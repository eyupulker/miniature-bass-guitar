"""Test cards for kerf and fits, the 10 cm practice neck and the mini body for paint and roundover trials."""
from shapely import affinity
from shapely.geometry import LineString, box
from shapely.ops import unary_union

from .part import Part
from .settings import BUSHING, DOWEL, DOWEL_HOLE, ROD, ROD_SLOT, STR_D, TA
from .shapes import A_OUT, circle, dot_holes, hatch, ROD_Y, rrect, STOP_BODY, zone_mark
from .text import text_region
from .wood import fretboard, layer_b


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
