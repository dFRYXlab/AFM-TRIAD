# AFM TRIAD

**Three independent AFM research studies and one local offline workbench for Microscopy Hackathon 3.** dFRYX LAB · MTC workstream · Version 1.0.0 · 18 December 2026.

![AFM TRIAD representative results from all three challenges](presentation/figures/overview_triad.png)

*Representative verified outputs: synthetic thermal-drift distortion (2.10), a real AFM scan under controlled noise (1.12), and a held-out force curve reconstructed from 5% of samples (1.14). Each module is an independent study; the workbench integrates their validated engines.*

<!-- project-cards -->
## Open a project

| [Challenge 2.10 — SIMULATE](challenges/challenge-2.10/README.md) | [Challenge 1.12 — ASSESS](challenges/challenge-1.12/README.md) | [Challenge 1.14 — RECONSTRUCT](challenges/challenge-1.14/README.md) |
|:---:|:---:|:---:|
| [![2.10](presentation/figures/showcase_2_10_thermal_drift.png)](challenges/challenge-2.10/README.md) | [![1.12](presentation/figures/showcase_1_12_image_quality.png)](challenges/challenge-1.12/README.md) | [![1.14](presentation/figures/showcase_1_14_force_recovery.png)](challenges/challenge-1.14/README.md) |
| *Thermal drift digital twin (synthetic)* | *Genuine features vs noise & artifacts (40 real scans)* | *Force-curve reconstruction (9 real NHF files)* |
| **[Project page](challenges/challenge-2.10/README.md)**<br>[▶ Video](videos/challenge-2.10/AFM-TRIAD-Challenge-2.10.mp4) · [Poster](poster/TRIAD-Challenge-2.10-A0.pdf) · [Summary](docs/project-summaries/AFM-TRIAD-Challenge-2.10-Project-Summary.pdf) | **[Project page](challenges/challenge-1.12/README.md)**<br>[▶ Video](videos/challenge-1.12/AFM-TRIAD-Challenge-1.12.mp4) · [Poster](poster/TRIAD-Challenge-1.12-A0.pdf) · [Summary](docs/project-summaries/AFM-TRIAD-Challenge-1.12-Project-Summary.pdf) | **[Project page](challenges/challenge-1.14/README.md)**<br>[▶ Video](videos/challenge-1.14/AFM-TRIAD-Challenge-1.14.mp4) · [Poster](poster/TRIAD-Challenge-1.14-A0.pdf) · [Summary](docs/project-summaries/AFM-TRIAD-Challenge-1.14-Project-Summary.pdf) |

All projects and materials: [challenges/README.md](challenges/README.md) · [publication/DELIVERABLES-INDEX.md](publication/DELIVERABLES-INDEX.md)

## Submission packages — videos, posters, summaries

Three independently usable submission packages. Full index: [publication/DELIVERABLES-INDEX.md](publication/DELIVERABLES-INDEX.md).

| | Challenge 2.10 — SIMULATE (synthetic) | Challenge 1.12 — ASSESS (real scans) | Challenge 1.14 — RECONSTRUCT (real force curves) |
|---|---|---|---|
| ▶ Narrated video | [MP4](videos/challenge-2.10/AFM-TRIAD-Challenge-2.10.mp4) · [subtitles](videos/challenge-2.10/subtitles.srt) | [MP4](videos/challenge-1.12/AFM-TRIAD-Challenge-1.12.mp4) · [subtitles](videos/challenge-1.12/subtitles.srt) | [MP4](videos/challenge-1.14/AFM-TRIAD-Challenge-1.14.mp4) · [subtitles](videos/challenge-1.14/subtitles.srt) |
| A0 poster | [PDF](poster/TRIAD-Challenge-2.10-A0.pdf) · [PNG](poster/TRIAD-Challenge-2.10-A0.png) | [PDF](poster/TRIAD-Challenge-1.12-A0.pdf) · [PNG](poster/TRIAD-Challenge-1.12-A0.png) | [PDF](poster/TRIAD-Challenge-1.14-A0.pdf) · [PNG](poster/TRIAD-Challenge-1.14-A0.png) |
| 2-page summary | [PDF](docs/project-summaries/AFM-TRIAD-Challenge-2.10-Project-Summary.pdf) | [PDF](docs/project-summaries/AFM-TRIAD-Challenge-1.12-Project-Summary.pdf) | [PDF](docs/project-summaries/AFM-TRIAD-Challenge-1.14-Project-Summary.pdf) |
| Expected Output | [assessment](challenges/challenge-2.10/docs/EXPECTED-OUTPUT-ASSESSMENT.md) | [assessment](challenges/challenge-1.12/docs/EXPECTED-OUTPUT-ASSESSMENT.md) | [assessment](challenges/challenge-1.14/docs/EXPECTED-OUTPUT-ASSESSMENT.md) |
| Scientific contribution | [doc](challenges/challenge-2.10/docs/SCIENTIFIC-CONTRIBUTION.md) | [doc](challenges/challenge-1.12/docs/SCIENTIFIC-CONTRIBUTION.md) | [doc](challenges/challenge-1.14/docs/SCIENTIFIC-CONTRIBUTION.md) |

