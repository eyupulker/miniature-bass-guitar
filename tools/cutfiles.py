"""Generate the laser cut files for the mini bass from olcumler.toml and the traced geometry.

Run:  .venv/bin/python tools/cutfiles.py
Writes cut/*.svg and cut/*.dxf (one per sheet), cut/*.png previews and cut/RAPOR.md.

Coordinates are millimetres in the front view: x from the tail toward the headstock and
y down the page, so a right-handed build has its bass side up. Every part is drawn
right-handed first; a left-handed build mirrors y. Parts whose etching goes on the back
of the guitar are mirrored once more when placed on the sheet.

Laser colours: blue = etch line (run first), magenta = inner cuts, red = outer cuts.
"""
import json
import logging
import math
import pathlib
import tomllib

import ezdxf
from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont
from shapely import affinity
from shapely.geometry import LineString, MultiLineString, Point, Polygon, box
from shapely.ops import unary_union

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "cut"
S = tomllib.loads((ROOT / "olcumler.toml").read_text())
G = json.loads((ROOT / "geometry" / "mini_geometry.json").read_text())
PANEL_SRC = json.loads((ROOT / "geometry" / "drawing_panels.json").read_text())
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# ---------------------------------------------------------------- settings
LEFT = S["el"] == "sol"
NAME = S["isim"].strip()
T = S["kontrplak"]["kalinlik"]
TA = S["pleksi"]["kalinlik"]
LK, LA = S["lazer_kontrplak"], S["lazer_pleksi"]
KP = 20.0 - LK["kare"] if LK["kare"] != 20.0 else 0.20      # plywood kerf
KA = 20.0 - LA["kare"] if LA["kare"] != 20.0 else 0.15      # acrylic kerf
PW, PH = S["levha"]["genislik"], S["levha"]["yukseklik"]   # plywood sheet, grain along PW
STR_D = S["teller"]["cap"]                                   # E A D G
KNOT = S["teller"]["uc"]
KNOT_LEN = S["teller"].get("uc_boyu", 15.5)
FRET_H = S["perde_teli"]["tac_yuksekligi"]
FRET_W = S["perde_teli"]["tac_genisligi"]
ROD = S["cubuk"]["cap"]
DOWEL = S["kavela"]["cap"]
TUNER = S["burgu"]
BUSHING = TUNER["burc_capi"]
BUSHING_DRAWN = TUNER.get("burc_deligi", 0.0)
ACTION = S["ayar"]["aksiyon_12"]
PIEZO = S["ayar"]["piezo"]

# Finished sizes. A test card shows drawn sizes; the cut grows by one kerf.
FRET_SLOT_DRAWN = LK["perde_yuvasi"]
DOWEL_HOLE = LK["kavela_deligi"] + KP
ROD_SLOT = LK["cubuk_kanali"] + KP
SADDLE_SLOT = LA["esik_yuvasi"] + KA
SCREW_HOLE = LA["vida_deligi"] + KA
STRING_GAP = LA["tel_payi"]                                 # the card already shows finished widths


def check_inputs():
    """Stop on values that cannot come off the test cards, before they reach the laser."""
    bad = []

    def within(name, v, lo, hi, hint=""):
        if not lo <= v <= hi:
            bad.append(f"{name} = {v:g}, beklenen {lo:g}–{hi:g}. {hint}")

    square = "Karttan DÜŞEN 20 mm'lik kareyi ölç, deliği değil."
    within("kontrplak kerf (20 − kare)", KP, 0.05, 0.5, square)
    within("pleksi kerf (20 − kare)", KA, 0.05, 0.5, square)
    within("perde_yuvasi", FRET_SLOT_DRAWN, 0.0, 0.5, "Kartta yazan çizim değeri: çizgi = 0, sonra ,10 … ,40.")
    within("kavela_deligi", LK["kavela_deligi"], DOWEL - 0.6, DOWEL + 0.2, "Kartta deliğin altında yazan sayı.")
    within("cubuk_kanali", LK["cubuk_kanali"], ROD - 0.6, ROD + 0.2, "Kartta kanalın yanında yazan sayı.")
    if BUSHING_DRAWN:
        within("burc_deligi", BUSHING_DRAWN, BUSHING - 0.6, BUSHING + 0.4, "Kartta BURGU deliğinin altında yazan sayı.")
    within("esik_yuvasi", LA["esik_yuvasi"], TA - 0.6, TA + 0.2, "Pleksi kartında yazan çizim değeri.")
    within("tel_payi", STRING_GAP, 0.0, 0.5)
    if bad:
        raise SystemExit("olcumler.toml kontrolü:\n  " + "\n  ".join(bad))


check_inputs()

# ---------------------------------------------------------------- base geometry (right-handed)
NUT, SADDLE, SCALE = G["nut_x"], G["saddle_x"], G["scale"]
FX = G["fret_x"]
NK = G["neck"]
HEEL_X = NK["heel_x"]
FB_END = NK["fretboard_end_x"]
BODY = Polygon(G["body"]).buffer(0)
HEAD = Polygon(G["head"]).buffer(0)
POSTS = G["posts"]                      # E A D G
KNOB = tuple(G["knob"])
BR = G["bridge"]
NUT_Y = [-14.25, -4.15, 5.44, 14.25]    # string centres at the zero fret, E A D G: equal 5.2 mm gaps between strings, E 1.7+ mm inside the fret ends (16 Nov)
BR_Y = [-22.5, -7.5, 7.5, 22.5]         # string centres at the saddle, 15 mm apart: E stays well inside the fret ends
COMB_X = NUT + 3.5                      # front face of the comb mortise, 3.3 mm of wood after the zero-fret slot
FB_TAIL = COMB_X + TA + 0.1 + 2.5       # fretboard runs past the comb mortise
DOT_FRETS = [3, 5, 7, 9, 15, 17]        # no 19th dot: it would leave 1.7 mm walls to the fret slots
ROD_Y, ROD_X0, ROD_X1 = 11.0, FB_END + 2, NUT - 6  # rods start under the fretboard, never on the body top
DOWELS = [(35, -26), (85, -20), (140, 20)]   # under the bridge and the two pickup covers, clear of their screws
WIRE_SLOT = box(34, 26.5, 50, 31.5)     # piezo wire, under the treble end of the saddle
HEAD_T = 3 * T                          # head thickness at the tuners: A + B + head plate (the bushing needs more than 2 plies)
STOP_BODY, STOP_HEAD = 6.0, 3.0         # roundover widths, mm
SLOT_EDGE = 3.0                         # fret slots stop this far from the fretboard edge
BRIDGE_BACK, BRIDGE_FWD = 10.0, 1.3     # how far the bridge may move from nominal, toward the tail / the neck


def hw(x):
    return NK["nut_half"] + (NUT - x) / (NUT - HEEL_X) * (NK["heel_half"] - NK["nut_half"])


COMB_LEN = 2 * (hw(COMB_X) - 3.5)       # 3.5 mm side walls around the comb mortise


def hw_b(x):
    """Layer B half width: where the elliptical neck back crosses the A/B glue line."""
    return 0.866 * hw(x) + 0.3


def strip(x0, x1, half):
    return Polygon([(x0, -half(x0)), (x1, -half(x1)), (x1, half(x1)), (x0, half(x0))])


def rrect(x0, y0, x1, y1, r):
    return box(x0, y0, x1, y1).buffer(-r, join_style="mitre").buffer(r, quad_segs=16)


def circle(cx, cy, r):
    return Point(cx, cy).buffer(r, quad_segs=32)


def smooth(g, r):
    return g.buffer(r, quad_segs=16).buffer(-2 * r, quad_segs=16).buffer(r, quad_segs=16)


def dot_x(n):
    return (FX[n - 1] + FX[n]) / 2


def string_y(k, x):
    return BR_Y[k] + (x - SADDLE) / (NUT - SADDLE) * (NUT_Y[k] - BR_Y[k])


def polys(g):
    if g.is_empty:
        return []
    return list(g.geoms) if hasattr(g, "geoms") else [g]


def flat_lines(gs):
    """Split multi-part and polygon geometries into plain LineStrings."""
    out = []
    for g in gs:
        for p in polys(g):
            if p.is_empty:
                continue
            if p.geom_type == "Polygon":
                out.append(LineString(p.exterior.coords))
                out += [LineString(i.coords) for i in p.interiors]
            elif p.geom_type in ("LineString", "LinearRing"):
                out.append(LineString(p.coords))
            elif p.geom_type == "GeometryCollection" or hasattr(p, "geoms"):
                out += flat_lines(list(p.geoms))
    return out


def hatch(region, spacing=3.0, angle=45):
    """Parallel etch lines filling a region."""
    if region.is_empty:
        return []
    c = region.centroid
    r = math.hypot(region.bounds[2] - region.bounds[0], region.bounds[3] - region.bounds[1])
    lines = []
    k = -r
    while k < r:
        ln = LineString([(c.x - r, c.y + k), (c.x + r, c.y + k)])
        lines.append(affinity.rotate(ln, angle, origin=c))
        k += spacing
    out = region.intersection(MultiLineString(lines))
    return [g for g in polys(out) if g.length > 0.5]


def ring_lines(ring_region, keep_out):
    """Boundary of a region as etch lines, with the part inside keep_out removed."""
    out = ring_region.boundary.difference(keep_out)
    return [g for g in polys(out) if g.length > 2]


# ---------------------------------------------------------------- text as vector outlines
class FlatPen(BasePen):
    def __init__(self, glyphset):
        super().__init__(glyphset)
        self.contours, self.cur = [], []

    def _moveTo(self, p):
        self.cur = [p]

    def _lineTo(self, p):
        self.cur.append(p)

    def _qCurveToOne(self, p1, p2):
        p0 = self.cur[-1]
        for i in range(1, 7):
            t = i / 6
            self.cur.append(((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
                             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]))

    def _curveToOne(self, p1, p2, p3):
        p0 = self.cur[-1]
        for i in range(1, 9):
            t = i / 8
            a, b, c, d = (1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3
            self.cur.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0],
                             a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))

    def _closePath(self):
        if len(self.cur) > 2:
            self.contours.append(self.cur)
        self.cur = []

    _endPath = _closePath


