# Requirement Coverage

Statuses: **IMPLEMENTED** (code exists), **TESTED** (automated tests pass), **EVALUATED** (real data + controlled experiments executed),
**HUMAN-ONLY / NOT DONE** (explicitly out of agent scope).

## A. Scientific scope

| Requirement | Status | Evidence |
|---|---|---|
| Lightweight, interpretable, multicomponent score with complementary measurements | IMPLEMENTED, TESTED, EVALUATED | 4 sub-scores + geometric mean, `src/afm_quality/scoring.py`, `docs/METHODOLOGY.md`, `results/real_scores.csv` |
| Rewards reproducible genuine surface detail; penalises noise, scan-line artifacts, spikes/directional artifacts, over-smoothing | TESTED, EVALUATED | Synthetic unit tests (`tests/test_corruptions.py`, `test_engine.py`); 1,480 corruption runs (`results/corruption_summary.csv`); Figures 3, 5, 7 |
| Smallest defensible feature subset chosen from candidates on actual data | IMPLEMENTED, EVALUATED | 4 primary features + 4 baselines; candidate features (multiple bands, wavelet-like MAD, anisotropy, etc.) screened during development; final subset frozen in `configs/scoring.json`; rationale in `docs/METHODOLOGY.md` |
| Robust noise estimation (MAD of half-difference after row/col-median removal) | IMPLEMENTED, TESTED, EVALUATED | `features.py::compute_features`; noise sweep in Figure 5a; median σ_n 0.0895 nm on real scans |
| Band-limited trace–retrace agreement on plane-detrended topography | IMPLEMENTED, TESTED, EVALUATED | `NCC_mid`; orientation audit 40/40 same; consistency sub-score; Figure 4d |
| Scan-line consistency (row/column offset excess above noise sampling) | IMPLEMENTED, TESTED, EVALUATED | `row_offset_excess_nm`, `col_offset_excess_nm`; row-offset and row-gain sweeps; Figure 5b,c |
| Local spike diagnostics | IMPLEMENTED, TESTED, EVALUATED | 6σ_n outlier fraction; spike density/amplitude sweeps; detection limit documented |
| Explicit detail-preservation term that drops under severe smoothing | IMPLEMENTED, TESTED, EVALUATED | Geometric Detail sub-score (0.8 mid / 0.2 coarse); blur sweep: Detail 74.9 → 15.4; Q −37.1% at σ=8 px, 40/40 clean > blurred |
| Separate interpretable sub-scores combined into documented 0–100 score | IMPLEMENTED, TESTED, EVALUATED | `subscores_from_features`, `combine_subscores`; weights 0.40/0.20/0.15/0.25 fixed a priori; anchor 75 |
| Constants/weights from training/calibration data or a priori, no leak from corruption labels | IMPLEMENTED, TESTED | Cohort medians from 40 clean scans (`configs/calibration.json`); tests verify equality to medians; no labels used |
| Per-feature breakdown for examples | IMPLEMENTED, TESTED, EVALUATED | `explain_score`, `run.py --image`, Figure 1, `results/cases.json` |
| Explicit detrending/preprocessing without smoothing away scored detail | IMPLEMENTED, TESTED, EVALUATED | OLS plane removal per direction only; no line flattening/smoothing; trim 12 px; tests `test_preprocessing.py` |
| Baselines: smoothness/roughness (Rq), noise/SNR, Laplacian variance, Brenner gradient on same experiments | IMPLEMENTED, TESTED, EVALUATED | `baselines.py`; `results/corruption_metric_summary.csv`, `metric_severity_correlation.csv`; Figure 6; outperformance and failure cases in `docs/EVALUATION_REPORT.md` |
| 40 real images used for baseline/feature characterisation, saved per-image table | EVALUATED | `results/real_scores.csv` (40 rows), `feature_summary.csv`, `session_summary.csv` |
| Controlled corruptions with exact definitions, levels, seeds | IMPLEMENTED, TESTED, EVALUATED | `configs/corruptions.json`, `corruptions.py`, seeds recorded in `results/corruption_runs.csv` |
| Noise at multiple levels relative to image roughness | EVALUATED | α = 0.25…4 × Rq_T, 5 levels × 40 scans |
| Scan-line artifacts at multiple severities | EVALUATED | row offsets β = 0.05…0.8 (5), row gain γ = 0.05…0.4 (4); shared-stripe diagnostic (4) |
| Local spikes at varying densities and amplitudes | EVALUATED | density 10⁻⁴…10⁻² (5) at 8·Rq; amplitude 1…16·Rq (5) at 10⁻³ |
| Excessive smoothing (Gaussian blur sigma sweep / low-pass) | EVALUATED | σ = 0.5…8 px (9 levels) × 40 scans |
| Response as severity increases; consistency across 4 sessions; distributions, medians/percentiles, clean > corrupted fractions, Spearman with severity | EVALUATED, TESTED | `corruption_summary.csv`, `corruption_summary_by_session.csv`, `metric_severity_correlation*.csv`; Figures 5–6; numerical checks in validation report |
| Genuine-detail-preservation check (mild denoise vs over-smoothing; independent retention metric) | EVALUATED | `detail_preservation.csv`; SSIM full/mid band, mid-band RMS ratio/correlation, RMSE/corr vs clean; Figures 7, 8e; unit test on synthetic pattern |
| Representative success AND failure cases with figures and discussion | EVALUATED | Figure 8 (6 cases), Figure 7, `docs/EVALUATION_REPORT.md` §5, `docs/LIMITATIONS.md` |
| Uncertainty/limitations; no verified tip-degradation claim; real-data outliers reported factually | DOCUMENTED | `docs/LIMITATIONS.md`, `docs/EVALUATION_REPORT.md` §6, `docs/DATA_AUDIT.md` |
| No ground-truth labels invented; prefixes/suffixes not used as labels | DOCUMENTED, IMPLEMENTED | `docs/DATA_AUDIT.md`, calibration excludes labels/suffixes |

