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

PAGES = [("page_template.html", "candy-apple-mini-bass.html"),
         ("page_template_tr.html", "seker-elma-mini-bas.html")]
geo = json.loads((ROOT / "geometry" / "mini_geometry.json").read_text())
length = round(max(p[0] for p in geo["head"]) - 2)


def pts(g):
    return [[round(x, 1), round(y, 1)] for x, y in g.exterior.coords]


def rings(g):
    return [pts(q) for q in cf.polys(g)]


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