Integrated A0 poster: [PDF](poster/TRIAD-Integrated-A0.pdf) · [PNG](poster/TRIAD-Integrated-A0.png). Video narration is synthetic text-to-speech (Windows SAPI), not a recording of the owner.

## What AFM TRIAD is

AFM TRIAD contains three standalone scientific projects and an optional offline desktop workbench that runs them on one machine without Python, Node.js, an API key, or an internet connection. It is **not** a new scientific algorithm and **not** a fourth research project. Each challenge asks a different question, uses different data, and has its own limitations.

| Module | Official challenge | Independent scientific question | Data | Poster |
|---|---|---|---|---|
| **SIMULATE** | **2.10** — *When Heat Bends the Image: A Digital Twin of Thermal Drift in Atomic Force Microscopy* (D. Alikin, Univ. Aveiro) | How do lagging internal thermal states distort an AFM image during a timed raster scan? | Synthetic four-node RC digital twin; illustrative, uncalibrated parameters | [A1 poster](presentation/posters/AFM-Thermal-Drift-2.10-A1.pdf) |
| **ASSESS** | **1.12** — *Data Quality* (H. Corte-León & H. Gunstheimer, Nanosurf) | Can genuine surface detail be separated from noise and artifacts without quality labels? | 40 real silicon Nanosurf NHF scans + 1,480 controlled corruptions | [A1 poster](presentation/posters/AFM-Image-Quality-1.12-A1.pdf) |
| **RECONSTRUCT** | **1.14** — *Force Curve Reconstruction* (H. Corte-León & H. Gunstheimer, Nanosurf) | How much curve data can be removed while preserving curve shape, peak force and adhesion? | All 9 official WaveMode NMA NHF files; offline subsampling | [A1 poster](presentation/posters/AFM-Force-Curve-1.14-A1.pdf) |
| **Workbench** | Integrated platform (conditional) | Can the three validated engines run reproducibly in one offline local application? | Synthetic demo inputs + user-authorised NHF uploads | [Integrated A1 poster](presentation/posters/AFM-TRIAD-Integrated-A1.pdf) |

## Representative results

### Challenge 2.10 — Thermal drift and raster-scan distortion (synthetic)

![Challenge 2.10 results showcase](presentation/figures/showcase_2_10_thermal_drift.png)

A four-node coupled thermal RC digital twin drives X/Y/Z drift and a timed 256×256 raster scan of a synthetic 4×4 µm surface. In the nominal run (25→37 °C at 3 °C/min, 300 s hold), peak drift is **|dx| = 0.214 µm, |dy| = 0.164 µm and |dz| = 166.99 nm**. The programmed stage temperature is flat during the hold, yet vertical drift grows **+56.81 nm** as internal nodes keep warming (holder 30.52→34.84 °C). The distorted scan has **RMSE 74.7 nm** and mean bias **+70.9 nm** relative to the reference. A separate held-out programme produces larger drift and image error. *All parameters are illustrative assumptions; no experimental calibration is claimed.* [Full challenge README](challenges/challenge-2.10/README.md)

### Challenge 1.12 — Genuine features versus noise and artifacts (real scans)

![Challenge 1.12 results showcase](presentation/figures/showcase_1_12_image_quality.png)

An interpretable 0–100 score, **Q = 100·(D/100)^0.40·(N/100)^0.20·(L/100)^0.15·(C/100)^0.65**, combines detail, noise, line/artifact and consistency components with cohort-median calibration only. Across 40 real silicon scans the median is **Q = 75.53** (range 64.09–79.25). All six controlled corruption families reduce median Q at maximum severity for **40/40 scans**; heavy blur (σ = 8 px) lowers Q from 75.53 to 46.65. Disclosed failure modes: mild blur (σ ≤ 1.5 px) can raise Q above clean, mild shared stripes are under-penalised, and flat clean scans score lower. *The score is cohort-relative, not a verified tip-degradation detector.* [Full challenge README](challenges/challenge-1.12/README.md)

### Challenge 1.14 — Measurement preservation in undersampled force-curve reconstruction (offline)