FONT = TTFont(FONT_PATH)
GLYPHS = FONT.getGlyphSet()
CMAP = FONT.getBestCmap()
UPM = FONT["head"].unitsPerEm
CAP = getattr(FONT["OS/2"], "sCapHeight", 0) or 0.73 * UPM


def text_shapes(s, x, y, h, angle=0, anchor="middle"):
    """Glyph outlines of s with cap height h, vertically centred on (x, y), in page coordinates."""
    k = h / CAP
    pen_x, glyphs = 0.0, []
    for ch in s:
        name = CMAP.get(ord(ch))
        if name is None:
            continue
        pen = FlatPen(GLYPHS)
        GLYPHS[name].draw(pen)
        for c in pen.contours:
            glyphs.append([((pen_x + px) * k, -py * k) for px, py in c])
        pen_x += GLYPHS[name].width
    width = pen_x * k
    dx = {"start": 0, "middle": -width / 2, "end": -width}[anchor]
    out = []
    for c in glyphs:
        pts = [(px + dx, py + h / 2) for px, py in c]
        ring = LineString(pts + [pts[0]])
        ring = affinity.rotate(ring, angle, origin=(0, 0))
        out.append(affinity.translate(ring, x, y))
    return out


def text_region(s, x, y, h, angle=0, anchor="middle"):
    """Filled letters (counters cut out) for masks and stencils."""
    region = Polygon()
    for ring in text_shapes(s, x, y, h, angle, anchor):
        region = region.symmetric_difference(Polygon(ring.coords).buffer(0))
    return region


# ---------------------------------------------------------------- parts
class Part:
    """One piece. region: finished material shape. etch: lines. drawn: extra cuts drawn as is."""

    def __init__(self, name, material, region, face="front", handed=True, qty=1, note=""):
        self.name, self.material, self.region = name, material, region
        self.face, self.handed, self.qty, self.note = face, handed, qty, note
        self.etch, self.drawn, self.texts = [], [], []

    def label(self, s, x, y, h=4.0, angle=0, anchor="middle"):
        self.texts.append((s, x, y, h, angle, anchor))
        return self

    def kerf(self):
        return {"ply": KP, "acr": KA, "tape": 0.1}[self.material]

    def mirrored(self):
        return (LEFT and self.handed) != (self.face == "back")

    def placed(self, ox, oy, rot=0):
        """Geometry on the sheet: (outer rings, inner rings, drawn cuts, etch lines)."""
        def tf(g):
            if self.mirrored():
                g = affinity.scale(g, 1, -1, origin=(0, 0))
            if rot:
                g = affinity.rotate(g, rot, origin=(0, 0))
            return g

        comp = self.region.buffer(self.kerf() / 2, join_style="mitre", mitre_limit=2.0)
        comp = tf(comp)
        bx0, by0 = comp.bounds[0], comp.bounds[1]

        def mv(g):
            return affinity.translate(g, ox - bx0, oy - by0)

        outer, inner = [], []
        for p in polys(comp):
            outer.append(mv(LineString(p.exterior.coords)))
            inner += [mv(LineString(i.coords)) for i in p.interiors]
        drawn = [mv(tf(g)) for g in flat_lines(self.drawn)]
        etch = [mv(tf(g)) for g in flat_lines(self.etch)]
        for s, x, y, h, angle, anchor in self.texts:
            p = tf(Point(x, y))
            a = (angle * (-1 if self.mirrored() else 1) + rot) % 360
            if 90 < a <= 270:          # keep every label readable
                a -= 180
            etch += [mv(g) for g in text_shapes(s, p.x, p.y, h, a, anchor)]
        footprint = mv(comp)
        return outer, inner, drawn, etch, footprint

    def size(self, rot=0):
        g = self.region.buffer(self.kerf() / 2)
        if rot:
            g = affinity.rotate(g, rot, origin=(0, 0))
        b = g.bounds
        return b[2] - b[0], b[3] - b[1]


# ---------------------------------------------------------------- shared shapes
NECK_ZONE = strip(HEEL_X - 12, NUT + 20, lambda x: hw(x) + 6)
HEAD_ONLY = HEAD.difference(box(0, -200, NUT + 12, 200))
PLATE_X0, PLATE_RAMP = NUT + 12, 22.0    # head plate on the back of B: thin end at x0, full thickness after the ramp
PLATE_HOLE = 0.6                        # plate holes this much over the tuner hole: B locates the tuner, the plate only needs clearance
A_OUT = smooth(unary_union([BODY, strip(190, FB_TAIL + 2, hw), HEAD]), 3)
B_OUT = smooth(unary_union([BODY, strip(190, FB_TAIL + 2, hw_b), HEAD]), 3)

# Electronics cavity (hidden in layers 2 and 3) under a back opening in layer 1.
OPENING = rrect(18, -8, 112, 78, 6).intersection(BODY.buffer(-16.5)).buffer(-1).buffer(1)   # covers the knob pocket: the pot goes in straight
JACK_IN = (17.0, 0.0)                   # where the endpin jack bore enters the cavity
CAVITY = unary_union([OPENING, circle(*KNOB, 15), box(17, -8, 62, 8), box(30, 20, 54, 38)])
CAVITY = CAVITY.intersection(BODY.buffer(-10)).buffer(-1.5).buffer(1.5)
COVER = OPENING.buffer(9, quad_segs=16)
B_POCKETS = unary_union([rrect(68, -2, 100, 50, 4), circle(*KNOB, 15),
                         box(17, -8, 75, 8)]).intersection(CAVITY.buffer(0.01))

BRIDGE_X0, BRIDGE_X1, BRIDGE_HALF = BR["x0"], BR["x1"], BR["half"]
BRIDGE_SCREWS = [(BRIDGE_X0 + 14, -16), (BRIDGE_X0 + 14, 16), (BRIDGE_X0 + 33, -16), (BRIDGE_X0 + 33, 16)]
BRIDGE_REAR = BRIDGE_X0 + 5.0           # plates start 5 mm ahead of the traced edge: the string stoppers lie on the body behind them
SADDLE_HALF = 31.5

COVERS = [rrect(p["x0"], -p["half"], p["x1"], p["half"], 6) for p in G["pickups"]]


def cover_screw_points():
    """Four screw spots 4.5 mm outside the opening, near its corners."""
    ring = OPENING.buffer(4.5).exterior
    cand = [ring.interpolate(d) for d in range(0, int(ring.length), 1)]
    cand = [q for q in cand if q.distance(Point(JACK_IN)) >= 15]   # room for the jack's inner nut (Ø18) beside the bosses
    x0, y0, x1, y1 = OPENING.bounds
    picks = []
    for cx, cy in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
        p = min(cand, key=lambda q: q.distance(Point(cx, cy)))
        picks.append((round(p.x, 1), round(p.y, 1)))
    return picks


COVER_SCREWS = cover_screw_points()
# Leave a solid boss in layers 2 and 3 under each cover screw.
CAVITY = CAVITY.difference(unary_union([circle(x, y, 5.5) for x, y in COVER_SCREWS]))
B_POCKETS = B_POCKETS.intersection(CAVITY.buffer(0.01))


def panels():
    keep_out = unary_union(COVERS + [box(BRIDGE_X0 - 12, -BRIDGE_HALF, BRIDGE_X1, BRIDGE_HALF)]).buffer(10)
    keep_out = keep_out.union(circle(*KNOB, 14)).union(NECK_ZONE.buffer(4))
    inside = BODY.buffer(-(STOP_BODY + 1))
    out = {}
    for k in ("A", "B"):
        p = Polygon(PANEL_SRC[k]).intersection(inside).difference(keep_out)
        p = max(polys(p), key=lambda g: g.area)
        p = smooth(p, 2).simplify(0.2).intersection(inside.buffer(-0.05))
        out[k] = max(polys(p), key=lambda g: g.area)
    return out


PANELS = panels()


def free_spot(target, region, avoid, r=6):
    """Nearest point to target that sits inside region with r mm clearance from avoid."""
    ok = region.buffer(-r).difference(avoid.buffer(r))
    tx, ty = target
    best = None
    for dx in range(-60, 61, 3):
        for dy in range(-60, 61, 3):
            p = Point(tx + dx, ty + dy)
            if ok.contains(p) and (best is None or p.distance(Point(tx, ty)) < best.distance(Point(tx, ty))):
                best = p
    return (best.x, best.y) if best else target


def zone_mark(part, n, x, y, r=4.0):
    part.etch.append(LineString(circle(x, y, r).exterior.coords))
    part.label(str(n), x, y, 3.6)


def dowel_holes():
    return unary_union([circle(x, y, DOWEL_HOLE / 2) for x, y in DOWELS])


def tuner_hole_d():
    if BUSHING_DRAWN > 0:
        return BUSHING_DRAWN + KP            # picked on the test card
    if BUSHING > 0:
        return BUSHING + 0.1                 # measured, not yet tested
    return 3.0                               # pilot only, drilled out later


def tuner_holes():
    d = tuner_hole_d()
    return unary_union([circle(x, y, d / 2) for x, y in POSTS])


def dot_holes(into_a):
    pts = [(dot_x(n), 0) for n in DOT_FRETS]
    if not into_a:
        pts += [(dot_x(12), -9), (dot_x(12), 9)]
    return unary_union([circle(x, y, DOWEL_HOLE / 2) for x, y in pts])


def rod_slots():
    w = ROD_SLOT / 2
    return unary_union([box(ROD_X0, y - w, ROD_X1, y + w) for y in (-ROD_Y, ROD_Y)])


