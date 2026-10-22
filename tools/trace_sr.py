"""Trace the Ibanez SR300EB outline from the official product photo.

Scale comes from a least-squares fit of the 24 visible frets to the 864 mm
scale-length formula (k = 2.1396 px/mm, rms 3.4 px).  Output coordinates are
millimetres with the origin at the bridge saddle on the string centre line,
x positive toward the nut, y positive toward the treble side.
"""
import json
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from skimage import measure, morphology

SRC, OUT_JSON, OUT_PNG = sys.argv[1], sys.argv[2], sys.argv[3]
K = 2.1396          # px per mm
X_SADDLE = 251.3    # px, scale-length end
X_NUT = 2106.0      # px, nut face (visible edge 2108-2111, fit 2100)
Y_C = 430.0         # px, string centre line


def to_mm(xp, yp):
    return (xp - X_SADDLE) / K, (yp - Y_C) / K


rgba = np.asarray(Image.open(SRC).convert("RGBA")).astype(float)
mask = rgba[..., 3] > 128
lum = rgba[..., :3].mean(axis=2)
H, W = mask.shape

# Neck edges: fit straight lines through the clear neck region.
xs, tops, bots = [], [], []
for x in range(1300, 2050, 5):
    col = mask[:, x]
    ys = np.where(col)[0]
    ys = ys[(ys > Y_C - 60) & (ys < Y_C + 60)]
    if len(ys) < 10:
        continue
    xs.append(x)
    tops.append(ys.min())
    bots.append(ys.max())
pt = np.polyfit(xs, tops, 1)
pb = np.polyfit(xs, bots, 1)
y_top = lambda x: np.polyval(pt, x)
y_bot = lambda x: np.polyval(pb, x)

# Cutaway roots: walking toward the body, where the gap beside the neck closes.
def root(side):
    for x in range(1300, 500, -1):
        y = int(round(y_top(x) - 4)) if side == "top" else int(round(y_bot(x) + 4))
        if mask[y, x] and mask[y, x - 3] and mask[y, x - 6]:
            return x
    return None


xr_top, xr_bot = root("top"), root("bot")
x_heel = min(xr_top, xr_bot)

# Body: drop the neck strip past the heel, remove strap buttons, keep the body.
body = mask.copy()
for x in range(x_heel, W):
    body[int(np.floor(y_top(x))) - 1:int(np.ceil(y_bot(x))) + 2, x] = False
body[:, int(X_NUT) - 40:] = False
body = morphology.binary_opening(body, morphology.disk(12))
lab, n = ndi.label(body)
sizes = ndi.sum(body, lab, range(1, n + 1))
body = lab == (1 + int(np.argmax(sizes)))
body = ndi.binary_fill_holes(body)

# Headstock: everything past the nut, keys cut off by an opening.
head = mask.copy()
head[:, :int(X_NUT)] = False
head = morphology.binary_opening(head, morphology.disk(9))
lab, n = ndi.label(head)
sizes = ndi.sum(head, lab, range(1, n + 1))
head = lab == (1 + int(np.argmax(sizes)))
head = ndi.binary_fill_holes(head)


def outline(m, tol):
    c = max(measure.find_contours(m.astype(float), 0.5), key=len)
    c = measure.approximate_polygon(c, tolerance=tol)
    return [[round(v, 2) for v in to_mm(p[1], p[0])] for p in c]


body_mm = outline(body, 0.6)
head_mm = outline(head, 0.6)

# Dark hardware inside the body: bridge, pickups, knobs.
dark = (lum < 70) & ndi.binary_erosion(body, iterations=6)
dark = morphology.binary_opening(dark, morphology.disk(2))
lab, n = ndi.label(dark)
parts = []
for i, sl in enumerate(ndi.find_objects(lab), start=1):
    area = int((lab[sl] == i).sum())
    if area < 150:
        continue
    y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
    a = to_mm(x0, y0)
    b = to_mm(x1, y1)
    parts.append({"x0": round(a[0], 1), "x1": round(b[0], 1), "y0": round(a[1], 1), "y1": round(b[1], 1),
                  "w": round(b[0] - a[0], 1), "h": round(b[1] - a[1], 1), "area_px": area})
parts.sort(key=lambda p: p["x0"])

bx = [p[0] for p in body_mm]
by = [p[1] for p in body_mm]
result = {
    "px_per_mm": K, "origin": "bridge saddle, string centre line; x toward nut; y toward treble side",
    "scale_mm": 864, "nut_x_mm": round((X_NUT - X_SADDLE) / K, 1),
    "neck_edge_top_mm": [[round(v, 1) for v in to_mm(x, y_top(x))] for x in (x_heel, 2100)],
    "neck_edge_bot_mm": [[round(v, 1) for v in to_mm(x, y_bot(x))] for x in (x_heel, 2100)],
    "cutaway_root_bass_mm": round((xr_top - X_SADDLE) / K, 1),
    "cutaway_root_treble_mm": round((xr_bot - X_SADDLE) / K, 1),
    "body_bbox_mm": [round(min(bx), 1), round(max(bx), 1), round(min(by), 1), round(max(by), 1)],
    "body": body_mm, "head": head_mm, "hardware": parts,
}
json.dump(result, open(OUT_JSON, "w"), indent=1)

# Overlay for a visual check.
img = Image.fromarray(np.where(mask[..., None], rgba[..., :3], 255).astype("uint8"))
d = ImageDraw.Draw(img)
for poly, colr in ((body_mm, (0, 90, 255)), (head_mm, (0, 160, 60))):
    pts = [(p[0] * K + X_SADDLE, p[1] * K + Y_C) for p in poly]
    d.line(pts + [pts[0]], fill=colr, width=4)
for p in parts:
    d.rectangle([p["x0"] * K + X_SADDLE, p["y0"] * K + Y_C, p["x1"] * K + X_SADDLE, p["y1"] * K + Y_C], outline=(255, 200, 0), width=3)
d.line([(X_SADDLE, 0), (X_SADDLE, H)], fill=(255, 0, 255), width=2)
d.line([(X_NUT, 0), (X_NUT, H)], fill=(255, 0, 255), width=2)
img.resize((W // 2, H // 2)).save(OUT_PNG)
print(json.dumps({k: v for k, v in result.items() if k not in ("body", "head")}, indent=1))
print("body points", len(body_mm), "head points", len(head_mm))
