# Modeling Time-Dependent Thermal Drift and Raster-Scan Distortion in Atomic Force Microscopy

**Official Challenge 2.10:** “When Heat Bends the Image: A Digital Twin of Thermal Drift in Atomic Force Microscopy” (Denis Alikin, University of Aveiro)  
**Team:** MTC  
**Scope:** runnable, documented, tested, synthetic four-node thermal RC digital twin of AFM thermal drift and raster-scan distortion.  
**Status:** IMPLEMENTED · TESTED (27 pytest tests) · SCIENTIFICALLY EVALUATED WITHIN SYNTHETIC SCOPE ONLY.  
**Integrity statement:** all model parameters are **illustrative assumptions**, not calibrated measurements. No experimental AFM data were used. No claim of experimental calibration is made. No deep learning or paid API/model was used.

![Methodology diagram](figures/fig01_methodology_diagram.png)

*Figure 1 (methodology schematic, not data). All nine scientific figures are available as 600 dpi PNG/TIFF plus PDF/SVG in [`figures/`](figures/).*

---

## 1. What the digital twin does

The twin connects a **prescribed stage-heating programme** (separate JSON from the model) to:

1. **Four internal thermal states** — heater/stage, sample+holder, scanner/cantilever environment and ambient enclosure — with four distinct thermal time constants (7.73, 13.11, 108.23 and 495.05 s).
2. **Four virtual sample-holder temperature sensors** (convex node-weight mixtures) with additive stationary AR(1) zero-mean readout noise. Noise enters sensor readings only and does **not** feed back into states or drift.
3. **Time-dependent relative tip–sample displacement** `d(t) = B θ(t)` with explicit units: x, y in µm; z in nm; effective coefficients in µm/K. Sign convention: `d = u_surface − u_tip`; positive `dx`, `dy` shift apparent features toward +x/+y; positive `dz` raises apparent topography.
4. **A timed trace-only raster scan** (256×256 px, 4×4 µm², 2 ms pixel dwell, 4 ms flyback, line 0.516 s, total 132.096 s) over a deterministic synthetic reference surface, with cubic-spline apparent-coordinate sampling:

   `z_dist(x, y, t) = z_ref(x − dx(t), y − dy(t)) + dz(t)`

5. **Scenario and validation outputs**: nominal heat–hold–cool run, a **separate held-out programme** never used for setup/selection, heating-rate and hold-duration sweeps, plateau-continuation evidence, and numerical/imaging validation.

The main physical finding demonstrated is that **drift continues while the programmed stage temperature is flat**. During the nominal 300 s hold, internal nodes are not in equilibrium: holder temperature rises from 30.52 to 34.84 °C, and apparent z drift continues from 110.15 to 166.96 nm (+56.81 nm). At hold onset + 20 s, the stage node is 36.06 °C (92.2% of the 25→37 °C step; 0.94 °C below setpoint) yet the drift rate is still `dz/dt = +0.455 nm/s`, `dx/dt = +0.753 nm/s`, `dy/dt = +0.589 nm/s`.

### Key actual results (from executed runs; see `results/`)

| Scenario | Peak \|dx\| (µm) | Peak \|dy\| (µm) | Peak \|dz\| (nm) | Hold Δdz (nm) | Image RMSE (nm) | Image mean bias (nm) | Phase-correlation shift (px) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Nominal (heat 3 °C/min → 37 °C, hold 300 s; scan 110–242.1 s) | 0.2140 | 0.1644 | 166.99 | +56.81 | 74.68 | +70.89 | (+4.90, +3.23) |
| Held-out (heat 5 °C/min → 40 °C, hold 360 s; scan 140–272.1 s) | 0.2695 | 0.2069 | 210.20 | +88.55 | 138.67 | +135.53 | (+10.38, +8.03) |