## B. Deliverables inside `G:\michack-afm\challenge-1.12\`

| Deliverable | Status | Location |
|---|---|---|
| `src/` implementation with clean engine API (`assess_image`, `corrupt_image`, `evaluate`) | IMPLEMENTED, TESTED | `src/afm_quality/{engine,features,scoring,corruptions,baselines,evaluation,preprocessing,config,plotting,figures}.py` |
| `run.py` CLI (`--all`, `--image`, `--out-dir`, `--figures-only`, `--validate-figures`, `--calibrate`) | IMPLEMENTED, TESTED end-to-end | `run.py` |
| `configs/` weights/thresholds/corruption settings | IMPLEMENTED | `configs/scoring.json`, `calibration.json`, `corruptions.json`, `visual_inspection.json` |
| `tests/` pytest suite (synthetic controlled patterns, orientation-safe metrics, config/engine; real-data smoke tests skip cleanly if files absent) | TESTED | `tests/` (final counts in final report) |
| `results/` actual CSV/JSON outputs | EVALUATED | `results/` (13 files, see `docs/REPRODUCIBILITY.md`) |
| `figures/` outputs + captions/provenance | EVALUATED, VERIFIED, VISUALLY INSPECTED | 8 figures × 4 formats, `captions/`, `data/`, `FIGURE-MANIFEST.csv`, `provenance.json`, `export_verification.json`, `font_verification.json`, `FIGURE-VALIDATION-REPORT.md` |
| `docs/`: methodology, data audit, evaluation report, limitations, requirement coverage, reproducibility | DOCUMENTED | `docs/*.md` |
| `README.md` (official Expected Output mapping, quick start, reproduction, dataset access, limitations) | DOCUMENTED | `README.md` |
| pinned `requirements.txt` | DOCUMENTED | `requirements.txt` |
| `notebooks/` runnable walkthrough | IMPLEMENTED, EXECUTED | `notebooks/walkthrough.ipynb` (+ `walkthrough.py`) |
| `submission/PROJECT_SUMMARY.md` (poster-style draft with actual numbers) | DOCUMENTED | `submission/PROJECT_SUMMARY.md` |
| `submission/DEMO_SCRIPT_2MIN.md` | DOCUMENTED | `submission/DEMO_SCRIPT_2MIN.md` |
| `submission/SUBMISSION_CHECKLIST.md` (honest statuses) | DOCUMENTED | `submission/SUBMISSION_CHECKLIST.md` |

## C. Mandatory figure directive

