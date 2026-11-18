"""Build the English and Turkish project pages from their templates and the mini geometry.

The Turkish page also gets the current design from tools/cutfiles.py (cavity, pockets, back
cover, dots, dowels, rods, comb, bridge) and is drawn left- or right-handed like the cut files.
"""
import html
import json
import pathlib
import re
import sys

import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from bass import acrylic, practice, settings, shapes, wood  # noqa: E402
from shapely.geometry import LineString, box  # noqa: E402

PAGES = [("page_template.html", "candy-apple-mini-bass.html"),
         ("page_template_tr.html", "seker-elma-mini-bas.html")]
geo = json.loads((ROOT / "geometry" / "mini_geometry.json").read_text())
length = round(max(p[0] for p in geo["head"]) - 2)


def pts(g):
    return [[round(x, 1), round(y, 1)] for x, y in g.exterior.coords]


def rings(g):
    return [pts(q) for q in shapes.polys(g)]


def ring(r):
    return [[round(x, 1), round(y, 1)] for x, y in r.coords]


def solids(g, tol=0.12):
    """Polygons as [exterior, *holes], small slivers dropped."""
    out = []
    for q in shapes.polys(g):
        if q.geom_type != "Polygon" or q.area < 4:
            continue
        q = q.simplify(tol, preserve_topology=True)
        out.append([ring(q.exterior)] + [ring(i) for i in q.interiors])
    return out


def lines(gs, tol=0.15):
    return [ring(ln.simplify(tol)) for ln in shapes.flat_lines(gs)]


def parts_3d():
    """Real part shapes for the 3D build. A and B are split into body, neck strip and head
    so the neck can be carved and the body rounded separately."""
    A, B, card, fb = wood.layer_a(), wood.layer_b(), practice.test_card_ply(), wood.fretboard()
    nut_side = box(0, -300, shapes.NUT + 2, 300)
    out = {f"L{n}": solids(wood.body_layer(n).region) for n in (1, 2, 3)}
    for k, part in (("A", A), ("B", B)):
        rest = part.region.difference(shapes.BODY)
        out[k + "_body"] = solids(part.region.intersection(shapes.BODY))
        out[k + "_strip"] = solids(rest.intersection(nut_side))
        out[k + "_head"] = solids(rest.difference(nut_side))
    out["plate"] = solids(wood.head_plate().region)
    out["FB"] = solids(fb.region, 0.05)
    out["card"] = solids(card.region, 0.05)
    out["base"] = solids(acrylic.bridge_base().region)
    out["K"] = solids(acrylic.bridge_plate("K", 0).region)
    out["T"] = solids(acrylic.bridge_plate("T", 0).region)
    out["cover"] = solids(acrylic.back_cover().region)
    panel_lines = [LineString(q.exterior.coords) for q in shapes.PANELS.values()]
    etch = {k: lines([ln for ln in shapes.flat_lines(part.etch) if not any(ln.equals(q) for q in panel_lines)])
            for k, part in (("A", A), ("B", B), ("L1", wood.body_layer(1)))}
    x0, y0, x1, y1 = shapes.name_box()
    return {"parts": out, "etch": etch, "fb_slots": lines(fb.drawn), "card_lines": lines(card.drawn + card.etch),
            "pins": [[round(shapes.dot_x(n), 1), 0] for n in shapes.DOT_FRETS],
            "plugs": [[round(shapes.dot_x(12), 1), -9], [round(shapes.dot_x(12), 1), 9]],
            "cover_screws": [list(p) for p in shapes.COVER_SCREWS],
            "name_box": [[round(x0, 1), round(y0, 1)], [round(x1, 1), round(y1, 1)]]}


def current_design():
    """Right-handed shapes from the cut-file generator, in the page's coordinates."""
    dot_pts = [(shapes.dot_x(n), 0) for n in shapes.DOT_FRETS] + [(shapes.dot_x(12), -9), (shapes.dot_x(12), 9)]
    return {
        "lefty": settings.LEFT,
        "ply": settings.T, "acrylic": settings.TA,
        "cavity": rings(shapes.CAVITY), "opening": rings(shapes.OPENING), "cover": rings(shapes.COVER),
        "pockets": rings(shapes.B_POCKETS), "wire": rings(shapes.WIRE_SLOT),
        "panels": {k: pts(v) for k, v in shapes.PANELS.items()},
        "dots": [[round(x, 1), y] for x, y in dot_pts],
        "dowels": [list(p) for p in shapes.DOWELS],
        "rods": {"x0": round(shapes.ROD_X0, 1), "x1": round(shapes.ROD_X1, 1), "y": shapes.ROD_Y},
        "comb_x": round(shapes.COMB_X, 1), "fb_tail": round(shapes.FB_TAIL, 1),
        "plate": {"x0": round(shapes.PLATE_X0, 1), "x1": round(shapes.PLATE_X0 + shapes.PLATE_RAMP, 1)},
        "bridge": rings(acrylic.bridge_outline()), "saddle_x": round(acrylic.XS, 1), "saddle_half": shapes.SADDLE_HALF,
        "screws": [list(p) for p in shapes.BRIDGE_SCREWS],
        "br_y": list(shapes.BR_Y), "nut_y": list(shapes.NUT_Y),
        "knob": list(shapes.KNOB),
        "stop": rings(shapes.BODY.buffer(-shapes.STOP_BODY)),
        **parts_3d(),
    }


