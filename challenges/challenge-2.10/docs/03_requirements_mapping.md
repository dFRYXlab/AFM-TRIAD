# Requirements Mapping — Challenge 2.10 (team MTC)

**Status legend**

- **IMPL** — implemented in repository code/config.
- **TEST** — verified by automated pytest tests (27 passed; see §4 and `docs/04_validation_report.md`).
- **EVAL-SYN** — evaluated with executed synthetic runs; actual numbers in `results/`.
- **DOC** — documented with assumptions, units and limitations.
- **HUMAN** — human-only step not performed by this workstream.
- **NOT IN SCOPE** — intentionally excluded by scope freeze; not claimed.

All scientific claims are limited to **synthetic scope with illustrative assumed parameters; no experimental calibration**.

---

## 1. Official challenge brief (`execution-tracking/official/2.10_README.md` and `ThermalDrift.pdf`, pages 1–3)

| # | Requirement / question from official brief | Status | Where evidenced |
| ---: | --- | --- | --- |
| 1 | Runnable, documented, executable digital twin connecting prescribed stage-heating programme to time-dependent relative tip–sample displacement | IMPL, TEST, EVAL-SYN, DOC | `run.py --all`; `src/thermal_drift/`; `results/nominal_timeseries.csv`; `docs/01_methodology.md` |
| 2 | Reduced interpretable thermal model (RC network / small state-space / reduced thermomechanical) — no detailed FEM required | IMPL, DOC | 4-node RC network in `configs/model.json`, `src/thermal_drift/thermal.py`; τ = 7.725, 13.114, 108.225, 495.054 s |
| 3 | Predict relative displacement in X, Y, Z | IMPL, TEST, EVAL-SYN | `B θ(t)` in `mechanics.py`; x/y µm, z nm; `figures/fig04_xyz_displacement.*`; peaks nominal 0.2140 µm / 0.1644 µm / 166.99 nm |
| 4 | Simulate readings of up to four temperature sensors on the sample holder | IMPL, TEST, EVAL-SYN | 4 holder channels S1–S4 (`configs/model.json` sensors; `SensorBank`); `results/nominal_sensors.csv`; `figures/fig03_virtual_sensor_readings.*` |
| 5 | State how sensor noise enters | IMPL, TEST, DOC | Stationary zero-mean AR(1) additive readout noise; σ 0.018–0.030 °C, ρ 0.88–0.95; readout only, no feedback; `docs/01_methodology.md` §4; `tests/test_thermal.py` |
| 6 | State represented components/effects, assumed/calibrated parameters | DOC | `docs/01_methodology.md` §1–3; `docs/02_assumptions_and_limitations.md` §2–4; config `metadata` |
| 7 | No claim of experimental calibration without measurements | DOC | Integrity statements in README, all figure captions/report, config metadata (`calibration: none`, `parameter_status` assumed) |
| 8 | Plot internal thermal states | IMPL, EVAL-SYN | `figures/fig02_temperature_programme_internal_states.*`; source `results/figure_data/fig02_thermal_timeseries.csv` |
| 9 | Simulate and plot virtual sensor readings | IMPL, TEST, EVAL-SYN | `figures/fig03_virtual_sensor_readings.*`; source `fig03_virtual_sensors.csv` |
| 10 | Plot X, Y, Z drift components over time | IMPL, EVAL-SYN | `figures/fig04_xyz_displacement.*`; source `fig04_xyz_displacement.csv` |
| 11 | Generate at least one distorted scan from reference height map and timed raster trajectory | IMPL, TEST, EVAL-SYN | Nominal 256×256 trace scan 110–242.096 s: `figures/fig05_reference_vs_distorted_maps.*`; `raster.py`, `surface.py`; zero-drift test passes |
| 12 | Side-by-side reference and distorted maps showing lateral shift and vertical height change | IMPL, EVAL-SYN | Figure 5 panels (a)–(f): common-scale maps, difference map, zoom pair, reference-contour overlay; actual RMSE 74.68 nm, mean bias +70.89 nm, recovered shift (+4.90, +3.23) px |
| 13 | Timed raster with explicit line time, total scan time, pixel timestamps, return/flyback, smooth interpolation | IMPL, TEST, DOC | 256×256, 4×4 µm², 2 ms dwell, 4 ms flyback, line 0.516 s, total 132.096 s, pixel-centre `t_ij`; cubic `RectBivariateSpline`; `tests/test_raster.py::test_timed_raster_trajectory_definition` |
| 14 | State sign convention so positive drift corresponds to a stated apparent shift | IMPL, TEST, DOC | `d = u_surface − u_tip`; `z_dist(x,y) = z_ref(x−dx, y−dy) + dz`; positive dx/dy shifts features +x/+y; positive dz raises height; tested including negative injection |
| 15 | Second run with heating programme not used to select model parameters / kept separate from setup | IMPL, TEST, EVAL-SYN, DOC | `configs/programmes/heldout.json` (5 °C/min → 40 °C, hold 360 s, cool 2.5 °C/min); CLI separate `--programme`; `figures/fig07_heldout_programme_evaluation.*`; tests enforce no model params in programmes and absent from sweeps |
| 16 | Demonstrate how output changes when important parameters or heating programme change (heating rate, hold duration) | IMPL, TEST, EVAL-SYN | `configs/sweeps.json`, 7 sweep programme files; `results/sweep_heating_rate_metrics.csv`, `sweep_hold_duration_metrics.csv`; `figures/fig06_parameter_sweeps.*`; actual numbers in README §1 |
| 17 | Explain why drift continues during a plateau / demonstrate continued drift after stage reaches plateau | IMPL, TEST, EVAL-SYN, DOC | `docs/01_methodology.md` §6; `docs/02_assumptions_and_limitations.md`; `figures/fig08_plateau_continued_drift.*`; nominal hold Δdz +56.81 nm; dz/dt +0.455 nm/s at hold+20 s with stage 36.06 °C (92.2% of step); `tests/test_thermal.py` |
| 18 | Model parameters in separate config from temperature programme; CLI accepts `--model-config` and `--programme` independently | IMPL, TEST, DOC | `configs/model.json`; `configs/programmes/*.json`; `run.py`; `tests/test_configs.py`, `tests/test_pipeline.py` |
| 19 | At least nominal heat/hold/cool, separate held-out, sweep of heating rates and hold durations | IMPL, TEST, EVAL-SYN | 9 programme JSONs: nominal, heldout, sweep_rate_1p5/3p0/6p0, sweep_hold_060/180/300/600; `tests/test_configs.py` |
| 20 | Zero excitation → zero displacement | IMPL, TEST | 0.0 actual; `tests/test_thermal.py::test_zero_excitation_gives_zero_displacement_and_zero_rates`; validation summary |
| 21 | Zero-drift raster reconstruction equals reference within tolerance | IMPL, TEST | max abs error <1e-9 nm; `tests/test_raster.py::test_zero_drift_reconstruction_equals_reference` |
| 22 | Thermal equilibrium matches steady-state solution for constant ambient/heater | IMPL, TEST | Residual 2.22e-6 °C at t = 15 τ_slow; `tests/test_thermal.py::test_long_time_constant_heating_reaches_analytical_equilibrium` |
| 23 | Numerical consistency: piecewise-linear matrix exponential vs independent ODE solver and time-step sensitivity | IMPL, TEST | DOP853 max \|ΔT\| 1.84e-9 °C, max \|Δz\| 1.63e-8 nm; output-step invariance max \|Δz\| 3.57e-12 nm; `tests/test_thermal.py` |
| 24 | Correct direction and units | IMPL, TEST, DOC | `tests/test_thermal.py::test_units_sign_conventions_and_linear_mapping`; `tests/test_raster.py::test_distortion_formula_sign_and_native_units` |
| 25 | Known synthetic displacement injection recovery with defined tolerance and sign | IMPL, TEST | +3.5/−2.0 px, +18 nm injected → (+3.709, −2.039) px, +18.000 nm; errors 0.209/0.039 px within ±0.35 px / ±0.05 nm; `tests/test_raster.py`, `tests/test_validation.py` |
| 26 | Repeat a heating–cooling cycle “if possible” | NOT IN SCOPE | Not implemented under scope freeze; documented future work in `docs/02_assumptions_and_limitations.md` §10 |
| 27 | Optional extensions (sensor placement, hidden drift, scan correction, surrogate) | NOT IN SCOPE | Excluded under scope freeze; documented §10 |
| 28 | No full AFM instrument twin, no deep learning; synthetic inputs allowed/expected | DOC | Scope-limited four-node thermal + linear mechanical + raster model; no deep learning; synthetic inputs described in README §5 |
| 29 | Reference height map synthetic with distinctive steps/particles/lattice/landmarks/roughness; effects visible but plausible | IMPL, EVAL-SYN, DOC | Curved step, hex lattice patch, 14 particles, ridge, ripples, seeded roughness; reference range −5.85…108.50 nm; distorted range 35.16…187.10 nm; `configs/scan.json`, `surface.py` |
| 30 | Primary script or notebook, reproducible | IMPL, TEST, EVAL-SYN | `run.py` primary; executed bonus notebook `notebooks/walkthrough.ipynb`; `docs/05_reproducibility.md` |
| 31 | Poster-style project summary, demo script, submission checklist with honest human-only steps | DOC, HUMAN | `submission/PROJECT_SUMMARY.md`, `DEMO_SCRIPT_2MIN.md`, `SUBMISSION_CHECKLIST.md` (no claim of video recording or form submission) |

