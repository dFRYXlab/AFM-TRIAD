# Expected Output Assessment — Challenge 1.14 Force Curve Reconstruction

Derived from `docs/REQUIREMENTS_MAPPING.md`, `docs/RESULTS.md` and `docs/LIMITATIONS_AND_ASSUMPTIONS.md`. All numbers are pooled held-out results on the 9 official (real) Nanosurf WaveMode files; 73,728 held-out curves per method/mask/fraction.

| ID | Official requirement | Capability | Evidence file | Verification | Status | Limitation |
|---|---|---|---|---|---|---|
| EO-1 | Reconstructed force curves | Linear, PCHIP, cubic spline and low-rank ridge-PCA reconstruction from 50/25/10/5% retained samples (uniform or training-derived importance mask) | `src/force_recon/models.py`, `figures/Fig02_force_curves.*`, `results/failure_curves.npz` | Unit tests in `tests/`; evaluated on held-out row bands | PASS | Offline subsampling of fully acquired curves; not acquired at reduced sampling on an instrument |
| EO-2 | Comparison of data size | Retained raw int16 payload vs original, incl. PCA model overhead (e.g. 612-sample maps: 641.7 MB -> 32.5 MB at 5%, 94.93% reduction) | `results/data_size.csv`, `figures/Fig01_methodology.*` (panel e), `docs/RESULTS.md` §3 | Computed from sample counts and file metadata | PARTIAL | Payload is estimated from sample counts; no instrument/storage-format measurement |
| EO-3 | Comparison of reconstruction error | RMSE/MAE/nRMSE/R² per method, mask, fraction; paired win rates | `results/summary_method.csv`, `results/summary_by_file.csv`, `results/paired_comparisons.csv`, Fig. 3, Fig. 5 | Leakage-free grouped evaluation, 72 strata | PASS | Results do not establish universal method superiority; rank capped at 16 |
| EO-4 | Accuracy of a relevant curve-derived scientific measurement | Peak repulsive force and adhesion magnitude MAE/RMSE/bias (e.g. 5%: peak MAE PCA 0.1426 nN vs 0.3423–0.4383 nN baselines) | `docs/RESULTS.md` §1, `figures/Fig04_measurement_accuracy.*`, `figures/Fig06_failure_cases.*`, `results/failure_cases.csv` | Identical measurement definitions on original and reconstructed curves | PASS | Force is calibrated WaveMode NMA interaction force, not independent quasi-static spectroscopy; uniform-sampled PCA adhesion at 5% (0.4133 nN) is not better than baselines |
| D-1 | Baselines (linear, PCHIP, cubic) | All three evaluated identically | `models.py`, `results/summary_method.csv` | Tests + evaluation | PASS | — |
| D-2 | Grouped split, no leakage | 4 contiguous row bands; training-only PCA, validation and masks | `evaluate.py`, `tests/test_data_split.py`, `tests/test_sampling.py` | Tests | PASS | Spatial row bands within a file, not cross-sample generalization |
| D-3 | Failure cases | Worst-case curves and anomalous pixels (worst PCA RMSE 7.03 nN) | `results/failure_cases.csv`, Fig. 6 | Actual worst held-out curves | PASS | Pooled means must be read with worst-case tables |
| D-4 | Instrument acquisition-time savings | Not implemented | — | — | NOT TESTED | Requires instrument integration |

Overall: all four official Expected Output items are delivered with real-data evidence; the data-size comparison is an estimate (PARTIAL), and no hardware/acquisition-time validation was performed.