def dec(v, n=2):
    return f"{v:.{n}f}".replace(".", ",")


def plates_html():
    """Plate table for the status board, from [plakalar] in olcumler.toml, evenest first."""
    pl = settings.S.get("plakalar", {})
    olc = pl.get("olcum", {})
    if not olc:
        return ""
    l1, l2 = str(pl.get("levha1", 0)), str(pl.get("levha2", 0))
    rows = sorted(olc.items(), key=lambda kv: (max(kv[1]) - min(kv[1]), -len(kv[1]), int(kv[0])))
    good = [k for k, v in rows if len(v) >= 3 and max(v) - min(v) <= 0.06][:2] + [k for k, v in rows if len(v) < 3][:1]
    out = []
    for k, v in rows:
        spread = max(v) - min(v)
        if k == l1:
            use, cls = "Levha 1: A, B, 3. katman, klavye", "ok"
        elif k == l2:
            use, cls = "Levha 2: 1. ve 2. katman, kılavuzlar, mastarlar", "ok"
        elif spread > 0.25:
            use, cls = "Gitar parçası değil: lazer ayarı denemesi", "wait"
        elif spread > 0.15 or max(v) >= 6.0:
            use, cls = "Ana parçalara kullanma, bir köşesi kalın", "wait"
        elif k in good and not (l1 != "0" and l2 != "0"):
            use, cls = "Levha 1–2 adayı: en düzünü seç" + (" (2 ölçüm)" if len(v) < 3 else ""), "go"
        else:
            use, cls = "Yedek", ""
        tag = f'<span class="tag {cls}">{use}</span>' if cls else use
        out.append(f"<tr><th>{k}</th><td>{' · '.join(dec(x) for x in v)}</td><td class=\"num\">{dec(sum(v) / len(v))}</td>"
                   f"<td class=\"num\">{dec(spread)}</td><td>{tag}</td></tr>")
    uneven = [k for k, v in rows if max(v) - min(v) > 0.15]
    vals = [x for k, v in olc.items() if k not in uneven for x in v]
    T, stack = settings.T, 3 * settings.T
    notes = [
        f"Kesim dosyaları <b>{dec(T)} mm</b>'ye göre üretildi (seçilen plakaların en ince noktası). Gövde {dec(5 * T, 1)} mm, sap {dec(3 * T, 1)} mm.",
        "Lazerin güç ve hızını önce düzensiz plakalardan birinde (15 ya da 16) bul; iyi plakalar deneme kartına ve asıl kesime kalsın.",
        "Seçimden önce adayların düzlüğüne bak: plakayı dik tut, damar yönünde cetvel daya. En düzü levha 1'e. Seçince <code>olcumler.toml</code>'da <code>levha1</code> ve <code>levha2</code>'ye numarasını yaz.",
        f"Pazar gövde yapıştırma: sapın altındaki tahta 1+2+3 katları kadar olmalı, yani ~{dec(stack, 1)} mm. 18 mm'lik tahta ~{dec(18 - stack, 1)} mm yüksek kalır: fark kadar kâğıt ya da kartonu <b>gövdenin altına</b> koy. Tahtayı ve üç katı önce kumpasla ölç.",
        f"Sap çubuğu M5. Kanal {dec(settings.ROD_SLOT, 1)} mm çiziliyor; deneme kartındaki beş kanaldan çubuğun hafif zorla girdiğini seç.",
    ]
    return ('<div class="plates">\n      <h3>Kontrplak plakaları</h3>\n'
            f'      <p class="tr-note">24 Ekim ölçümü, 3 yerden. Kalınlığı düzensiz plakalar ({", ".join(sorted(uneven, key=int))}) hariç {dec(min(vals))}–{dec(max(vals))} mm, ortalama {dec(sum(vals) / len(vals))}. En düzgün kalınlıktan en düzensize sıralı.</p>\n'
            '      <div class="tbl-wrap"><table class="plate-tbl">\n'
            '        <thead><tr><th>Plaka</th><th>Ölçümler (mm)</th><th class="num">Ortalama</th><th class="num">Fark</th><th>Kullanım</th></tr></thead>\n'
            "        <tbody>\n          " + "\n          ".join(out) + "\n        </tbody>\n      </table></div>\n"
            "      <ul class=\"plate-notes\">\n" + "\n".join(f"        <li>{n}</li>" for n in notes) + "\n      </ul>\n    </div>")


