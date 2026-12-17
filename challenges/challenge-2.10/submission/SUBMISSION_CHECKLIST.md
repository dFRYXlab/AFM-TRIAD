# Submission Checklist — Challenge 2.10 (team MTC)

**Project:** Modeling Time-Dependent Thermal Drift and Raster-Scan Distortion in Atomic Force Microscopy  
**Directory:** `G:\michack-afm\challenge-2.10\`  
**Last verified:** final full pipeline + pytest + export verification (see `docs/04_validation_report.md`, `figures/FIGURE-VALIDATION-REPORT.md`).

Legend: **DONE** = present and verified locally; **HUMAN** = requires a person / external platform and was **NOT performed** in this workstream.

---

## 1. Core scientific and software deliverables

| Item | Status | Evidence / note |
| --- | :---: | --- |
| Scientific implementation (`src/thermal_drift/`) | DONE | thermal RC, mechanics, synthetic surface, raster/metrics, pipeline, validation, runner, plotting, I/O |
| CLI entry point `run.py` with `--all` and independent `--model-config` / `--programme` | DONE | Nominal/held-out/sweeps full run passes; CLI single-run tested via subprocess; `--scan-config`, `--scan-start-s`, `--out-dir`, `--label`, `--plot` supported |
| Separate model config vs programme configs | DONE | `configs/model.json`; 9 files in `configs/programmes/`; enforced by config tests |
| Nominal programme (heat, hold, cool) | DONE | `configs/programmes/nominal.json`; run executed |
| Separate held-out programme never used for setup/selection | DONE | `configs/programmes/heldout.json`; independent run executed; absent from sweeps; no fitting/calibration code exists |
| Heating-rate sweep (1.5, 3.0, 6.0 °C/min) | DONE | 3 programme files + `configs/sweeps.json`; results & figure 6 |
| Hold-duration sweep (60, 180, 300, 600 s) | DONE | 4 programme files + `configs/sweeps.json`; results & figure 6 |
| Timed raster trajectory and smooth interpolation | DONE | 256×256 trace-only, explicit pixel-centre timestamps, cubic spline; tested |
| Deterministic synthetic reference height map | DONE | Step + lattice + 14 particles + ridge + ripples + seeded roughness; `configs/scan.json` |
| Virtual readings of 4 sample-holder sensors + noise model | DONE | Convex node weights + stationary AR(1) readout noise; tested; figure 3 |
| x, y, z displacement with units and sign conventions | DONE | µm (x,y), nm (z), µm/K coefficients; figures 4, 7, 8; tested |
| Plateau continued-drift demonstration | DONE | +56.81 nm hold Δdz; +0.455 nm/s dz/dt at hold+20 s; figure 8; tests |

---

## 2. Results and documentation deliverables

| Item | Status | Evidence |
| --- | :---: | --- |
| Results tables with actual computed numbers | DONE | `results/nominal_timeseries.csv`, `nominal_sensors.csv`, `nominal_summary.json`, `heldout_*`, `sweep_*_metrics.csv`, `scenario_metrics.csv`, `validation_summary.json`, `run_key_results.json` |
| Provenance and checksums | DONE | `results/provenance.json`, `figures/FIGURE-MANIFEST.csv`, `results/figure_validation.json` |
| `README.md` with requirement coverage, quick start, inputs, limitations | DONE | `README.md` |
| Methodology document | DONE | `docs/01_methodology.md` |
| Assumptions and limitations document | DONE | `docs/02_assumptions_and_limitations.md` |
| Requirements mapping | DONE | `docs/03_requirements_mapping.md` |
| Validation report | DONE | `docs/04_validation_report.md` |
| Reproducibility guide | DONE | `docs/05_reproducibility.md` |
| Pinned requirements | DONE | `requirements.txt` (verified environment versions; no packages installed) |
| Executed walkthrough notebook | DONE | `notebooks/walkthrough.ipynb` (executed with nbclient; see `notebooks/README.md`) |
| Poster-style 2-page project summary with actual numbers | DONE | `submission/PROJECT_SUMMARY.md` |
| 2-minute demo script | DONE | `submission/DEMO_SCRIPT_2MIN.md` |
| Submission checklist (this file) | DONE | `submission/SUBMISSION_CHECKLIST.md` |

---

## 3. Mandatory figure / export directive deliverables

| Item | Status | Verification |
| --- | :---: | --- |
| 9 scientific figures covering methodology, thermal/sensors, XYZ, maps, sweeps, held-out, plateau, validation/limitations | DONE | `figures/fig01…fig09`; all generated from actual data |
| Every figure as PNG + TIFF at 600 dpi | DONE | Pillow read-back: PNG DPI 600×600; TIFF X/Y resolution tags = 600, ResolutionUnit = 2 (inch), LZW; table in `figures/FIGURE-VALIDATION-REPORT.md` §2 |
| Every figure as PDF + SVG with vector text | DONE | pypdf: 1 page, extractable text, Times New Roman font mention; SVG XML: vector `<text>`, embedded `<image>` only for map panels; table in report §2 |
| White background; Times New Roman Bold (checked; no fallback needed) | DONE | `results/figure_font_status.json`: Times New Roman at `C:\Windows\Fonts\times.ttf`, bold at `timesbd.ttf`, `fallback_used: false` |
| Four-sided frames, panel labels `(a)`, `(b)`, …, units, scale bars, consistent palette, no overlaps/clipping | DONE | Inspected after fixes; `figures/VISUAL_INSPECTION_NOTES.json`; report §6 |
| Methodology flow diagram generated in matplotlib, clearly labelled schematic not AI imagery | DONE | Fig 1 + `results/figure_data/fig01_methodology_source.json` |
| Plot-ready CSV/JSON source data for every figure | DONE | 18 files in `results/figure_data/`; mapping in `figures/PROVENANCE_MAP.csv` and manifest |
| Reproducible figure script(s) | DONE | `scripts/generate_figures.py`, `scripts/validate_figures.py`, `src/thermal_drift/plotting.py` |
| `FIGURE-MANIFEST.csv` with checksum/size/provenance | DONE | 36 data rows in `figures/FIGURE-MANIFEST.csv` |
| Publication-quality captions | DONE | `figures/FIGURE_CAPTIONS.md` |
| `DATA-DICTIONARY.md` | DONE | `figures/DATA-DICTIONARY.md` |
| `FIGURE-DESIGN-STANDARD.md` | DONE | `figures/FIGURE-DESIGN-STANDARD.md` |
| `figures/README.md` | DONE | `figures/README.md` |
| `FIGURE-VALIDATION-REPORT.md` with visual inspection record | DONE | `figures/FIGURE-VALIDATION-REPORT.md` §6 + `figures/VISUAL_INSPECTION_NOTES.json` |
| Actual visual inspection with image-read tool (not only code) | DONE | Previews derived from final exported PNGs inspected via image-read; issues fixed and re-inspected; notes JSON records observations/status |
| All numerical values from executed code; no fabricated numbers | DONE | Every figure source CSV/JSON written by runner from simulation; README summary values match `run_key_results.json` |

---

## 4. Verification runs (local, actual)

| Check | Command | Result |
| --- | --- | --- |
| Full pipeline | `G:\michack-afm\.venv\Scripts\python.exe run.py --all` | Completed; nominal/held-out/sweeps/validation pass; 36 figure files pass export checks |
| Automated tests | `G:\michack-afm\.venv\Scripts\python.exe -m pytest` | **27 passed** (latest run 19.49 s; observed ≈11–20 s); zero failed/error/skipped |
| Figure export validator | `G:\michack-afm\.venv\Scripts\python.exe scripts\validate_figures.py` | 9 figures, 36 files, PASS |
| Independent figures regeneration from source data | `G:\michack-afm\.venv\Scripts\python.exe scripts\generate_figures.py` | Generated 9 figures, export validation pass |
| Single-run CLI (held-out) | `python run.py --model-config configs/model.json --programme configs/programmes/heldout.json --scan-config configs/scan_heldout.json --out-dir results/single/heldout --label heldout_run` | Tested in pytest on 128×128 test scan; full config supported |
| Local git commit | `git init` + one commit inside `challenge-2.10` | DONE after final verification; local repository only; **no remote, no push** |

*Note: the definitive verification logs are the commands above, `results/provenance.json`, and `docs/04_validation_report.md`. The final local pytest run was 27 passed in 19.49 s (observed ≈11–20 s across runs).*

---

## 5. Human-only steps NOT performed (do not claim as done)

| Step | Status | Owner action |
| --- | :---: | --- |
| Record 2-minute demo video / screen capture | **NOT DONE** | Use `submission/DEMO_SCRIPT_2MIN.md`; confirm audio, captions, platform length limit |
| Upload/present poster or project summary on official platform | **NOT DONE** | Convert `submission/PROJECT_SUMMARY.md` to required poster format/template if needed |
| Official submission form / portal entry | **NOT DONE** | Submit links/files before deadline; keep confirmation |
| Add full author names, affiliations, contact and acknowledgements | **HUMAN** | Only team label “MTC” is recorded here; confirm with team |
| Check official competition rules on AI-assistance disclosure and figure format | **HUMAN** | Declare tooling/assistance exactly as required |
| External repository push / publication | **NOT DONE** | Not requested; no push performed |
| Experimental validation (if ever pursued) | **NOT DONE / OUT OF SCOPE** | Would require real AFM measurements and calibration; not claimed |

---

## 6. Known caveats to mention honestly in submission

- Model is synthetic/reduced and **not experimentally calibrated**; parameters are illustrative assumptions.
- No full AFM instrument twin, no deep learning.
- Repeat heat–cool cycle and optional sensor-placement/correction extensions were not implemented.
- Time-varying scan distortion is not a uniform translation; phase-correlation shift differs from pixel-time mean applied drift (reported explicitly).
- In the hold-duration sweep, 300 s and 600 s holds give identical early-hold scanned images at the common 330 s scan start; later peak/hold drift still differs.
- In the heating-rate sweep, faster heating increases hold drift rate/change but lowers early-plateau image RMSE at the fixed scan start due to larger thermal lag.
- No video recorded; no form submitted; no remote push.
- Files outside `G:\michack-afm\challenge-2.10\` were only read (official brief and shared venv); no other project directory was modified.