# ---------------------------------------------------------------- wood parts
def layer_a(clip=None):
    holes = unary_union([dowel_holes(), tuner_holes(), rod_slots(), WIRE_SLOT, dot_holes(True)])
    region = A_OUT.difference(holes)
    p = Part("A", "ply", region, "front", note="ön katman: gövde + sap + kafa, tek parça")
    body_ring = BODY.buffer(-STOP_BODY)
    p.etch += ring_lines(body_ring, NECK_ZONE)
    p.etch += ring_lines(HEAD_ONLY.buffer(-STOP_HEAD), box(0, -200, NUT + 12 + STOP_HEAD + 2, 200))
    xe = HEEL_X - 3                   # fretboard footprint, only where A is body (the neck edge is cut anyway)
    p.etch.append(LineString([(xe, -hw(xe)), (FB_END, -hw(FB_END)), (FB_END, hw(FB_END)), (xe, hw(xe))]))
    for k in ("A", "B"):
        p.etch.append(LineString(PANELS[k].exterior.coords))
    avoid = unary_union(list(PANELS.values()) + COVERS + [NECK_ZONE])
    for target in ((60, -80), (250, 80), (60, 85)):
        zone_mark(p, 1, *free_spot(target, BODY.buffer(-STOP_BODY - 4), avoid))
    hx = (NUT + max(c[0] for c in HEAD.exterior.coords)) / 2 + 30
    nb = box(*name_box())
    zone_mark(p, 4, *free_spot((hx, 0), HEAD_ONLY.buffer(-STOP_HEAD - 1), unary_union([tuner_holes().buffer(4), nb]), r=5))
    cx = (G["pickups"][1]["x0"] + G["pickups"][1]["x1"]) / 2
    p.label("A ÖN", cx, 0, 4.5, angle=90)
    x0, y0, x1, y1 = name_box()       # alignment crosses for the name stencil, etched even before the name is chosen
    for x, y in ((x0, y0), (x1, y1)):
        p.etch += [LineString([(x - 2, y), (x + 2, y)]), LineString([(x, y - 2), (x, y + 2)])]
    if clip is not None:
        p.region = p.region.intersection(clip)
        p.etch = [g.intersection(clip) for g in p.etch if not g.intersection(clip).is_empty]
        p.texts = []
    return p


def neck_back_etch():
    x0, x1 = HEEL_X + 8, NUT - 4
    outer = strip(x0, x1, hw_b)
    inner = strip(x0, x1, lambda x: 0.45 * hw_b(x))
    # zone numbers sit in the hatched band, so carving takes them off the bare neck back
    marks = [(300.0, -0.72 * hw_b(300.0)), (450.0, 0.72 * hw_b(450.0))]
    clear = unary_union([circle(x, y, 5.2) for x, y in marks])
    lines = hatch(outer.difference(inner).difference(clear), 3.0, 45)
    return lines + [LineString([(x0, 0), (x1, 0)])], marks


def layer_b(clip=None):
    holes = unary_union([dowel_holes(), tuner_holes(), WIRE_SLOT, B_POCKETS])
    p = Part("B", "ply", B_OUT.difference(holes), "back", note="ikinci katman: sap arkası, yüzü ARKAYA bakar")
    lines, marks = neck_back_etch()
    p.etch += lines
    for x, y in marks:
        zone_mark(p, 2, x, y)
    p.label("B ARKA", 160, -70, 5)
    if clip is not None:
        p.region = p.region.intersection(clip)
        p.etch = [g.intersection(clip) for g in p.etch if not g.intersection(clip).is_empty]
        p.texts = []
    return p


def head_plate():
    holes = unary_union([circle(x, y, (tuner_hole_d() + PLATE_HOLE) / 2) for x, y in POSTS])
    region = B_OUT.intersection(box(PLATE_X0, -200, 900, 200))
    p = Part("kafa-arkası", "ply", region.difference(holes), "back",
             note="kafanın arkasına 3. kat: burgu burcu ancak 3 kat kalınlığı sıkar. Yazılı yüz ARKAYA, taralı uç sapa")
    x1 = PLATE_X0 + PLATE_RAMP
    ramp = region.intersection(box(PLATE_X0 - 1, -200, x1, 200))
    # label and zone number on the ramp: carving it takes them off the bare back of the head
    zx, lx = PLATE_X0 + 0.25 * PLATE_RAMP, PLATE_X0 + 0.65 * PLATE_RAMP
    label = text_region("KAFA ARKA", lx, 0, 3.2, angle=90)
    clear = unary_union([circle(zx, 0, 5.2), label.envelope.buffer(1.2)])
    p.etch += hatch(ramp.difference(clear), 3.0, -45)
    p.etch += polys(region.intersection(LineString([(x1, -200), (x1, 200)])))
    p.etch += ring_lines(HEAD_ONLY.buffer(-STOP_HEAD), box(0, -200, x1 + STOP_HEAD + 2, 200))
    zone_mark(p, 2, zx, 0)
    p.label("KAFA ARKA", lx, 0, 3.2, angle=90)
    return p


def body_layer(n):
    if n == 1:
        p = Part("1", "ply", BODY.difference(unary_union([OPENING, dowel_holes()])), "back",
                 note="arka katman, kazıma yüzü ARKAYA bakar")
        heel_end = HEEL_X - 0.2
        ramp = box(heel_end - 30, -hw(heel_end) - 4, heel_end + 2, hw(heel_end) + 4).intersection(BODY)
        p.etch += ring_lines(BODY.buffer(-STOP_BODY), ramp.buffer(6))
        zx = heel_end - 15                  # zone 3 on the ramp it names: carved away with it
        p.etch += hatch(ramp.difference(circle(zx, 0, 5.2)), 3.0, -45)
        p.etch.append(LineString([(heel_end - 30, -hw(heel_end) - 4), (heel_end - 30, hw(heel_end) + 4)]))
        zone_mark(p, 3, zx, 0)
        # zone 1 and the label go in the strip the back cover hides, not on the painted back
        y = OPENING.bounds[1] - 4.5
        zone_mark(p, 1, 96, y, r=3.5)
        p.label("1 ARKA", 62, y, 4)
        return p
    p = Part(str(n), "ply", BODY.difference(unary_union([CAVITY, dowel_holes()])), "front",
             note=f"gövde katmanı {n}, yazılı yüz öne (sapa) bakar")
    p.label(f"{n} ÖN YÜZ", 170, -60, 5)
    return p


def fretboard(clip=None):
    region = strip(FB_END, FB_TAIL, hw)
    holes = [dot_holes(False), box(COMB_X, -COMB_LEN / 2 - 0.1, COMB_X + TA + 0.1, COMB_LEN / 2 + 0.1)]
    p = Part("klavye", "ply", region.difference(unary_union(holes)), "front", note="klavye: 21 perde yuvası, tarak yuvası, 9 nokta")
    for n in range(0, G["frets"] + 1):
        x, half = FX[n], hw(FX[n]) - SLOT_EDGE
        w = FRET_SLOT_DRAWN
        if w < 0.05:
            p.drawn.append(LineString([(x, -half), (x, half)]))
        else:
            p.drawn.append(LineString(box(x - w / 2, -half, x + w / 2, half).exterior.coords))
    if clip is not None:
        p.region = p.region.intersection(clip)
        p.drawn = [g.intersection(clip) for g in p.drawn if not g.intersection(clip).is_empty]
    return p


def mortise_filler():
    """Plywood stand-in for the comb while the frets go in and the fretboard is glued. Cut from the
    fretboard's plate it sits flush, so the fret press and caul 1 bear on it instead of on a comb."""
    w = TA + 0.1 - 0.25                         # mortise width less room for a wrap of baking paper
    return Part("yuva-dolgusu", "ply", box(0, 0, COMB_LEN - 0.2, w), handed=False, qty=2,
                note="tarak yuvasına geçici dolgu (klavyeyle aynı hizada): perde basarken ve klavyeyi yapıştırırken, pişirme kâğıdına sarılı")


def caul(layer):
    half = lambda x: hw(x) + 8
    region = strip(FB_END, FB_TAIL, half)
    if layer == 1:
        c = FRET_W / 2 + 0.35                   # the crown fits with 0.35 mm a side
        holes = [box(FX[n] - c, -(hw(FX[n]) - 1), FX[n] + c, hw(FX[n]) - 1) for n in range(G["frets"] + 1)]
        holes += [circle(dot_x(n), 0, 3.3) for n in DOT_FRETS]
        holes += [circle(dot_x(12), y, 3.3) for y in (-9, 9)]
        region = region.difference(unary_union(holes))
        region = region.buffer(-0.7, join_style="mitre").buffer(0.7, join_style="mitre")   # thin bridges merge into one window
    p = Part(f"takoz{layer}", "ply", region, handed=False, note="perdeli klavyeyi yapıştırma takozu" + (" (perde yuvalı)" if layer == 1 else " (düz)"))
    p.label(f"TAKOZ {layer}", (FB_END + FB_TAIL) / 2, 0 if layer == 2 else -hw(380) - 4, 3.5)
    return p


def bridge_jig():
    nh = hw(FB_END) + 0.2
    region = unary_union([box(FB_END - 12, -48, FB_END + 12, 48),
                          box(10, -48, FB_END, -BRIDGE_HALF - 0.2), box(10, BRIDGE_HALF + 0.2, FB_END, 48),
                          box(110, -48, 120, 48)])
    region = region.difference(box(FB_END, -nh, FB_END + 13, nh))
    p = Part("köprü-şablonu", "ply", region, handed=False, note="köprüyü ortalar; çentik klavyenin ucuna oturur")
    for s in range(-int(BRIDGE_BACK), 4):
        x = SADDLE + s
        ln = 5 if s % 5 == 0 else 2.5
        for y0 in (-BRIDGE_HALF - 0.2, BRIDGE_HALF + 0.2):
            sg = -1 if y0 < 0 else 1
            p.etch.append(LineString([(x, y0), (x, y0 + sg * ln)]))
        if s % 5 == 0 or s == 3:
            p.label(f"{s:+d}" if s else "0", x, -44, 3)
    p.label("EŞİK ORTASI", 75, 44, 3)
    return p


def dowel_jig():
    sq = box(0, 0, 60, 30)
    holes = unary_union([circle(12 + 12 * i, 15, DOWEL_HOLE / 2 + 0.1) for i in range(4)])
    left = unary_union([circle(12 + 12 * i, 15, DOWEL_HOLE / 2 + 0.1) for i in range(2)])
    a = Part("kavela-şablonu-alt", "ply", sq, handed=False, note="kavela kesme şablonu, dolu taban")
    b = Part("kavela-şablonu-orta", "ply", sq.difference(left), handed=False, note="soldaki 2 delik (alt → orta → üst)")
    c = Part("kavela-şablonu-üst", "ply", sq.difference(holes), handed=False, note="4 delik: soldakiler 2 kat (12 mm), sağdakiler 1 kat (6 mm) derin")
    a.label("TABAN", 30, 15, 4)
    return [a, b, c]


