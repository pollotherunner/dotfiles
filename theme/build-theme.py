#!/usr/bin/env python3
"""
Gera o Plasma Style "Rice Charcoal" a partir do tema Breeze default do sistema.

O tema resultante é instalado em ~/.local/share/plasma/desktoptheme/rice-charcoal
e contém:
  - fundo de painel charcoal translúcido com cantos arredondados (raio 12)
  - itens de taskbar com hover/ativo arredondados e neutros
  - sombras, máscaras e demais assets herdados do Breeze

Uso: python3 theme/build-theme.py
"""
import gzip
import json
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

SRC = Path("/usr/share/plasma/desktoptheme/default")
THEME = Path.home() / ".local/share/plasma/desktoptheme/rice-charcoal"
SVG_NS = "http://www.w3.org/2000/svg"

# ----------------------- ajustes do rice -----------------------
PANEL_COLOR = "#1e1e1e"   # charcoal (preto "menos escuro")
PANEL_OPACITY = "0.82"    # transparência do fundo do painel
PANEL_RADIUS = 3         # raio dos cantos do painel (px)
TASK_RADIUS = 6           # raio dos itens da taskbar (px)
# ---------------------------------------------------------------


def load_svgz(path: Path) -> ET.Element:
    with gzip.open(path, "rb") as f:
        return ET.fromstring(f.read())


def find(root: ET.Element, id_: str) -> ET.Element:
    for el in root.iter():
        if el.get("id") == id_:
            return el
    raise KeyError(id_)


def set_geom(el: ET.Element, **kw):
    for k, v in kw.items():
        el.set(k, str(v))