| Sweep | Condition | Hold Δdz (nm) | dz rate at hold+10 s (nm/s) | Image RMSE (nm) | Recovered \|shift\| (px) |
| --- | --- | ---: | ---: | ---: | ---: |
| Heating rate (25→37 °C, 300 s hold; scan starts hold+5 s) | 1.5 °C/min | 31.60 | 0.284 | 151.4 | 16.0 |
| | 3.0 °C/min | 56.81 | 0.512 | 137.0 | 14.9 |
| | 6.0 °C/min | 85.33 | 0.771 | 121.3 | 12.2 |
| Hold duration (3 °C/min; common scan starts at 330 s) | 60 s | 25.79 | 0.512 | 125.0 | 15.0 |
| | 180 s | 49.05 | 0.512 | 153.5 | 17.0 |
| | 300 s | 56.81 | 0.512 | 154.5 | 17.0 |
| | 600 s | 60.57 | 0.512 | 154.5 | 17.0 |

Interpretation notes:

- **Heating rate:** faster heating strongly increases *hold-phase drift rate* (`0.284 → 0.771 nm/s` at hold+10 s) and *hold-integrated* vertical drift (`31.60 → 85.33 nm`), but decreases the early-plateau image RMSE in this design because the slower internal nodes lag further behind at the fixed scan start (`hold + 5 s`), giving smaller absolute displacement during that early-plateau scan.
- **Hold duration:** with a common scan window at 330 s, the 60 s-hold scan explores cooling, the 180 s-hold scan changes thermal phase, and 300 s/600 s holds are still in the same early-hold state during 330–462 s, so their scanned images are identical (negative-result nuance). Longer holds still increase the later peak and total hold drift (`peak |dz| 166.99 → 170.72 nm`, hold Δdz `56.81 → 60.57 nm`).
- **Held-out programme:** stronger heating and a higher/longer hold increase every drift and image-error metric under the same frozen model parameters.

---

## 2. Official requirement coverage checklist

Status codes: **IMPL** = implemented; **TEST** = covered by automated pytest; **EVAL-SYN** = scientifically evaluated within synthetic scope; **DOC** = documented; **HUMAN** = human-only action not performed here.

| Official requirement (brief / PDF) | Status | Evidence / location |
| --- | --- | --- |
| Runnable, documented, executable digital twin from stage-heating programme to time-dependent tip–sample displacement | IMPL, TEST, EVAL-SYN, DOC | `run.py`, `src/thermal_drift/`, `results/nominal_timeseries.csv`, `docs/01_methodology.md` |
| Physically interpretable reduced model (multi-time-constant state-space / RC network) | IMPL, DOC | 4-node RC network, exact piecewise-linear matrix-exponential propagation, τ = 7.73/13.11/108.23/495.05 s; `src/thermal_drift/thermal.py` |
| Connect to x, y, z drift with explicit units and defensible signs | IMPL, TEST, DOC | `B` matrix in µm/K; z reported in nm; `src/thermal_drift/mechanics.py`; `tests/test_thermal.py`; figure 4 |
| Simulate readings of up to four temperature sensors on the sample holder, state noise model | IMPL, TEST, EVAL-SYN, DOC | 4 holder channels S1–S4 with convex node weights and stationary AR(1) noise (σ = 0.018–0.030 °C, ρ = 0.88–0.95); `results/nominal_sensors.csv`; figure 3 |
| Plot internal thermal states | IMPL, EVAL-SYN | `figures/fig02_temperature_programme_internal_states.*` |
| Plot virtual sensor readings | IMPL, EVAL-SYN | `figures/fig03_virtual_sensor_readings.*` |
| Plot x, y, z displacement over time | IMPL, EVAL-SYN | `figures/fig04_xyz_displacement.*` |
| Reference height map and timed raster trajectory | IMPL, TEST, DOC | Deterministic synthetic surface (`configs/scan.json`) and 256×256 trace-only geometry with explicit pixel-centre timestamps; `src/thermal_drift/surface.py`, `raster.py` |
| Generate at least one distorted scan showing lateral shift and vertical height change | IMPL, TEST, EVAL-SYN | Nominal scan `figures/fig05_reference_vs_distorted_maps.*`; held-out scan `fig07_*` |
| Second run with heating programme not used to select model parameters / kept separate from setup | IMPL, TEST, EVAL-SYN, DOC | `configs/programmes/heldout.json` (5 °C/min → 40 °C, hold 360 s); `run.py --all` executes it separately; `figures/fig07_*`; `docs/02_assumptions_and_limitations.md` |
| Demonstrate effect of important parameters or heating programme (heating rate, hold duration) | IMPL, TEST, EVAL-SYN | `configs/sweeps.json`, 7 sweep programme files, `results/sweep_*_metrics.csv`, `figures/fig06_parameter_sweeps.*` |
| Explain and demonstrate continued drift during plateau | IMPL, TEST, EVAL-SYN, DOC | `results/nominal_summary.json` (thermal/drift hold metrics), `figures/fig08_plateau_continued_drift.*`, `docs/01_methodology.md` §6 |
| State represented components/effects, assumed/calibrated parameters, sensor-noise entry; no false calibration claim | DOC | `README.md`, `docs/01_methodology.md`, `docs/02_assumptions_and_limitations.md`, config `metadata` |
| Model parameters separate from temperature programme; CLI accepts `--model-config` and `--programme` independently | IMPL, TEST | `configs/model.json` vs `configs/programmes/*.json`; `run.py`; `tests/test_configs.py`, `tests/test_pipeline.py` |
| Zero excitation → zero drift; zero-drift raster = reference; equilibrium matches steady state; plateau continuation; numerical consistency vs ODE solver; units/signs; injection recovery; held-out | IMPL, TEST, EVAL-SYN | `tests/` (27 tests), `results/validation_summary.json`, `figures/fig09_model_validation_and_limitations.*`, `docs/04_validation_report.md` |
| Minimal scope: no full AFM instrument twin, no deep learning, synthetic inputs expected | DOC | Scope enforced throughout; explicitly stated in every figure caption and summary |
| Repeat heating–cooling cycle (PDF “if possible”) | Not implemented (scope freeze) | Not required; noted as limitation/extension in `docs/02_assumptions_and_limitations.md` |
| Optional extensions (sensor placement, hidden drift, correction, surrogate) | Not implemented (scope freeze) | Explicitly out of scope; noted as future work |