def sanding_blocks():
    out = []
    for i, (w, h) in enumerate(((120, 40), (120, 40), (70, 25), (70, 25))):
        p = Part(f"zımpara-takozu-{i + 1}", "ply", rrect(0, 0, w, h, 3), handed=False, qty=2, note="ikişer kat yapıştır")
        out.append(p)
    return out


def knob_guide():
    c = COVERS[0]
    x0, y0, x1, y1 = c.bounds
    region = rrect(x0 - 5, y0 - 10, x1 + 12, KNOB[1] + 18, 5).difference(c.buffer(0.3))   # clears the bridge
    region = region.difference(circle(*KNOB, 1.5))
    p = Part("düğme-deliği-kılavuzu", "ply", region, note="SONRA: elektronikle. Pencere köprü tarafı manyetik kapağına oturur")
    p.label("SONRA: DÜĞME", (x0 + x1) / 2, KNOB[1] + 10, 3)
    return p


def jack_jig():
    """Four plies hugging the tail. Ply 3 is two halves; their gap guides a 5 mm pilot drill."""
    outer = box(-70, -40, 20, 40).difference(BODY.buffer(0.3))
    outer = max(polys(outer), key=lambda g: g.area)
    note = "SONRA: bas sırtüstü, arka kapak sökülü; 1-2-3a/3b-4 sırayla üst üste; 3a ile 3b arasındaki 5,2 mm boşluk matkabı kuyruğun ortasına götürür"
    # handed: used with the bass on its back. The tail is not quite symmetric, so the labels mark the upper face too.
    parts = [Part(f"jak-kılavuzu-{i}", "ply", outer, note=note).label(f"JAK {i}", -45, 0, 4) for i in (1, 2, 4)]
    halves = sorted(polys(outer.difference(box(-80, -2.6, 25, 2.6))), key=lambda g: g.centroid.y)
    parts += [Part(f"jak-kılavuzu-3{c}", "ply", h, note=note).label(f"JAK 3{c}", -45, h.centroid.y, 4)
              for c, h in zip("ab", halves)]
    return parts


# ---------------------------------------------------------------- acrylic parts
def bridge_outline():
    return rrect(BRIDGE_REAR, -BRIDGE_HALF, BRIDGE_X1, BRIDGE_HALF, 4)


def screw_holes(pts, d):
    return unary_union([circle(x, y, d / 2) for x, y in pts])


XS = BRIDGE_X0 + 24          # saddle centre line inside the bridge


def saddle_slot(slant):
    """Slot along the saddle; slant = how much further back the E end sits than the G end."""
    a = (XS - slant / 2, -SADDLE_HALF)
    b = (XS + slant / 2, SADDLE_HALF)
    return LineString([a, b]).buffer(SADDLE_SLOT / 2, cap_style="flat")


ROOF = 4.0                   # T stays solid this far over the string channels: the strings leave the stoppers flat under it
SLANTS = (-4, -2, 0, 2, 4)   # one K/T pair per slant


def string_channels(level, slant=None):
    """Slots for the strings in bridge ply `level` (0 taban, 1 K, 2 T). The stoppers press on the back face; each
    string runs flat under the T plate's roof, then climbs to the saddle. Taban and K are cut until the thickest
    string clears them by 0.5 mm (the base serves every slant, so it takes the shallowest climb); T's slots run into
    the saddle slot, so no thin strip is left in front of the saddle."""
    w = max(STR_D) + 0.4     # same width for all four, so a flipped plate still fits every string
    x_roof = BRIDGE_REAR + ROOF
    lift = T + FRET_H + 2 * ACTION                    # string underside above the body at the saddle
    x_end = XS if level == 2 else x_roof
    for s in (SLANTS if slant is None else (slant,)) if level < 2 else ():
        for k, y in enumerate(BR_Y):
            bottom = max(0.0, 2 * TA - STR_D[k])      # underside where the string leaves the roof
            rise = (lift - bottom) / (XS + s / 2 * y / SADDLE_HALF - x_roof)
            x_end = max(x_end, x_roof + ((level + 1) * TA + 0.5 - bottom) / rise)
    x0 = x_roof if level == 2 else BRIDGE_REAR - 2
    return unary_union([box(x0, y - w / 2, x_end, y + w / 2) for y in BR_Y])


def bridge_base():
    region = bridge_outline().difference(screw_holes(BRIDGE_SCREWS, SCREW_HOLE))
    region = region.difference(box(XS - 5, 26.5, XS + 5, 31))
    region = max(polys(region.difference(string_channels(0))), key=lambda g: g.area)
    p = Part("köprü-taban", "acr", region, "back", note="köprü alt plakası; telin kablosu için yarık")
    p.label("TABAN", XS, -20, 3)
    return p


def bridge_plate(kind, slant):
    region = bridge_outline().difference(screw_holes(BRIDGE_SCREWS, SCREW_HOLE)).difference(saddle_slot(slant))
    region = region.difference(string_channels(1 if kind == "K" else 2, slant))
    region = max(polys(region), key=lambda g: g.area)
    name = f"köprü-{kind}{slant:+d}" if slant else f"köprü-{kind}0"
    p = Part(name, "acr", region, "back",
             note=("orta kat" if kind == "K" else "üst kat, arkası tel kanallarının tavanı") +
             (f", eğim {slant:+d} mm ({'E' if slant > 0 else 'G'} ucu {abs(slant)} mm geride)" if slant else ", düz"))
    p.label(f"{kind} {slant:+d}" if slant else f"{kind} 0", XS + 9, 0, 3, angle=90)
    return p


def saddle_height():
    z_string = 6 * T + FRET_H + 2 * ACTION
    floor = 5 * T + TA + PIEZO
    return z_string - floor


def profile(region):
    """Profile parts are drawn with u (string order, bass side negative) across and v up.
    Swap to x = v, y = u so the left-hand mirror (page y) reverses the string order."""
    return affinity.affine_transform(region, [0, 1, 1, 0, 0, 0])


def saddle(offset):
    """Profile piece: u along the saddle (bass side negative), v up. Notches hold the strings."""
    h = saddle_height() + 0.6 + offset
    region = box(-SADDLE_HALF + 0.3, 0, SADDLE_HALF - 0.3, h)
    for k, y in enumerate(BR_Y):
        w = STR_D[k] * 0.7
        region = region.difference(Polygon([(y - w / 2, h + 0.01), (y + w / 2, h + 0.01), (y, h - 0.6)]))
    action = ACTION + offset / 2
    p = Part(f"eşik{offset:+.1f}", "acr", profile(region), note=f"alt eşik, 12. perdede ~{action:.2f} mm aksiyon")
    p.label(f"{action:.2f}".replace(".", ","), 1.6, 0, 1.8, angle=90)
    return p


def comb(reverse=False):
    """String spacer behind the zero fret, standing in the fretboard mortise."""
    floor = T + FRET_H - 0.8                     # above layer A, under the strings
    top = floor + max(STR_D) / 2 + 2.8         # walls reach ~2 mm above the thickest string's centre
    region = box(-COMB_LEN / 2, 0, COMB_LEN / 2, top)
    for k, y in enumerate(NUT_Y):
        w = STR_D[k] + STRING_GAP
        u = -y if reverse else y
        slot = unary_union([box(u - w / 2, floor + w / 2, u + w / 2, top + 1), circle(u, floor + w / 2, w / 2)])
        region = region.difference(slot)
    p = Part("tarak-yedek" if reverse else "tarak", "acr", profile(region),
             note="yedek tarak, ters sıralı (asıl tarak ters çevrilince de aynı işi görür)" if reverse
             else "sıfır perdenin arkasındaki tarak")
    p.label("YEDEK" if reverse else "TARAK", 1.8, 0, 2, angle=90)
    return p


def pickup_cover(i):
    pu = G["pickups"][i]
    cx = (pu["x0"] + pu["x1"]) / 2
    region = COVERS[i].difference(screw_holes([(cx, -pu["half"] + 4), (cx, pu["half"] - 4)], 2.9))
    p = Part(f"manyetik-kapağı-{i + 1}", "acr", region, note="süs kapağı, kazınmış manyetik başları")
    for dx in (-5, 5):
        for k in range(4):
            p.etch.append(LineString(circle(cx + dx, string_y(k, cx + dx), 1.4).exterior.coords))
    return p


def back_cover():
    region = COVER.difference(screw_holes(COVER_SCREWS, 3.4 + KA))
    p = Part("arka-kapak", "acr", region, note="elektronik boşluğunun arka kapağı; yazılı yüz içe")
    c = OPENING.centroid
    p.label("İÇ YÜZ", c.x, c.y, 4)
    return p


def neck_gauge(n):
    x = FX[n]
    h = hw(x)
    h += 0.1                                            # 0.2 mm clearance across the neck
    opening = unary_union([box(-h, 5 * T, h, 6 * T + 9),
                           affinity.scale(Point(0, 5 * T).buffer(1, quad_segs=64), h, 2 * T)])
    opening = opening.intersection(box(-h - 1, 3 * T, h + 1, 6 * T + 9))
    outer = box(-h - 10, 3 * T - 12, h + 10, 6 * T + 8)
    region = outer.difference(opening)
    region = affinity.scale(region, 1, -1, origin=(0, 0))
    p = Part(f"N{n}", "ply", region, handed=False, note=f"sap mastarı, {n}. perdede")
    p.label(f"N{n}", 0, -(3 * T - 6), 4)
    return p


def roundover_gauge(r):
    rounded = box(-100, -100, 0, 0).buffer(-r, join_style="mitre").buffer(r, quad_segs=24)
    region = box(-28, -28, 14, 14).difference(rounded)
    region = region.difference(box(-28, -28, -4, -4))
    region = max(polys(region), key=lambda g: g.area)
    region = affinity.scale(region, 1, -1, origin=(0, 0))
    p = Part(f"R{int(r)}", "ply", region, handed=False, note=f"{r:g} mm yuvarlatma mastarı")
    p.label(f"R{int(r)}", 6, -8, 3.5)
    return p


