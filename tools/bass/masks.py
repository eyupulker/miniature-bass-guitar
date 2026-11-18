"""Masks cut from paper tape laid on baking paper: paint panels, the name stencil, fret-gap strips."""
from shapely.geometry import box
from shapely.ops import unary_union

from .part import Part
from .settings import FRET_W, G, NAME
from .shapes import FB_END, FX, hw, name_box, name_height, PANELS
from .text import text_region


def masks():
    out = []
    for k in ("A", "B"):
        out.append(Part(f"maske-{k}", "tape", PANELS[k], note=f"resim alanı {k} maskesi; kazınmış çizgiye oturt"))
    if NAME:
        x0, y0, x1, y1 = name_box()
        letters = text_region(NAME, (x0 + x1) / 2, (y0 + y1) / 2, name_height(), angle=-90)
        frame = box(x0, y0, x1, y1).difference(box(x0 + 1, y0 + 1, x1 - 1, y1 - 1))
        out.append(Part("isim-şablonu", "tape", unary_union([letters, frame]), note="harfler + hizalama çerçevesi"))
    return out


def fret_gap_masks(row_len=140, gap=3):
    """Tape strips that cover the fretboard between the frets while they are levelled and polished.
    One piece per gap, laid out in order (zero-fret gap first) so they come off the sheet sorted."""
    clear = FRET_W / 2 + 0.3
    spans = [(FX[n + 1] + clear, FX[n] - clear) for n in range(G["frets"])] + [(FB_END, FX[G["frets"]] - clear)]
    pieces, x, y, row_h = [], 0.0, 0.0, 0.0
    for x0, x1 in spans:
        w, h = x1 - x0, 2 * (hw((x0 + x1) / 2) + 5)          # 5 mm folds down over each fretboard edge
        if x > 0 and x + w > row_len:
            x, y, row_h = 0.0, y + row_h + gap, 0.0
        pieces.append(box(x, y, x + w, y + h))
        x, row_h = x + w + gap, max(row_h, h)
    return Part("perde-arası-maskeler", "tape", unary_union(pieces), handed=False,
                note=f"{len(spans)} parça, sırayla dizili: en büyüğü sıfır perde ile 1. perde arası; perde düzlemede klavyeyi korur")