**Added mandatory figure/export directive coverage** (all verified programmatically and by image inspection):

- White background, Times New Roman Bold (found at `C:\Windows\Fonts\timesbd.ttf`; fallback not needed), four-sided plot frames, consistent `(a)`, `(b)`, … labels, units, scientific notation, scale bars, consistent palette: `figures/FIGURE-DESIGN-STANDARD.md`.
- Every one of the 9 figures exported as **PNG + TIFF at 600 dpi** and **PDF + SVG**: 36 files in `figures/`, verified with Pillow/TIFF tags, pypdf and SVG XML parsing (`figures/FIGURE-VALIDATION-REPORT.md`).
- Methodology schematic (drawn with matplotlib, clearly labelled “Methodology diagram (schematic, not data)”), thermal/sensor/XYZ/scan/held-out/sweep/plateau/validation-limitations coverage: figures 1–9.
- Reproducible figure scripts (`scripts/generate_figures.py`, `scripts/validate_figures.py`, `src/thermal_drift/plotting.py`), plot-ready source data for every figure (`results/figure_data/`), captions (`figures/FIGURE_CAPTIONS.md`), `figures/FIGURE-MANIFEST.csv`, `figures/DATA-DICTIONARY.md`, `figures/FIGURE-DESIGN-STANDARD.md`, `figures/README.md`, `figures/PROVENANCE_MAP.csv`, `figures/FIGURE-VALIDATION-REPORT.md`, and visual-inspection record `figures/VISUAL_INSPECTION_NOTES.json`.

---

## 3. Quick start and reproduction

Use the existing project virtual environment (do not install extra packages):

```powershell
cd G:\michack-afm\challenge-2.10
& 'G:\michack-afm\.venv\Scripts\python.exe' run.py --all
& 'G:\michack-afm\.venv\Scripts\python.exe' -m pytest
```

`run.py --all` runs nominal + held-out + 7 sweep conditions + validation checks, writes all tables to `results/`, plot-ready source data to `results/figure_data/`, exports all 9 figures in 4 formats to `figures/`, and writes `results/provenance.json`, `figures/FIGURE-MANIFEST.csv`, previews and the export validation report. It takes roughly one to two minutes on the provided machine (dominated by 600 dpi figure rendering and nine 256×256 scans).

