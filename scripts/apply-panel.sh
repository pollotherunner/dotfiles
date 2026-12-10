#!/usr/bin/env bash
# Monta o layout do rice:
#   - top bar full-width: logo Arch, bolinhas de desktops, título da janela
#     centralizado, tray, relógio e lock/logout
#   - painel inferior: só apps, centralizado, fit-content, sempre flutuando
# Idempotente: se os painéis/widgets já existirem, só reconfigura.
# Requer os widgets de scripts/install-widgets.sh.
set -euo pipefail

LAYOUT_JS=$(cat <<'JS'
var all = panels();
var bottom = null;
var top = null;

function widgetsOfType(p, t) {
    var ws = p.widgets();
    var out = [];
    for (var i = 0; i < ws.length; i++) {
        if (ws[i].type === t) out.push(ws[i]);
    }
    return out;
}
function typesOf(p) {
    var ws = p.widgets();
    var out = [];
    for (var i = 0; i < ws.length; i++) out.push(ws[i].type);
    return out;
}
function ensureTop(type) {
    var ws = widgetsOfType(top, type);
    return ws.length ? ws[0] : top.addWidget(type);
}

for (var i = 0; i < all.length; i++) {
    var p = all[i];
    if (p.location === "top") top = p;
    if (p.location === "bottom") {
        if (typesOf(p).indexOf("org.kde.plasma.icontasks") !== -1) bottom = p;
        else if (!bottom) bottom = p;
    }
}

var needed = ["org.rice.archlogo", "org.rice.desktopdots", "org.rice.windowtitle"];
var missing = [];
for (var i = 0; i < needed.length; i++) {
    if (knownWidgetTypes.indexOf(needed[i]) === -1) missing.push(needed[i]);
}

if (missing.length) {
    print("ERRO: widgets ausentes: " + missing.join(", ") + " — rode scripts/install-widgets.sh --restart");
} else if (!bottom) {
    print("ERRO: painel inferior nao encontrado");
} else {
    if (!top) {
        top = new Panel("org.kde.panel");
        top.objectName = "rice-topbar";
    }
    top.location = "top";
    top.height = 30;
    top.floating = false;
    top.hiding = "none";
    top.opacity = "translucent";
    top.lengthMode = "fill";
    top.alignment = "center";

    // remove appmenu/spacers da versão anterior do layout
    var old = widgetsOfType(top, "org.kde.plasma.appmenu")
        .concat(widgetsOfType(top, "org.kde.plasma.panelspacer"));
    for (var i = 0; i < old.length; i++) {
        old[i].remove();
    }

    var logo = ensureTop("org.rice.archlogo");
    var dots = ensureTop("org.rice.desktopdots");
    var title = ensureTop("org.rice.windowtitle");

    var trays = widgetsOfType(top, "org.kde.plasma.systemtray");
    if (!trays.length) {
        var bt = widgetsOfType(bottom, "org.kde.plasma.systemtray");
        trays.push(bt.length ? top.addWidget(bt[0]) : top.addWidget("org.kde.plasma.systemtray"));
    }

    var clocks = widgetsOfType(top, "org.kde.plasma.digitalclock");
    if (!clocks.length) {
        var bc = widgetsOfType(bottom, "org.kde.plasma.digitalclock");
        clocks.push(bc.length ? top.addWidget(bc[0]) : top.addWidget("org.kde.plasma.digitalclock"));
    }

    var locks = widgetsOfType(top, "org.kde.plasma.lock_logout");
    if (!locks.length) {
        locks.push(top.addWidget("org.kde.plasma.lock_logout"));
    }

    // inferior: só apps
    var bw = bottom.widgets();
    var hasTasks = false;
    for (var i = 0; i < bw.length; i++) {
        if (bw[i].type === "org.kde.plasma.icontasks") hasTasks = true;
    }
    for (var i = 0; i < bw.length; i++) {
        if (bw[i].type !== "org.kde.plasma.icontasks") {
            bw[i].remove();
        }
    }
    if (!hasTasks) {
        bottom.addWidget("org.kde.plasma.icontasks");
    }

    bottom.floating = true;
    bottom.hiding = "autohide"; // visível só quando o mouse encosta na borda
    bottom.opacity = "translucent";
    bottom.lengthMode = "fit";
    bottom.alignment = "center";
    bottom.height = 50;

    print("LAYOUT top=" + top.id
        + " bottom=" + bottom.id
        + " logo=" + logo.id
        + " dots=" + dots.id
        + " title=" + title.id
        + " tray=" + trays[0].id
        + " clock=" + clocks[0].id
        + " lock=" + locks[0].id);
}
JS
)

OUT=$(qdbus6 org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript "$LAYOUT_JS")
echo "$OUT"

val() { grep -oE "(^| )$1=[0-9]+" <<<"$OUT" | head -1 | cut -d= -f2; }

TOP_ID=$(val top)
BOTTOM_ID=$(val bottom)
if [[ -z "${TOP_ID:-}" || -z "${BOTTOM_ID:-}" ]]; then
  echo "Falha ao montar o layout (veja a saída acima)." >&2
  exit 1
fi

# AppletOrder explícito (a ordem de inserção dos widgets movidos não é confiável)
ORDER="$(val logo);$(val dots);$(val title);$(val tray);$(val clock);$(val lock)"

systemctl --user stop plasma-plasmashell.service
kwriteconfig6 --file "$HOME/.config/plasma-org.kde.plasma.desktop-appletsrc" \
  --group Containments --group "$TOP_ID" --group General \
  --key AppletOrder "$ORDER"
systemctl --user start plasma-plasmashell.service

echo "Layout aplicado: bottom=$BOTTOM_ID (só apps, flutuando), top=$TOP_ID (top bar)."