def knob_cap():
    """Volume knob cap: three plywood discs with a fluted edge. The lower two carry a pilot hole that
    is drilled out to the pot shaft once the electronics arrive; the top one has a pointer and a stop
    ring for rounding its edge. Two sets, one spare."""
    r, flutes = 10.0, 24
    notches = unary_union([circle(r * math.cos(a), r * math.sin(a), 0.9)
                           for a in (2 * math.pi * k / flutes for k in range(flutes))])
    outline = circle(0, 0, r).difference(notches)
    parts = [Part(f"düğme-{k}", "ply", outline.difference(circle(0, 0, 1.5)), handed=False, qty=2,
                  note="ses düğmesi alt katı; 3 mm öncü delik, pot miline göre büyütülür") for k in (1, 2)]
    top = Part("düğme-3", "ply", outline, handed=False, qty=2, note="ses düğmesi üstü: işaret çizgisi, kenarı halkaya kadar yuvarla")
    top.etch += [LineString([(0, -2.0), (0, -(r - 2.5))]), LineString(circle(0, 0, r - 3).exterior.coords)]
    return parts + [top]


def rockers():
    out = []
    for w, h in ((60, 25), (30, 15)):
        p = Part(f"perde-terazisi-{w}", "ply", box(0, 0, w, h), handed=False, note="üç perdeye birden değen düz kenar")
        p.label(f"{w}", w / 2, h / 2, 4)
        out.append(p)
    return out


def fret_press():
    """Flat block that seats a whole fret at once: the frets come pre-radiused, the fretboard is flat."""
    longest = max(2 * (hw(FX[n]) - SLOT_EDGE) for n in range(G["frets"] + 1))
    w = math.ceil(longest + 10)
    p = Part("perde-pres-takozu", "ply", box(0, 0, w, 20), handed=False, qty=3,
             note="3 katı üst üste yapıştır; perdeyi boydan boya tek seferde bastırır")
    p.label("PRES", w / 2, 10, 4)
    return p


# ---------------------------------------------------------------- masks (tape on baking paper)
NAME_ZONE = HEAD_ONLY.buffer(-STOP_HEAD - 1.5)


def name_box():
    """Strip across the headstock tip where the name goes, inside the roundover line."""
    xc = max(c[0] for c in HEAD.exterior.coords) - 14
    spans = []
    for x in (xc - 4, xc, xc + 4):
        seg = NAME_ZONE.intersection(LineString([(x, -100), (x, 100)]))
        spans.append(seg.bounds[1::2])
    y0 = max(a for a, b in spans) + 0.5
    y1 = min(b for a, b in spans) - 0.5
    return xc - 4, y0, xc + 4, y1


def name_height():
    """Cap height that fits the name along the strip, at most 6.5 mm."""
    x0, y0, x1, y1 = name_box()
    probe = unary_union([Polygon(r.coords).buffer(0) for r in text_shapes(NAME, 0, 0, 6.5)])
    length = probe.bounds[2] - probe.bounds[0]
    return min(6.5, 6.5 * (y1 - y0 - 3) / length)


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


# ---------------------------------------------------------------- calibration and practice
def test_card_ply():
    card = box(0, 0, 175, 110)
    p = Part("deneme-kartı", "ply", card, handed=False,
             note="kerf (düşen 20 mm kare), perde yuvası, kavela, çubuk ve kazıma denemesi")
    p.drawn.append(LineString(box(5, 5, 25, 25).exterior.coords))     # drawn at exactly 20 mm
    p.label("20", 15, 30, 3)
    for i, w in enumerate((0.0, 0.10, 0.20, 0.30, 0.40)):
        x = 38 + i * 8
        if w == 0:
            p.drawn.append(LineString([(x, 6), (x, 30)]))
        else:
            p.drawn.append(LineString(box(x - w / 2, 6, x + w / 2, 30).exterior.coords))
        p.label(f"{w:.2f}".replace(".", ",")[1:] if w else "çizgi", x, 34, 2.2)
    p.label("PERDE", 54, 39, 2.6)
    for i, d in enumerate(DOWEL + v for v in (-0.4, -0.3, -0.2, -0.1, 0.0)):
        x = 90 + i * 16
        p.drawn.append(LineString(circle(x, 13, d / 2).exterior.coords))
        p.label(f"{d:.1f}".replace(".", ","), x, 23, 2.6)
    p.label("KAVELA", 122, 28, 2.6)
    for i, w in enumerate(ROD + v for v in (-0.4, -0.3, -0.2, -0.1, 0.0)):
        y = 45 + i * 10
        p.drawn.append(LineString(box(8, y - w / 2, 40, y + w / 2).exterior.coords))
        p.label(f"{w:.1f}".replace(".", ","), 48, y, 2.6)
    p.label("ÇUBUK", 25, 95, 2.6)
    # etch samples
    p.etch.append(LineString([(62, 48), (110, 48)]))
    p.etch += hatch(box(62, 52, 110, 70), 3.0, 45)
    p.etch.append(LineString(box(62, 52, 110, 70).exterior.coords))
    zone_mark(p, 2, 122, 61)
    for i, h in enumerate((2.5, 4, 6)):
        p.label("Aa1", 145, 46 + i * 12, h)
    p.label("KONTRPLAK DENEME", 75, 104, 4)
    if BUSHING > 0:                          # tuner bushing holes, drawn sizes around the measured diameter
        for i, d in enumerate(BUSHING + v for v in (-0.3, -0.1, 0.1)):
            x = 125 + i * 16
            p.drawn.append(LineString(circle(x, 92, d / 2).exterior.coords))
            p.label(f"{d:.1f}".replace(".", ","), x, 104, 2.6)
        p.label("BURGU", 165, 92, 2.4, angle=90)
    return p


def test_card_acrylic():
    card = box(0, 0, 120, 82)
    p = Part("deneme-pleksi", "acr", card, handed=False, note="pleksi kerf, eşik yuvası, vida, tarak denemesi")
    p.drawn.append(LineString(box(5, 5, 25, 25).exterior.coords))
    p.label("20", 15, 30, 3)
    for i, w in enumerate(TA + v for v in (-0.4, -0.3, -0.2, -0.1, 0.0)):
        x = 36 + i * 9
        p.drawn.append(LineString(box(x - w / 2, 5, x + w / 2, 25).exterior.coords))
        p.label(f"{w:.2f}".replace(".", ","), x, 29, 2.0)      # two decimals: 2.95 − 0.4 is 2.55, not "2,6"
    p.label("EŞİK YUVASI", 54, 34, 2.4)
    for i, d in enumerate((3.4, 3.6, 3.8)):
        x = 92 + i * 10
        p.drawn.append(LineString(circle(x, 12, d / 2).exterior.coords))
        p.label(f"{d:.1f}".replace(".", ","), x, 20, 2.2)
    p.label("VİDA", 102, 26, 2.4)
    for k in range(4):
        for j, extra in enumerate((0.0, 0.2, 0.4)):
            w = STR_D[k] + extra
            x = 10 + k * 28 + j * 8.5
            slot = unary_union([box(x - w / 2, 66, x + w / 2, 83), circle(x, 66, w / 2)])
            p.region = p.region.difference(slot)
            p.label(f"{extra:.1f}".replace(".", ","), x, 58, 2)
        p.label("EADG"[k], 10 + k * 28 + 8.5, 50, 3)
    for dx in (0, 6, 12):
        p.etch.append(LineString(circle(70 + dx, 45, 1.4).exterior.coords))
    p.label("PLEKSİ DENEME", 90, 40, 2.6)
    return p


def tuner_stack_strip():
    """Two strips with the card's BURGU holes: card + 2 strips = the 3-ply head at the tuners."""
    p = Part("burgu-şeridi", "ply", box(0, 0, 56, 24), handed=False, qty=2,
             note="deneme kartının BURGU delikleriyle aynı: kart + 2 şerit = burgu yerindeki kafa (3 kat), burç sıkıyor mu diye")
    for i, d in enumerate(BUSHING + v for v in (-0.3, -0.1, 0.1)):
        p.drawn.append(LineString(circle(12 + i * 16, 12, d / 2).exterior.coords))
    return p


def test_saddle_strip():
    p = Part("deneme-eşik", "acr", box(0, 0, 20, 10), handed=False, note="eşik yuvası denemesi için şerit")
    p.label("EŞİK", 10, 5, 2.6)
    return p


PRACTICE_CLIP = (430, -40, 530, 40)


def practice_neck():
    clip = box(*PRACTICE_CLIP)                          # 3rd and 5th fret dots both inside: two pins
    w = ROD_SLOT / 2
    rods = unary_union([box(450, y - w, 530, y + w) for y in (-ROD_Y, ROD_Y)])
    a = Part("deneme-sap-A", "ply", A_OUT.intersection(clip).difference(rods.union(dot_holes(True))),
             note="10 cm sap örneği, A katmanı")
    b = layer_b(clip)
    b.name, b.note = "deneme-sap-B", "10 cm sap örneği, B katmanı (yüzü arkaya)"
    f = fretboard(clip)
    f.name, f.note = "deneme-sap-klavye", "10 cm sap örneği, klavye"
    return [a, b, f]


def mini_body():
    base = rrect(0, 0, 120, 80, 25)
    pins = unary_union([circle(30, 40, DOWEL_HOLE / 2), circle(90, 40, DOWEL_HOLE / 2)])
    out = []
    for i in range(5):
        p = Part(f"mini-gövde-{i + 1}", "ply", base.difference(pins), handed=False,
                 face="back" if i == 0 else "front", note="boya ve yuvarlatma denemesi, 5 kat")
        if i in (0, 4):
            p.etch.append(LineString(base.buffer(-STOP_BODY).exterior.coords))
        if i == 4:
            p.etch.append(LineString(affinity.scale(circle(60, 40, 1), 22, 13).exterior.coords))
            p.label("DENEME", 60, 64, 4)
        out.append(p)
    return out


def mini_masks():
    ell = affinity.scale(circle(60, 40, 1), 22, 13)
    return [Part("maske-deneme", "tape", ell, handed=False, note="mini gövdedeki elips"),
            Part("harf-deneme", "tape", text_region("ABC", 0, 0, 8), handed=False, note="harf şablonu denemesi")]