### Independent single run (CLI; model and programme are independent arguments)

```powershell
& 'G:\michack-afm\.venv\Scripts\python.exe' run.py `
  --model-config configs/model.json `
  --programme configs/programmes/heldout.json `
  --scan-config configs/scan_heldout.json `
  --out-dir results/single/heldout --label heldout_run
```

Optional flags: `--scan-start-s`, `--time-step-s`, `--plot` (also exports a single-run overview in all four formats), `--fig-dir`. A scan-free run omits `--scan-config`.

### Regenerate figures from saved source data (no simulation rerun)

```powershell
& 'G:\michack-afm\.venv\Scripts\python.exe' scripts\generate_figures.py
& 'G:\michack-afm\.venv\Scripts\python.exe' scripts\validate_figures.py
```

### Engine API for reuse (AFM TRIAD and others)

```python
from thermal_drift import simulate, run_sweeps
res = simulate("configs/model.json", "configs/programmes/nominal.json", "configs/scan.json")
res.summary["drift"]["dz_peak_abs_nm"]      # 166.99 nm
res.scan.ref_nm, res.scan.distorted_nm      # 256 x 256 arrays (nm)
res.drift["dx_um"], res.drift["dy_um"], res.drift["dz_nm"]
```

CLI: `python run.py --model-config ... --programme ... [--scan-config ...] [--out-dir ...]`; full pipeline: `python run.py --all`.

---

## 4. Repository layout

```
challenge-2.10/
├── README.md                         <- this file
├── requirements.txt                  <- pinned verified versions
├── run.py                            <- CLI entry point (--all / single run)
├── pytest.ini
├── configs/
│   ├── model.json                    <- RC parameters, B coefficients, sensor/noise config
│   ├── scan.json / scan_heldout.json / scan_sweep.json
│   ├── sweeps.json                   <- sweep rules and condition list
│   └── programmes/*.json             <- 9 excitation-only programmes (nominal, heldout, 7 sweeps)
├── src/thermal_drift/
│   ├── thermal.py                    <- Programme, ThermalRCNetwork, SensorBank
│   ├── mechanics.py                  <- DriftModel (µm/K -> dx, dy µm, dz nm)
│   ├── surface.py                    <- deterministic synthetic reference surface
│   ├── raster.py                     <- timed raster, distortion, phase correlation, metrics
│   ├── pipeline.py                   <- simulate(), run_sweeps(), summaries
│   ├── validation.py                 <- independent solver, limits, injection checks
│   ├── runner.py                     <- run_all(), run_single(), provenance
│   ├── plotting.py                   <- all figure builders, 4-format export, export validator
│   └── io_utils.py
├── scripts/                          <- build_configs.py, generate_figures.py, validate_figures.py
├── tests/                            <- pytest suite (27 tests)
├── results/                          <- actual CSV/JSON tables, figure_data/, previews, provenance
├── figures/                          <- 9 figures × 4 formats + captions, manifest, docs, validation report
├── docs/                             <- methodology, assumptions/limitations, requirements mapping, validation, reproducibility
├── notebooks/walkthrough.ipynb       <- executed walkthrough notebook
├── notebooks/README.md
└── submission/
    ├── PROJECT_SUMMARY.md            <- 2-page academic poster-style draft with actual numbers
    ├── DEMO_SCRIPT_2MIN.md           <- timed 2-minute demo script
    └── SUBMISSION_CHECKLIST.md       <- done vs human-only steps
```

---

## 5. Inputs and data description (no external dataset)

