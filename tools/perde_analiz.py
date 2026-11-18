"""Fret alignment from a top-down photo of the fretboard: how far each fret end sits from its slot end, in mm.

Finds the two board edges and the 21 fret lines, fits a homography from the design (tools/bass/shapes.py: fret
positions, neck half width) to the photo using only where fret lines cross the edges, then maps the measured fret
ends back into millimetres. Used on 16 Nov 2026 (three photos, averaged) to plan the fret-end filing.

Run:  .venv/bin/python tools/perde_analiz.py <photo> <out-prefix> x0 x1
      x0 x1: a column window (full-resolution pixels) around the board, so the table and clamps are ignored.
Writes <out-prefix>.json (one row per fret) and <out-prefix>-ov.png (overlay: green edges, magenta slot ends from
the design, cyan measured fret ends). Columns: sol/sag pay = gap between fret end and slot end, + = fret short,
- = fret sticks out past the slot end.

Photo tips: phone straight above the board, board fills the frame, even light, no flash glare on the frets.
"""
import json
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from bass.settings import G  # noqa: E402
from bass.shapes import FX, SLOT_EDGE, hw  # noqa: E402

N_FRETS = G["frets"] + 1                       # zero fret + 20

path, out = sys.argv[1], sys.argv[2]
X0, X1 = int(sys.argv[3]), int(sys.argv[4])
im = Image.open(path).convert("RGB")
g = np.asarray(im).astype(float).mean(axis=2)
win = np.zeros_like(g, bool); win[:, X0:X1] = True
BG = 140.0      # table / level brightness, roughly

# ---- rough board mask (only used to find the frets)
dark = (g < 75) & win
lab, n = ndi.label(dark)
board = lab == (1 + int(np.argmax(ndi.sum(dark, lab, range(1, n + 1)))))
board = ndi.binary_fill_holes(board)

# ---- frets: bright thin components inside the board
bright = (g > 140) & board
lab, n = ndi.label(bright, structure=np.ones((3, 3)))
frets = []
for sl in ndi.find_objects(lab):
    h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
    if w > 80 and 6 <= h < 40 and w > 6 * h:
        frets.append(sl)
keep = []
for sl in sorted(frets, key=lambda s: -(s[1].stop - s[1].start)):      # widest first; drop split highlights of the same fret
    if all(sl[0].stop + 8 < k[0].start or sl[0].start > k[0].stop + 8 for k in keep):
        keep.append(sl)
frets = sorted(keep, key=lambda sl: sl[0].start)
if len(frets) != N_FRETS:
    for sl in frets: print("  ", sl[0].start, sl[0].stop, sl[1].start, sl[1].stop)
assert len(frets) == N_FRETS, f"{N_FRETS} perde bulunamadı: {len(frets)}"
blobs = [sl for sl in ndi.find_objects(ndi.label((g > 110) & board)[0]) if sl[0].stop - sl[0].start >= 15]   # dots

F = []
for sl in frets:
    y0, y1 = sl[0].start - 6, sl[0].stop + 6
    x0, x1 = sl[1].start - 4, sl[1].stop + 4
    sub = g[y0:y1, x0:x1]
    base = np.median(sub[~bright[y0:y1, x0:x1]])
    wts = np.clip(sub - base, 0, None)
    cols = np.arange(x0, x1)
    colsum = wts.sum(axis=0)
    good = colsum > colsum.max() * 0.3
    cy = (wts * np.arange(y0, y1)[:, None]).sum(axis=0)[good] / colsum[good]
    am, bm = np.polyfit(cols[good], cy, 1)                # y = am*x + bm
    F.append(dict(am=am, bm=bm, sl=sl, base=base, straight=float(np.std(cy - (am * cols[good] + bm)))))

# ---- board edges, only on clean rows between frets (no fret, no dot)
busy = np.zeros(g.shape[0], bool)
for sl in frets:
    busy[sl[0].start - 10: sl[0].stop + 10] = True
for sl in blobs:
    busy[sl[0].start - 6: sl[0].stop + 6] = True