# ---------------------------------------------------------------- sheets
class Sheet:
    def __init__(self, name, title, material, w, h):
        self.name, self.title, self.material, self.w, self.h = name, title, material, w, h
        self.items, self.reserved = [], []

    def put(self, part, x, y, rot=0):
        self.items.append((part, x, y, rot))

    def pack(self, parts, rects, gap=4):
        """Shelf packing into one rect (x0, y0, x1, y1) or a list of them, filled in order.
        Rotates a part 90 degrees when that fits better."""
        rects = [rects] if isinstance(rects[0], (int, float)) else list(rects)
        parts = [p for p in parts for _ in range(p.qty)]
        ri = 0
        x0, y0, x1, y1 = rects[ri]
        x, y, shelf = x0, y0, 0
        for p in sorted(parts, key=lambda q: -min(q.size())):
            w, h = p.size()
            rot = 0
            if h > w and h <= (x1 - x0):
                rot, (w, h) = 90, p.size(90)
            if x + w > x1:
                x, y, shelf = x0, y + shelf + gap, 0
            while y + h > y1:
                ri += 1
                if ri == len(rects):
                    raise SystemExit(f"{self.name}: no room for {p.name}")
                x0, y0, x1, y1 = rects[ri]
                x, y, shelf = x0, y0, 0
            self.put(p, x, y, rot)
            x += w + gap
            shelf = max(shelf, h)

    def geometry(self):
        out = []
        for part, x, y, rot in self.items:
            out.append((part,) + part.placed(x, y, rot))
        return out


def build():
    A, B = layer_a(), layer_b()
    L1, L2, L3 = body_layer(1), body_layer(2), body_layer(3)
    FB = fretboard()
    sheets = []

    p1 = Sheet("10-kontrplak-1", f"Kontrplak levha 1 ({PW / 10:g} × {PH / 10:g} cm, damar yatay)", "ply", PW, PH)
    p1.put(A, 10, 10)
    p1.put(B, 10, 245)
    p1.put(L3, 10, 480)
    p1.put(FB, 385, 485)
    p1.put(caul(1), 385, 550)
    p1.put(caul(2), 385, 635)
    p1.put(head_plate(), 380, 10)          # above A's neck, right of the upper horn
    filler = mortise_filler()              # from the fretboard's plate, so it sits flush with it
    p1.put(filler, 385, 714)
    p1.put(filler, 430, 714)
    sheets.append(p1)

    p2 = Sheet("11-kontrplak-2", f"Kontrplak levha 2 ({PW / 10:g} × {PH / 10:g} cm, damar yatay)", "ply", PW, PH)
    p2.put(L1, 10, 10)
    p2.put(L2, 10, 245)
    test_area = (380, 10, PW - 10, 470)
    p2.reserved.append(test_area)
    gauges = [neck_gauge(n) for n in (3, 7, 12)] + [roundover_gauge(6), roundover_gauge(3)] + rockers()   # needed Sunday on
    gauges.append(fret_press())                                                                          # glued Saturday, used Sunday
    gauges += knob_cap()                                                                                  # free knob, used after 1 Nov
    p2.pack([bridge_jig(), knob_guide()] + dowel_jig() + sanding_blocks() + jack_jig() + gauges, (10, 480, PW - 10, PH - 10))
    sheets.append(p2)

    t1 = Sheet("00-deneme-kontrplak", "DENEME: ayrı bir yedek plakada kes, levha 2'de değil (önce bu)", "ply", PW, PH)
    t1.reserved.append((10, 10, 370, PH - 10))
    t1.pack([test_card_ply()] + ([tuner_stack_strip()] if BUSHING > 0 else []) + practice_neck() + mini_body(), test_area)
    sheets.append(t1)

    acr = Sheet("20-pleksi", "Pleksi 3 mm siyah döküm (50 × 35 cm)", "acr", 500, 350)
    acr_test = (360, 230, 490, 340)
    acr.reserved.append(acr_test)
    parts = [bridge_base()]
    for s in SLANTS:
        parts += [bridge_plate("K", s), bridge_plate("T", s)]
    parts += [saddle(o) for o in (-1.0, -0.5, 0.0, 0.5, 1.0)]
    parts += [comb(), comb(reverse=True), pickup_cover(0), pickup_cover(1), back_cover()]
    acr.pack(parts, [(10, 10, 490, 225), (10, 230, 352, 340)])
    sheets.append(acr)

    t2 = Sheet("00-deneme-pleksi", "DENEME: pleksinin sağ alt köşesi (önce bu)", "acr", 500, 350)
    t2.reserved.append((10, 10, 490, 225))
    t2.pack([test_card_acrylic(), test_saddle_strip()], acr_test)
    sheets.append(t2)

    tape = Sheet("30-maske", "Maske: kâğıt bant, pişirme kâğıdının üstünde", "tape", 300, 270)
    tape.pack(masks() + mini_masks() + [fret_gap_masks()], (10, 10, 290, 260))
    sheets.append(tape)
    return sheets, dict(A=A, B=B, L1=L1, L2=L2, L3=L3, FB=FB)


# ---------------------------------------------------------------- output
COLORS = {"etch": "#0000FF", "inner": "#FF00FF", "outer": "#FF0000"}
DXF_LAYERS = {"etch": ("1_KAZIMA_mavi", 5), "inner": ("2_IC_KESIM_mor", 6), "outer": ("3_DIS_KESIM_kirmizi", 1)}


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


def write_dxf(sheet, paths):
    doc = ezdxf.new("R2010")
    doc.units = ezdxf.units.MM
    msp = doc.modelspace()
    for op, (name, aci) in DXF_LAYERS.items():
        doc.layers.add(name, color=aci)
        for g in paths[op]:
            pts = [(x, sheet.h - y) for x, y in coords(g)]      # DXF y points up
            closed = len(pts) > 2 and pts[0] == pts[-1]
            msp.add_lwpolyline(pts[:-1] if closed else pts, close=closed, dxfattribs={"layer": name, "color": aci})
    doc.header["$EXTMIN"] = (0, 0, 0)
    doc.header["$EXTMAX"] = (sheet.w, sheet.h, 0)
    doc.saveas(OUT / f"{sheet.name}.dxf")


R12_LAYERS = {"etch": "1_KAZIMA_MAVI", "inner": "2_IC_KESIM_MOR", "outer": "3_DIS_KESIM_KIRMIZI"}


def write_dxf_r12(sheet, paths):
    """The same drawing as an R12 DXF (POLYLINE entities), for laser software that will not open R2010."""
    logging.getLogger("ezdxf").setLevel(logging.ERROR)        # R12 has no $INSUNITS header; the drawing is mm, 1:1
    doc = ezdxf.new("R12")
    msp = doc.modelspace()
    for op, (_, aci) in DXF_LAYERS.items():
        name = R12_LAYERS[op]
        doc.layers.add(name, color=aci)
        for g in paths[op]:
            pts = [(x, sheet.h - y) for x, y in coords(g)]
            closed = len(pts) > 2 and pts[0] == pts[-1]
            msp.add_polyline2d(pts[:-1] if closed else pts, close=closed, dxfattribs={"layer": name, "color": aci})
    (OUT / "r12").mkdir(exist_ok=True)
    doc.saveas(OUT / "r12" / f"{sheet.name}.dxf")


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


# ---------------------------------------------------------------- checks
def zero_fret_angles():
    """Down-bearing angle of each string on the zero fret, degrees. The comb's slots are open on top,
    so only the post pulls the string down: to its lowest wrap, no lower than the top of the bushing."""
    drop = T + FRET_H - (TUNER["pul_kalinligi"] + TUNER["altigen_yuksekligi"])
    r_post = TUNER["mil_capi"] / 2
    out = []
    for k, (px, py) in enumerate(POSTS):
        reach = math.hypot(px - NUT, abs(py) - r_post - STR_D[k] / 2 - abs(NUT_Y[k]))
        out.append(math.degrees(math.atan2(drop, reach) - 2 * ACTION / SCALE))
    return out