---

## 2. Additional mandatory figure / export directive

| Directive item | Status | Evidence / actual verification |
| --- | --- | --- |
| White background; Times New Roman Bold wherever available (check availability, record fallback) | IMPL, VERIFIED | `configure_style()` checks `font_manager.findfont`; Times New Roman found at `C:\Windows\Fonts\times.ttf` and bold at `C:\Windows\Fonts\timesbd.ttf`; fallback not used; recorded in `results/figure_font_status.json`, `figures/FIGURE-VALIDATION-REPORT.md` |
| Four-sided plot frames; consistent panel labels `(a)`, `(b)`, …; scientific notation; units; scale bars; meaningful palette; no overlaps/clipping | IMPL, INSPECTED | `plotting.py` `_finish_axes`, `_panel_label`, `_scale_bar`; figures visually inspected (see §3); `figures/FIGURE-DESIGN-STANDARD.md` |
| Every mandatory scientific figure exported PNG + TIFF at 600 DPI and PDF + SVG | IMPL, VERIFIED | 9 figures × 4 formats = 36 files in `figures/`; Pillow PNG metadata = 599.9988×599.9988 dpi (pHYs integer-px/m quantization of 600-dpi target; difference 0.0012 dpi); TIFF X/Y resolution tags = 600.0, unit tag 2 (inch), LZW compression; PDF/SVG text verification; `figures/FIGURE-MANIFEST.csv`, `results/figure_validation.json`, `figures/FIGURE-VALIDATION-REPORT.md` |
| Figure size genuinely readable at 600 DPI, not upscaled from low-res | IMPL, VERIFIED | Canvas rendered directly at 600 dpi; raster dimensions e.g. fig01 7766×3948 px, fig05 7112×5127 px (all actual dimensions in manifest); raster map panels `interpolation='nearest'`, 256×256 data resampled at 600-dpi export; no low-res upscaling |
| PDF/SVG include vector text/axes where feasible | IMPL, VERIFIED | PDF TrueType embedding `pdf.fonttype=42`, text extractable; SVG `svg.fonttype='none'`, text elements retained; raster maps embedded where present (figures 5, 7, 9b); verification table in report |
| Required coverage: (i) methodology schematic/flow diagram generated in matplotlib/SVG (not AI imagery) | IMPL, INSPECTED | Fig 1 drawn with matplotlib patches/text; labelled “Methodology diagram (schematic, not data)”; source JSON `fig01_methodology_source.json` |
| Required coverage: (ii) temperature programme + virtual sensor responses | IMPL, INSPECTED | Figs 2 and 3 |
| Required coverage: (iii) time-dependent XYZ displacement | IMPL, INSPECTED | Fig 4 (and figs 7b,c and 8b,c) |
| Required coverage: (iv) reference vs distorted maps | IMPL, INSPECTED | Figs 5 and 7 |
| Required coverage: (v) separate/held-out programme evaluation | IMPL, INSPECTED | Fig 7 |
| Required coverage: (vi) validation and limitations | IMPL, INSPECTED | Fig 8 (plateau) and fig 9 (solver error, injection recovery, residual/tolerance, limitations); sweep evidence fig 6 |
| Reproducible figure script(s) | IMPL, TESTED (manual run) | `scripts/generate_figures.py`, `scripts/validate_figures.py`, `src/thermal_drift/plotting.py`; regenerate all 9 figures + manifest + report from saved source data |
| Plot-ready CSV/JSON source data for every figure | IMPL, VERIFIED | 18 files in `results/figure_data/`; mapping in `figures/FIGURE-MANIFEST.csv` and `figures/PROVENANCE_MAP.csv`; data dictionary in `figures/DATA-DICTIONARY.md` |
| Publication-quality captions | DOC | `figures/FIGURE_CAPTIONS.md` |
| `FIGURE-MANIFEST.csv` with figure id, file, format/dpi, description, source data, script, provenance, checksum/size | IMPL, VERIFIED | 36 data rows + header in `figures/FIGURE-MANIFEST.csv` |
| `DATA-DICTIONARY.md`, `FIGURE-DESIGN-STANDARD.md`, `figures/README.md`, provenance mapping, `FIGURE-VALIDATION-REPORT.md` | DOC / IMPL | Present in `figures/`; validation report programmatically re-generated and includes visual-inspection record |
| Actual visual inspection by image-read tool (not only code) | INSPECTED | All 9 rendered previews generated from final exported 600-dpi PNGs inspected; findings/fixes recorded in `figures/VISUAL_INSPECTION_NOTES.json`; final PNG files directly opened as supported (see report §6). No unresolved overlaps/clipping after fixes |
| No fabricated numbers; plots only actual simulation outputs; negative findings/limitations where relevant | DOC | Every plotted value read from `results/figure_data/`; limitations explicit in fig 1/9 and captions; hold-duration 300/600 identical-image nuance noted; phase-shift vs applied-mean difference noted |
| Verify all mandatory files before final report; state verified DPI/formats and visual-inspection results | IMPL, HUMAN VERIFIED | Final verification log in README/docs/report; see `submission/SUBMISSION_CHECKLIST.md` |