- **Model config:** `configs/model.json` — 4 lumped nodes: stage (18 J/K), holder (30 J/K), scanner/cantilever env. (2 J/K), ambient enclosure (80 J/K); conductances 0.02–2.0 W/K; ambient 25.0 °C. Assumed illustrative values; no fitting.
- **Programmes:** `configs/programmes/*.json` — excitation only (`waypoints` of time_s/temperature_C, quantitative phase labels, provenance metadata). Nominal: 25→37 °C at 3 °C/min, hold 37 °C for 300 s, cool 3 °C/min, settle to 1020 s. Held-out: 25→40 °C at 5 °C/min, hold 40 °C for 360 s, cool 2.5 °C/min, settle to 1080 s.
- **Reference surface:** synthetic deterministic field in `configs/scan.json`: curved terrace step (34 nm), hexagonal lattice patch (9 nm + 4 nm pedestal, 0.24 µm period), 14 rotated Gaussian particles (28–76 nm), narrow ridge (15 nm), weak ripples (2.2 nm), seeded band-limited roughness (RMS 1.1 nm, correlation 0.035 µm, seed 20260210). Stored on a 640×640 extended grid with 2.5 µm margin; cubic `RectBivariateSpline` sampling. Not an AFM measurement.
- **Scan:** 256×256 px over 4×4 µm², trace only, 2 ms pixel dwell, 4 ms flyback, 0.516 s line time, 132.096 s total; pixel-centre timestamps `t_ij = t_start + i·(N_x·dt_pixel + t_flyback) + (j+0.5)·dt_pixel`.
- **Sensor noise:** stationary AR(1) driver seeds 1101–1104, 1 s sampling clock; realized noise std 0.0262, 0.0191, 0.0306, 0.0219 °C for S1–S4 (config σ 0.025, 0.018, 0.030, 0.022 °C).

Full model equations, parameter tables and validation details are in [`docs/01_methodology.md`](docs/01_methodology.md), [`docs/02_assumptions_and_limitations.md`](docs/02_assumptions_and_limitations.md), [`docs/04_validation_report.md`](docs/04_validation_report.md).

---

## 6. Outputs and figures

**Results (`results/`):** `nominal_timeseries.csv`, `nominal_sensors.csv`, `nominal_summary.json`, `heldout_timeseries.csv`, `heldout_sensors.csv`, `heldout_summary.json`, `sweep_heating_rate_metrics.csv`, `sweep_hold_duration_metrics.csv`, `scenario_metrics.csv`, `validation_summary.json`, `run_key_results.json`, `provenance.json`, scan metadata JSON, `figure_data/` (plot-ready CSV/JSON for figures 1–9), `figure_validation.json`, `figure_font_status.json`, `figure_previews/`.

**Figures (`figures/`):** each as `.png` (600 dpi), `.tiff` (600 dpi LZW), `.pdf` (vector text + 600-dpi raster panels where present) and `.svg` (vector text preserved):

1. `fig01_methodology_diagram` — methodology schematic (matplotlib, not AI imagery, not data).
2. `fig02_temperature_programme_internal_states` — nominal programme + four internal states, full run and hold zoom.
3. `fig03_virtual_sensor_readings` — four virtual holder sensors with AR(1) noise, full run and early-hold zoom.
4. `fig04_xyz_displacement` — x/y (µm) and z (nm) drift vs time, hold/scan shading, actual peak/hold annotations.
5. `fig05_reference_vs_distorted_maps` — reference, distorted (common scale), difference, zoom pair and reference-contour overlay.
6. `fig06_parameter_sweeps` — heating-rate and hold-duration sweeps: drift curves, image RMSE, recovered vs applied lateral shift.
7. `fig07_heldout_programme_evaluation` — held-out thermal states, x/y/z drift, reference/distorted/difference maps.
8. `fig08_plateau_continued_drift` — hold-phase evidence: flat programme vs rising internal nodes, displacement nm, drift rates.
9. `fig09_model_validation_and_limitations` — DOP853 error series, injection recovery overlay, residual/tolerance checks, explicit scope/limitations.

See [`figures/FIGURE_CAPTIONS.md`](figures/FIGURE_CAPTIONS.md), [`figures/FIGURE-MANIFEST.csv`](figures/FIGURE-MANIFEST.csv), [`figures/FIGURE-VALIDATION-REPORT.md`](figures/FIGURE-VALIDATION-REPORT.md) and [`figures/README.md`](figures/README.md).

---

## 7. Validation summary (actual numbers)

