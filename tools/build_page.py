"""Build the English and Turkish project pages from their templates and the mini geometry.

The Turkish page also gets the current design from tools/cutfiles.py (cavity, pockets, back
cover, dots, dowels, rods, comb, bridge) and is drawn left- or right-handed like the cut files.
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import cutfiles as cf  # noqa: E402
from shapely.geometry import LineString, box  # noqa: E402

PAGES = [("page_template.html", "candy-apple-mini-bass.html"),
         ("page_template_tr.html", "seker-elma-mini-bas.html")]
geo = json.loads((ROOT / "geometry" / "mini_geometry.json").read_text())
length = round(max(p[0] for p in geo["head"]) - 2)


def pts(g):
    return [[round(x, 1), round(y, 1)] for x, y in g.exterior.coords]


def rings(g):
    return [pts(q) for q in cf.polys(g)]


def ring(r):
    return [[round(x, 1), round(y, 1)] for x, y in r.coords]


def solids(g, tol=0.12):
    """Polygons as [exterior, *holes], small slivers dropped."""
    out = []
    for q in cf.polys(g):
        if q.geom_type != "Polygon" or q.area < 4:
            continue
        q = q.simplify(tol, preserve_topology=True)
        out.append([ring(q.exterior)] + [ring(i) for i in q.interiors])
    return out


def lines(gs, tol=0.15):
    return [ring(ln.simplify(tol)) for ln in cf.flat_lines(gs)]


def parts_3d():
    """Real part shapes for the 3D build. A and B are split into body, neck strip and head
    so the neck can be carved and the body rounded separately."""
    A, B, card, fb = cf.layer_a(), cf.layer_b(), cf.test_card_ply(), cf.fretboard()
    nut_side = box(0, -300, cf.NUT + 2, 300)
    out = {f"L{n}": solids(cf.body_layer(n).region) for n in (1, 2, 3)}
    for k, part in (("A", A), ("B", B)):
        rest = part.region.difference(cf.BODY)
        out[k + "_body"] = solids(part.region.intersection(cf.BODY))
        out[k + "_strip"] = solids(rest.intersection(nut_side))
        out[k + "_head"] = solids(rest.difference(nut_side))
    out["FB"] = solids(fb.region, 0.05)
    out["card"] = solids(card.region, 0.05)
    out["base"] = solids(cf.bridge_base().region)
    out["K"] = solids(cf.bridge_plate("K", 0).region)
    out["T"] = solids(cf.bridge_plate("T", 0).region)
    out["cover"] = solids(cf.back_cover().region)
    panel_lines = [LineString(q.exterior.coords) for q in cf.PANELS.values()]
    etch = {k: lines([ln for ln in cf.flat_lines(part.etch) if not any(ln.equals(q) for q in panel_lines)])
            for k, part in (("A", A), ("B", B), ("L1", cf.body_layer(1)))}
    x0, y0, x1, y1 = cf.name_box()
    return {"parts": out, "etch": etch, "fb_slots": lines(fb.drawn), "card_lines": lines(card.drawn + card.etch),
            "pins": [[round(cf.dot_x(n), 1), 0] for n in cf.DOT_FRETS],
            "plugs": [[round(cf.dot_x(12), 1), -9], [round(cf.dot_x(12), 1), 9]],
            "cover_screws": [list(p) for p in cf.COVER_SCREWS],
            "name_box": [[round(x0, 1), round(y0, 1)], [round(x1, 1), round(y1, 1)]]}


def current_design():
    """Right-handed shapes from the cut-file generator, in the page's coordinates."""
    dot_pts = [(cf.dot_x(n), 0) for n in cf.DOT_FRETS] + [(cf.dot_x(12), -9), (cf.dot_x(12), 9)]
    return {
        "lefty": cf.LEFT,
        "ply": cf.T, "acrylic": cf.TA,
        "cavity": rings(cf.CAVITY), "opening": rings(cf.OPENING), "cover": rings(cf.COVER),
        "pockets": rings(cf.B_POCKETS), "wire": rings(cf.WIRE_SLOT),
        "panels": {k: pts(v) for k, v in cf.PANELS.items()},
        "dots": [[round(x, 1), y] for x, y in dot_pts],
        "dowels": [list(p) for p in cf.DOWELS],
        "rods": {"x0": round(cf.ROD_X0, 1), "x1": round(cf.ROD_X1, 1), "y": cf.ROD_Y},
        "comb_x": round(cf.COMB_X, 1), "fb_tail": round(cf.FB_TAIL, 1),
        "bridge": rings(cf.bridge_outline()), "saddle_x": round(cf.XS, 1), "saddle_half": cf.SADDLE_HALF,
        "screws": [list(p) for p in cf.BRIDGE_SCREWS],
        "knob": list(cf.KNOB),
        "stop": rings(cf.BODY.buffer(-cf.STOP_BODY)),
        **parts_3d(),
    }


def mirror(v):
    """Flip y everywhere: the page shows the front view the same way the cut-file preview does."""
    if isinstance(v, list):
        if len(v) == 2 and all(isinstance(a, (int, float)) for a in v):
            return [v[0], -v[1]]
        return [mirror(a) for a in v]
    if isinstance(v, dict):
        out = {k: mirror(a) for k, a in v.items()}
        if "cy" in out:
            out["cy"] = -out["cy"]
        if "y0" in out and "y1" in out:
            out["y0"], out["y1"] = -v["y1"], -v["y0"]
        return out
    return v


tr_geo = dict(geo, cut=current_design())
if cf.LEFT:
    keep = {k: tr_geo[k] for k in ("units", "scale", "saddle_x", "nut_x", "frets", "fret_x", "neck", "pickups", "bridge", "checks")}
    tr_geo = dict(mirror(tr_geo), **keep)
    tr_geo["cut"]["lefty"] = True
    tr_geo["cut"]["rods"]["y"] = cf.ROD_Y

for template, name in PAGES:
    page = (ROOT / "tools" / template).read_text()
    data = tr_geo if name.startswith("seker") else geo
    page = page.replace("__GEO__", json.dumps(data, separators=(",", ":")))
    page = page.replace("__LEN__", str(length))
    assert "__GEO__" not in page and "__LEN__" not in page

    out = ROOT / "docs" / name
    out.write_text(page)
    print(f"wrote {out} ({len(page) // 1024} KB), length {length} mm")