def checks(parts):
    out = []

    def add(ok, text):
        out.append(("TAMAM" if ok else "SORUN", text))

    def handed(x, y):
        return (x, -y) if LEFT else (x, y)

    def bridge_at(shift):
        return rrect(BRIDGE_REAR + shift, -BRIDGE_HALF, BRIDGE_X1 + shift, BRIDGE_HALF, 4)

    A, B = parts["A"], parts["B"]

    # Fit checks from the 24 Oct review: pot, jack nut, knot, comb, fret ends, cauls, practice neck
    pot = Point(KNOB).buffer(12)
    add(pot.within(OPENING.buffer(0.01)), "Ø24'e kadar pot arka açıklıktan dik girer (açıklık düğme cebinin üstünde)")
    d = min(math.dist(JACK_IN, sc) for sc in COVER_SCREWS)
    add(d >= 14.5, f"jakın iç somunu (Ø18) arka kapak vida desteklerine çarpmaz: en yakın vida {d:.1f} mm")
    w = max(STR_D) + 0.4
    add(w + 1.5 <= KNOT <= 3 * TA + 0.5, f"tel ucundaki tutucu ({KNOT:g} mm) köprünün arka yüzüne yaslanır: "
        f"yüz {3 * TA:g} mm yüksek, kanal {w:.1f} mm geniş")
    add(max(STR_D) <= 2 * TA, f"en kalın tel ({max(STR_D):g} mm) arka kanaldan geçer (kanal {2 * TA:g} mm: taban + K, tavanı T)")
    gap = min(saddle_slot(s).distance(string_channels(1, s)) for s in SLANTS)
    add(gap >= 1.0, f"K plakasında tel yarığı ile eşik yuvası arası en az {gap:.1f} mm (en az 1; T'nin yarıkları eşik yuvasına açılır)")
    pieces = [len(polys(bridge_outline().difference(saddle_slot(s)).difference(string_channels(lv, s)))) for s in SLANTS for lv in (1, 2)]
    add(max(pieces) == 1, "köprü K ve T plakaları yarıklarla bölünmüyor, her biri tek parça")
    ends = []
    for y in BR_Y:
        hit = LineString([(BRIDGE_REAR, y), (-50, y)]).intersection(BODY.exterior)
        ends.append(BRIDGE_REAR - max(q.x for q in getattr(hit, "geoms", [hit])) - KNOT_LEN)
    add(min(ends) >= 3, f"köprü 0'dayken tel tutucularının ({KNOT_LEN:g} mm) ucu gövde kenarına {min(ends):.1f} mm; "
        f"köprü kuyruğa doğru {min(ends):.0f} mm'den fazla kayarsa tutucular kenardan taşar")
    rest = T + FRET_H - 0.3
    wall = (T + FRET_H - 0.8 + max(STR_D) / 2 + 2.8) - (rest + max(STR_D) / 2)
    add(wall >= 1.5, f"tarak duvarı en kalın telin ortasının {wall:.1f} mm üstüne çıkıyor (en az 1,5)")
    x20 = FX[G["frets"]]
    margin = (hw(x20) - SLOT_EDGE - 0.5) - (abs(string_y(0, x20)) + STR_D[0] / 2)
    add(margin >= 1.5, f"E teli {G['frets']}. perdede perde ucundan {margin:.1f} mm içeride (uç 0,5 mm yuvarlatılınca; en az 1,5)")
    cr = caul(1).region
    thin = cr.difference(cr.buffer(-0.6, join_style="mitre").buffer(0.6, join_style="mitre")).area   # square corners are not slivers
    add(thin < 1.0, f"takoz1'de 1,2 mm'den ince şerit yok ({thin:.1f} mm²)")
    x0, _, x1, _ = PRACTICE_CLIP
    inside = [n for n in DOT_FRETS if x0 + 3.5 <= dot_x(n) <= x1 - 3.5]
    cut = [n for n in DOT_FRETS if abs(dot_x(n) - x0) < 3.5 or abs(dot_x(n) - x1) < 3.5]
    add(len(inside) >= 2 and not cut, f"deneme sapında {len(inside)} nokta pimi, kenarda yarım delik yok")
    add(A.region.is_valid and B.region.is_valid, "A ve B katmanlarının çizimi geçerli")
    hidden = COVER.difference(OPENING).buffer(-0.3)
    marks = [text_region(s, x, y, h, a, an).union(Point(x, y).buffer(3.5) if s == "1" else Polygon())
             for s, x, y, h, a, an in parts["L1"].texts if s != "3"]
    add(all(hidden.contains(m) for m in marks), "1. kattaki \"1 ARKA\" yazısı ve \"1\" dairesi arka kapağın altında kalıyor")
    wall = BODY.exterior.distance(CAVITY)
    add(wall >= 9.9, f"elektronik boşluğu ile gövde kenarı arası en az {wall:.1f} mm")
    for i, (x, y) in enumerate(DOWELS):
        c = circle(x, y, DOWEL_HOLE / 2)
        hx, hy = handed(x, y)
        add(c.distance(CAVITY.union(OPENING).union(B_POCKETS)) >= 3,
            f"pim {i + 1} (önden x={hx:g}, y={hy:g}) boşluklara en az 3 mm uzak")
    back, fwd = bridge_at(-BRIDGE_BACK), bridge_at(BRIDGE_FWD)
    add(back.intersection(fwd).contains(circle(*DOWELS[0], DOWEL_HOLE / 2)),
        f"pim 1 köprünün −{BRIDGE_BACK:g}…+{BRIDGE_FWD:g} mm aralığının her yerinde köprünün altında")
    add(back.contains(WIRE_SLOT.buffer(0.3)) and fwd.contains(WIRE_SLOT.buffer(0.3)),
        f"kablo yarığı köprünün −{BRIDGE_BACK:g}…+{BRIDGE_FWD:g} mm aralığında örtülü")
    off = back.difference(BODY.buffer(-STOP_BODY)).area
    add(off <= 25, f"köprü −{BRIDGE_BACK:g} mm'deyken köşeleri kenar yuvarlatmasına {off:.0f} mm² biniyor (−8'e kadar 0)")
    add(not any(circle(x, y, 2).intersects(B_POCKETS) for x, y in BRIDGE_SCREWS), "köprü vidaları B'de dolu tahtaya giriyor")
    acr_wall = min(COVER.exterior.distance(Point(x, y)) for x, y in COVER_SCREWS) - (3.4 + KA) / 2
    wood_wall = min(OPENING.distance(Point(x, y)) for x, y in COVER_SCREWS) - 1.5
    add(acr_wall >= 2.5 and wood_wall >= 2.5,
        f"arka kapak vidaları: pleksi kenarına {acr_wall:.1f} mm, açıklığa {wood_wall:.1f} mm et kalıyor")
    add(all(not circle(x, y, 2).intersects(CAVITY.buffer(1)) for x, y in COVER_SCREWS), "arka kapak vidaları 2. katta dolu tahtaya giriyor")
    add(BODY.buffer(-(STOP_BODY + 1)).contains(COVER), "arka kapak yuvarlatma bölgesinin içinde, düz yüzde oturuyor")
    batt = box(68 + 1, -2 + 1, 68 + 27.5, -2 + 1 + 48.5)
    add(OPENING.contains(batt) and B_POCKETS.contains(batt), "9V pil arka açıklıktan giriyor ve B cebine oturuyor")
    depth = 3 * T + T
    add(depth >= 17.5 + 1.0, f"pil derinliği {depth:.1f} mm (pil 17,5 mm)")
    add(B_POCKETS.contains(circle(*KNOB, 12)), "düğme altında B cebi var: üst kalınlık sadece A, " + f"{T:.1f} mm")
    for i, pu in enumerate(G["pickups"]):
        cx = (pu["x0"] + pu["x1"]) / 2
        for y in (-pu["half"] + 4, pu["half"] - 4):
            d = min(Point(cx, y).distance(Point(*q)) for q in DOWELS) - DOWEL_HOLE / 2 - 1.25
            add(d >= 1.5, f"manyetik kapağı {i + 1} vidası pime {d:.1f} mm uzak")
    add(ROD <= T - 0.1, f"çubuk {ROD:g} mm, kontrplak {T:g} mm: çubuk A'dan en az 0,1 mm ince olmalı "
                        "(değilse 5 mm çubuk al ya da B'ye sığ kanal kazınır)")
    edge = min(0.866 * hw(x) - (ROD_Y + ROD / 2) for x in (ROD_X0 + 40, NUT - 6))
    add(edge >= 3, f"çubuklar biten sap profilinin içinde, kenara en az {edge:.1f} mm")
    add(strip(FB_END, ROD_X0 + 0.5, hw).buffer(0.01).contains(box(FB_END + 0.5, -1, ROD_X0, 1)) and ROD_X0 > FB_END,
        "çubuk kanalları klavyenin altında başlıyor, gövde üstünde görünmüyor")
    add(A_OUT.buffer(0.05).contains(strip(FB_END, FB_TAIL, hw)), "klavye A katmanının dışına taşmıyor (kafa boğazı dahil)")
    for name, pnl in PANELS.items():
        d = min(pnl.distance(c) for c in COVERS)
        add(d >= 9.9 and BODY.buffer(-STOP_BODY - 0.9).contains(pnl),
            f"resim alanı {name}: {pnl.area / 100:.1f} cm², kapaklara {d:.1f} mm, yuvarlatma çizgisinin içinde")
    x0, y0, x1, y1 = name_box()
    ok = NAME_ZONE.contains(box(x0, y0, x1, y1))
    if NAME:
        ok = ok and NAME_ZONE.contains(text_region(NAME, (x0 + x1) / 2, (y0 + y1) / 2, name_height(), angle=-90))
    add(ok, f"isim alanı kafanın içinde ({y1 - y0:.0f} mm uzunluk" + (f", harf boyu {name_height():.1f} mm)" if NAME else ")"))
    # tuners: the bushing bottoms out a fixed distance from the housing, so the head must be thicker than that gap
    if "bosluk" in TUNER:
        clamp = HEAD_T - TUNER["bosluk"]
        add(0.8 <= clamp <= 5.0, f"burgu burcu kafayı sıkıyor: kafa burgu yerinde {HEAD_T:.2f} mm, burç dibe oturunca pul kutudan "
            f"{TUNER['bosluk']:.2f} mm uzakta (pay {clamp:+.1f} mm; 0,8 ile 5 arası olmalı)")
        hex_top = TUNER["pul_kalinligi"] + TUNER["altigen_yuksekligi"]
        drop = T + FRET_H - hex_top
        ang = zero_fret_angles()
        add(drop >= 2.0, f"en alt sargı (burcun üstü, kafa yüzünden {hex_top:.1f} mm) sıfır perdenin tepesinden {drop:.1f} mm aşağıda: "
            f"tel sıfır perdeye oturur. Bastırma açısı E {ang[0]:.1f}°, A {ang[1]:.1f}°, D {ang[2]:.1f}°, G {ang[3]:.1f}° "
            "(tarak teli aşağı tutmaz; A ve D için tel bastırıcı, kart 31-4)")
        zone = TUNER["mil_boyu"] - HEAD_T - hex_top - TUNER["yarik_derinligi"]
        add(zone >= 1.5 * STR_D[0], f"milde sargıya {zone:.1f} mm yer: E teli {zone / STR_D[0]:.1f} tur (en az 1,5)")
        reach = TUNER["kutu"][1] - TUNER["kutu"][0] / 2          # housing from the post toward the zero fret (worm side)
        d = min(x for x, _ in POSTS) - reach - (PLATE_X0 + PLATE_RAMP)
        add(d >= 2, f"burgu kutuları kafa arkası plakasının tam kalın yerinde: rampanın bitişine en yakın kutu {d:.1f} mm")
        add(TUNER["vida_tasma"] <= HEAD_T - 2, f"kulak vidası {TUNER['vida_tasma']:g} mm giriyor, kafanın önünde {HEAD_T - TUNER['vida_tasma']:.1f} mm tahta kalır")
    # string vs neighbouring post
    for a, b in ((0, 1), (3, 2)):
        px, py = POSTS[a]
        sx, sy = POSTS[b]
        r_post = TUNER.get("mil_capi", 9.0) / 2
        sy_at = NUT_Y[b] + (px - NUT) / (sx - NUT) * (sy - math.copysign(r_post + STR_D[b] / 2, sy) - NUT_Y[b])
        wrap_edge = abs(py) - r_post - STR_D[a]
        gap = wrap_edge - (abs(sy_at) + STR_D[b] / 2)
        add(gap >= 1.0, f"{'EADG'[b]} teli {'EADG'[a]} burgusunun sargısını {gap:.1f} mm ile geçiyor")
    slot = FRET_SLOT_DRAWN + KP                      # finished slot width
    walls = {"nokta ile perde yuvası": min(min(abs(dot_x(n) - FX[n - 1]), abs(dot_x(n) - FX[n])) - DOWEL_HOLE / 2 - slot / 2
                                           for n in DOT_FRETS + [12]),
             "sıfır perde ile tarak yuvası": COMB_X - NUT - slot / 2 - KP / 2,
             "tarak yuvasının yanları": hw(COMB_X) - COMB_LEN / 2 - 0.1 - KP / 2,
             "yuva uçlarındaki kenar şeridi": SLOT_EDGE - KP / 2}
    worst = min(walls, key=walls.get)
    add(walls[worst] >= 2.0, "klavyede en ince tahta " + f"{walls[worst]:.1f} mm ({worst}); "
        + ", ".join(f"{k} {v:.1f}" for k, v in walls.items()))
    zs = 6 * T + FRET_H + 2 * ACTION
    drop = zs - (5 * T + 3 * TA)
    ang = math.degrees(math.atan2(drop, 14))
    add(ang >= 15, f"köprüde telin arkaya kırılma açısı ~{ang:.0f}° (piezo için ≥15°)")
    out_min = saddle_height() + 0.6 - 1.0 + PIEZO - 2 * TA     # the saddle stands on the piezo at the bottom of the slot
    add(out_min > 1.5 and 2 * TA - PIEZO >= 2.5,
        f"en kısa eşik köprüden {out_min:.1f} mm çıkıyor, yuvaya {2 * TA - PIEZO:.1f} mm giriyor")
    return out


