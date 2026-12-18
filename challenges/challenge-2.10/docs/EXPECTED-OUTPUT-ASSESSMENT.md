# Expected Output Assessment — Challenge 2.10 (synthetic scope)

Derived from `docs/03_requirements_mapping.md` and `docs/04_validation_report.md`. All results are synthetic, with illustrative assumed parameters; no experimental calibration. "PASS" means delivered and verified in synthetic scope only.

| ID | Official requirement (abridged) | Capability | Evidence | Verification | Status | Limitation |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | Runnable digital twin: heating programme → tip–sample displacement | `run.py`, `src/thermal_drift/` | `results/nominal_timeseries.csv` | pytest (27 passed per validation report) | PASS | Synthetic only |
| 2 | Reduced interpretable thermal model | 4-node RC network, τ = 7.725/13.114/108.225/495.054 s | `configs/model.json` | `test_network_stability_and_time_constants` | PASS | Parameters assumed, not fitted |
| 3 | X, Y, Z relative displacement | Linear map d = Bθ | `figures/fig04_xyz_displacement.png` | unit/sign tests | PASS | Linear thermomechanics only |
| 4–5, 9 | Up to 4 holder sensors; state noise model; plot readings | 4 channels, AR(1) readout noise, no feedback | `figures/fig03_virtual_sensor_readings.png` | noise-statistics test | PASS | Noise parameters assumed |
| 6–7 | State components/parameters; no calibration claim | Documentation + config metadata | `docs/01_methodology.md`, `docs/02_assumptions_and_limitations.md` | doc review | PASS | — |
| 8, 10 | Plot internal states and XYZ drift | Figures 2 and 4 | `figures/fig02_*.png`, `fig04_*.png` | visual inspection notes | PASS | — |
| 11–14 | Distorted scan from timed raster; side-by-side maps; sign convention | 256×256 trace raster, cubic interpolation | `figures/fig05_reference_vs_distorted_maps.png` (RMSE 74.68 nm, bias +70.89 nm) | zero-drift and sign tests | PASS | Trace-only raster; no scanner nonlinearity |
| 15 | Held-out heating programme | `configs/programmes/heldout.json` | `figures/fig07_heldout_programme_evaluation.png` (peak dz 210.20 nm) | config-separation tests | PASS | Held-out is synthetic, not measured |
| 16, 19 | Heating-rate and hold-duration sweeps | 7 sweep programmes | `figures/fig06_parameter_sweeps.png` | `test_sweeps_run_end_to_end_with_expected_effects` | PASS | Single-factor sweeps |
| 17 | Explain/demonstrate continued drift on plateau | Multi-timescale thermal memory | `figures/fig08_plateau_continued_drift.png` (hold Δdz +56.81 nm; dz/dt +0.455 nm/s at hold+20 s) | `test_continued_drift_during_constant_temperature_plateau` | PASS | Synthetic mechanism demonstration |
| 18 | Model config separate from programme; independent CLI flags | `--model-config`, `--programme` | `tests/test_configs.py`, `tests/test_pipeline.py` | pytest | PASS | — |
| 20–25 | Zero excitation, zero-drift raster, equilibrium, ODE cross-check, units, injection recovery | Validation suite | `docs/04_validation_report.md` (DOP853 max ΔT 1.84e-9 °C) | pytest | PASS | Numerical, not experimental, validation |
| 26 | Repeat heating–cooling cycle "if possible" | — | `docs/02_assumptions_and_limitations.md` §10 | — | NOT TESTED (not in scope) | Future work |
| 27 | Optional extensions (sensor placement, hidden drift, correction, surrogate) | — | §10 | — | NOT TESTED (not in scope) | Future work |
| 28–30 | No full twin / no DL; synthetic reference surface; reproducible script | `run.py`, `notebooks/walkthrough.ipynb` | `docs/05_reproducibility.md` | pytest | PASS | — |
| 31 | Poster-style summary, demo script, checklist | `submission/` | `submission/PROJECT_SUMMARY.md` | doc review | PASS | Human submission steps not performed by this workstream |

Experimental accuracy on a real AFM: **NOT TESTED** (no measured data exist in this project).