| Requirement | Status | Evidence |
|---|---|---|
| White background; Times New Roman Bold wherever available; fallback recorded only if missing | DONE, VERIFIED | `figures/font_verification.json`: Times New Roman available; regular `times.ttf`, bold `timesbd.ttf`, italic `timesi.ttf`; mathtext configured to Times New Roman Bold / Bold Italic; no fallback used |
| Four-sided plot frames where appropriate; consistent panel labels (a), (b), …; notation, units, scale bars; consistent colours; readable legends; no overlap/clipping | DONE, VISUALLY INSPECTED | Each PNG inspected (see `configs/visual_inspection.json`, `figures/FIGURE-VALIDATION-REPORT.md` §5); issues found and fixed (scale-bar overlap, tick crowding, clipped labels, colorbar clipping) |
| Every figure exported as PNG + TIFF at 600 DPI, plus PDF and SVG for vector-compatible figures | DONE, VERIFIED programmatically | 32 files; Pillow reads back PNG/TIFF 600 DPI (599.9988 due to PNG pHYs rounding) and `tiff_lzw`; PDF fonts present; SVG XML parsed, `<text>` counts > 0 |
| Actual exported DPI/formats verified programmatically (not assumed) | DONE | `figures/export_verification.json`, `FIGURE-VALIDATION-REPORT.md` §1 |
| Figure sizes readable at 600 DPI, not upscaled | DONE | Figures 9.4–10.2 in wide → 5,520–6,120 px at 600 DPI; vector text; raster AFM panels rendered at 600 DPI |
| AFM panels `interpolation='nearest'`, scale bars with correct units (1 µm scan range from metadata) | DONE | `plotting.plot_afm`, `add_scale_bar` (100 px = 200 nm); metadata `rect_axis_range = [1e-6, 1e-6]` verified |
| PDF/SVG contain vector text/axes where feasible | DONE | PDF font objects ≥ 3 per figure; SVG `<text>` 51–124 per figure; raster `<image>` only for AFM/heatmap panels (fig02 schematic has 0) |
| (i) representative real AFM images | DONE | Figures 1, 3, 4, 7, 8 |
| (ii) quality assessment methodology schematic (matplotlib/SVG, not AI-generated) | DONE | Figure 2 (pure vector, 0 raster elements) |
| (iii) genuine surface detail versus noise/artifacts examples | DONE | Figures 1, 3, 8 |
| (iv) quality-score performance and baseline comparisons | DONE | Figures 4, 6 (and 3i) |
| (v) controlled corruption experiments (noise, line artifacts, spikes, over-smoothing) | DONE | Figures 5, 6, 7 |
| (vi) representative failure cases; success/detail-preservation evidence; honest limitations | DONE | Figures 7, 8; `docs/LIMITATIONS.md` |
| Figure reproducibility files: generation scripts, plot-ready CSV/JSON per figure, captions, `FIGURE-MANIFEST.csv`, `DATA-DICTIONARY.md`, `FIGURE-DESIGN-STANDARD.md`, `figures/README.md`, provenance, `FIGURE-VALIDATION-REPORT.md` | DONE | `src/afm_quality/figures.py`, `figures/data/*.csv|json`, `figures/captions/*.md`, `FIGURE-MANIFEST.csv`, `DATA-DICTIONARY.md`, `FIGURE-DESIGN-STANDARD.md`, `figures/README.md`, `provenance.json`, `FIGURE-VALIDATION-REPORT.md` |
| Only actual experimental data + perturbations; no AI-generated microscopy images; schematic labelled | DONE | All images regenerated from real NHF files/seeds; Figure 2 labelled "vector diagram; not microscopy data" |
| Raw NHF files not redistributed | DONE | No `.nhf` copied into project; manifest records provenance |
| Actual visual inspection with image-read tool | DONE | All 8 final PNGs opened and inspected; findings in `configs/visual_inspection.json`; report §5 status PASS |

## D. Human-only / not done

| Item | Status |
|---|---|
| Demo video recording | NOT DONE (human-only) |
| Official challenge submission/upload | NOT DONE (human-only) |
| Verified tip-degradation criterion | NOT CLAIMED (no labelled tip-change data; single probe UUID) |
| Absolute quality labels | NOT CLAIMED (no labels exist) |
