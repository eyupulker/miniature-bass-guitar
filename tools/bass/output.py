"""Writers: SVG, DXF (R2010 and R12), PNG previews of each sheet, and the assembled front view."""
import logging
from collections import OrderedDict

import ezdxf
from PIL import Image, ImageDraw, ImageFont

from .acrylic import bridge_outline
from .settings import FONT_PATH, G, LEFT, OUT, STR_D
from .shapes import (
    A_OUT, BR_Y, CAVITY, COVERS, DOT_FRETS, dot_x, FB_END, FB_TAIL, FX, HEAD, HEEL_X, hw, KNOB, NUT, NUT_Y,
    PANELS, polys, POSTS, SADDLE, strip)


COLORS = {"etch": "#0000FF", "inner": "#FF00FF", "outer": "#FF0000"}
DXF_LAYERS = {"etch": ("1_KAZIMA_mavi", 5), "inner": ("2_IC_KESIM_mor", 6), "outer": ("3_DIS_KESIM_kirmizi", 1)}
R12_LAYERS = {"etch": "1_KAZIMA_MAVI", "inner": "2_IC_KESIM_MOR", "outer": "3_DIS_KESIM_KIRMIZI"}

# Fixed creation dates and GUIDs: a DXF only changes in git when its drawing changes.
ezdxf.options.write_fixed_meta_data_for_testing = True
logging.getLogger("ezdxf").setLevel(logging.ERROR)          # R12 warns that it has no $INSUNITS


def coords(g):
    return [(round(x, 3), round(y, 3)) for x, y in g.coords]


def sheet_paths(sheet):
    paths = {"etch": [], "inner": [], "outer": []}
    feet = []
    for part, outer, inner, drawn, etch, foot in sheet.geometry():
        paths["outer"] += outer
        paths["inner"] += inner + drawn
        paths["etch"] += etch
        feet.append((part, foot))
    return paths, feet


def write_svg(sheet, paths):
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{sheet.w}mm" height="{sheet.h}mm" '
             f'viewBox="0 0 {sheet.w} {sheet.h}">',
             f"<title>{sheet.title}</title>"]
    for op in ("etch", "inner", "outer"):
        lines.append(f'<g id="{op}" fill="none" stroke="{COLORS[op]}" stroke-width="0.1">')
        for g in paths[op]:
            pts = coords(g)
            closed = len(pts) > 2 and pts[0] == pts[-1]
            d = "M" + " L".join(f"{x},{y}" for x, y in (pts[:-1] if closed else pts)) + (" Z" if closed else "")
            lines.append(f'<path d="{d}"/>')
        lines.append("</g>")
    lines.append("</svg>")
    (OUT / f"{sheet.name}.svg").write_text("\n".join(lines))


def _write_dxf(sheet, paths, version, path):
    """One sheet as a DXF: a layer per operation, closed paths as closed polylines, y flipped (DXF y points up)."""
    r12 = version == "R12"                                   # R12 has POLYLINE only and no $INSUNITS; the drawing is mm, 1:1
    doc = ezdxf.new(version)
    if not r12:
        doc.units = ezdxf.units.MM
    msp = doc.modelspace()
    add = msp.add_polyline2d if r12 else msp.add_lwpolyline
    for op, (name, aci) in DXF_LAYERS.items():
        name = R12_LAYERS[op] if r12 else name
        doc.layers.add(name, color=aci)
        for g in paths[op]:
            pts = [(x, sheet.h - y) for x, y in coords(g)]
            closed = len(pts) > 2 and pts[0] == pts[-1]
            add(pts[:-1] if closed else pts, close=closed, dxfattribs={"layer": name, "color": aci})
    if not r12:
        doc.header["$EXTMIN"] = (0, 0, 0)
        doc.header["$EXTMAX"] = (sheet.w, sheet.h, 0)
        # ezdxf adds the CLASS entries for the entity types in use from a set, so their order changes from run
        # to run; register them now in a fixed order (saving keeps entries that are already there).
        doc.classes.add_required_classes(doc.dxfversion)
        doc.classes.classes = OrderedDict(sorted(doc.classes.classes.items()))
    path.parent.mkdir(exist_ok=True)
    doc.saveas(path)


def write_dxf(sheet, paths):
    _write_dxf(sheet, paths, "R2010", OUT / f"{sheet.name}.dxf")


def write_dxf_r12(sheet, paths):
    """The same drawing as an R12 DXF, for laser software that will not open R2010."""
    _write_dxf(sheet, paths, "R12", OUT / "r12" / f"{sheet.name}.dxf")


