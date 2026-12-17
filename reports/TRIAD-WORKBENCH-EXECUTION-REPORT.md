# TRIAD Workbench Execution Report

**Application:** AFM TRIAD v1.0.0 — An Integrated Workbench for Thermal Drift Simulation, Image Quality Assessment, and Force-Curve Reconstruction  
**Report generated:** 2026-12-18 (ICT) from executed tests  
**Internal deadline:** 06:00 ICT 2026-12-18 · **Official submission deadline:** 11:59 ICT 2026-12-18  
**Final distribution:** `G:\michack-afm\deliverables\AFM-TRIAD\Portable-Release\AFM-TRIAD-Windows-x64-Portable.zip` — 94,592,853 bytes (90.2 MB); SHA-256 `01629a510b8be62506869227d27f79c0c14cf46c8388dd93a66390c346f6a9a6`; extracted 204.1 MB / 1,254 files.

## 1. System and application under test
| Item | Recorded value |
|---|---|
| Operating system | Windows 10.0.26300 (platform `Windows-10-10.0.26300-SP0`) |
| Hardware | AMD64 Family 23 Model 24 Stepping 1; 8 logical CPUs; 6.37 GB RAM |
| Environment A runtime | `G:\michack-afm\.venv\Scripts\python.exe` (Python 3.11.9, normal Windows environment) |
| Environment B runtime | Extracted portable `AFM-TRIAD.exe` (fresh path with spaces); bundled `_internal\python311.dll`, `python3.dll`, NumPy/SciPy/pandas/h5py/NSFopen loaded from inside the extracted folder (73 mapped modules recorded); PATH restricted to `C:\Windows\System32;C:\Windows`, Python/Node environment variables removed |
| Node.js | v24.15.0 installed on host, not used at runtime |
| App version / commit | 1.0.0; portable binary built from `afm-triad` sources (see release git commit in final readiness report) |
| Engines reused | `thermal_drift` (Challenge 2.10), `afm_quality` (Challenge 1.12), `force_recon` (Challenge 1.14); no scientific algorithm duplicated in platform |
| Local data handling | Server binds only 127.0.0.1; no outbound network calls; synthetic demo inputs labelled; raw datasets never bundled |

## 2. Inputs and execution protocol
1. **SIMULATE (Challenge 2.10):** synthetic nominal programme (3 °C/min, 25→37 °C, hold 300 s, cool 3 °C/min, default illustrative RC parameters, 160×160 preview raster). Synthetic inputs are the official permitted input for 2.10.
2. **ASSESS (Challenge 1.12):** actual authorized NHF file `G:\michack-afm\datasets\1.12\Albert_A_1.nhf` (22,562,562 bytes, 500×500 Forward/Backward Topography), uploaded locally through the workbench.
3. **RECONSTRUCT (Challenge 1.14):** actual authorized WaveMode NMA file `2026-10-13_11-47-28_WMNMA_WM0.8PTD_SBS-PS_SP0.06.nhf` (54,900,974 bytes, 256×256×166, Forward scan), uploaded locally; 10% retained samples, uniform mask, low-rank ridge-PCA, curve index 0.

Each environment was launched as a fresh process (Env B from a fresh extraction), monitored for process-tree CPU and peak resident memory at 0.1 s sampling, then exercised three sequential runs per module (18 benchmark requests total). Actual commands are recorded in `TRIAD-TEST-LOGS/environment_info.json`, `TRIAD-TEST-LOGS/environment_benchmark.log` and the raw JSON. After benchmarking, the workbench UI was driven interactively via the real local browser on the extracted portable app: datasets were loaded, workflows run, numerical results and figures inspected, scientific reports generated (HTML in export ZIP and openable in the UI), and exported reports opened from `TRIAD-EXPORTED-RESULTS/envB/...` (screenshots 01–13 in `TRIAD-TEST-SCREENSHOTS/`).

