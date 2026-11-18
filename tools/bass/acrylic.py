"""Plexi parts: the stacked bridge (base, K and T plates in five slants), saddles, comb and covers."""
from shapely import affinity
from shapely.geometry import LineString, Polygon, box
from shapely.ops import unary_union

from .part import Part
from .settings import ACTION, FRET_H, G, KA, PIEZO, SADDLE_SLOT, SCREW_HOLE, STR_D, STRING_GAP, T, TA
from .shapes import (
    BR_Y, BRIDGE_HALF, BRIDGE_REAR, BRIDGE_SCREWS, BRIDGE_X0, BRIDGE_X1, circle, COMB_LEN, COVER,
    COVER_SCREWS, COVERS, NUT_Y, OPENING, polys, rrect, SADDLE_HALF, screw_holes, string_y)


def bridge_outline():
    return rrect(BRIDGE_REAR, -BRIDGE_HALF, BRIDGE_X1, BRIDGE_HALF, 4)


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
