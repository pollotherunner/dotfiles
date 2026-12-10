#!/usr/bin/env bash
# Aplica a configuração do painel (centralizado, fit-content, floating,
# translúcido, sempre visível). Detecta o ID do painel automaticamente.
# Uso: ./scripts/apply-panel.sh [--restart]
set -euo pipefail

APPLETS="$HOME/.config/plasma-org.kde.plasma.desktop-appletsrc"
SHELLRC="$HOME/.config/plasmashellrc"

PANEL_ID="$(awk '
  /^\[Containments\]\[[0-9]+\]$/ { id=$0; gsub(/[^0-9]/, "", id) }
  /^plugin=org\.kde\.panel$/ { print id; exit }
' "$APPLETS")"

if [[ -z "${PANEL_ID:-}" ]]; then
  echo "Nenhum painel (org.kde.panel) encontrado em $APPLETS" >&2
  exit 1
fi

RESTART=0
if systemctl --user is-active --quiet plasma-plasmashell.service; then
  systemctl --user stop plasma-plasmashell.service
  RESTART=1
fi

kc() { kwriteconfig6 --file "$SHELLRC" --group PlasmaViews --group "Panel $PANEL_ID" --key "$1" "$2"; }

kc alignment 132            # centro
kc floating 1               # floating
kc panelVisibility 0        # sempre visível
kc panelOpacity 2           # translúcido
kc panelLengthMode 1        # fit content

kwriteconfig6 --file "$SHELLRC" --group PlasmaViews --group "Panel $PANEL_ID" --group Defaults --key thickness 46

if [[ "$RESTART" == "1" && "${1:-}" != "--no-restart" ]]; then
  systemctl --user start plasma-plasmashell.service
  echo "Painel $PANEL_ID configurado e plasmashell reiniciado."
else
  echo "Painel $PANEL_ID configurado. Reinicie o plasmashell ou faça logout/login."
fi