![Challenge 1.14 results showcase](presentation/figures/showcase_1_14_force_recovery.png)

All 9 official WaveMode NMA files were evaluated with grouped row-band hold-out: **73,728 held-out curves per method/mask/fraction condition**. At 5% retained samples, low-rank ridge-PCA reaches **RMSE 0.369 nN** (uniform mask) or **0.247 nN** (training-derived importance mask), versus **0.912 nN** for PCHIP and **0.950 nN** for cubic splines. At 10%, uniform PCA RMSE (0.182 nN) is slightly lower than cubic (0.188 nN), but cubic splines are better for peak repulsive force (0.093 vs 0.111 nN MAE) and adhesion magnitude (0.056 vs 0.140 nN MAE); from 25% onward uniform cubic splines achieve the lowest RMSE (0.0757 nN). The sample-count estimate suggests roughly **90–95% raw int16 payload reduction** at 5–10% retention. *This is an offline study, not an instrument acquisition-speed claim.* [Full challenge README](challenges/challenge-1.14/README.md)

## Key scientific findings

- **A flat thermal programme does not mean a stable image.** Finite thermal resistance and capacitance keep internal AFM states evolving after the programmed plateau is reached; the resulting drift depends on when each pixel is acquired.
- **Whole-scan quality assessment needs complementary penalties.** Detail and consistency preserve genuine texture while noise and line-artifact terms catch distinct corruption families, but mild smoothing and weak shared stripes remain hard cases without external labels.
- **Reconstruction method must follow the measurement objective.** Ridge-PCA is strongest for curve shape at 5–10% retention; splines better preserve peak force and adhesion at moderate retention, and worst-case curves can still fail badly.
- **Scientific figures must keep provenance and scope visible.** Synthetic data (2.10), real scans (1.12) and offline force-curve subsampling (1.14) are labelled separately throughout the repository; the workbench does not turn them into one pipeline.

## Methodology overview

| Challenge 2.10 — SIMULATE | Challenge 1.12 — ASSESS | Challenge 1.14 — RECONSTRUCT |
|---|---|---|
| ![2.10 methodology](presentation/figures/methodology_2_10.png) | ![1.12 methodology](presentation/figures/methodology_1_12.png) | ![1.14 methodology](presentation/figures/methodology_1_14.png) |

Each diagram follows **Input → scientific model → processing → output → validation**. Parameters, equations and implementation details are in each challenge's `docs/` and `configs/`.

## Validation and reproducibility

| Check | Result | Evidence |
|---|---|---|
| Challenge 2.10 automated tests | **27 passed** | `challenges/challenge-2.10/tests/`; numerical cross-check vs independent ODE solver |
| Challenge 1.12 automated tests | **48 passed** | `challenges/challenge-1.12/tests/`; 40 real scans, 1,480 corruptions |
| Challenge 1.14 automated tests | **45 passed** | `challenges/challenge-1.14/tests/`; 9 files, grouped folds |
| Portable workbench acceptance | **43/43 PASS** on the final ZIP extracted to a fresh path with spaces, restricted PATH, loopback-only | [Acceptance report](reports/TRIAD-PORTABLE-ACCEPTANCE-REPORT.md) |
| Environment A (Python launcher) vs B (frozen portable exe) | 18/18 benchmark runs OK; numerically identical outputs across modules | [Environment comparison CSV](reports/TRIAD-ENVIRONMENT-COMPARISON.csv) |
| Workbench execution report | 5-page report with actual runs, timings, logs and exports | [PDF](reports/TRIAD-WORKBENCH-EXECUTION-REPORT.pdf) · [Markdown](reports/TRIAD-WORKBENCH-EXECUTION-REPORT.md) |
| Scientific consistency review | Scope, units, labels and numbers checked against source outputs | [Consistency report](reports/TRIAD-SCIENTIFIC-CONSISTENCY-REPORT.md) |
| Final presentation figure QA | `make_figures.py` regenerates all figures and writes annotated values to `presentation/figures/source_data/showcase_values.json`; poster preflight PASS on all four A1 PDFs | `presentation/figures/source_data/`, [poster preflight](presentation/posters/preflight.json) |

**What was not tested:** a genuine clean Windows VM/Sandbox run (no Sandbox/VM available without elevation; the restricted-PATH portable test is separate evidence), physical plotter proofs of posters, live voiceover recording, and instrument acquisition-speed gains.

## Quick start

### Portable workbench (Windows x64)

