# Submission readiness checklist — Challenge 1.14

**Overall status:** SCIENTIFICALLY EVALUATED · REPRODUCIBLE locally · SUBMISSION PACKAGE DRAFTED (human review, video recording and official form submission are NOT done).

| Item | Status | Evidence / note |
|---|---|---|
| Official Expected Output: reconstructed force curves | DONE | `src/force_recon/models.py`; Fig. 2; per-curve worst cases; 73,728 held-out curves per condition |
| Official Expected Output: data-size comparison | DONE (estimated payload) | `results/data_size.csv`; 50–95% raw int16 payload reduction; PCA model overhead; no re-written NHF file/instrument timing measured |
| Official Expected Output: reconstruction error comparison | DONE | `results/summary_method.csv`, `summary_by_file.csv`; Figs. 3, 5 |
| Official Expected Output: accuracy of relevant curve-derived measurement | DONE | Peak repulsive force + adhesion magnitude in nN; Figs. 4, 6; `RESULTS.md` |
| Dataset inventory independently verified | DONE | 9 files, 4,947,850,798 bytes; `ELIGIBILITY_AND_RIGHTS.md`, `DATA_AUDIT.md` |
| Actual NHF reader verified | DONE | NSFopen 2.5.1 + official nanosurf 2.0.7 cross-check; `NHF_READER_GATE.md` |
| Real experimental data used (no synthetic replacement) | DONE | All 9 official files evaluated |
| Baselines linear/PCHIP/cubic implemented | DONE | `models.py`, tests |
| ML candidate low-rank PCA implemented | DONE | Ridge-PCA, training-only rank/ridge validation |
| Uniform vs training-derived importance comparison | DONE | `sampling.py`, tests, results/tables/figures |
| Grouped split/no test leakage | DONE | Row-band holdout; mask/PCA/validation training-only; tests |
| Failure cases reported | DONE | `results/failure_cases.csv`; Fig. 6 (4 distinct worst cases); outlier noted |
| Automated tests | DONE | Run `pytest tests -q`; results recorded in final mission status (see `docs/REPRODUCIBILITY.md`) |
| Figures standard (600 dpi PNG/TIFF + PDF/SVG, TNR Bold, etc.) | DONE | 6 figures × 4 formats; `FIGURE-MANIFEST.csv`, `FIGURE-VALIDATION-REPORT.md`, visual inspection recorded |
| Source data/captions/manifest/data dictionary/design standard | DONE | `figures/source_data/`, `CAPTIONS.md`, `FIGURE-MANIFEST.csv`, `DATA-DICTIONARY.md`, `FIGURE-DESIGN-STANDARD.md` |
| Scientific methodology, assumptions, limitations | DONE | `docs/METHODOLOGY.md`, `docs/LIMITATIONS_AND_ASSUMPTIONS.md` |
| Reproduction instructions | DONE | `README.md`, `docs/REPRODUCIBILITY.md`, `run.py` |
| Notebook/walkthrough | DONE | `notebooks/force_curve_reconstruction_walkthrough.ipynb` (executed) |
| 1–2 page project summary draft | DRAFT READY | `submission/PROJECT_SUMMARY.md` — needs human review for final competition formatting |
| Two-minute demonstration script | DRAFT READY | `submission/DEMO_SCRIPT_2MIN.md` — video NOT recorded |
| Poster (internal mandatory deliverable, ISO A0) | PRODUCED SEPARATELY | See mission poster deliverables; not part of public code submission |
| Raw dataset redistribution permission | NOT ESTABLISHED | Do not upload raw NHF or derived data assets publicly without user/organizer confirmation |
| Public code repository/package | PENDING HUMAN | Local git/package ready; user confirmation needed on public release and repo destination |
| Official competition form submission | NOT DONE (human only) | Not attempted by agent |
| Portable AFM TRIAD app | CONDITIONAL | Not required for this standalone challenge; engine ready for reuse if platform passes gate |
