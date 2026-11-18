"""Fit checks run on every build; their results end up in cut/RAPOR.md."""
import math

from shapely.geometry import LineString, Point, Polygon, box

from .acrylic import bridge_outline, saddle_height, saddle_slot, SLANTS, string_channels
from .practice import PRACTICE_CLIP
from .settings import (
    ACTION, DOWEL_HOLE, FRET_H, FRET_SLOT_DRAWN, G, KA, KNOT, KNOT_LEN, KP, LEFT, NAME, PIEZO, ROD, STR_D, T,
    TA, TUNER)
from .shapes import (
    A_OUT, B_POCKETS, BODY, BR_Y, BRIDGE_BACK, BRIDGE_FWD, BRIDGE_HALF, BRIDGE_REAR, BRIDGE_SCREWS, BRIDGE_X1,
    CAVITY, circle, COMB_LEN, COMB_X, COVER, COVER_SCREWS, COVERS, DOT_FRETS, dot_x, DOWELS, FB_END, FB_TAIL,
    FX, HEAD_T, hw, JACK_IN, KNOB, name_box, name_height, NAME_ZONE, NUT, NUT_Y, OPENING, PANELS, PLATE_RAMP,
    PLATE_X0, polys, POSTS, ROD_X0, ROD_Y, rrect, SCALE, SLOT_EDGE, STOP_BODY, string_y, strip, WIRE_SLOT)
from .text import text_region
from .wood import caul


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