L, R = [], []
for y in range(frets[0][0].start, frets[-1][0].stop):
    if busy[y]:
        continue
    cols = np.nonzero(board[y])[0]
    if len(cols) < 100:
        continue
    row = g[y]
    xc = int(cols.mean())
    for step, acc in ((-1, L), (+1, R)):
        # walk out until the first sharp rise above the running minimum (the top face's edge, not the side face or shadow)
        x, lo = xc, row[xc]
        while not row[x + step] > lo + 22:
            x += step
            lo = min(lo, row[x]) if abs(x - xc) > 40 else max(lo, row[x])   # inside: track the board level
            if abs(x - xc) > 400: break
        lo = row[x - 6 * step: x + step: step].min() if step > 0 else row[x: x - 6 * step][::-1].min()
        plateau = np.median(row[x + 2 * step: x + 7 * step: step])
        mid = (lo + plateau) / 2
        for k in range(-4, 5):
            a_, b_ = x + k * step, x + (k + 1) * step
            if (row[a_] - mid) * (row[b_] - mid) <= 0 and row[a_] != row[b_]:
                acc.append((y, a_ + (mid - row[a_]) / (row[b_] - row[a_]) * step))
                break
L, R = np.array(L), np.array(R)

def robust_line(pts, iters=6, k=2.5):
    """x = m*y + c, iteratively dropping outliers"""
    keep = np.ones(len(pts), bool)
    for _ in range(iters):
        m, cc = np.polyfit(pts[keep, 0], pts[keep, 1], 1)
        r = pts[:, 1] - (m * pts[:, 0] + cc)
        s = 1.4826 * np.median(np.abs(r[keep]))
        keep = np.abs(r) < max(k * s, 0.6)
    return m, cc, r, keep

mL, cL, rL, kL = robust_line(L)
mR, cR, rR, kR = robust_line(R)

