# TRIAD Scientific Consistency Report

**Date:** 2026-12-18 ICT · **Scope:** AFM TRIAD v1.0.0 vs validated standalone scientific references.

## 1. Principle
The workbench contains no duplicate scientific algorithms; each module calls the standalone engine source (`thermal_drift`, `afm_quality`, `force_recon`). Consistency is therefore checked at three levels: (i) A vs B portable/development runtime equality, (ii) standalone engine comparison on identical inputs, and (iii) documented scope differences between interactive previews and full scientific studies.

## 2. Module 01 — SIMULATE (Challenge 2.10)
- **Input:** synthetic nominal programme (3 °C/min, 25→37 °C, hold 300 s, cool 3 °C/min), default illustrative RC parameters, preview scan 160×160. No experimental calibration claimed.
- **Workbench Environment A = Environment B exactly:** peak |dx| 0.2140126159237477 µm; peak |dy| 0.16437536944704262 µm; peak |dz| 166.991937647326 nm; Δx hold 0.06739532034378645 µm; Δy hold 0.05426539517867557 µm; Δz hold 56.812440015938904 nm; raster image RMSE 48.80311667390836 nm (preview resolution).
- **Standalone reference (Challenge 2.10 frozen `run_key_results.json`/`validation_summary.json`, 256×256 scan):** peak |dx| 0.2140126 µm, peak |dy| 0.1644 µm, peak |dz| 166.9919 nm, hold Δx +0.0673953 µm, hold Δz +56.81244 nm → match within 1e-9. Preview image RMSE differs from full 256×256 study (74.68 nm at 256×256 vs 48.80 nm at 160×160 preview) because fewer timestamps cover a shorter scan window; this is a declared UI preview resolution difference, not a scientific baseline change.
- **Validation evidence in standalone project:** 27 tests passed; matrix exponential vs independent DOP853 max |ΔT| 1.84e-9 °C / max |Δz| 1.63e-8 nm; output-step invariance 3.57e-12 nm; zero excitation 0.0; long-time equilibrium residual 2.22e-6 °C; synthetic injection (+3.5, −2.0 px, +18 nm) recovered (+3.709, −2.039) px, +18.000 nm within tolerances; held-out programme separate.
- **Status:** PASS within synthetic scope; no experimental validation.

## 3. Module 02 — ASSESS (Challenge 1.12)
- **Input:** actual official file `Albert_A_1.nhf` (22,562,562 bytes; 500×500 Forward/Backward Topography in m → converted to nm).
- **Workbench Environment A = Environment B:** overall quality score reported 69.47 (summary displayed 69.5/100); subscores detail 75.0, noise 71.5, line 66.7, consistency 61.5; warnings none; indicators genuine_detail 0.1599 nm, noise σ 0.0978 nm, row excess 0.0174 nm, col excess 0.0098 nm, n_spike_pixels 0, NCC_mid 0.6051, NCC_coarse 0.9609.
- **Standalone reference:** `afm_quality.assess_image(Albert_A_1.nhf)` with identical scoring/calibration files = **69.4727407890668**; raw subscores 74.9944 / 71.5389 / 66.7026 / 61.5307. Workbench summary (2-decimal rounding) agrees within 0.01; exported detailed indicator table matches engine output.
- **Full study baseline (unchanged):** 40 real scans + 1,480 controlled corruptions; 48 tests passed; 33/33 figure numeric checks; cohort median Q 75.53 (range 64.09–79.25). No labels used; no verified tip-degradation claim.
- **Status:** PASS; exact match within stated rounding.

## 4. Module 03 — RECONSTRUCT (Challenge 1.14)
- **Input:** actual official WaveMode NMA file F01 `2026-10-13_11-47-28_WMNMA_WM0.8PTD_SBS-PS_SP0.06.nhf` (54,900,974 bytes; 166 samples, closest approach sample 84; calibration k = 0.94052 N/m, sensitivity = 6.4155793e-8 m/V). Forward scan. Interactive upload procedure: 2,048 training curves in 16 evenly spaced 128-curve blocks, internal validation last ~256 curves, PCA rank 4 and ridge 1e-4 selected on training-validation only; 48 test curves from a later region; 10% retained (k=17), uniform mask, method PCA, curve index 0.
- **Workbench Environment A = Environment B exactly:** selected curve RMSE 0.0873 nN, MAE 0.0615 nN, nRMSE 1.795%, original peak 3.4075 nN, reconstructed peak 3.3688 nN, |ΔPeak| 0.0387 nN, |ΔAdhesion| 0.1987 nN; pooled 48-curve means: PCA RMSE 0.0778, peak MAE 0.0513, adhesion MAE 0.0779 nN; linear/PCHIP/cubic RMSE 0.4778/0.4525/0.4576 nN; estimated payload reduction 89.8% for this session.
- **Standalone reference and scope distinction:** full scientific study uses grouped row-band hold-out across all 9 files ×2 directions ×4 folds ×1,024 held-out curves = 73,728 curves per condition, training 8,192 curves/fold and validation 1,024. Full-study reference at 10% uniform: PCA RMSE 0.1820 nN, peak MAE 0.1112 nN, adhesion MAE 0.1404 nN; cubic RMSE 0.1883 nN, peak MAE 0.0926, adhesion MAE 0.0562. At 5% uniform: PCA RMSE 0.3689 nN vs PCHIP 0.9121. The workbench's uploaded-NHF interactive mode is a transparent, faster demonstration subset; its outputs are explicitly labelled "interactive demo" and must not be cited as full-study results. Synthetic demo mode values were separately verified against standalone `force_recon` functions (curve 0, PCA uniform 10%: RMSE 0.0542 nN, peak error 0.0277 nN).
- **Status:** PASS for interactive implementation consistency and cross-environment equality; full-study claims remain those of Challenge 1.14 standalone artifacts.

## 5. Exports and reports consistency
- For each module and environment, the exported ZIP contains valid CSV + JSON + `scientific_report.html`; report character counts A = B exactly (3,702 / 4,338 / 4,724); HTML reports were opened and displayed actual reported values and limitations.
- 18/18 benchmark runs `ok=true`; portable acceptance suite 43/43 PASS; no numerical discrepancy required a change to scientific algorithms.

## 6. Discrepancies, warnings and limitations
- Preview resolution difference for SIMULATE image RMSE (declared above).
- Rounding to 2 decimals in UI summaries (declared; engine returns full precision in exports).
- RECONSTRUCT interactive subset vs full grouped study (declared; not interchangeable).
- No genuine clean-machine test; fonts fallback warning for unused STIX glyphs only; interactive UI report popup was blocked only in headless test browser, exported reports opened directly.
- **Conclusion:** No unresolved scientific computation discrepancy was found. Reproducibility and limitations are explicitly documented.
