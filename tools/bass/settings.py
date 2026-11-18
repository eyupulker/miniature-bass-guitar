"""Paths, measurements from olcumler.toml and the finished sizes they give.

Every value that comes off a caliper or a laser test card lives in olcumler.toml; this module reads it once
and stops with a readable message when a value cannot be right (check_inputs).
"""
import json
import pathlib
import tomllib

ROOT = pathlib.Path(__file__).resolve().parents[2]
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
