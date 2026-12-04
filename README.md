# Candy Apple Mini Bass

[![Live 3D Build Viewer](https://img.shields.io/badge/Live_3D_Viewer-ulker.tech%2Fdemos%2Fmini--bass-b3121f?style=flat-square)](https://ulker.tech/demos/mini-bass/)
[![Geometric Checks](https://img.shields.io/badge/Automated_Checks-47%2F48_passing-2e7d32?style=flat-square)](cut/RAPOR.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-444?style=flat-square)](LICENSE)

*Türkçe dokümantasyon için: [docs/README.tr.md](docs/README.tr.md)*

![Candy Apple Mini Bass — headless Blender Cycles render](docs/renders/hero.png)

A playable, left-handed (and reversible) 20-inch scale mini bass guitar engineered from a product photograph of an **Ibanez SR300EB** all the way to kerf-compensated CO₂ laser cut sheets, automated mechanical verification, computer-vision fret metrology, headless Blender Cycles renders, and an interactive Three.js build viewer.

**Interactive 3D viewer:** **[https://ulker.tech/demos/mini-bass/](https://ulker.tech/demos/mini-bass/)**

---

## Specifications

| Parameter | Value |
|---|---|
| Reference silhouette | Ibanez SR300EB-CA traced from product photo (`RMS 3.4 px` across 24 frets) |
| Scale length | **508 mm (20")**, 20 frets + zero fret (`21` laser-cut fret slots) |
| Overall length | **~709 mm** (`0.70×` body about bridge saddle, `0.85×` headstock about nut) |
| Body & neck | 5-layer laminated birch ply (`5.82 mm` measured, `29.1 mm` body); continuous neck-through layers `A` & `B` |
| Neck reinforcement | **2 × M5 threaded steel rods (345 mm)** epoxied into layer `A` (`17.5 mm` total neck depth incl. fretboard) |
| Headstock | 2 continuous layers + 3rd rear plate (`17.46 mm` at tuners for DerJung DJ242B bushing clamping) |
| Bridge & nut comb | Bolt-on 3-layer cast black acrylic (`2.95 mm` measured), 5 cant pairs (`−4…+4 mm`), 5 saddle heights (`±0.5 / ±1.0 mm`) |
| Strings | Kala Road Toad Pahoehoe polyurethane U-Bass (`5.03 / 4.73 / 4.02 / 3.16 mm` measured) |
| Electronics (queued) | Under-saddle piezo strip (`58 mm` measured) + custom TL072 preamp inside rear-access cavity |

---

## Engineering Pipeline

### 1. Photo-Trace & Parametric Scaling (`tools/trace_sr.py`, `tools/gen_mini.py`)

![Ibanez SR300EB photo-trace overlay](geometry/reference/trace_overlay.png)

- Fits all 24 visible frets of the full-size 864 mm SR300EB front photo by least squares (`k = 2.1396 px/mm`, **RMS 3.4 px**) to establish metric coordinates anchored at the bridge saddle.
- Extracts body, headstock, and hardware geometry via morphological contours (`geometry/sr300eb_trace.json`) and generates the 508 mm mini bass outline (`geometry/mini_geometry.json`) with blended headstock throat widening to accommodate 5 mm polyurethane bass strings and exact distance-transform inward edge offsets for hand-shaping stop lines.

### 2. Single-Source-of-Truth Parametric CAD (`olcumler.toml` → `tools/cutfiles.py`)

![Left-handed CAD assembly preview](cut/onizleme-montaj.png)

- Every physical caliper measurement lives in [`olcumler.toml`](olcumler.toml) (measured birch sheets `5.82 mm`, acrylic `2.95 mm`, calibration-card kerf `0.13 mm` wood / `0.245 mm` acrylic, string diameters, tuner geometry, fret wire tang/crown dimensions).
- `tools/cutfiles.py` (`tools/bass/` package) compiles all parts, jigs, clamping cauls, neck-profile gauges (`N3`/`N7`/`N12`), roundover gauges (`R3`/`R6`), fret-leveling beams, paint masks, and calibration cards into kerf-compensated **SVG**, **DXF**, and **R12 DXF** (`cut/r12/`, for LaserWork V6 compatibility) with deterministic DXF metadata so diffs only appear when geometry changes.
- Laser-etched blue markings turn manual luthier steps into "colour-by-numbers" guides: edge roundover stop lines, hatched removal zones on the neck back and heel, and hidden alignment dowel pins under the bridge and pickup covers.

### 3. 48 Automated Geometric & Mechanical Checks (`47/48` passing)

Every cut-file regeneration runs **48 deterministic assertions** (`tools/bass/checks.py` → [`cut/RAPOR.md`](cut/RAPOR.md)), verifying:
- Minimum cavity wall thickness (`11.9 mm`), dowel-to-cavity and screw-to-dowel clearances, 9V battery pocket depth (`23.3 mm` vs `17.5 mm` battery), and Ø24 potentiometer clearance through the rear cover opening.
- Dual M5 neck rods staying ≥ `5.6 mm` inside the carved neck profile and hidden beneath the fretboard.
- Tuner bushing clamping margin (`+3.1 mm` via the 3rd rear headstock ply, after caliper measurements revealed the bushing bottoms out at `14.40 mm` vs a `11.64 mm` two-ply headstock).
- String break angles over the zero fret and bridge saddle (`~17°`, above the `15°` piezo threshold), string-to-post clearances, and minimum fretboard web thickness (`2.4 mm`).
- **The 1 remaining open check (`❌`):** E-string wrap height on the tuner post (`5.7 mm` ≈ `1.1` turns vs `1.5`-turn target), flagged explicitly for a lock-wrap bench test before gluing the rear headstock plate.

### 4. Phone-Photo CV Homography Fret Metrology (`tools/perde_analiz.py`)

- Takes a top-down smartphone photo of the dark-stained fretted board, segments the 21 bright metal fret crowns and board edges (robust iteratively reweighted line fits), and solves a normalized DLT/SVD **projective homography** using the 42 fret-line × board-edge intersections from the CAD model (`tools/bass/shapes.py`).
- Maps the measured left/right fret ends back into CAD millimetres to quantify per-fret overhang asymmetry (`0.3–1.2 mm` after hand-nipping), outputting a JSON table and annotated verification overlay (`*-ov.png`) to guide flush fret-end filing.

### 5. Headless Blender Cycles Renders & Interactive 3D Web Viewer

- **`tools/render_bass.py`** builds the full 3D model directly from `geometry/mini_geometry.json` inside headless Blender (`blender -b --factory-startup`) with procedural lengthwise birch grain, metallic-flake candy-apple clearcoat BSDF shaders, studio lighting, and a 72-frame turntable (`docs/renders/turntable.mp4`).
- **`tools/build_page.py`** injects the live parametric geometry into interactive Three.js web pages (`docs/seker-elma-mini-bas.html`, `docs/candy-apple-mini-bass.html`), also hosted standalone at **[https://ulker.tech/demos/mini-bass/](https://ulker.tech/demos/mini-bass/)**.

---

## Physical Build Status

- **Completed:** CO₂ laser cutting of birch plywood sheets 1 & 2, calibration test cards, and cast black acrylic parts (bridge stack, 5 cant pairs, 5 saddles, comb, covers); 5-layer laminated body & neck-through glue-up with dual epoxied M5 steel rods; fretboard staining; **21 frets cut, hand-straightened, and pressed**; fretboard glued to the neck.
- **Next:** Fret-end flush filing & CA stabilization (step card `26-U`) + follow-up 3-photo CV measurement, fret leveling & crowning (`27-P`), rear headstock plate after E-string lock-wrap check (`27-K`), hand-shaping neck/heel/body edges, paint/finish, bridge intonation, and under-saddle piezo + custom TL072 preamp (`S-1`–`S-3`).

---

## Reproducing the Files

```bash
make kur      # create .venv and install pinned Python dependencies (Python 3.12 + DejaVu Sans Bold)
make hepsi    # regenerate cut files + web pages + printable build guide
make kesim    # regenerate cut/ only (after editing olcumler.toml)
```

---

## Repository Structure & Documentation

The detailed workshop logs, design-change history, and printable step cards are written in Turkish and preserved intact:

| Path | Description |
|---|---|
| [`olcumler.toml`](olcumler.toml) | Single-source-of-truth measurements & calibration results |
| [`geometry/`](geometry/) | Traced Ibanez SR300EB contour (`sr300eb_trace.json`) and scaled mini bass geometry (`mini_geometry.json`) |
| [`tools/cutfiles.py`](tools/cutfiles.py), [`tools/bass/`](tools/bass/) | Parametric CAD generator, SVG/DXF/PNG exporters, 48 automated checks, report builder |
| [`tools/perde_analiz.py`](tools/perde_analiz.py) | Top-down phone-photo CV homography fret-overhang metrology |
| [`tools/trace_sr.py`](tools/trace_sr.py), [`tools/gen_mini.py`](tools/gen_mini.py) | Reference photo scale-fit & contour extraction pipeline |
| [`tools/render_bass.py`](tools/render_bass.py) | Headless Blender Cycles render script (`docs/renders/`) |
| [`tools/build_page.py`](tools/build_page.py), [`tools/build_guide.py`](tools/build_guide.py) | Static HTML project page & printable step-card builders |
| [`cut/RAPOR.md`](cut/RAPOR.md) | Generated cut report: laser layers, sheet tables, fret lengths, and 48 automated checks (TR) |
| [`docs/README.tr.md`](docs/README.tr.md) | Turkish README |
| [`docs/yapim-kilavuzu.md`](docs/yapim-kilavuzu.md) | Step-by-step build cards (`Tools · Do · Done when · Too far if`, TR) |
| [`docs/GUNLUK.md`](docs/GUNLUK.md) | Chronological build log (15 Oct – 18 Nov 2026, TR) |
| [`docs/TASARIM-DEGISIKLIKLERI.md`](docs/TASARIM-DEGISIKLIKLERI.md) | Design-change log with commit references and rationale (TR) |
| [`docs/DERSLER.md`](docs/DERSLER.md) | Post-mortem lessons learned across materials, laser, assembly, and fretting (TR) |
| [`docs/alisveris-listesi.md`](docs/alisveris-listesi.md) | Bill of materials, sourcing notes, and part checklists (TR) |
| [`docs/seker-elma-mini-bas.html`](docs/seker-elma-mini-bas.html) | Turkish interactive Three.js 13-step build viewer & status page |
| [`docs/candy-apple-mini-bass.html`](docs/candy-apple-mini-bass.html) | Initial English design snapshot (15 Oct 2026) with 3D build sequence & renders |

---

## License

MIT License — see [LICENSE](LICENSE).
