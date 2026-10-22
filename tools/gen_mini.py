"""Turn the traced SR300EB outline into the mini bass geometry.

Mini coordinates: millimetres, x from the tail toward the headstock,
y negative on the bass (E string) side, matching the overview drawing.
"""
import json
import math
import sys

import numpy as np

SRC, OUT = sys.argv[1], sys.argv[2]
sr = json.load(open(SRC))

SCALE = 508.0          # mini scale length
S_BODY = 0.70          # body scale about the saddle
S_HEAD = 0.85          # headstock scale about the nut
NUT_HALF = 22.0        # mini nut half width (rubber strings need room)
FRETS = 20             # fretboard runs onto the body like the SR's
SR_NUT_X = sr["nut_x_mm"]


def resample(poly, step):
    p = np.array(poly + [poly[0]], float)
    seg = np.hypot(*np.diff(p, axis=0).T)
    s = np.concatenate([[0], np.cumsum(seg)])
    t = np.arange(0, s[-1], step)
    return np.c_[np.interp(t, s, p[:, 0]), np.interp(t, s, p[:, 1])]


def smooth(p, w=2):
    out = p.copy()
    for k in range(-w, w + 1):
        if k:
            out += np.roll(p, k, axis=0)
    return out / (2 * w + 1)


# Body: SR mm (origin at saddle) -> mini, scaled about the saddle.
body = smooth(resample(sr["body"], 1.5)) * S_BODY
tail = body[:, 0].min()
X_SADDLE = round(2.0 - tail, 1)
body[:, 0] += X_SADDLE
NUT = X_SADDLE + SCALE

heel = X_SADDLE + S_BODY * sr["cutaway_root_treble_mm"]
bass_root = X_SADDLE + S_BODY * sr["cutaway_root_bass_mm"]
HEEL_HALF = 27.5


def hw(x):
    return NUT_HALF + (NUT - x) / (NUT - heel) * (HEEL_HALF - NUT_HALF)


def fret(n):
    return SCALE * (1 - 2 ** (-n / 12))


fb_end = NUT - fret(FRETS) - 6.0

# Headstock: SR mm (origin at saddle) -> relative to SR nut, scaled, throat widened.
head = smooth(resample(sr["head"], 1.0), 1)
head[:, 0] -= SR_NUT_X
head *= S_HEAD
sr_nut_half = 0.5 * (sr["neck_edge_bot_mm"][1][1] - sr["neck_edge_top_mm"][1][1]) * S_HEAD
widen = NUT_HALF - sr_nut_half
BLEND = 60.0
fade = np.clip(1 - head[:, 0] / BLEND, 0, 1)
head[:, 1] += np.sign(head[:, 1]) * widen * fade
head = head[head[:, 0] >= -1.5]           # drop anything behind the nut line
head[:, 0] += NUT

# Tuner posts measured on the SR photo, relative to its nut (mm): E, A, D, G.
SR_POSTS = [(75.0, -20.3), (138.1, -12.2), (118.7, 8.9), (64.3, 16.4)]
posts = []
for x, y in SR_POSTS:
    xs, ys = x * S_HEAD, y * S_HEAD
    ys += math.copysign(widen * max(0, 1 - xs / BLEND), ys)
    posts.append([round(NUT + xs, 1), round(ys, 1)])

# Hardware placed from the SR photo, scaled with the body (SR mm about the saddle).
def sb(x, y):
    return [round(X_SADDLE + S_BODY * x, 1), round(S_BODY * y, 1)]

pickups = [
    {"name": "bridge pickup cover", "x0": sb(32.6, 0)[0], "x1": sb(77.4, 0)[0], "half": round(S_BODY * 52, 1)},
    {"name": "neck pickup cover", "x0": sb(111.6, 0)[0], "x1": sb(154.6, 0)[0], "half": round(S_BODY * 51.5, 1)},
]
knob = sb(47.0, 86.6)

# Clearance between the mini neck and the horns past the bass-side root.
gaps = []
for x, y in body:
    if bass_root + 3 < x < NUT and abs(y) < 60:
        gaps.append(abs(y) - hw(x))
min_gap = round(min(gaps), 1) if gaps else None

def inset(poly, d, res=0.25):
    """Exact inward offset of a closed outline by d mm (distance transform)."""
    from scipy import ndimage as ndi
    from skimage import draw, measure
    p = np.asarray(poly)
    x0, y0 = p.min(axis=0) - 2
    w, h = (p.max(axis=0) - p.min(axis=0) + 4) / res
    m = np.zeros((int(h) + 1, int(w) + 1), bool)
    rr, cc = draw.polygon((p[:, 1] - y0) / res, (p[:, 0] - x0) / res, m.shape)
    m[rr, cc] = True
    dist = ndi.distance_transform_edt(m) * res
    c = max(measure.find_contours(dist, d), key=len)
    out = np.c_[c[:, 1] * res + x0, c[:, 0] * res + y0]
    return smooth(resample(out.tolist(), 1.5))


body_in4 = inset(body, 4.0)
body_in6 = inset(body, 6.0)

geo = {
    "units": "mm; x from tail toward headstock; y negative on the bass side",
    "scale": SCALE, "saddle_x": X_SADDLE, "nut_x": round(NUT, 1), "frets": FRETS,
    "fret_x": [round(NUT - fret(n), 2) for n in range(0, FRETS + 1)],
    "neck": {"nut_half": NUT_HALF, "heel_half": HEEL_HALF, "heel_x": round(heel, 1),
             "bass_root_x": round(bass_root, 1), "fretboard_end_x": round(fb_end, 1)},
    "body": [[round(a, 1), round(b, 1)] for a, b in body],
    "head": [[round(a, 1), round(b, 1)] for a, b in head],
    "body_inset4": [[round(a, 1), round(b, 1)] for a, b in body_in4],
    "body_inset6": [[round(a, 1), round(b, 1)] for a, b in body_in6],
    "chamber": {"cx": 105, "cy": 20, "rx": 65, "ry": 45},
    "battery_hatch": {"x0": 85, "x1": 135, "y0": 0, "y1": 30},
    "posts": posts, "pickups": pickups, "knob": knob,
    "bridge": {"x0": round(X_SADDLE - 24, 1), "x1": round(X_SADDLE + 14, 1), "half": 34},
    "checks": {
        "overall_length": round(head[:, 0].max() - 2.0, 1),
        "body_length": round(body[:, 0].max() - body[:, 0].min(), 1),
        "body_width": round(body[:, 1].max() - body[:, 1].min(), 1),
        "horn_tip_x": round(body[:, 0].max(), 1),
        "min_neck_to_horn_gap": min_gap,
        "tail_to_saddle": round(X_SADDLE - 2.0, 1),
    },
}
json.dump(geo, open(OUT, "w"))
print(json.dumps({k: v for k, v in geo.items() if k not in ("body", "head", "fret_x")}, indent=1))
print("body pts", len(geo["body"]), "head pts", len(geo["head"]))
