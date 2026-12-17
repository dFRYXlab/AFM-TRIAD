# Submission Checklist — Challenge 1.12 (team MTC)

Legend: ✅ done & verified · ⚠️ done with documented limitation · ⬜ human-only / not done.
All items refer to `G:\michack-afm\challenge-1.12\` (project root). Raw NHF data were read-only in `G:\michack-afm\datasets\1.12\`.

## 1. Scientific deliverables

| # | Item | Status | Evidence / note |
|---|---|---|---|
| 1 | Interpretable multicomponent AFM quality score (0–100) with 4 sub-scores | ✅ | `src/afm_quality/scoring.py`; weights Detail 0.40, Noise 0.20, Line 0.15, Consistency 0.25; geometric mean; anchor 75 at cohort median |
| 2 | Reusable engine API (`assess_image`, `assess_pair`, `corrupt_pair`, `corrupt_image`) | ✅ | `src/afm_quality/engine.py`, `corruptions.py`; exports in `afm_quality/__init__.py`; API unchanged since freeze |
| 3 | Cohort calibration from real data only (no labels, no synthetic fit) | ✅ | `configs/calibration.json`; verified equal to medians of `results/real_scores.csv` (max deviation < 1e-12; validation checks 11–16) |
| 4 | All 40 real NHF scans scored and characterised | ✅ | `results/real_scores.csv` (40 rows); Q median 75.53, range 64.09–79.25; `feature_summary.csv`, `session_summary.csv` |
| 5 | Empirical Forward/Backward orientation verification | ✅ | `results/orientation_audit.csv`, Figure 4d: same orientation best for 40/40 scans |
| 6 | Controlled corruptions: noise, row offsets, row gain, spikes (density + amplitude), Gaussian blur, diagnostic shared stripe | ✅ | 37 levels × 40 scans = 1,480 runs; `configs/corruptions.json`, `results/corruption_runs.csv` (seeds stored) |
| 7 | Response summaries, per-session consistency, percentiles/fractions, Spearman severity correlations | ✅ | `corruption_summary.csv`, `corruption_summary_by_session.csv`, `metric_severity_correlation*.csv`, `corruption_metric_summary.csv` |
| 8 | Baselines (Rq smoothness, SNR, Laplacian variance, Brenner gradient) on identical experiments | ✅ | `baselines.py`, `results/corruption_metric_summary.csv`, `metric_severity_correlation.csv`, Figure 6 |
| 9 | Detail-preservation / over-smoothing check with independent retention metrics | ✅ | `results/detail_preservation.csv` (400 rows), Figure 7; artists: SSIM full/mid, mid-band RMS ratio/corr, RMSE/corr; σ=8 px: Detail 15.4, Q 46.6, mid-band SSIM 0.011 |
| 10 | Success AND failure cases documented with figures | ✅ | Figure 8 + `results/cases.json` + `docs/EVALUATION_REPORT.md` §5 (flat low-detail scan, shared stripe, mild-blur trade-off, baseline surprise, spike detection limit, line penalty) |
| 11 | Honest limitations; no tip-degradation / absolute-label overclaim | ✅ | `docs/LIMITATIONS.md`; README; no labels fabricated; single probe UUID stated |
| 12 | No modification of raw data / other directories | ✅ | Raw NHF untouched; all writes inside `challenge-1.12\`; no paid APIs/Claude used |

## 2. Code, configs, tests, reproducibility

| # | Item | Status | Evidence / note |
|---|---|---|---|
| 13 | `run.py` CLI: `--all`, `--image`, `--out-dir`, `--figures-only`, `--validate-figures`, `--calibrate` | ✅ | `run.py`; final `run.py --all` executed end-to-end; `--image` prints breakdown |
| 14 | `configs/` scoring, calibration, corruptions, visual inspection | ✅ | `configs/scoring.json`, `calibration.json`, `corruptions.json`, `visual_inspection.json` |
| 15 | `tests/` pytest suite (unit synthetic patterns, orientation-safe metrics, config/engine, real-data smoke tests that skip cleanly if files absent) | ✅ | **48 passed** in 61 s (`python -m pytest tests -q`); 0 skipped when dataset present; skip logic via `pytest.skip` in `tests/conftest.py` / `test_real_data.py` |
| 16 | Pinned `requirements.txt` | ✅ | Versions match executed venv; `afm-nhf-io` noted as shared environment package |
| 17 | Runnable notebook walkthrough | ✅ | `notebooks/walkthrough.ipynb` executed (0 errors, outputs stored); plain-script mirror `notebooks/walkthrough.py` |
| 18 | Reproducibility docs | ✅ | `docs/REPRODUCIBILITY.md` (env, commands, seeds, runtime, files) |

## 3. Figures — mandatory directive compliance

| # | Item | Status | Evidence / note |
|---|---|---|---|
| 19 | 8 scientific figures covering real AFM images, methodology schematic, detail-vs-artefacts, performance/baselines, corruptions, failure cases | ✅ | Figures 1–8; all from real data / deterministic corruptions / vector schematic; no AI-generated imagery |
| 20 | Every figure in PNG + TIFF at 600 DPI + PDF + SVG | ✅ | 32 files (`figures/`); Pillow verified PNG/TIFF DPI 599.9988 / 600.00 (PNG pHYs rounding, within 0.01 of 600) and TIFF `tiff_lzw`; PDF font objects ≥ 3; SVG XML valid |
| 21 | Times New Roman Bold typography; fallback recorded only if missing | ✅ | `figures/font_verification.json`: Times New Roman present (`times.ttf`, `timesbd.ttf`, `timesi.ttf`), no fallback; mathtext bold/bold-italic |
| 22 | White background; four-sided frames; panel labels (a…); units; scale bars 200 nm; consistent colours; readable legends | ✅ | `figures/FIGURE-DESIGN-STANDARD.md`; inspected PNGs; scale bar 100 px = 200 nm from 1 µm / 500 px metadata |
| 23 | Vector text/axes in PDF/SVG where feasible; schematic pure vector | ✅ | Figure 2 SVG: 0 `<image>` elements, PDF 0 image XObjects; other figures raster only for image/heatmap panels |
| 24 | Captions with actual numbers | ✅ | `figures/captions/*_caption.md` (8 files; numbers injected by generator) |
| 25 | Plot-ready source data for every figure | ✅ | `figures/data/` (9 files: fig01–fig08 sources incl. fig02 parameters) |
| 26 | `FIGURE-MANIFEST.csv`, `provenance.json`, `DATA-DICTIONARY.md`, `FIGURE-DESIGN-STANDARD.md`, `figures/README.md` | ✅ | present in `figures/`; manifest has formats/DPI/sizes/SHA-256/caption/source data/script/provenance |
| 27 | `FIGURE-VALIDATION-REPORT.md`: numerical consistency, units, export/DPI/vector verification, visual inspection, provenance | ✅ | Overall status **PASS**: export checks 8/8, numerical checks 33/33, visual inspection of final PNGs recorded in `configs/visual_inspection.json` (all 8 PASS; 7 issue groups found & fixed) |
| 28 | Actual visual inspection with image-read tool | ✅ | All 8 rendered PNGs opened/inspected; issues resolved (scale-bar overlap fig01, arrow routing fig02, clipped table labels fig03, x-tick crowding fig05/07, clipped twin-axis labels fig07, panel-edge colorbar clipping fig08, badge overflow fig08) |
| 29 | Raw NHF files not redistributed in public package/figures | ✅ | No `.nhf` inside project; `figures/data` derived tables only |

## 4. Documentation & submission drafts

| # | Item | Status | Evidence / note |
|---|---|---|---|
| 30 | `README.md` (Expected Output mapping, quick start, reproduction, dataset access, limitations) | ✅ | project root |
| 31 | `docs/METHODOLOGY.md`, `DATA_AUDIT.md`, `EVALUATION_REPORT.md`, `LIMITATIONS.md`, `REQUIREMENT_COVERAGE.md`, `REPRODUCIBILITY.md` | ✅ | `docs/` |
| 32 | `submission/PROJECT_SUMMARY.md` (poster draft with actual numbers) | ✅ | this directory |
| 33 | `submission/DEMO_SCRIPT_2MIN.md` | ✅ | timed 2-minute script with optional live commands |
| 34 | `submission/SUBMISSION_CHECKLIST.md` | ✅ | this file |

## 5. Human-only / not done (explicit)

| # | Item | Status | Note |
|---|---|---|---|
| 35 | Record demo video | ⬜ NOT DONE | Human-only; script ready in `submission/DEMO_SCRIPT_2MIN.md` |
| 36 | Official challenge submission / upload | ⬜ NOT DONE | Human-only; no portal/upload performed |
| 37 | Verified tip-degradation criterion | ⬜ NOT CLAIMED | All 40 files share one probe model/UUID; no labelled tip-change data |
| 38 | Absolute quality grades / external validation | ⬜ NOT CLAIMED | No quality labels exist; cohort-relative score only; single dataset/instrument |

## 6. Final verification snapshot (to be confirmed by last `run.py --all` + `pytest`)

- `python run.py --all` — final end-to-end regeneration: completed; results deterministic, 40 real + 1,480 corruption rows.
- `python -m pytest tests -q` — **48 passed** (61 s), 0 failed, 0 skipped (dataset present).
- `python run.py --validate-figures` — status **PASS**, exports 8/8, numerical checks 33/33, visual inspection present & PASS.
- Local git repository: optional local commit only, **not pushed**.
