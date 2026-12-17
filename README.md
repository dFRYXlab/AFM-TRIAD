# AFM TRIAD — Integrated Workbench for Thermal Drift Simulation, Image Quality Assessment, and Force-Curve Reconstruction

**Microscopy Hackathon 3 · dFRYX LAB · Version 1.0.0 (18 December 2026)**

This repository contains three independent scientific projects for Microscopy Hackathon 3 Challenges **2.10**, **1.12** and **1.14**, plus **AFM TRIAD**, a local offline scientific workbench that reuses their validated engines in one application. The platform is not a fourth research project and has no platform-level scientific poster.

> **Status:** independently implemented, tested, and scientifically evaluated within the stated scopes. **Official submission and final video recording have not been performed** — they are owner-only actions. Raw NHF datasets are not redistributed here; see Dataset access below.

## Projects

| Challenge | Presentation title | Key evidence | Folder |
|---|---|---|---|
| 2.10 Thermal drift | **Modeling Time-Dependent Thermal Drift and Raster-Scan Distortion in Atomic Force Microscopy** | Four-node RC digital twin, 4 virtual sensors, timed 256×256 raster distortion, held-out programme and sweeps; 27 tests; 9 figures × PNG/TIFF/PDF/SVG; A0 poster | [`challenges/challenge-2.10`](challenges/challenge-2.10) |
| 1.12 Data quality | **Distinguishing Genuine Surface Features from Noise and Artifacts in Atomic Force Microscopy** | Interpretable score Q (0–100) from 40 real silicon NHF scans and 1,480 controlled corruptions; 48 tests; 8 figures; A0 poster | [`challenges/challenge-1.12`](challenges/challenge-1.12) |
| 1.14 Force-curve reconstruction | **Evaluating Measurement Preservation in Undersampled AFM Force-Curve Reconstruction** | All 9 official WaveMode NMA files; 73,728 held-out curves per condition; linear/PCHIP/cubic vs ridge-PCA; uniform vs training-derived importance sampling; 45 tests; 6 figures; A0 poster | [`challenges/challenge-1.14`](challenges/challenge-1.14) |
| Integrated platform | **AFM TRIAD — An Integrated Workbench for Thermal Drift Simulation, Image Quality Assessment, and Force-Curve Reconstruction** | SIMULATE · ASSESS · RECONSTRUCT modules; offline local workbench; portable Windows x64 ZIP; acceptance suite 43/43 PASS; Environment A/B comparative execution report | [`workbench/afm-triad`](workbench/afm-triad) |

## Headline results
- **2.10 (synthetic, assumed illustrative parameters):** nominal peak drift |dx| = 0.214 µm, |dy| = 0.164 µm, |dz| = 166.99 nm; vertical drift still grows **+56.81 nm** during the flat 300 s hold; held-out programme peak |dx| = 0.2695 µm; numerical validation passes (DOP853 vs matrix-exponential max |ΔT| 1.84e-9 °C; zero excitation 0.0; injection recovery within tolerance; 27 tests).
- **1.12 (real silicon AFM, no verified quality labels):** cohort median Q = **75.53** (range 64.09–79.25). All six corruption families reduce Q at maximum severity for 40/40 scans; heavy blur (σ = 8 px) lowers median Detail 74.9→15.4 and Q to 46.6. Documented failures: mild blur σ≤1.5 px raises Q; mild shared stripes are not penalised; flat clean scans score lower. Not a verified tip-degradation detector.
- **1.14 (offline subsampling):** at 5% retained samples PCA RMSE 0.369 nN (uniform) or 0.247 nN (training-derived importance) vs 0.912 nN PCHIP and 0.950 nN cubic; at 10% uniform PCA 0.182 vs cubic 0.188 nN, but cubic better for peak/adhesion measurements; at ≥25% uniform cubic spline wins. Estimated raw int16 payload reduction ~90–95%; not an instrument speed-up claim.
- **Workbench:** portable ZIP 90.2 MB; extracted acceptance **43/43 PASS**; Environment A (Python launcher) and Environment B (frozen portable extracted to path with spaces, restricted PATH) produced identical numerical outputs for all modules.

## Quick start
### Use the portable workbench (Windows x64)
Download `AFM-TRIAD-Windows-x64-Portable.zip` from the GitHub Release. Extract to any writable folder (paths with spaces supported) and double-click `AFM-TRIAD.exe`. No Python/Node.js installation, API key, or internet connection is needed. Close cleanly via **About & limitations → Quit AFM TRIAD**. Bundled demo inputs are **synthetic** and labelled non-experimental; load your own authorized Nanosurf `.nhf` files in ASSESS / RECONSTRUCT.