---

## 3. Visual inspection summary (details in `figures/FIGURE-VALIDATION-REPORT.md` §6)

All nine figure previews (downscaled from actual exported PNGs) were opened and inspected. Issues found in the first rendering pass were fixed before final export:

- Fig 1: info-box text overflow/collision → lines shortened, wording compacted; final inspection clean.
- Fig 2: bottom-right note and hold-zoom annotations collided with curves → notes moved to footer, equilibrium label repositioned, arrow/box moved; final clean.
- Fig 3: full-run note and noise formula overlapped curves → footer used, formula box moved to lower right; final clean.
- Fig 5: annotation overlays on maps → local-drift box moved to lower-right of zoom, verbose overlay removed from panel (f); final clean.
- Fig 6: bar value labels overlapped in-panel legend, 600 s curve partially hidden by legend → legends for (b)/(d) moved above axes, headroom added and (c) legend moved to upper left; final clean.
- Fig 7: annotation boxes overlapped curves; large row whitespace reduced; final clean.
- Fig 8: panel (a) legend/annotation overlap and hidden programmed-T segment → direct right-margin labels used, no box over programme, minor footer/annotation cleanup; final clean.
- Fig 9: panel (d) bullet text overflowed the box; output-step check initially red due to resampling probe error (corrected to aligned probe times; now 3.57e-12 nm) → compact single-line bullets, spacing fixed; final clean and all checks green.