def write_png(sheet, paths, feet, px=1.6):
    W, H = int(sheet.w * px), int(sheet.h * px)
    bg = {"ply": (236, 214, 178), "acr": (60, 60, 64), "tape": (250, 246, 225)}[sheet.material]
    im = Image.new("RGB", (W + 40, H + 70), (250, 250, 248))
    d = ImageDraw.Draw(im)
    d.rectangle([20, 50, 20 + W, 50 + H], fill=bg, outline=(120, 120, 120))
    font = ImageFont.truetype(FONT_PATH, 22)
    small = ImageFont.truetype(FONT_PATH, 13)
    d.text((20, 12), f"{sheet.name} · {sheet.title}", fill=(30, 30, 30), font=font)

    def P(x, y):
        return (20 + x * px, 50 + y * px)

    for x0, y0, x1, y1 in sheet.reserved:
        for i in range(int(x0), int(x1), 12):
            d.line([P(i, y0), P(min(i + 6, x1), y0)], fill=(90, 90, 90), width=1)
            d.line([P(i, y1), P(min(i + 6, x1), y1)], fill=(90, 90, 90), width=1)
        for j in range(int(y0), int(y1), 12):
            d.line([P(x0, j), P(x0, min(j + 6, y1))], fill=(90, 90, 90), width=1)
            d.line([P(x1, j), P(x1, min(j + 6, y1))], fill=(90, 90, 90), width=1)
    rgb = {"etch": (30, 60, 230), "inner": (210, 0, 210), "outer": (220, 20, 20)}
    if sheet.material == "acr":
        rgb["etch"] = (120, 170, 255)
    for op in ("etch", "inner", "outer"):
        for g in paths[op]:
            d.line([P(x, y) for x, y in g.coords], fill=rgb[op], width=1 if op == "etch" else 2)
    for part, foot in feet:
        b = foot.bounds
        d.text(P(b[0] + 1, b[1] + 1), part.name, fill=(0, 110, 0), font=small)
    im.save(OUT / f"{sheet.name}.png")


def assembly_png(parts, px=1.4):
    """Top view of the finished instrument, to check orientation and layout at a glance."""
    W, H = int(740 * px), int(260 * px)
    im = Image.new("RGB", (W, H + 50 + 20), (250, 250, 248))
    d = ImageDraw.Draw(im)
    font = ImageFont.truetype(FONT_PATH, 18)
    d.text((10, 10), f"Önden görünüm · {'SOLAK' if LEFT else 'SAĞ ELLE'} · bas tarafı {'altta' if LEFT else 'üstte'}", fill=(30, 30, 30), font=font)
    m = -1 if LEFT else 1

    def P(x, y):
        return (10 + x * px, 50 + (130 + m * y) * px)

    def oval(x, y, r, **kw):
        (ax, ay), (bx, by) = P(x - r, y - r), P(x + r, y + r)
        d.ellipse([min(ax, bx), min(ay, by), max(ax, bx), max(ay, by)], **kw)

    def poly(g, fill=None, outline=(0, 0, 0), width=1):
        for p in polys(g):
            d.polygon([P(*c) for c in p.exterior.coords], fill=fill, outline=outline)

    poly(A_OUT, fill=(190, 30, 40))
    poly(strip(HEEL_X, NUT, hw), fill=(214, 186, 140))
    poly(HEAD, fill=(190, 30, 40))
    for k in ("A", "B"):
        poly(PANELS[k], fill=(234, 215, 181), outline=(40, 80, 200))
    poly(strip(FB_END, FB_TAIL, hw), fill=(45, 30, 25))
    for n in range(G["frets"] + 1):
        d.line([P(FX[n], -hw(FX[n]) + 2), P(FX[n], hw(FX[n]) - 2)], fill=(200, 200, 200), width=2)
    for n in DOT_FRETS:
        oval(dot_x(n), 0, 3, fill=(225, 200, 160))
    for y in (-9, 9):
        oval(dot_x(12), y, 3, fill=(225, 200, 160))
    poly(bridge_outline(), fill=(20, 20, 22))
    for c in COVERS:
        poly(c, fill=(20, 20, 22))
    for p in polys(CAVITY):
        d.line([P(*c) for c in p.exterior.coords], fill=(255, 230, 120), width=1)
    oval(*KNOB, 8, outline=(255, 255, 255))
    for x, y in POSTS:
        oval(x, y, 5, fill=(200, 200, 205))
    for k in range(4):
        d.line([P(SADDLE, BR_Y[k]), P(NUT, NUT_Y[k]), P(*POSTS[k])], fill=(10, 10, 10), width=max(1, int(STR_D[k] * px * 0.6)))
    small = ImageFont.truetype(FONT_PATH, 14)
    side = "altta" if LEFT else "üstte"
    d.text((10, H + 22), f"Bas tarafı (E, kalın tel) {side} · beyaz halka: düğme yeri (sonra) · sarı: gövdenin içindeki boşluk · bej: resim alanları",
           fill=(60, 60, 60), font=small)
    im.save(OUT / "onizleme-montaj.png")
