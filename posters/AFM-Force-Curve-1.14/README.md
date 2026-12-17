# AFM Force-Curve Reconstruction — ISO A0 conference poster (Challenge 1.14)

**Deliverable:** ISO A0 portrait (841 × 1189 mm), three-column academic research poster.
**Title:** Evaluating Measurement Preservation in Undersampled AFM Force-Curve Reconstruction.
**Status:** produced, print-preflight passed, preview and print layout visually inspected. Internal research deliverable; no separate AFM TRIAD platform poster.

## Files
| File | Purpose |
|---|---|
| `AFM-Force-Curve-1.14-A0.pdf` | Print-ready vector PDF: exact A0 page size, embedded Type 42 Times New Roman Regular + Bold subsets, vector text + 6 raster figure panels from verified data (400 dpi sources) |
| `AFM-Force-Curve-1.14-A0_preview.png` | Digital preview rendered from the same layout (3973 × 5617 px, ~120 dpi) |
| `poster.py` | Editable poster source (layout, content, typography; matplotlib vector PDF) |
| `make_assets.py` | Regenerates poster-scale figures from the verified Challenge 1.14 figure source CSVs / summary table; copies provenance |
| `../shared/poster_lib.py` | Shared three-column A0 layout engine (copy into this folder for fully standalone editing if desired) |
| `../shared/preflight_poster.py` | Automated print-preflight (page size, embedded fonts, PNG preview, keyword/text checks) |
| `preflight.json` | Actual preflight result (`automated_preflight_pass: true`) |
| `assets/` | Poster-scale figures (`p_methods.png`, `p_baselines.png`, `p_curves.png`, `p_error.png`, `p_measurement.png`, `p_failures.png`, `p_parity.png` unused in final layout) |
| `provenance/` | Exact source-data CSVs copied from `challenge-1.14/figures/source_data/` + `summary_method.csv` |

## Scientific content and provenance
- All numbers are actual values from the Challenge 1.14 evaluation on all 9 official NHF files (73,728 held-out curves per condition; see `challenge-1.14/results/summary_method.csv`, `failure_cases.csv`, `eval_metadata.json`).
- Figures are re-plotted from the verified source CSVs at larger typography for A0 legibility: Figure 1 protocol schematic; Figure 2 baseline bars; Figure 3 original vs reconstructed curves; Figure 4 RMSE vs retained fraction; Figure 5 peak-force/adhesion MAE vs retained fraction; Figure 6 worst-case failure curves. No new data or invented results.
- Sections: 01 Background & research question; 02 Data, calibration & NHF reader verification; 03 Grouped leakage-free experimental design; 04 Baseline comparison at 5%; 05 Evaluation metrics, data accounting & reproducibility; 06 Curve reconstruction results; 07 Data reduction vs physical-measurement accuracy; 08 Failure cases; 09 Data reduction, discussion, limitations, conclusions, references.
- References: official Challenge 1.14 README (KalininGroup/2026_ML_for_Microscopy, MIT repo); official dataset Drive folder `1unetbnQ4xjkuG20zNpOVhn8xD7q-akBs` (accessed 17 Dec 2026); NSFopen 2.5.1; Nanosurf Python 2.0.7; Fritsch & Carlson (1980); Jolliffe (2002); Golub & Van Loan (2013).

## Preflight and visual inspection
- Automated preflight: `automated_preflight_pass = true`; 1 page; 841.0 × 1189.0 mm; all fonts embedded; Times New Roman Regular (`TimesNewRomanPSMT`) and Bold (`TimesNewRomanPS-BoldMT`) subsets embedded; 10,557 text characters extracted; title and keywords (limitations, conclusion, references, failure cases, data reduction, adhesion) found in text.
- Visual inspection of preview (full page + column crops): header/title/tagline/team line clear; three columns aligned; no overlapping text or clipped elements after fixing an initial image-placement bug (image axes used bottom-origin coordinates); Figure 6 titles shortened to avoid collision; columns end evenly (bottom at 83/83/121 mm above page bottom; footer starts at 20 mm). A take-home callout was added to balance column 3.
- Known limitation: print proofing is preflight + visual inspection on screen; no physical plotter proof was made. Raster figure panels are 300–400 dpi sources placed at ≤239 mm width (effective >300 PPI).
- Raw dataset redistribution permission remains unestablished: this poster is an internal research deliverable for user review before public upload/submission.

## Regenerate
```powershell
Set-Location G:\michack-afm\deliverables\posters\AFM-Force-Curve-1.14
$py = "G:\michack-afm\.venv\Scripts\python.exe"
& $py make_assets.py
& $py poster.py
& $py ..\shared\preflight_poster.py AFM-Force-Curve-1.14-A0.pdf AFM-Force-Curve-1.14-A0_preview.png preflight.json --title "Evaluating Measurement Preservation in Undersampled AFM Force-Curve Reconstruction" --keywords "limitations,conclusion,references,failure cases,data reduction,adhesion"
```
