"""Generate the laser cut files for the mini bass from olcumler.toml and the traced geometry.

Run:  .venv/bin/python tools/cutfiles.py   (or: make kesim)
Writes cut/*.svg and cut/*.dxf (one per sheet), cut/r12/*.dxf, cut/*.png previews and cut/RAPOR.md.

Coordinates are millimetres in the front view: x from the tail toward the headstock and
y down the page, so a right-handed build has its bass side up. Every part is drawn
right-handed first; a left-handed build mirrors y. Parts whose etching goes on the back
of the guitar are mirrored once more when placed on the sheet.

Laser colours: blue = etch line (run first), magenta = inner cuts, red = outer cuts.

The code lives in the tools/bass package:
  settings  olcumler.toml, finished sizes, input checks     part      Part and Sheet
  text      letters as vector outlines                        wood      plywood parts, jigs, gauges
  shapes    base geometry and shared shapes                   acrylic   bridge, saddles, comb, covers
  masks     tape masks                                        practice  test cards, practice neck, mini body
  layout    parts on sheets                                   output    SVG, DXF, PNG writers
  checks    fit checks                                        report    cut/RAPOR.md
"""
from shapely.geometry import box

from bass.checks import checks
from bass.layout import build
from bass.output import assembly_png, sheet_paths, write_dxf, write_dxf_r12, write_png, write_svg
from bass.report import report
from bass.settings import OUT
from bass.shapes import polys


def main():
    OUT.mkdir(exist_ok=True)
    sheets, parts = build()
    for sh in sheets:
        paths, feet = sheet_paths(sh)
        # one piece per part, inside the sheet, no overlaps
        for pa, _ in feet:
            if pa.material != "tape" and pa.region.geom_type != "Polygon":
                raise SystemExit(f"{sh.name}: {pa.name} birden çok parçaya bölünüyor ({len(polys(pa.region))})")
        for i, (pa, fa) in enumerate(feet):
            b = fa.bounds
            if b[0] < 2 or b[1] < 2 or b[2] > sh.w - 2 or b[3] > sh.h - 2:
                raise SystemExit(f"{sh.name}: {pa.name} sayfanın dışında {b}")
            for pb, fb in feet[i + 1:]:
                if fa.buffer(1).intersects(fb):
                    raise SystemExit(f"{sh.name}: {pa.name} ile {pb.name} üst üste")
            for r in sh.reserved:
                if fa.intersects(box(*r)):
                    raise SystemExit(f"{sh.name}: {pa.name} ayrılmış alana taşıyor")
        write_svg(sh, paths)
        write_dxf(sh, paths)
        write_dxf_r12(sh, paths)
        write_png(sh, paths, feet)
        print(f"{sh.name}: {len(feet)} parça, {sum(len(v) for v in paths.values())} yol")
    results = checks(parts)
    report(sheets, parts, results)
    assembly_png(parts)
    bad = [t for s, t in results if s != "TAMAM"]
    print("kontroller:", len(results) - len(bad), "tamam,", len(bad), "sorun")
    for t in bad:
        print("  SORUN:", t)


if __name__ == "__main__":
    main()