def report(sheets, parts, results):
    est = [k for k in ("levha", "kontrplak", "pleksi", "lazer_kontrplak", "lazer_pleksi", "teller", "perde_teli", "cubuk", "kavela", "burgu")
           if not S[k].get("olculdu")]
    L = ["# Kesim dosyaları · rapor", "",
         f"Üretildi: `tools/cutfiles.py` · el: **{'solak' if LEFT else 'sağ elle'}** · isim: **{NAME or '(yok, şablon üretilmedi)'}**", ""]
    if est:
        L += ["## ⚠️ Tahmini değerler", "",
              "Bu bölümler henüz ölçülmedi (`olcumler.toml` içinde `olculdu = false`). "
              "Dosyalar bu tahminlerle üretildi; **ölçmeden son kesimi yapma.** Deneme dosyaları (`00-…`) tahminle de kesilebilir.", "",
              "- " + ", ".join(f"`{k}`" for k in est), ""]
    L += ["## Lazer ayarı", "",
          "| Renk | Ne | Sıra |", "|---|---|---|",
          "| 🔵 mavi `#0000FF` | kazıma çizgisi (yazı, durma çizgisi, tarama): **çizgi modu** (LightBurn *Line*, RDWorks *Cut*), **düşük güç, kesmeden** | 1 |",
          "| 🟣 mor `#FF00FF` | iç kesimler (delik, yuva, kanal) | 2 |",
          "| 🔴 kırmızı `#FF0000` | dış kesim (parçanın kenarı) | 3, en son |", "",
          "⚠️ **Mavi katmanı *Fill* ya da *Scan* (tarama/doldurma) moduna alma.** Kapalı mavi çizgilerin (durma çizgisi, resim alanı çerçeveleri, daireler) "
          "içi dolu yakılır; A'nın ön yüzü ve resim alanları gider. Kazıma tırnağa takılmayan, kahverengi bir çizgi olsun (~0,05–0,1 mm): "
          "bazı çizgiler sapın ve kafanın vernikli arka yüzünde kalıyor, sonunda zımparayla silinecek.", "",
          "Her dosyanın SVG ve DXF hali var, ikisi de aynı. LaserWork/RDWorks DXF'i **File → Import** ile alır (Open yalnız `.rld` açar), LightBurn ikisini de açar. "
          "Açılmazsa `cut/r12/` içindeki eski biçim (R12) DXF'i dene. "
          "Ölçek **mm, 1:1**. İçeri alınca bir parçanın ölçüsünü kumpasla kontrol et (örneğin deneme kartı 175 × 110 mm).", "",
          "⚠️ **LaserWork/RDWorks: Handle → Cut optimize → *Order of layer* işaretli olsun.** İşaretsizken lazer katman sırasına bakmadan "
          "5 cm'lik şeritlerle kesiyor; parçanın dış hattı delikleri kesilmeden kesilip parça düşüyor (25 Ekim deneme kesiminde oldu).", "",
          "**Başlangıç noktası:** dosyalarda köşe artısı yok, işin çerçevesi parçalar kadar. Kafayı plakanın köşesine (kenarlardan 1–2 cm içeri) getir, "
          "panelde **Origin**, sonra **Frame** ile çerçevenin plakanın üstünde kaldığını gör. "
          "**Deneme dosyasını (`00-deneme-kontrplak`) ayrı bir yedek plakada kes**, levha 2'nin plakasında değil. "
          "Plakayı tablaya düz bastır (kesim yolunun dışındaki köşelere ağırlık). **Kesim bitince plakayı oynatma:** önce parçaların düştüğüne bak, "
          "düşmeyen varsa aynı başlangıç noktasıyla kırmızı katmanı bir kez daha çalıştır.", "",
          f"Kullanılan kerf: kontrplak **{KP:.2f} mm**, pleksi **{KA:.2f} mm**. Parçalar bu kadar büyük çizildi, delikler bu kadar küçük.", ""]
    L += ["## Dosyalar ve kesim sırası", ""]
    for sh in sheets:
        L.append(f"### `{sh.name}` · {sh.title}")
        L.append("")
        L.append(f"![{sh.name}]({sh.name}.png)")
        L.append("")
        L.append("| Parça | Adet | Ne için | Yüz |")
        L.append("|---|---|---|---|")
        counts, order = {}, []
        for part, x, y, rot in sh.items:
            if part.name not in counts:
                order.append(part)
            counts[part.name] = counts.get(part.name, 0) + 1
        for part in order:
            face = "—"
            if part.etch or part.texts:
                if part.material == "ply":
                    face = "kazıma yüzü yukarı = gitarın ARKASI" if part.face == "back" else "kazıma yüzü yukarı = ön"
                elif part.face == "back":
                    face = "yazı alt yüzde kalır"
            L.append(f"| {part.name} | {counts[part.name]} | {part.note} | {face} |")
        L.append("")
    zs = 6 * T + FRET_H + 2 * ACTION
    L += ["## Sayılar", "",
          f"- Kontrplak {T:.2f} mm → gövde {5 * T:.1f} mm, sap derinliği {3 * T:.1f} mm (klavye dahil, perdesiz), kafa {2 * T:.1f} mm, burgu yerinde kafa arkası plakasıyla {HEAD_T:.1f} mm.",
          f"- Sap çubukları: **2 × {ROD_X1 - ROD_X0 - 1:.0f} mm** kes (kanal {ROD_X1 - ROD_X0:.0f} mm), çap {ROD} mm, merkezleri sap ekseninden ±{ROD_Y:g} mm.",
          f"- Kavela: gövde pimi 3 × {5 * T - 1:.0f} mm (kumpasla işaretle); klavye noktası {len(DOT_FRETS)} × {2 * T:.0f} mm (A'ya da girer) + 2 × {T:.0f} mm (12. perde, sadece klavye) + 6 × {T:.0f} mm geçici (perde basarken nokta deliklerine, kart 25-4). Nokta parçalarını kavela şablonu verir.",
          "- Tarak telleri yana dizer; yuvalarının üstü açık, teli aşağı tutmaz. Teli sıfır perdeye burgudaki en alt sargı bastırır "
          "(sargılar aşağı doğru, burcun üstüne kadar). Bastırma açısı: "
          + ", ".join(f"{'EADG'[k]} {a:.1f}°" for k, a in enumerate(zero_fret_angles()))
          + ". A ve D için tel bastırıcı (string tree): sıfır perdeden ~20 mm geride, orta çizgide.",
          f"- Köprü ayar aralığı: kuyruğa doğru {BRIDGE_BACK:g} mm, sapa doğru {BRIDGE_FWD:g} mm (şablondaki çentikler).",
          f"- Burgu deliği: {tuner_hole_d():.1f} mm" + (" (öncü delik, burgu ölçülünce büyür)" if tuner_hole_d() == 3.0 else "") + ".",
          f"- Eşik yüksekliği (aksiyon {ACTION:.2f} mm için): {saddle_height() + 0.6:.2f} mm. Set: ±0,5 ve ±1,0 mm, yani 12. perdede ±0,25 ve ±0,5 mm.",
          f"- Tel altı yüksekliği eşikte {zs:.1f} mm (gövde üstünden {zs - 5 * T:.1f} mm).",
          f"- Köprü plakaları vidalarla tutulur, yapıştırılmaz. Eğim seti −4…+4 mm (E ucu G ucuna göre geride).",
          f"- Tellerin ucundaki pul kullanılmaz. Siyah tutucu ({KNOT:g} × {KNOT_LEN:g} mm) köprünün arka yüzüne yaslanır; "
          f"tel T plakasının arkadaki {ROOF:g} mm'lik şeridinin altından geçip yarıktan eşiğe çıkar.",
          f"- Klavye {FB_TAIL - FB_END:.0f} mm, sıfır perde ile tarak yuvası arası {COMB_X - NUT:.1f} mm.", ""]
    L += ["### Perde boyları (yuva boyu = perde teli boyu)", "", "| Perde | Sıfırdan uzaklık (mm) | Tel boyu (mm) |", "|---|---|---|"]
    for n in range(G["frets"] + 1):
        L.append(f"| {n} | {NUT - FX[n]:.2f} | {2 * (hw(FX[n]) - SLOT_EDGE):.1f} |")
    L += ["", "## Kontroller", ""]
    for status, text in results:
        L.append(f"- {'✅' if status == 'TAMAM' else '❌'} {text}")
    L.append("")
    (OUT / "RAPOR.md").write_text("\n".join(L))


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
