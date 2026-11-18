"""Plywood parts: the two neck-through layers, body layers, head plate, fretboard, cauls, jigs and gauges."""
import math

from shapely import affinity
from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union

from .part import Part
from .settings import DOWEL_HOLE, FRET_SLOT_DRAWN, FRET_W, G, T, TA
from .shapes import (
    A_OUT, B_OUT, B_POCKETS, BODY, BRIDGE_BACK, BRIDGE_HALF, CAVITY, circle, COMB_LEN, COMB_X, COVERS,
    DOT_FRETS, dot_holes, dot_x, dowel_holes, FB_END, FB_TAIL, free_spot, FX, hatch, HEAD, HEAD_ONLY, HEEL_X,
    hw, hw_b, KNOB, name_box, NECK_ZONE, NUT, OPENING, PANELS, PLATE_HOLE, PLATE_RAMP, PLATE_X0, polys, POSTS,
    ring_lines, rod_slots, rrect, SADDLE, SLOT_EDGE, STOP_BODY, STOP_HEAD, strip, tuner_hole_d, tuner_holes,
    WIRE_SLOT, zone_mark)
from .text import text_region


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