---

## 4. Automated test inventory (27 tests, all passing)

Command: `& 'G:\michack-afm\.venv\Scripts\python.exe' -m pytest`  
Latest result: **27 passed** (latest run 19.49 s; observed ≈11–20 s across runs; see `docs/04_validation_report.md` for run details).

| File | Tests | Focus |
| --- | ---: | --- |
| `tests/test_thermal.py` | 8 | Zero excitation, steady state, plateau continuation, units/signs/linearity, DOP853 consistency, output-step invariance, network stability/constants, sensor AR(1) noise/determinism/no feedback |
| `tests/test_raster.py` | 7 | Timed trajectory, zero-drift reconstruction, deterministic/bounded surface, distortion formula/sign/units, known injection ± signs, zero self-shift, out-of-margin error |
| `tests/test_configs.py` | 6 | Programme/model separation, all programme parsing, held-out distinctness/isolation, sweep condition values, validation errors, CLI argument independence |
| `tests/test_pipeline.py` | 4 | Simulation shapes/summary consistency, sweep end-to-end effects, CLI separate held-out run + file outputs, CLI no-argument error |
| `tests/test_validation.py` | 2 | Full validation suite pass, validator fails when tolerance intentionally too tight |
| **Total** | **27** |  |

---

## 5. Human-only / remaining steps (not claimed)

| Item | Status |
| --- | --- |
| Record 2-minute demo video | **NOT DONE** (human-only; script provided in `submission/DEMO_SCRIPT_2MIN.md`) |
| Submit project via official form / platform | **NOT DONE** (human-only; no upload, no push, no external submission performed) |
| Confirm team member names/affiliations/contact on final poster | **HUMAN** (only team “MTC” recorded) |
| Record final submission confirmation/links | **HUMAN** |
| Optional repeat-cycle extension / experimental validation | Not implemented under scope freeze; not claimed |

All code, test, figure-export and documentation checks listed as done above were executed locally within `G:\michack-afm\challenge-2.10\`; no other project directory was modified.