# ---- fret ends: contiguous bright run along the fret line, starting from its middle, stopping at the board edges
for f in F:
    am, bm = f["am"], f["bm"]
    def edge_x(m, cc):
        y = (am * cc + bm) / (1 - am * m)
        return m * y + cc
    exl, exr = edge_x(mL, cL), edge_x(mR, cR)
    xs_ = np.arange(exl + 1, exr - 1, 0.2)
    prof = np.array([ndi.map_coordinates(g, [np.arange(int(am * x + bm) - 4, int(am * x + bm) + 6), np.full(10, x)], order=1).max()
                     for x in xs_])
    midi = len(xs_) // 2
    top = np.median(prof[midi - len(xs_) // 4: midi + len(xs_) // 4])
    thr = (top + f["base"]) / 2
    i = midi
    while i > 0 and prof[i - 1] > thr:
        i -= 1
    j = midi
    while j < len(prof) - 1 and prof[j + 1] > thr:
        j += 1
    f.update(xl=xs_[i], xr=xs_[j], yl=am * xs_[i] + bm, yr=am * xs_[j] + bm, exl=exl, exr=exr,
             hit_l=i == 0, hit_r=j == len(prof) - 1)

# ---- homography design -> image from fret-line x edge-line intersections (independent of the fret ends)
def inter(f, m, cc):
    y = (f["am"] * cc + f["bm"]) / (1 - f["am"] * m)
    return m * y + cc, y

src, dst = [], []
for k, f in enumerate(F):
    x = FX[k]
    for side, (m, cc) in ((-1, (mL, cL)), (+1, (mR, cR))):
        dst.append(inter(f, m, cc))
        src.append((x, side * hw(x)))
src, dst = np.array(src), np.array(dst)

def fit_h(src, dst):
    def norm(p):
        mu, s = p.mean(0), np.sqrt(2) / np.mean(np.linalg.norm(p - p.mean(0), axis=1))
        return np.array([[s, 0, -s * mu[0]], [0, s, -s * mu[1]], [0, 0, 1]])
    Ts, Td = norm(src), norm(dst)
    ps = np.c_[src, np.ones(len(src))] @ Ts.T; pd = np.c_[dst, np.ones(len(dst))] @ Td.T
    A = []
    for (X, Y, _), (u, v, _) in zip(ps, pd):
        A.append([X, Y, 1, 0, 0, 0, -u * X, -u * Y, -u])
        A.append([0, 0, 0, X, Y, 1, -v * X, -v * Y, -v])
    Hn = np.linalg.svd(np.array(A))[2][-1].reshape(3, 3)
    Hm = np.linalg.inv(Td) @ Hn @ Ts
    return Hm / Hm[2, 2]

def apply(Hm, pts):
    p = np.c_[pts, np.ones(len(pts))] @ Hm.T
    return p[:, :2] / p[:, 2:]

Hm = fit_h(src, dst)
res = np.linalg.norm(apply(Hm, src) - dst, axis=1)
Hinv = np.linalg.inv(Hm)
c0 = apply(Hm, np.array([[FX[10], 0.0], [FX[10] + 1, 0.0], [FX[10], 1.0]]))
pxmm_along, pxmm_across = np.linalg.norm(c0[1] - c0[0]), np.linalg.norm(c0[2] - c0[0])

rows = []
for k, f in enumerate(F):
    ends = apply(Hinv, np.array([[f["xl"], f["yl"]], [f["xr"], f["yr"]]]))
    half = hw(FX[k]) - SLOT_EDGE
    yl, yr = ends[0, 1], ends[1, 1]
    rows.append(dict(perde=k, yuva=2 * half, olculen=yr - yl, sol=yl + half, sag=half - yr,
                     x_hata=ends[:, 0].mean() - FX[k], duz=f["straight"], kenar=bool(f["hit_l"] or f["hit_r"])))

print(f"ölçek ~{pxmm_across:.2f} px/mm (enine), {pxmm_along:.2f} (boyuna); kenar noktaları: sol {len(L)}, sağ {len(R)}; "
      f"kenar düzlüğü (std) sol {np.std(rL[kL]):.2f} px, sağ {np.std(rR[kR]):.2f} px")
print(f"homografi artığı: ort {res.mean():.2f} px, en büyük {res.max():.2f} px")
print(" perde  yuva  ölçülen  sol pay  sağ pay   (mm; pay = perde ucu ile yuva ucu arası, + = kısa kalmış)")
for r in rows:
    print(f" {r['perde']:5d} {r['yuva']:5.1f} {r['olculen']:8.2f} {r['sol']:8.2f} {r['sag']:8.2f}   x {r['x_hata']:+.2f}  düz {r['duz']:.2f}px{'  KENARA DEĞİYOR' if r['kenar'] else ''}")
json.dump(dict(rows=rows, px_mm=pxmm_across), open(out + ".json", "w"), indent=1, default=float)

# ---- overlay
ov = im.copy(); d = ImageDraw.Draw(ov)
ya, yb = frets[0][0].start - 80, frets[-1][0].stop + 80
for m, cc in ((mL, cL), (mR, cR)):
    d.line([(m * ya + cc, ya), (m * yb + cc, yb)], fill=(0, 255, 0), width=1)
for k, f in enumerate(F):
    half = hw(FX[k]) - SLOT_EDGE
    se = apply(Hm, np.array([[FX[k], -half], [FX[k], half]]))
    for p in se:
        d.line([p[0], p[1] - 9, p[0], p[1] + 9], fill=(255, 0, 255), width=2)          # slot end (design)
    for x, y in ((f["xl"], f["yl"]), (f["xr"], f["yr"])):
        d.ellipse([x - 3, y - 3, x + 3, y + 3], outline=(0, 220, 255), width=2)       # fret end (measured)
    d.text((f["exr"] + 12, f["yr"] - 8), str(k), fill=(255, 255, 0))
x0b = int(min(mL * ya + cL, mL * yb + cL)) - 40; x1b = int(max(mR * ya + cR, mR * yb + cR)) + 60
ov.crop((x0b, ya, x1b, yb)).save(out + "-ov.png")