| Check | Result | Tolerance | Status |
| --- | ---: | ---: | --- |
| Zero excitation → max displacement | 0.0 | < 1e-12 | PASS |
| Long-time constant-T equilibrium residual (t = 7425.8 s) | 2.22e-6 °C | < 1e-5 °C | PASS |
| expm piecewise-linear vs independent DOP853 (2041 times): max \|ΔT\| | 1.84e-9 °C | < 1e-6 °C | PASS |
| Same: max \|Δz\| | 1.63e-8 nm | < 1e-3 nm | PASS |
| Output-step invariance (2, 1, 0.5, 0.25 s): max \|Δz\| | 3.57e-12 nm | < 1e-6 nm | PASS |
| Known injection (+3.50, −2.00) px / +18.00 nm: recovered | (+3.709, −2.039) px / +18.000 nm | ±0.35 px / ±0.05 nm | PASS |
| Injection errors | 0.209, 0.039 px / ~0 nm | as above | PASS |
| Automated tests | **27 passed** (pytest; latest 19.5 s, observed ≈11–20 s) | — | PASS |
| Figure export checks | **9 figures × 4 formats = 36 files PASS** | actual format/DPI/vector checks | PASS |

These checks establish numerical/procedural correctness on synthetic inputs; they are **not** experimental validation.

---

## 8. Limitations (explicit)

- Linear four-node RC network with constant parameters; no spatial gradients, FEM geometry, temperature-dependent material properties, or radiative nonlinearities.
- All thermal/mechanical/sensor parameters are illustrative assumptions; **no experimental calibration or fitting** was performed.
- Sensor noise is additive stationary AR(1) readout noise only, no drift/state feedback, no quantization or sensor lag beyond convex mixing; virtual sensor weights are assumed.
- Reference topography is synthetic and deterministic; no external AFM dataset was used.
- Raster trajectory is trace-only with flyback; no PI feedback loop, scanner resonance, creep/hysteresis, tip–sample force physics, or setpoint control. The twin is a reduced thermal-drift/scan-distortion model, not a full AFM instrument twin.
- The held-out programme tests generalisation only within this synthetic model; it cannot establish real-instrument predictive accuracy.
- Optional repeat-cycle and correction/sensor-placement extensions were not implemented under the scope freeze.
- Rendering images use `interpolation='nearest'`; 600 dpi canvas text/lines are vector-rendered, raster map panels embedded in PDF/SVG at 600 dpi.

---

## 9. References

1. D. Alikin, Challenge 2.10 brief: “When Heat Bends the Image: A Digital Twin of Thermal Drift in Atomic Force Microscopy”, Microscopy Hackathon 3, University of Aveiro (official `2.10_README.md` and `ThermalDrift.pdf`).
2. M. Dickbreder et al., “unDrift: A versatile software for fast offline SPM image drift correction”, *Beilstein J. Nanotechnol.* 14 (2023). DOI: 10.3762/bjnano.14.101.
3. C. Ophus et al., “Correcting nonlinear drift distortion of scanning probe and scanning transmission electron microscopies from image pairs with orthogonal scan directions”, *Ultramicroscopy* (2016). DOI: 10.1016/j.ultramic.2015.12.002.
4. A. Degenhardt et al., “Correction method for 3D non-linear drift distortions in atomic force microscopy raster measurements”, *Meas. Sci. Technol.* (2022). DOI: 10.1088/1361-6501/ac9992.
5. P. Bacher and H. Madsen, “Identifying suitable models for the heat dynamics of buildings”, *Energy Build.* (2011). DOI: 10.1016/j.enbuild.2011.02.005.
6. R. Gebhardt et al., “High precision grey-box model for compensation of thermal errors on five-axis machines”, *CIRP Ann.* (2014). DOI: 10.1016/j.cirp.2014.03.029.
7. J. Salmons et al., “Correction of distortion due to thermal drift in scanning probe microscopy”, *Ultramicroscopy* (2010). DOI: 10.1016/j.ultramic.2010.01.006.
8. A. Mosse et al., “Predictive drift compensation of multi-frame STEM via live scan modification”, *Ultramicroscopy* (2026). DOI: 10.1016/j.ultramic.2026.114416.

*(Only the official brief was required for this implementation; the listed works are context from the brief and were not needed for network access.)*
