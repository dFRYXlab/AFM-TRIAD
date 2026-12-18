# AFM TRIAD — Presentation & Publication Asset Index

**Repository:** https://github.com/dFRYXlab/AFM-TRIAD · **Release:** https://github.com/dFRYXlab/AFM-TRIAD/releases/tag/v1.0.0 · **Team:** dFRYX LAB / MTC · **Date:** 18 December 2026

This index links every presentation asset added in the final scientific-communication pass. All displayed results are traceable to verified project outputs; see [PUBLICATION-QA.md](PUBLICATION-QA.md) for the verification record.

## 1. Scientific posters (four A1 landscape, 841 × 594 mm, white, embedded Arial Regular/Bold)

| Poster | PDF (print) | PNG preview (3476 × 2455) | Reproducible source |
|---|---|---|---|
| **AFM TRIAD — Integrated Project Poster** | [AFM-TRIAD-Integrated-A1.pdf](posters/AFM-TRIAD-Integrated-A1.pdf) | [preview](posters/AFM-TRIAD-Integrated-A1_preview.png) | [make_posters.py](source/make_posters.py) |
| **Challenge 2.10 — Thermal Drift Twin** | [AFM-Thermal-Drift-2.10-A1.pdf](posters/AFM-Thermal-Drift-2.10-A1.pdf) | [preview](posters/AFM-Thermal-Drift-2.10-A1_preview.png) | same |
| **Challenge 1.12 — Image Quality** | [AFM-Image-Quality-1.12-A1.pdf](posters/AFM-Image-Quality-1.12-A1.pdf) | [preview](posters/AFM-Image-Quality-1.12-A1_preview.png) | same |
| **Challenge 1.14 — Force-Curve Reconstruction** | [AFM-Force-Curve-1.14-A1.pdf](posters/AFM-Force-Curve-1.14-A1.pdf) | [preview](posters/AFM-Force-Curve-1.14-A1_preview.png) | same |

- Automated preflight: [posters/preflight.json](posters/preflight.json) — **all four PASS** (one page, exact 841.0 × 594.0 mm, embedded fonts, extractable text, preview PNG > 2400 px).
- Visual inspection: all four previews inspected; no clipped text, overlapping panels or missing legends. Earlier A0 portrait posters remain in `/posters/` for history.
- Design: consistent three-zone grid; white page; thin accent rules; actual result figures as the visual focus; scope labels (synthetic / real / offline) on every poster.

## 2. Presentation (10 slides, 16:9)

