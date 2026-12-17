# Challenge 1.14 — Evaluating Measurement Preservation in Undersampled AFM Force-Curve Reconstruction

**Official challenge:** 1.14 Force Curve Reconstruction (Héctor Corte-León, Hans Gunstheimer, Nanosurf), Microscopy Hackathon 3.
**Scientific project title:** Evaluating Measurement Preservation in Undersampled AFM Force-Curve Reconstruction.
**Status:** IMPLEMENTED · TESTED · SCIENTIFICALLY EVALUATED on all 9 official NHF files (4,947,850,798 bytes) with grouped force-map hold-out · locally reproducible; **not** officially submitted and **not** tested on an AFM instrument for acquisition-speed savings.

## What was done
We tested how much of each WaveMode NMA force curve can be removed while still reconstructing the curve and two curve-derived physical measurements: **peak repulsive force** (approach, including closest approach) and **adhesion magnitude** (pull-off minimum on retract). On all 9 official NHF files, held-out row bands of each force map were reconstructed from 50%, 25%, 10% and 5% of samples using:
- **Baselines:** linear interpolation, PCHIP (shape-preserving), natural cubic spline.
- **ML candidate:** low-rank ridge-PCA fitted on training curves only, with rank and ridge chosen on internal training-validation curves only.
- **Two sampling masks:** uniform grid vs training-derived D-optimal importance mask (pivoted QR on the training PCA basis, endpoints anchored). No test-curve values ever select retained samples.

**Scale of evidence:** 9 files × 2 scan directions × 4 band folds × 1,024 held-out test curves = **73,728 held-out curves per method × mask × fraction** (2,359,296 curve-method-mask evaluations including 100% reference rows excluded from the CSV; see metadata).

## Headline results (actual pooled held-out values)
| Condition | Method | Curve RMSE (nN) | Peak-force MAE (nN) | Adhesion MAE (nN) | Verdict |
|---|---|---:|---:|---:|---|
| 50% uniform | Cubic spline | 0.0235 | 0.0150 | 0.0106 | Interpolation excellent; PCA truncation plateau ~0.16 nN |
| 25% uniform | Cubic spline | 0.0757 | 0.0497 | 0.0244 | Interpolation still best; PCA ~0.16 nN |
| 10% uniform | Low-rank PCA | 0.1820 | 0.1112 | 0.1404 | Mixed vs cubic RMSE (0.1883); cubic better on physical measurements (0.0926 / 0.0562 nN) |
| 5% uniform | Low-rank PCA | 0.3689 | 0.1426 | 0.4133 | PCA clearly better than interpolation for curve & peak force; adhesion not improved |
| 5% importance | Low-rank PCA | **0.2470** | 0.1609 | **0.1775** | Best curve RMSE and adhesion; peak MAE slightly worse than PCA uniform (0.1426) |
| 5% uniform | PCHIP / Linear / Cubic | 0.912 / 0.937 / 0.950 | 0.436 / 0.438 / 0.342 | 0.425 / 0.425 / 0.395 | Baseline methods miss sharp peaks and adhesion dips |

- **Paired win rates on the same test curves:** at 5% uniform, PCA beats PCHIP on 92.15% of curves; PCA+importance beats PCA+uniform on 80.32% of curves at 5%, but only 21.28% at 10% and 0.01–0.19% at 25–50%. Importance sampling is a **low-fraction** lever, not a universal improvement.
- **Data size:** retaining 50%, 25%, 10%, 5% of samples cuts raw int16 curve payload by 50%, ~75%, ~90%, ~95% (PCA model overhead ≤ ~43 kB per model changes totals by <0.1%). For example, file F03: 641.7 MB raw curve payload → 64.0 MB at 10% or 32.5 MB at 5% (plus ~34–42 kB PCA model).
- **Failure cases are real:** worst held-out pixels are often anomalous/oscillatory curves; a 2.95 nN adhesion error can occur with a PCHIP curve whose global RMSE is only 1.04 nN (Fig. 6c). Mean metrics hide these outliers; worst-case tables and figures are included.

## Reproduce
```powershell
# Windows PowerShell, from this folder
$py = "G:\michack-afm\.venv\Scripts\python.exe"
& $py -m pytest tests -q                    # unit + real-data tests
& $py run.py --describe                     # calibrated metadata of available NHF files
& $py run.py --all                          # evaluation + figures + result tables
& $py run.py --figures-only                 # regenerate figures from results/
& $py scripts/validate_figures.py           # 600 dpi / vector / manifest / numeric checks
```
Requirements: Python 3.11, pinned packages in `requirements.txt`; shared reader `../shared-tools/afm_nhf_io` (install with `pip install -e ../shared-tools/afm_nhf_io`). Set `data_dir` in `configs/experiment.json` or pass `--data-dir` to point at your own official NHF file folder. The evaluation is deterministic and caches per-file results under `results/raw/` (`--no-resume` recomputes).

## Dataset access
Official Drive folders linked from the challenge README: `https://drive.google.com/drive/folders/1unetbnQ4xjkuG20zNpOVhn8xD7q-akBs` → shared folder shown as "Polzmer WMNMA". Downloaded inventory verified: 9 NHF files, 54.9–686.1 MB each, total **4,947,850,798 bytes** (4.948 GB). Raw data are not redistributed here; access instructions only. See `docs/DATA_AUDIT.md` and `../execution-tracking/ELIGIBILITY_AND_RIGHTS.md`.

## Folder map
- `src/force_recon/` — engine: `data.py`, `sampling.py`, `models.py`, `metrics.py`, `evaluate.py`, `pipeline.py`, `figures.py`
- `run.py` — reproduction entry point
- `configs/experiment.json` — frozen protocol
- `tests/` — 45 unit/integration tests (see `docs/REPRODUCIBILITY.md`)
- `results/` — actual tables (`summary_method.csv`, `summary_by_file.csv`, `paired_comparisons.csv`, `data_size.csv`, `pca_hyperparameters.csv`, `failure_cases.csv`, `eval_metadata.json`, `figure_validation.json`)
- `figures/` — 6 scientific figures in PNG/TIFF (600 dpi) + PDF/SVG + source data + captions/manifest/design/data dictionary/validation report
- `docs/` — data audit, methodology, results, limitations, requirement coverage, reproducibility, references
- `notebooks/` — executed walkthrough notebook
- `submission/` — 1–2 page summary draft, 2-minute demo script, submission readiness checklist
- `scripts/validate_figures.py` — figure QA/validation and manifest generator

## Limitations in one view
All nine files were processed, with 8,192 training curves and 1,024 held-out test curves per file-direction-fold (bands contiguous, no leakage). Different files use different sampling rates/probes/calibration; PCA is fitted per file and cannot be transferred across sampling grids without normalization. Force is the calibrated WaveMode NMA interaction force (`interaction × sensitivity × spring constant`), not an independent quasi-static force measurement. This is an **offline subsampling** experiment: it estimates payload reduction and reconstruction accuracy, not measured instrument acquisition-time savings. Raw data redistribution is not established. Full list: `docs/LIMITATIONS_AND_ASSUMPTIONS.md`.
