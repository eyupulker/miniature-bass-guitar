"""Build the English and Turkish project pages from their templates and the mini geometry."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = [("page_template.html", "candy-apple-mini-bass.html"),
         ("page_template_tr.html", "seker-elma-mini-bas.html")]
geo = json.loads((ROOT / "geometry" / "mini_geometry.json").read_text())
length = round(max(p[0] for p in geo["head"]) - 2)

for template, name in PAGES:
    page = (ROOT / "tools" / template).read_text()
    page = page.replace("__GEO__", json.dumps(geo, separators=(",", ":")))
    page = page.replace("__LEN__", str(length))
    assert "__GEO__" not in page and "__LEN__" not in page

    out = ROOT / "docs" / name
    out.write_text(page)
    print(f"wrote {out} ({len(page) // 1024} KB), length {length} mm")