## 3. Results — actual measurements (3-run medians unless noted)
| Module | Environment | Launch (s, fresh) | Dataset-load ref. (s) | End-to-end API median (s) | In-app runtime median (s) | CPU median (% of all cores) | Peak RSS tree median (MB) | Export valid | Report chars |
|---|---|---:|---:|---:|---:|---:|---:|---|---:|
| SIMULATE | A | 3.63 | 0 (synthetic) | 5.55 | 5.43 | 11.9 | 181.9 | true | 3,702 |
| SIMULATE | B | 9.27 | 0 (synthetic) | 6.50 | 5.66 | 11.4 | 171.6 | true | 3,702 |
| ASSESS | A | 3.63 | 1.074 | 3.50 | 3.16 | 10.7 | 327.3 | true | 4,338 |
| ASSESS | B | 9.27 | 1.074 | 4.85 | 4.47 | 10.8 | 351.5 | true | 4,338 |
| RECONSTRUCT | A | 3.63 | 0.546 | 8.31 | not separately reported by interactive mode | 10.2 | 636.9 | true | 4,724 |
| RECONSTRUCT | B | 9.27 | 0.546 | 6.10 | not separately reported by interactive mode | 10.5 | 573.0 | true | 4,724 |

- Individual run timings include cold-cache first runs: SIMULATE A 12.49/4.98/5.55 s; B 13.53/5.78/6.50 s. ASSESS A 5.57/3.50/3.30 s; B 7.81/4.85/3.08 s. RECONSTRUCT A 8.31/4.45/8.34 s; B 3.97/7.94/6.10 s.
- Launch measured once per fresh environment in the benchmark: Environment A 3.63 s; Environment B 9.27 s to health-ready. The separate acceptance test (fresh extraction to a different path with spaces) measured 16.6 s to ready including first-run extraction/cold start.
- **Workflow meaning:** dataset loading reference times are separate direct library measurements on the same host (not inflating the app); end-to-end API time includes uploading base64 file bytes over loopback, decoding, scientific computation, figure generation, HTML report generation and response packaging. In-app runtime is the engine's own reported processing time (SIMULATE figures + twin; ASSESS engine+figures; RECONSTRUCT omits a separate runtime field in interactive mode).
- **GPU/disk:** no GPU used; disk footprint portable 90.2 MB ZIP / 204.1 MB extracted.

## 4. Functional execution coverage (all actual, no mockups)
| Requirement | Evidence | Status |
|---|---|---|
| Application launch | benchmark launches; acceptance fresh extraction; UI screenshots | PASS |
| Runtime initialisation | health endpoint `{ok:true, app:"AFM TRIAD", version:"1.0.0"}`; Env B loaded DLLs from `_internal` | PASS |
| Navigation between modules | browser interaction switched SIMULATE → ASSESS → RECONSTRUCT; all rendered | PASS |
| Actual dataset loading | `Albert_A_1.nhf` (1.12) and F01 NMA (1.14) loaded via UI file input; file name shown; scores/outputs computed | PASS |
| Input validation / error handling | 7 invalid inputs returned HTTP 400 with plain-language errors (bogus programme, hold temp below ambient, wrong extension, malformed NHF, bad fraction 0.33, curve index 9999, bad reconstruct extension) | PASS |
| Scientific computation | SIMULATE, ASSESS, RECONSTRUCT outputs generated; numerical checks in §5 | PASS |
| Interactive parameter controls | SIMULATE programme/model inputs (incl. custom programme 6 °C/min → peak |dx| changes 0.214→0.2168 µm); ASSESS synthetic demo corruption variants (clean score 79.94 → spikes 33.74); RECONSTRUCT fraction/mask/method controls (10% PCA vs 5% importance PCHIP differ; 4-method comparison table) | PASS |
| Figure generation | 4 SIMULATE figures, 1 ASSESS topography figure, 2 RECONSTRUCT figures returned as PNG data and verified; scientific figures remain separate deliverables | PASS |
| Numerical result presentation | UI result panels show actual metrics; screenshots 01, 06, 11 and exported CSVs | PASS |
| Scientific report generation | HTML report generated in-app per module (3,702 / 4,338 / 4,724 chars) and included in export ZIP; opened successfully from exported results (screenshots 03, 08, 12) | PASS |
| Export functionality | ZIP per module contains CSV/JSON + `scientific_report.html`; recovered via benchmark and acceptance tests; 18/18 runs export valid | PASS |
| Shutdown / relaunch | `/api/shutdown` returned exit code 0 for both environments; acceptance test relaunch fresh extraction and clean shutdown PASS | PASS |
| Actual browser UI interaction | real private browser (CDP) drove buttons, file input (authorized NHF bytes supplied from a temporary localhost CORS test server to the browser file input), scrolling, and screenshots | PASS |
| Genuine clean-machine Windows test | no Sandbox/VM available without enabling features/installing virtualization (not authorized) | NOT TESTED |