| Asset | Link / path |
|---|---|
| Editable PowerPoint | [AFM-TRIAD-Presentation.pptx](AFM-TRIAD-Presentation.pptx) |
| PDF (exported by Microsoft PowerPoint) | [AFM-TRIAD-Presentation.pdf](AFM-TRIAD-Presentation.pdf) |
| Slide previews (1600 × 900 PNG) | [slides/slide01.png](slides/slide01.png) … [slides/slide10.png](slides/slide10.png) |
| Contact sheet of all 10 slides | [previews/slides-contact-sheet.png](previews/slides-contact-sheet.png) |
| Speaking notes (10 slides) | [SPEAKING-NOTES.md](SPEAKING-NOTES.md) (also embedded in each PPTX slide's notes) |
| Deck generator | [source/make_deck.py](source/make_deck.py) |

Slide outline: (1) AFM TRIAD introduction with integrated overview; (2) motivation and three challenge questions; (3) 2.10 methodology and results; (4) 2.10 key finding — drift continues on a flat plateau; (5) 1.12 methodology and results; (6) 1.14 methodology and results; (7) validation and reproducibility; (8) integrated scientific contributions; (9) limitations and future work; (10) conclusion and repository access.

Earlier v1.0.0 animated presentation and silent base video remain in the repository root/release as a separate earlier deliverable; **no new video was produced in this pass** (priority was given to mandatory figures, posters, READMEs and publication).

## 3. Scientific figure gallery (consistent white, Arial sans-serif, colourblind-accessible palette)

| Figure | Primary showcase | Formats | Source data / generator |
|---|---|---|---|
| **Integrated overview** (3 challenges) | [overview_triad.png](figures/overview_triad.png) | PNG 300 dpi, TIFF 600 dpi, PDF, SVG | `source_data/showcase_values.json`; `source/make_figures.py` |
| **2.10 results showcase** (6 panels) | [showcase_2_10_thermal_drift.png](figures/showcase_2_10_thermal_drift.png) | PNG, TIFF 600 dpi, PDF, SVG | `challenges/challenge-2.10/results/figure_data/` |
| **1.12 results showcase** (6 panels) | [showcase_1_12_image_quality.png](figures/showcase_1_12_image_quality.png) | PNG, TIFF 600 dpi, PDF, SVG | `results/real_scores.csv`, `results/corruption_summary.csv`, `source_data/showcase_1_12_maps.npz` |
| **1.14 results showcase** (6 panels) | [showcase_1_14_force_recovery.png](figures/showcase_1_14_force_recovery.png) | PNG, TIFF 600 dpi, PDF, SVG | `challenges/challenge-1.14/figures/source_data/`, `results/summary_method.csv` |
| **2.10 simplified methodology** | [methodology_2_10.png](figures/methodology_2_10.png) | PNG, PDF, SVG | `source/make_figures.py` |
| **1.12 simplified methodology** | [methodology_1_12.png](figures/methodology_1_12.png) | PNG, PDF, SVG | same |
| **1.14 simplified methodology** | [methodology_1_14.png](figures/methodology_1_14.png) | PNG, PDF, SVG | same |

Existing detailed challenge figures (27 scientific figures × PNG/TIFF/PDF/SVG) remain in `challenges/*/figures/`; the new presentation figures are additive and do not overwrite frozen scientific results. Regenerate everything with `python presentation/source/make_figures.py` (add `--refresh-1-12` with `AFM_1_12_DATA_DIR` pointing to the local raw NHF folder to rebuild the derived 1.12 map cache). Annotated numbers are exported to [figures/source_data/showcase_values.json](figures/source_data/showcase_values.json).

## 4. Project cover / social preview

[previews/social-preview-1280x640.png](previews/social-preview-1280x640.png) — 1280 × 640 px, built only from actual verified outputs by `source/make_social_preview.py`. Upload it manually under GitHub **Settings → General → Social preview** if desired; repository settings were not changed by this pass.

## 5. Reports, validation and reproducibility

| Document | Link |
|---|---|
| Workbench execution report (5 pages) | [reports/TRIAD-WORKBENCH-EXECUTION-REPORT.pdf](../reports/TRIAD-WORKBENCH-EXECUTION-REPORT.pdf) · [Markdown](../reports/TRIAD-WORKBENCH-EXECUTION-REPORT.md) |
| Portable acceptance report | [reports/TRIAD-PORTABLE-ACCEPTANCE-REPORT.md](../reports/TRIAD-PORTABLE-ACCEPTANCE-REPORT.md) |
| Environment comparison CSV | [reports/TRIAD-ENVIRONMENT-COMPARISON.csv](../reports/TRIAD-ENVIRONMENT-COMPARISON.csv) |
| Module validation summary CSV | [reports/TRIAD-MODULE-VALIDATION-SUMMARY.csv](../reports/TRIAD-MODULE-VALIDATION-SUMMARY.csv) |
| Scientific consistency report | [reports/TRIAD-SCIENTIFIC-CONSISTENCY-REPORT.md](../reports/TRIAD-SCIENTIFIC-CONSISTENCY-REPORT.md) |
| Model execution & failover log | [reports/TRIAD-MODEL-EXECUTION-AND-FAILOVER-LOG.md](../reports/TRIAD-MODEL-EXECUTION-AND-FAILOVER-LOG.md) |
| Challenge 2.10 reproduction | [challenges/challenge-2.10/README.md](../challenges/challenge-2.10/README.md) · [docs/05_reproducibility.md](../challenges/challenge-2.10/docs/05_reproducibility.md) |
| Challenge 1.12 reproduction | [challenges/challenge-1.12/README.md](../challenges/challenge-1.12/README.md) · [docs/REPRODUCIBILITY.md](../challenges/challenge-1.12/docs/REPRODUCIBILITY.md) |
| Challenge 1.14 reproduction | [challenges/challenge-1.14/README.md](../challenges/challenge-1.14/README.md) · [docs/REPRODUCIBILITY.md](../challenges/challenge-1.14/docs/REPRODUCIBILITY.md) |
| Workbench usage and limitations | [workbench/afm-triad/README.md](../workbench/afm-triad/README.md) |

## 6. Submission materials (drafts; official submission not performed)

- Challenge 2.10: [PROJECT_SUMMARY.md](../challenges/challenge-2.10/submission/PROJECT_SUMMARY.md) · [DEMO_SCRIPT_2MIN.md](../challenges/challenge-2.10/submission/DEMO_SCRIPT_2MIN.md) · [SUBMISSION_CHECKLIST.md](../challenges/challenge-2.10/submission/SUBMISSION_CHECKLIST.md)
- Challenge 1.12: [PROJECT_SUMMARY.md](../challenges/challenge-1.12/submission/PROJECT_SUMMARY.md) · [DEMO_SCRIPT_2MIN.md](../challenges/challenge-1.12/submission/DEMO_SCRIPT_2MIN.md) · [SUBMISSION_CHECKLIST.md](../challenges/challenge-1.12/submission/SUBMISSION_CHECKLIST.md)
- Challenge 1.14: [PROJECT_SUMMARY.md](../challenges/challenge-1.14/submission/PROJECT_SUMMARY.md) · [DEMO_SCRIPT_2MIN.md](../challenges/challenge-1.14/submission/DEMO_SCRIPT_2MIN.md) · [SUBMISSION_CHECKLIST.md](../challenges/challenge-1.14/submission/SUBMISSION_CHECKLIST.md)

## 7. Reproduce the presentation pass

```powershell
cd presentation\source
..\..\..\.venv\Scripts\python.exe make_figures.py      # figures + annotated values JSON
..\..\..\.venv\Scripts\python.exe make_posters.py      # four A1 PDFs + PNG previews + preflight.json
..\..\..\.venv\Scripts\python.exe make_deck.py         # PPTX + SPEAKING-NOTES.md
..\..\..\.venv\Scripts\python.exe make_social_preview.py
```
PowerPoint export of the PDF and slide PNGs: open `AFM-TRIAD-Presentation.pptx` and save as PDF / export slides, or use the bundled exported files.
