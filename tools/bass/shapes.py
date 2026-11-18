"""The traced outline turned into the mini bass: base geometry, small shape helpers and the shapes
several parts share (body, head, cavity, covers, bridge footprint, holes, name strip).

Coordinates are millimetres in the front view, right-handed: x from the tail toward the headstock,
y down the page (bass side negative). A left-handed build is mirrored later, when parts are placed.
"""
import math

from shapely import affinity
from shapely.geometry import LineString, MultiLineString, Point, Polygon, box
from shapely.ops import unary_union

from .settings import ACTION, BUSHING, BUSHING_DRAWN, DOWEL_HOLE, FRET_H, G, KP, NAME, PANEL_SRC, ROD_SLOT, T, TA
from .text import text_shapes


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
STRING_Z = 6 * T + FRET_H + 2 * ACTION  # string underside at the saddle, from the back: 5 body plies, fretboard, fret, 2 × action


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


def screw_holes(pts, d):
    return unary_union([circle(x, y, d / 2) for x, y in pts])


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