## 5. Scientific numerical consistency (summary; details in `TRIAD-SCIENTIFIC-CONSISTENCY-REPORT.md`)
- **SIMULATE:** A == B exact; peak |dx| 0.2140126159 µm, peak |dy| 0.1643753694 µm, peak |dz| 166.9919376 nm, Δx hold 0.0673953203 µm, Δz hold 56.8124400 nm, preview image RMSE 48.8031 nm. Matches standalone Challenge 2.10 frozen nominal values within 1e-9.
- **ASSESS:** A == B exact; score 69.47/100 (rounded 69.5), subscores detail 74.99, noise 71.54, line 66.70, consistency 61.53, warnings none; standalone `afm_quality.assess_image` on the same file = 69.4727407891 → agreement within 0.01 (2-dp report rounding).
- **RECONSTRUCT:** A == B exact; interactive NHF subset: curve RMSE 0.0873 nN, MAE 0.0615 nN, nRMSE 1.795%, |ΔPeak| 0.0387 nN, |ΔAdhesion| 0.1987 nN; pooled 48 held-out curves: PCA RMSE 0.0778 vs linear 0.4778 / PCHIP 0.4525 / cubic 0.4576 nN; payload reduction 89.8% for the 48-curve session. This interactive mode is a declared demonstration subset; the authoritative full grouped study (9 files, 73,728 held-out curves per condition) is in Challenge 1.14 deliverables.

## 6. Errors, warnings and resolved issues during testing
1. **Initial portable test 40/43** (resolved): zip audit falsely flagged Python runtime `base_library.zip` as a raw dataset (test corrected to check NHF/NID/NH5 extensions); ASSESS score rounding tolerance mismatch (test tolerance aligned to 0.01 for 2-dp summary); malformed `.nhf` upload caused HTTP 500 from h5py/NSFopen error (fixed in `triad_core.py` to return HTTP 400 friendly validation error; rebuilt portable ZIP; retested **43/43 PASS**).
2. **UI scientific report button:** `window.open(blob)` was blocked in the private headless browser used for automated screenshots; exported HTML reports were opened directly from the exported ZIP (`TRIAD-EXPORTED-RESULTS/envB/...`) and verified. In a normal desktop browser the button uses a standard user-gesture new-tab open.
3. **Unused STIX math-font fallback warning** appears on console for symbols in matplotlib; does not affect rendered engine figures (Times New Roman Bold used for visible text).
4. No scientific algorithm was changed during testing.

## 7. Runtime and resource summary
- Portable ZIP: 94,592,853 bytes; extracted ~204 MB; compression ~53%.
- Environment B cold launch 9.27 s benchmark / 16.6 s first acceptance extraction; Env A 3.63 s. Module API medians 3.5–8.3 s; CPU 10–12% of 8 logical cores; peak RSS 172–637 MB. No out-of-memory or network failures.

## 8. Artifacts
- `TRIAD-ENVIRONMENT-COMPARISON.csv`, `TRIAD-ENVIRONMENT-COMPARISON-RAW.csv`, `TRIAD-ENVIRONMENT-SUMMARY.csv`, `environment_benchmark_raw.json`.
- `TRIAD-MODULE-VALIDATION-SUMMARY.csv`, `TRIAD-SCIENTIFIC-CONSISTENCY-REPORT.md`, `TRIAD-PORTABLE-ACCEPTANCE-REPORT.md`.
- `TRIAD-TEST-LOGS/` (environment_info.json, environment_benchmark.log, afm-triad-portable-acceptance.log copy), `TRIAD-TEST-SCREENSHOTS/` (13 screenshots), `TRIAD-EXPORTED-RESULTS/envA|envB/{SIMULATE,ASSESS,RECONSTRUCT}/` (CSV, JSON, HTML report, PNG figures).
- Execution PDF: `TRIAD-WORKBENCH-EXECUTION-REPORT.pdf`.

## 9. Limitations
- No genuine clean Windows machine/VM test was possible; restricted-PATH isolated-process testing is not equivalent. Environment B runtime path verification relied on process memory-map sampling and packaged DLL paths.
- Scientific timing separation (dataset load vs compute vs figure vs report) is only approximate inside the single API call; separate dataset-load reference times are reported.
- Only one representative real NHF file per experimental challenge was loaded interactively through the workbench; the full-dataset grouped scientific studies were executed by the standalone project entry points (reported separately).
- Interactive RECONSTRUCT mode is a small-subset demonstration procedure, not the full evaluation protocol.
- Raw dataset redistribution permission remains unestablished; raw NHF files not included in ZIP or public release.