def patch_panel(root: ET.Element) -> ET.Element:
    """Redesenha o corpo 9-slice do painel (base + variante floating)."""
    NS = f"{{{SVG_NS}}}"

    style = find(root, "current-color-scheme")
    style.text = f"""
            .RicePanel {{
                color:{PANEL_COLOR};
            }}
            .RiceHighlight {{
                color:#ffffff;
            }}
            .ColorScheme-Text {{
                color:#232629;
            }}
            .ColorScheme-Background {{
                color:#eff0f1;
            }}
    """

    R = PANEL_RADIUS
    C = R * 0.42
    SIZE = 44

    # canvas maior para caber a variante floating
    root.set("width", "210")
    root.set("height", "130")
    root.set("viewBox", "0 0 210 130")

    def body_elements(prefix: str, x0: float, y0: float):
        """Desenha um corpo 9-slice (ids com prefixo)."""
        y1 = y0 + SIZE
        groups = {}
        for name in ("center", "left", "right", "top", "bottom",
                     "topleft", "topright", "bottomleft", "bottomright"):
            gid = f"{prefix}{name}"
            g = None
            for el in root.iter():
                if el.get("id") == gid:
                    g = el
                    break
            if g is None:
                g = ET.SubElement(root, f"{NS}g", {"id": gid})
            g.attrib.pop("transform", None)
            for child in list(g):
                g.remove(child)
            groups[name] = g

        def rect(name, x, y, w, h):
            ET.SubElement(groups[name], f"{NS}rect", {
                "x": str(x), "y": str(y), "width": str(w), "height": str(h),
                "style": f"opacity:{PANEL_OPACITY};fill:currentColor",
                "class": "RicePanel",
            })

        rect("center", x0 + R, y0 + R, SIZE - 2 * R, SIZE - 2 * R)
        rect("left", x0, y0 + R, R, SIZE - 2 * R)
        rect("right", x0 + SIZE - R, y0 + R, R, SIZE - 2 * R)
        rect("top", x0 + R, y0, SIZE - 2 * R, R)
        rect("bottom", x0 + R, y0 + SIZE - R, SIZE - 2 * R, R)

        def path(name, d):
            ET.SubElement(groups[name], f"{NS}path", {
                "d": d,
                "style": f"opacity:{PANEL_OPACITY};fill:currentColor",
                "class": "RicePanel",
            })

        path("topleft",
             f"M {x0},{y0 + R} H {x0 + R} V {y0} "
             f"C {x0 + R - C},{y0} {x0},{y0 + R - C} {x0},{y0 + R} Z")
        path("topright",
             f"M {x0 + SIZE - R},{y0} V {y0 + R} H {x0 + SIZE} "
             f"C {x0 + SIZE},{y0 + R - C} {x0 + SIZE - C},{y0} {x0 + SIZE - R},{y0} Z")
        path("bottomleft",
             f"M {x0 + R},{y1} V {y1 - R} H {x0} "
             f"C {x0},{y1 - R + C} {x0 + R - C},{y1} {x0 + R},{y1} Z")
        path("bottomright",
             f"M {x0 + SIZE - R},{y1} V {y1 - R} H {x0 + SIZE} "
             f"C {x0 + SIZE},{y1 - R + C} {x0 + SIZE - C},{y1} {x0 + SIZE - R},{y1} Z")

        # highlight sutil de 1px no topo
        ET.SubElement(groups["top"], f"{NS}path", {
            "style": "opacity:0.05;fill:currentColor",
            "class": "RiceHighlight",
            "fill": "currentColor",
            "d": f"M {x0 + R},{y0} V {y0 + 1} H {x0 + SIZE - R} V {y0} Z",
        })

    # corpo usado quando o painel está anexado (top bar) / base
    body_elements("", 0, 10)
    # corpo usado quando o painel está floating (bottom)
    body_elements("floating-", 160, 66)

    # margens do 9-slice base
    hints = {
        "hint-left-margin": dict(x=0, y=30, width=R, height=4),
        "hint-right-margin": dict(x=SIZE - R, y=30, width=R, height=4),
        "hint-top-margin": dict(x=20, y=10, width=4, height=R),
        "hint-bottom-margin": dict(x=20, y=54 - R, width=4, height=R),
    }
    for hid, geom in hints.items():
        set_geom(find(root, hid), **geom)

    # margens da variante floating = gap de 4px até a borda da tela
    fhints = {
        "floating-hint-left-margin": dict(x=160, y=116, width=4, height=4),
        "floating-hint-right-margin": dict(x=200, y=116, width=4, height=4),
        "floating-hint-top-margin": dict(x=180, y=116, width=4, height=4),
        "floating-hint-bottom-margin": dict(x=180, y=120, width=4, height=4),
    }
    for hid, geom in fhints.items():
        g = None
        for el in root.iter():
            if el.get("id") == hid:
                g = el
                break
        if g is None:
            g = ET.SubElement(root, f"{NS}rect", {"id": hid})
        set_geom(g, **geom)
        g.set("style", "fill:#ff00ff")

    # máscaras do corpo base (a variante floating usa o alpha do próprio fundo)
    ox = 113
    masks = {
        "mask-center": dict(x=ox + R, y=10 + R, width=SIZE - 2 * R, height=SIZE - 2 * R),
        "mask-left": dict(x=ox, y=10 + R, width=R, height=SIZE - 2 * R),
        "mask-right": dict(x=ox + SIZE - R, y=10 + R, width=R, height=SIZE - 2 * R),
        "mask-top": dict(x=ox + R, y=10, width=SIZE - 2 * R, height=R),
        "mask-bottom": dict(x=ox + R, y=54 - R, width=SIZE - 2 * R, height=R),
    }
    for mid, geom in masks.items():
        el = find(root, mid)
        for k in list(el.attrib):
            if k.split("}")[-1] in ("x", "y", "width", "height", "transform"):
                del el.attrib[k]
        set_geom(el, **geom)
        el.set("style", "fill:#000000")

    for name, d in {
        "mask-topleft": f"M {ox},{10 + R} H {ox + R} V 10 C {ox + R - C},10 {ox},{10 + R - C} {ox},{10 + R} Z",
        "mask-topright": f"M {ox + SIZE - R},10 V {10 + R} H {ox + SIZE} C {ox + SIZE},{10 + R - C} {ox + SIZE - C},10 {ox + SIZE - R},10 Z",
        "mask-bottomleft": f"M {ox + R},54 V {54 - R} H {ox} C {ox},{54 - R + C} {ox + R - C},54 {ox + R},54 Z",
        "mask-bottomright": f"M {ox + SIZE - R},54 V {54 - R} H {ox + SIZE} C {ox + SIZE},{54 - R + C} {ox + SIZE - C},54 {ox + SIZE - R},54 Z",
    }.items():
        el = find(root, name)
        if "transform" in el.attrib:
            del el.attrib["transform"]
        el.set("d", d)
        el.set("style", "fill:#000000")

    return root