### Run from source (Python 3.11)
```powershell
# workspace layout expected: shared-tools/afm_nhf_io next to challenges/ and workbench/
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install -e .\shared-tools\afm_nhf_io
# Challenge entry points (each folder has its own pinned requirements.txt and README):
cd challenges\challenge-2.10; ..\..\.venv\Scripts\python.exe run.py --all
cd ..\challenge-1.12; ..\..\.venv\Scripts\python.exe run.py --all
cd ..\challenge-1.14; ..\..\.venv\Scripts\python.exe run.py --all
cd ..\..\workbench\afm-triad; ..\..\.venv\Scripts\python.exe launcher.py   # local UI on 127.0.0.1
```
Each challenge README gives exact commands, dataset placement, reproduction steps, tests, and limitations.

## Dataset access and attribution
Official challenge data are linked from the organizers' repository `KalininGroup/2026_ML_for_Microscopy` (MIT-licensed repository). Datasets used in this work:
- Challenge 1.12 "Roughness silicon": Google Drive folder `1ALy8IA1uBxepjo69RjkSTxgJgrN24MXO` — 40 NHF files, 902,502,480 bytes (0.903 GB).
- Challenge 1.14 "Polymer WMNMA": Google Drive folder `1unetbnQ4xjkuG20zNpOVhn8xD7q-akBs` — 9 NHF files, 4,947,850,798 bytes (4.948 GB).
- Challenge 2.10 uses synthetic inputs generated by the project (no external dataset).

**Raw NHF files are not included in this repository or the portable release** (dataset redistribution permission is not established; no raw-data rights are claimed). Download them from the official challenge folders above. Third-party readers: NSFopen 2.5.1 and Nanosurf Python 2.0.7 were used locally for verification; please check their licences for your use.

## Repository map
- `challenges/challenge-2.10`, `challenges/challenge-1.12`, `challenges/challenge-1.14` — standalone source, configs, tests, docs, results tables, figures (600 dpi PNG/PDF; high-resolution TIFFs available in local deliverables), notebooks, submission drafts. Large TIFFs are excluded from Git to keep the repository practical.
- `workbench/afm-triad` — local offline workbench source, configs, synthetic demo inputs, tests, packaging notices.
- `posters/` — three ISO A0 academic research posters (PDF + preview PNG + editable Python source/assets + provenance + preflight).
- `presentation/` — `TRIAD-Presentation.pptx` (editable, native animations), `TRIAD-Presentation.pdf`, voiceover script, provisional SRT/VTT subtitles, timeline, animation cues, `TRIAD-Presentation-NoSubtitles.mp4`.
- `reports/` — Workbench execution report (MD/PDF), environment comparison CSV, module validation summary CSV, scientific consistency report, portable acceptance report, model/failover log.
- `submission/` — submission form drafts and final checklist (owner fills official forms).

## Limitations (summary)
- **2.10:** synthetic digital twin with illustrative, uncalibrated parameters; no experimental AFM validation; trace-only preview/full raster without feedback-loop or scanner-dynamics simulation.
- **1.12:** no verified real quality labels; score is cohort-relative, not an absolute grade or verified tip-degradation detector; shared artifacts and mild blur are disclosed failure modes.
- **1.14:** offline subsampling only; no instrument acquisition speed-up tested; calibrated WaveMode interaction force is not independent quasi-static spectroscopy; interactive workbench uploaded-NHF mode uses a small training subset and is a demonstration, not the full grouped study.
- **Workbench:** no genuine clean Windows VM/Sandbox test was possible; restricted-PATH isolated-process testing is not equivalent. Native PPTX animations were parsed by Microsoft PowerPoint (effects present on every slide) and PDF exported by PowerPoint; full live slideshow playback was not visually audited. No voiceover audio was recorded; subtitle timings are provisional. Demo montage is built from actual captured UI screenshots, not continuous screen capture.
- **Rights:** raw dataset redistribution permission unestablished; derived figures/tables are provided for hackathon research and user review under the official challenge terms. Confirm permissions before public redistribution.

## Licence
Original code, documentation and derived figures in this repository are released under the MIT Licence (see `LICENSE`) to the extent permitted by the underlying dataset terms. Third-party libraries and datasets retain their own licences/terms.

## Citation
AFM TRIAD / dFRYX LAB, *Microscopy Hackathon 3 — Challenges 2.10, 1.12, 1.14 and AFM TRIAD Workbench* (Version 1.0.0, 18 December 2026). Official challenge descriptions: KalininGroup, *2026_ML_for_Microscopy* (MIT repository); Challenges 1.12/1.14 proposed by Héctor Corte-León and Hans Gunstheimer (Nanosurf); Challenge 2.10 proposed by Denis Alikin (University of Aveiro). Methods: Fritsch & Carlson (1980) PCHIP; Jolliffe (2002) PCA; Golub & Van Loan (2013) matrix computations.
