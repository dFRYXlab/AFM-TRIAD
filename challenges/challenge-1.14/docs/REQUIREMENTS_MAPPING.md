# Official requirement coverage — Challenge 1.14

Official source: `../execution-tracking/official/1.14_README.md` (KalininGroup/2026_ML_for_Microscopy). Official Expected Output: reconstructed force curves; comparison of data size; comparison of reconstruction error; accuracy comparison for a relevant curve-derived scientific measurement. Directive expectations (Set AFM TRIAD) additionally require grouped splitting, training-only PCA/sampling, baselines vs ML, failure cases and honest limitations.

| Requirement / directive expectation | Where implemented / evidence | Status |
|---|---|---|
| Reconstructed force curves | `src/force_recon/models.py`; Fig. 2 (`figures/Fig02_force_curves.*`, source CSV); per-curve worst/cases in `results/failure_curves.npz`; 73,728 held-out curves per condition | IMPLEMENTED, TESTED, EVALUATED |
| Comparison of data size | `results/data_size.csv`; Fig. 1(e); Results §3; k = 8–306 of 166–612 samples; reduction 50–95% raw payload plus PCA model overhead | EVALUATED (estimated payload) |
| Comparison of reconstruction error | `results/summary_method.csv`, `summary_by_file.csv`; Fig. 3 & Fig. 5; RMSE/MAE/nRMSE/R² | EVALUATED |
| Accuracy for relevant curve-derived measurement | Peak repulsive force and adhesion magnitude (calibrated nN, file metadata); Results §1, Fig. 4 parity and MAE lines, failure Fig. 6 | EVALUATED |
| Baselines: linear, PCHIP, cubic spline | `models.py`; all three evaluated identically on every held-out curve | IMPLEMENTED, TESTED, EVALUATED |
| ML candidate: low-rank PCA / regularized regression | Ridge-PCA with training-only rank/ridge validation; `models.py`, `pca_hyperparameters.csv` | IMPLEMENTED, TESTED, EVALUATED |
| Uniform vs training-derived importance sampling | `sampling.py`; uniform grid vs pivoted-QR D-optimal mask from training PCA basis; endpoints anchored; test curves never enter mask | IMPLEMENTED, TESTED, EVALUATED |
| Fractions 100/50/25/10/5% | 100% identity reference in `data_size.csv`; 50/25/10/5% in all results; actual retained fraction reported (rounding e.g. 42/166=25.3%) | EVALUATED |
| Grouped splitting, no leakage | 4 contiguous row-band groups per map; training-only PCA/validation/masks; `evaluate.py`, tests `test_data_split.py`, `test_sampling.py` | IMPLEMENTED, TESTED |
| Failure cases | `results/failure_cases.csv`, `failure_curves.npz`, Fig. 6 (4 actual worst cases); worst adhesion outlier noted | EVALUATED |
| Runtime / resource efficiency | `runtime_ms_per_curve` in summary tables; lazy block reading; per-file elapsed times in `eval_metadata.json` | EVALUATED |
| Experimental configuration reproducible | `configs/experiment.json`, `results/eval_metadata.json` (SHA-256, versions, counts), requirements, CLI, tests, notebook | IMPLEMENTED, TESTED |
| All 9 files audited / processed | `docs/DATA_AUDIT.md`, `audit-1.14.json`, metadata lists F01–F09; 4,947,850,798 bytes | VERIFIED |
| Physical units/calibration verified | Shared reader gate + `docs/DATA_AUDIT.md`; force nN = interaction × sensitivity × k; no invented constants | VERIFIED |
| Honest limitations and no overclaiming | `docs/LIMITATIONS_AND_ASSUMPTIONS.md`; offline subsampling only; no instrument speed claim; raw redistribution not established | DOCUMENTED |
| Figures: publication standards | 6 figures × PNG/TIFF 600 dpi + PDF/SVG; Times New Roman Bold; white; 4-sided frames; panel labels; source CSV; captions; manifest; design standard; data dictionary; validation report | VERIFIED (automated checks + visual inspection) |
| Independent submission drafts | `submission/PROJECT_SUMMARY.md`, `DEMO_SCRIPT_2MIN.md`, `SUBMISSION_CHECKLIST.md` | DRAFTED (human-only steps not done) |
| Presentation poster ISO A0 (internal mandatory deliverable) | Produced separately in the posters workspace (3-column TNR A0 portrait) | See poster delivery record |
| AFM TRIAD platform | Optional/conditional; engine exposed in `src/force_recon/` for reuse; no platform-specific algorithms here | Conditional |