def md_html(text):
    """Markdown from the shopping list, shaped for the page: tables scroll, prices align right,
    '- [ ]' items become checkboxes with ids that follow their text, '- [x]' ones come ticked."""
    lines, prev = [], ""
    for line in text.splitlines():          # a table or list right under a paragraph needs a blank line first
        starts = line.startswith("|") and not prev.startswith("|") or line.startswith("- ") and not prev.startswith("- ")
        if starts and prev.strip():
            lines.append("")
        lines.append(line)
        prev = line
    out = markdown.markdown("\n".join(lines), extensions=["tables", "sane_lists"])
    out = out.replace("<table>", '<div class="tbl-wrap"><table>').replace("</table>", "</table></div>")
    out = re.sub(r"<th>([^<]*TL)</th>\s*</tr>", r'<th class="num">\1</th>\n</tr>', out)
    out = re.sub(r"<td>((?:(?!</td>).)*)</td>\s*</tr>", r'<td class="num">\1</td>\n</tr>', out, flags=re.S)

    def check(m):
        done, label = m.group(1) == "x", m.group(2)
        slug = re.sub(r"\W+", "-", re.sub(r"<[^>]+>", "", label).lower()).strip("-")[:48]
        return (f'<li class="shop-check"><input type="checkbox" id="shop-{slug}"{" checked" if done else ""}>'
                f'<label for="shop-{slug}">{label}</label></li>')
    return re.sub(r"<li>\[([ x])\] (.*?)</li>", check, out, flags=re.S)


def shopping_html():
    """The whole shopping list: legend and totals open, every shop folded with an item count."""
    src = (ROOT / "docs" / "alisveris-listesi.md").read_text()
    parts = re.split(r"(?m)^## ", src)
    intro = "\n".join(line for line in parts[0].splitlines() if not line.startswith("# "))
    out = [f'<div class="shop-intro">{md_html(intro)}</div>']
    for part in parts[1:]:
        title, _, body = part.partition("\n")
        title, body_html = html.escape(title.strip()), md_html(body)
        if title.startswith("Tahmini toplam"):
            out.append(f'<div class="shop-total"><h3>{title}</h3>{body_html}</div>')
            continue
        rows = re.findall(r"<tr>\s*<td>(.*?)</tr>", body_html, flags=re.S)
        got = sum("✅" in r for r in rows)
        count = (f"{len(rows)} kalem" + (f", {got} alındı" if got else "")) if rows else ""
        badge = f' <span class="shop-count">{count}</span>' if count else ""
        out.append(f'<details class="more shop"><summary>{title}{badge}</summary>\n<div class="shop-body">{body_html}</div></details>')
    return "\n    ".join(out)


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


ESTIMATE_NAMES = {"levha": "plaka ölçüsü", "kontrplak": "kontrplak kalınlığı", "pleksi": "pleksi kalınlığı",
                  "lazer_kontrplak": "lazer ayarı (kontrplak)", "lazer_pleksi": "lazer ayarı (pleksi)", "teller": "teller",
                  "perde_teli": "perde teli", "cubuk": "çubuk", "kavela": "kavela", "burgu": "burgu"}


def estimates_html():
    """Sections of olcumler.toml still marked olculdu = false."""
    est = [v for k, v in ESTIMATE_NAMES.items() if not settings.S[k].get("olculdu")]
    return ", ".join(est) + "." if est else "hiçbiri, hepsi ölçüldü."


tr_geo = dict(geo, cut=current_design())
if settings.LEFT:
    keep = {k: tr_geo[k] for k in ("units", "scale", "saddle_x", "nut_x", "frets", "fret_x", "neck", "pickups", "bridge", "checks")}
    tr_geo = dict(mirror(tr_geo), **keep)
    tr_geo["cut"]["lefty"] = True
    tr_geo["cut"]["rods"]["y"] = shapes.ROD_Y

for template, name in PAGES:
    page = (ROOT / "tools" / template).read_text()
    data = tr_geo if name.startswith("seker") else geo
    page = page.replace("__GEO__", json.dumps(data, separators=(",", ":")))
    page = page.replace("__LEN__", str(length)).replace("__PLAKALAR__", plates_html()).replace("__ALISVERIS__", shopping_html()).replace("__TAHMIN__", estimates_html())
    assert "__GEO__" not in page and "__LEN__" not in page and "__PLAKALAR__" not in page and "__ALISVERIS__" not in page and "__TAHMIN__" not in page

    out = ROOT / "docs" / name
    out.write_text(page)
    print(f"wrote {out} ({len(page) // 1024} KB), length {length} mm")
