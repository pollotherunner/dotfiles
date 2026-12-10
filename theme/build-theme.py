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
PANEL_RADIUS = 10         # raio dos cantos do painel (px)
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
    """Redesenha o corpo 9-slice do painel (mantém sombras/máscaras do Breeze)."""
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
    y0, y1 = 10, 54  # área do corpo no canvas original do Breeze
    body = {
        "center": (R, y0 + R, 44 - 2 * R, (y1 - y0) - 2 * R),
        "left": (0, y0 + R, R, (y1 - y0) - 2 * R),
        "right": (44 - R, y0 + R, R, (y1 - y0) - 2 * R),
        "top": (R, y0, 44 - 2 * R, R),
        "bottom": (R, y1 - R, 44 - 2 * R, R),
    }
    for name, (x, y, w, h) in body.items():
        g = find(root, name)
        g.attrib.pop("transform", None)
        for child in list(g):
            g.remove(child)
        rect = ET.SubElement(g, f"{{{SVG_NS}}}rect")
        set_geom(rect, x=x, y=y, width=w, height=h)
        rect.set("style", f"opacity:{PANEL_OPACITY};fill:currentColor")
        rect.set("class", "RicePanel")

    # highlight sutil de 1px no topo
    top = find(root, "top")
    hl = ET.SubElement(top, f"{{{SVG_NS}}}path")
    hl.set("style", "opacity:0.05;fill:currentColor")
    hl.set("class", "RiceHighlight")
    hl.set("fill", "currentColor")
    hl.set("d", f"M {R},{y0} V {y0 + 1} H {44 - R} V {y0} Z")

    corners = {
        "topleft": f"M 0,{y0 + R} H {R} V {y0} C {R - 7},{y0} 0,{y0 + R - 7} 0,{y0 + R} Z",
        "topright": f"M {44 - R},{y0} V {y0 + R} H 44 C 44,{y0 + R - 7} {44 - 7},{y0} {44 - R},{y0} Z",
        "bottomleft": f"M {R},{y1} V {y1 - R} H 0 C 0,{y1 - R + 7} {R - 7},{y1} {R},{y1} Z",
        "bottomright": f"M {44 - R},{y1} V {y1 - R} H 44 C 44,{y1 - R + 7} {44 - 7},{y1} {44 - R},{y1} Z",
    }
    for name, d in corners.items():
        g = find(root, name)
        g.attrib.pop("transform", None)
        for child in list(g):
            g.remove(child)
        path = ET.SubElement(g, f"{{{SVG_NS}}}path")
        path.set("d", d)
        path.set("style", f"opacity:{PANEL_OPACITY};fill:currentColor")
        path.set("class", "RicePanel")

    # margens do 9-slice
    hints = {
        "hint-left-margin": dict(x=0, y=30, width=R, height=4),
        "hint-right-margin": dict(x=44 - R, y=30, width=R, height=4),
        "hint-top-margin": dict(x=20, y=y0, width=4, height=R),
        "hint-bottom-margin": dict(x=20, y=y1 - R, width=4, height=R),
    }
    for hid, geom in hints.items():
        set_geom(find(root, hid), **geom)

    # máscaras (mesma geometria do corpo, deslocadas +113 como no Breeze)
    ox = 113
    masks = {
        "mask-center": dict(x=ox + R, y=y0 + R, width=44 - 2 * R, height=44 - 2 * R),
        "mask-left": dict(x=ox, y=y0 + R, width=R, height=44 - 2 * R),
        "mask-right": dict(x=ox + 44 - R, y=y0 + R, width=R, height=44 - 2 * R),
        "mask-top": dict(x=ox + R, y=y0, width=44 - 2 * R, height=R),
        "mask-bottom": dict(x=ox + R, y=y1 - R, width=44 - 2 * R, height=R),
    }
    for mid, geom in masks.items():
        el = find(root, mid)
        for k in list(el.attrib):
            if k.split("}")[-1] in ("x", "y", "width", "height", "transform"):
                del el.attrib[k]
        set_geom(el, **geom)
        el.set("style", "fill:#000000")

    for name, d in {
        "mask-topleft": f"M {ox},{y0 + R} H {ox + R} V {y0} C {ox + R - 7},{y0} {ox},{y0 + R - 7} {ox},{y0 + R} Z",
        "mask-topright": f"M {ox + 44 - R},{y0} V {y0 + R} H {ox + 44} C {ox + 44},{y0 + R - 7} {ox + 44 - 7},{y0} {ox + 44 - R},{y0} Z",
        "mask-bottomleft": f"M {ox + R},{y1} V {y1 - R} H {ox} C {ox},{y1 - R + 7} {ox + R - 7},{y1} {ox + R},{y1} Z",
        "mask-bottomright": f"M {ox + 44 - R},{y1} V {y1 - R} H {ox + 44} C {ox + 44},{y1 - R + 7} {ox + 44 - 7},{y1} {ox + 44 - R},{y1} Z",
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
        ("hover", "RiceItemHover", 0.10, 0.65, "#ffffff"),
        ("focus", "RiceItemFocus", 0.15, 0.90, "#ffffff"),
        ("focus-hover", "RiceItemFocus", 0.18, 0.90, "#ffffff"),
        ("attention", "RiceItemAttention", 0.28, 0.90, "#f5a623"),
        ("attention-hover", "RiceItemAttention", 0.32, 0.90, "#f5a623"),
        ("minimized", "RiceItemMinimized", 0.04, 0.35, "#ffffff"),
        ("progress", "RiceItemProgress", 0.25, 0.80, "#3daee9"),
        # launcher puro (sem janela aberta) não tem indicador
        ("launcher-hover", "RiceItemHover", 0.08, None, None),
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