1. Download `AFM-TRIAD-Windows-x64-Portable.zip` from the [v1.0.0 GitHub Release](https://github.com/dFRYXlab/AFM-TRIAD/releases/tag/v1.0.0).
2. Extract to any writable folder and run `AFM-TRIAD.exe`. No Python, Node.js, API key, or internet connection is required; the local server binds to loopback only.
3. Close cleanly through **About & limitations → Quit AFM TRIAD**. Bundled demo inputs are **synthetic**; load your own authorised Nanosurf `.nhf` files in ASSESS and RECONSTRUCT.

### Run from source (Python 3.11)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install -e .\shared-tools\afm_nhf_io
# Challenges
cd challenges\challenge-2.10; ..\..\.venv\Scripts\python.exe run.py --all
cd ..\challenge-1.12; ..\..\.venv\Scripts\python.exe run.py --all
cd ..\challenge-1.14; ..\..\.venv\Scripts\python.exe run.py --all
# Workbench from source
cd ..\..\workbench\afm-triad; ..\..\.venv\Scripts\python.exe launcher.py
# Presentation assets
cd ..\..; .\.venv\Scripts\python.exe presentation\source\make_figures.py
.\.venv\Scripts\python.exe presentation\source\make_posters.py
.\.venv\Scripts\python.exe presentation\source\make_deck.py
```

Raw NHF datasets are not included in this repository. Challenge 1.12 and 1.14 expect the official data downloaded separately; see each challenge README and [NOTICE.md](NOTICE.md).

## Posters and presentation materials

| Asset | Files |
|---|---|
| **Integrated project poster** | [A1 PDF](presentation/posters/AFM-TRIAD-Integrated-A1.pdf) · [PNG preview](presentation/posters/AFM-TRIAD-Integrated-A1_preview.png) |
| **Challenge 2.10 poster** | [A1 PDF](presentation/posters/AFM-Thermal-Drift-2.10-A1.pdf) · [PNG preview](presentation/posters/AFM-Thermal-Drift-2.10-A1_preview.png) |
| **Challenge 1.12 poster** | [A1 PDF](presentation/posters/AFM-Image-Quality-1.12-A1.pdf) · [PNG preview](presentation/posters/AFM-Image-Quality-1.12-A1_preview.png) |
| **Challenge 1.14 poster** | [A1 PDF](presentation/posters/AFM-Force-Curve-1.14-A1.pdf) · [PNG preview](presentation/posters/AFM-Force-Curve-1.14-A1_preview.png) |
| **Presentation** | [Editable PPTX](presentation/AFM-TRIAD-Presentation.pptx) · [PDF](presentation/AFM-TRIAD-Presentation.pdf) · [Speaking notes](presentation/SPEAKING-NOTES.md) · [Slides](presentation/slides/) |
| **Presentation index** | [Complete asset index, figure gallery and links](presentation/PRESENTATION-INDEX.md) |
| **Earlier videos and script** | [v1.0.0 Release](https://github.com/dFRYXlab/AFM-TRIAD/releases/tag/v1.0.0) (existing silent base video, provisional subtitles; no new video was produced for this pass) |
| **Social preview** | [1280×640 project cover](presentation/previews/social-preview-1280x640.png) |

Repository structure for new assets:

```text
presentation/
  posters/       four A1 landscape PDFs + PNG previews + preflight.json
  slides/        rendered slide previews (slide01.png … slide10.png)
  previews/      project cover / social preview
  figures/       three result showcases, integrated overview, three methodology diagrams, source_data/
  source/        make_figures.py, make_posters.py, make_deck.py, make_social_preview.py
  reports/       links to technical reports and reproducibility docs
  PRESENTATION-INDEX.md, SPEAKING-NOTES.md
```

## Detailed documentation

- **Challenge 2.10:** [overview](challenges/challenge-2.10/README.md) · [methodology](challenges/challenge-2.10/docs/01_methodology.md) · [assumptions & limitations](challenges/challenge-2.10/docs/02_assumptions_and_limitations.md) · [validation](challenges/challenge-2.10/docs/04_validation_report.md) · [submission drafts](challenges/challenge-2.10/submission/PROJECT_SUMMARY.md) · [executed notebook](challenges/challenge-2.10/notebooks/walkthrough.ipynb)
- **Challenge 1.12:** [overview](challenges/challenge-1.12/README.md) · [methodology](challenges/challenge-1.12/docs/METHODOLOGY.md) · [evaluation report](challenges/challenge-1.12/docs/EVALUATION_REPORT.md) · [limitations](challenges/challenge-1.12/docs/LIMITATIONS.md) · [submission drafts](challenges/challenge-1.12/submission/PROJECT_SUMMARY.md) · [executed notebook](challenges/challenge-1.12/notebooks/walkthrough.ipynb)
- **Challenge 1.14:** [overview](challenges/challenge-1.14/README.md) · [methodology](challenges/challenge-1.14/docs/METHODOLOGY.md) · [results](challenges/challenge-1.14/docs/RESULTS.md) · [limitations & assumptions](challenges/challenge-1.14/docs/LIMITATIONS_AND_ASSUMPTIONS.md) · [submission drafts](challenges/challenge-1.14/submission/PROJECT_SUMMARY.md) · [executed notebook](challenges/challenge-1.14/notebooks/force_curve_reconstruction_walkthrough.ipynb)
- **Workbench:** [README](workbench/afm-triad/README.md) · [usage & limitations](workbench/afm-triad/packaging/README.txt) · [third-party notices](NOTICE.md) · [reports](reports/)
- **Raw data links:** [NOTICE.md](NOTICE.md#dataset-access-and-attribution) · official repository [KalininGroup/2026_ML_for_Microscopy](https://github.com/KalininGroup/2026_ML_for_Microscopy)

## Limitations and scientific integrity

- **2.10 is synthetic.** The four-node RC twin uses illustrative, uncalibrated parameters, a deterministic synthetic topography and trace-only raster timing; it does not simulate scanner feedback dynamics and is not experimentally validated.
- **1.12 has no verified quality labels.** Q is calibrated to the cohort median and is not an absolute grade or a verified tip-degradation detector; mild blur and weak shared stripes are known failure modes.
- **1.14 is offline only.** It quantifies subsampling reconstruction error and payload reduction; no AFM instrument was tested for acquisition speed-up, and worst-case curves show large errors. WaveMode interaction force is not independent quasi-static spectroscopy.
- **Workbench scope.** The interactive RECONSTRUCT NHF upload mode is a small-subset demonstration, not the full grouped study; in-app SIMULATE previews at 160×160 versus the standalone 256×256 scan. A genuine clean Windows VM/Sandbox test was **not tested**; portable acceptance used a restricted-PATH extracted-ZIP test instead.
- **Raw datasets are not redistributed.** Redistribution permission is unestablished; the repository contains code, derived tables/figures and synthetic demo inputs only. Derived tables and figures are for hackathon research and user review; confirm rights before public redistribution.
- **No official submission was performed by the agent.** Official forms, final video approval and eligibility/rights confirmation remain owner-only actions.

## Claude contribution and attribution

The scientific methods and frozen results in this repository predate the final production pass and are unchanged by it. AFM TRIAD does **not** call any LLM at runtime.
On 18 December 2026 (≈11:00–11:30 ICT), **Claude Opus 5.5 (`claude-opus-5-5`)** running in the Claude desktop app (Claude Code, Windows 11) acted as production coordinator, with three parallel general-purpose subagents (same model) — one per challenge. Claude-assisted work in this pass:
- narrated per-challenge videos (slides built from existing project figures, local Windows SAPI TTS, ffmpeg H.264/AAC), subtitles and ffprobe verification reports under [`videos/`](videos/);
- Expected Output assessments and scientific-contribution documents derived from the existing requirement mappings and validation reports;
- A0 poster exports scaled from the verified A1 posters ([`poster/`](poster/)), 2-page summary PDFs ([`docs/project-summaries/`](docs/project-summaries/)), and the [deliverables index](publication/DELIVERABLES-INDEX.md).
Token usage and monetary cost were not accessible from the session and are not reported.

## References and acknowledgments

Official challenges (Microscopy Hackathon 3): Challenge 2.10 *When Heat Bends the Image: A Digital Twin of Thermal Drift in Atomic Force Microscopy*, proposed by **Denis Alikin** (University of Aveiro); Challenges 1.12 *Data Quality* and 1.14 *Force Curve Reconstruction*, proposed by **Héctor Corte-León** and **Hans Gunstheimer** (Nanosurf). Official descriptions and data links: [KalininGroup/2026_ML_for_Microscopy](https://github.com/KalininGroup/2026_ML_for_Microscopy) (MIT repository). Methods: Fritsch & Carlson (1980) PCHIP; Jolliffe (2002) PCA; Golub & Van Loan (2013) matrix computations. Built with Python, NumPy, SciPy, pandas, matplotlib, Pillow, NSFopen, python-pptx, ReportLab and PyInstaller; see [NOTICE.md](NOTICE.md) for licences. With thanks to the hackathon organisers, challenge proposers and open-source contributors.

**Licence:** original code, documentation and derived figures are released under the [MIT Licence](LICENSE) to the extent permitted by the underlying dataset terms. Third-party libraries and datasets keep their own licences and terms.
