# TRIAD Portable Acceptance Report

**Release tested:** `AFM-TRIAD-Windows-x64-Portable.zip` — 94,592,853 bytes; SHA-256 `01629a510b8be62506869227d27f79c0c14cf46c8388dd93a66390c346f6a9a6`  
**Test script:** `G:\michack-afm\afm-triad\tests\acceptance_test.py`  
**Raw result:** `G:\michack-afm\deliverables\AFM-TRIAD\Integration-Tests\portable_acceptance_result.json`  
**Executed:** 2026-12-18 00:16 ICT (17 Dec 17:16 UTC) — **43/43 checks PASS**.

## 1. What was tested
The ZIP was extracted to a fresh directory whose path contains spaces: `C:\Users\worap\AppData\Local\Temp\opencode\AFM TRIAD Acceptance ci_52lbl\Extracted App (portable test)`. Extracted size 204,136,275 bytes (204.1 MB), 1,254 entries; **no raw `.nhf`, `.nh5` or `.nid` files** in archive (only Python's `base_library.zip` runtime archive). The frozen `AFM-TRIAD.exe` was launched with `--no-browser --ready-file` under a restricted environment: `PATH=C:\Windows\System32;C:\Windows`, no `PYTHONPATH`/`PYTHONHOME`/`NODE_PATH`/`VIRTUAL_ENV`/`CONDA_PREFIX`; working directory = fresh extraction path. No system Python/Node was used to launch the release; node not required.

## 2. Checks (43/43 pass)
| Group | Checks and actual results |
|---|---|
| Extraction / assets (10) | Extract to spaces path succeeds; packaged `README.txt`, `THIRD-PARTY-NOTICES.txt`, `_internal/static/{index.html,app.js,style.css}`, `_internal/demo/{reconstruct_demo.npz,assess_demo.npz}`, `_internal/configs/{sim/model.json,quality/calibration.json}`, `_internal/assets/research_examples/fig05...png` all exist; no raw datasets in ZIP |
| Launch / runtime (4) | Launched under minimal environment in **16.60 s** to ready; loopback-only listening socket `127.0.0.1:56421`; health endpoint returns `{ok:true, app:"AFM TRIAD", version:"1.0.0", modules:[SIMULATE,ASSESS,RECONSTRUCT], offline:true}`; UI HTML and static CSS/JS + evaluation example images served HTTP 200 |
| Offline audit (1) | No external `http(s)`/CDN/font URLs in HTML/CSS/JS; all resources served from `127.0.0.1` extracted package |
| SIMULATE (7) | Runs; peak |dx| 0.2140126159237477 µm and hold Δz 56.812440015938904 nm and peak |dz| 166.991937647326 nm match standalone Challenge 2.10 frozen values within 1e-6/1e-3; 4 figures returned; export ZIP valid with 4 files; custom programme 6 °C/min changes peak |dx| to 0.21683198057749878 µm |
| ASSESS (5) | Clean synthetic demo runs and returns score 79.94 (within 0.01 of standalone 79.9360), four subscores and indicators; corruption demo (spikes) returns lower score 33.74; topography figure returned; export ZIP valid with `quality_indicators.csv`, `assessment_summary.json`, `scientific_report.html` |
| RECONSTRUCT (5) | Synthetic demo curve 0 PCA uniform 10% returns RMSE 0.0542 nN and peak error 0.0277 nN (within 0.002 of standalone values), comparison table 4 methods + data-size table 5 rows; alternative settings (5% importance PCHIP curve 5) work; 2 figures returned; export ZIP valid with curve/comparison CSV + report |
| Validation / errors (2) | 7 invalid inputs return HTTP 400 with clear errors and do not crash: unknown programme, hold temp below ambient, wrong extension for ASSESS, malformed `.nhf`, invalid fraction 0.33, curve index 9999, wrong extension for RECONSTRUCT; unknown route returns 404 |
| Shutdown (1) | `POST /api/shutdown` stops server cleanly; process exits with code 0 |

## 3. Bugs found and corrected during acceptance
1. First build returned HTTP 500 for malformed `.nhf` bytes in ASSESS (h5py/NSFopen read error propagated as generic 500). **Fix:** wrapped NHF opening/loading in `triad_core.py` to raise a plain `ValueError` explaining the file is not a valid Nanosurf NHF image; server returns HTTP 400. Rebuilt portable ZIP and reran all checks: PASS.
2. Test-side fixes only: exclude Python's `base_library.zip` from the raw-dataset audit; align score rounding tolerance to 0.01 for the 2-dp UI summary.
3. Added in-app scientific HTML report generation per module and included it in every export ZIP; acceptance checks now verify `scientific_report.html` in all three exports.

## 4. Comparisons and limitations
- **Restricted-PATH portable runtime verification: PASS.** Bundled Python 3.11 runtime DLLs and scientific libraries were loaded from `_internal` inside the extracted folder (verified separately by process memory-map sampling: e.g. `...\_internal\python311.dll`, `python3.dll`, `numpy\_core\_multiarray_umath.cp311-win_amd64.pyd`, OpenBLAS DLL under `...\_internal\numpy.libs`).
- **Genuine clean-machine verification (no Python/Node installed): NOT TESTED.** No Windows Sandbox or clean VM was available; enabling Windows features/installing virtualization was outside authorization. Restricted-PATH testing is not equivalent to genuine clean-machine testing.
- Offline verification: no external URLs in UI; server binds loopback only; deterministic scientific processing uses local libraries only (no AI/API calls).
- Raw NHF datasets are not bundled; users may load their own authorized files. Synthetic demo inputs are clearly labelled non-experimental.