def build_tasks() -> ET.Element:
    """tasks.svg: raio 6, estados neutros, padding 4px e linha de app aberto."""
    NS = f"{{{SVG_NS}}}"
    # state, classe, opacidade do tile, opacidade da linha, cor da linha
    states = [
        ("normal", "RiceItemNormal", 0.0, 0.55, "#ffffff"),
        ("hover", "RiceItemHover", 0.0, 0.65, "#ffffff"),
        ("focus", "RiceItemFocus", 0.0, 0.90, "#ffffff"),
        ("focus-hover", "RiceItemFocus", 0.0, 0.90, "#ffffff"),
        ("attention", "RiceItemAttention", 0.0, 0.90, "#f5a623"),
        ("attention-hover", "RiceItemAttention", 0.0, 0.90, "#f5a623"),
        ("minimized", "RiceItemMinimized", 0.0, 0.35, "#ffffff"),
        ("progress", "RiceItemProgress", 0.0, 0.80, "#3daee9"),
        # launcher puro (sem janela aberta) não tem indicador
        ("launcher-hover", "RiceItemHover", 0.0, None, None),
    ]
    width = len(states) * 50
    root = ET.Element(f"{NS}svg", {
        "id": "rice-tasks",
        "width": str(width),
        "height": "112",
        "viewBox": f"0 0 {width} 112",
        "version": "1.1",
    })
    style = ET.SubElement(root, f"{NS}style", {"type": "text/css", "id": "current-color-scheme"})
    style.text = """
        .RiceItemNormal { color:#ffffff; }
        .RiceItemHover { color:#ffffff; }
        .RiceItemFocus { color:#ffffff; }
        .RiceItemAttention { color:#f5a623; }
        .RiceItemProgress { color:#3daee9; }
        .RiceItemMinimized { color:#ffffff; }
    """

    R = TASK_RADIUS
    size = 44
    for i, (state, cls, opacity, line_opacity, line_color) in enumerate(states):
        cx, cy = i * 50, 0
        base = {
            "center": (cx + R, cy + R, size - 2 * R, size - 2 * R),
            "left": (cx, cy + R, R, size - 2 * R),
            "right": (cx + size - R, cy + R, R, size - 2 * R),
            "top": (cx + R, cy, size - 2 * R, R),
            "bottom": (cx + R, cy + size - R, size - 2 * R, R),
        }
        for name, (x, y, w, h) in base.items():
            g = ET.SubElement(root, f"{NS}g", {"id": f"{state}-{name}"})
            ET.SubElement(g, f"{NS}rect", {
                "x": str(x), "y": str(y), "width": str(w), "height": str(h),
                "style": f"opacity:{opacity};fill:currentColor", "class": cls,
            })

        corners = {
            "topleft": f"M {cx},{cy + R} H {cx + R} V {cy} C {cx + R - 4},{cy} {cx},{cy + R - 4} {cx},{cy + R} Z",
            "topright": f"M {cx + size - R},{cy} V {cy + R} H {cx + size} C {cx + size},{cy + R - 4} {cx + size - 4},{cy} {cx + size - R},{cy} Z",
            "bottomleft": f"M {cx + R},{cy + size} V {cy + size - R} H {cx} C {cx},{cy + size - R + 4} {cx + R - 4},{cy + size} {cx + R},{cy + size} Z",
            "bottomright": f"M {cx + size - R},{cy + size} V {cy + size - R} H {cx + size} C {cx + size},{cy + size - R + 4} {cx + size - 4},{cy + size} {cx + size - R},{cy + size} Z",
        }
        for name, d in corners.items():
            g = ET.SubElement(root, f"{NS}g", {"id": f"{state}-{name}"})
            ET.SubElement(g, f"{NS}path", {
                "d": d, "style": f"opacity:{opacity};fill:currentColor", "class": cls,
            })

        # hints de margem (padding de 4px independente do raio visual)
        for j, side in enumerate(("top", "bottom", "left", "right")):
            ET.SubElement(root, f"{NS}rect", {
                "id": f"{state}-hint-{side}-margin",
                "x": str(cx + j * 6), "y": "52", "width": "4", "height": "4",
                "style": "fill:#ff00ff",
            })

        # overlay: linha indicadora de app aberto (esticada no item)
        if line_opacity is not None:
            g = ET.SubElement(root, f"{NS}g", {"id": f"{state}-overlay"})
            ET.SubElement(g, f"{NS}rect", {
                "x": str(cx), "y": "60", "width": str(size), "height": str(size),
                "fill": "#ffffff", "fill-opacity": "0.001",
            })
            ET.SubElement(g, f"{NS}rect", {
                "x": str(cx + 12), "y": "100", "width": "20", "height": "3.5",
                "rx": "1.75", "fill": line_color,
                "fill-opacity": str(line_opacity),
            })
            ET.SubElement(root, f"{NS}rect", {
                "id": f"{state}-hint-overlay-stretch",
                "x": str(cx + 22), "y": "106", "width": "4", "height": "4",
                "style": "fill:#00ff00",
            })

    return root


def main():
    if not SRC.exists():
        raise SystemExit(f"tema Breeze não encontrado em {SRC}")
    if THEME.exists():
        shutil.rmtree(THEME)
    shutil.copytree(SRC, THEME)

    meta_path = THEME / "metadata.json"
    meta = json.loads(meta_path.read_text())
    meta["KPlugin"]["Id"] = "rice-charcoal"
    meta["KPlugin"]["Name"] = "Rice Charcoal"
    meta_path.write_text(json.dumps(meta, indent=4, ensure_ascii=False))

    panel_files = [THEME / "widgets/panel-background.svgz"]
    for variant in ("translucent", "solid", "opaque"):
        p = THEME / variant / "widgets/panel-background.svgz"
        if p.exists():
            panel_files.append(p)
    for path in panel_files:
        panel = patch_panel(load_svgz(path))
        with gzip.open(path, "wb", compresslevel=9) as f:
            f.write(ET.tostring(panel, encoding="utf-8", xml_declaration=True))

    tasks = build_tasks()
    with gzip.open(THEME / "widgets/tasks.svgz", "wb", compresslevel=9) as f:
        f.write(ET.tostring(tasks, encoding="utf-8", xml_declaration=True))

    print(f"tema criado em {THEME} ({len(panel_files)} variantes de painel)")


if __name__ == "__main__":
    main()
