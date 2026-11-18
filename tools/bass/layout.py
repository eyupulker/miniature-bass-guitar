"""Which part goes on which sheet, and where."""
from .acrylic import back_cover, bridge_base, bridge_plate, comb, pickup_cover, saddle, SLANTS
from .masks import fret_gap_masks, masks
from .part import Sheet
from .practice import (
    mini_body, mini_masks, practice_neck, test_card_acrylic, test_card_ply, test_saddle_strip,
    tuner_stack_strip)
from .settings import BUSHING, PH, PW, TA
from .wood import (
    body_layer, bridge_jig, caul, dowel_jig, fret_press, fretboard, head_plate, jack_jig, knob_cap,
    knob_guide, layer_a, layer_b, mortise_filler, neck_gauge, rockers, roundover_gauge, sanding_blocks)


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

    acr = Sheet("20-pleksi", f"Pleksi {TA:g} mm siyah döküm (50 × 35 cm)".replace(".", ",", 1), "acr", 500, 350)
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
