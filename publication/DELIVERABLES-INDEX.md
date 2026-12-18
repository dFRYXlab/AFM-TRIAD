# AFM TRIAD — Central Deliverables Index

dFRYX LAB · MTC workstream · Microscopy Hackathon 3 · 18 December 2026.
Each challenge is an **independent submission package**. Synthetic (2.10) and real-data (1.12, 1.14) scopes are kept separate.

| Deliverable | Challenge 2.10 — SIMULATE | Challenge 1.12 — ASSESS | Challenge 1.14 — RECONSTRUCT |
|---|---|---|---|
| Narrated submission video (MP4, 1920×1080, synthetic TTS voice) | [MP4](../videos/challenge-2.10/AFM-TRIAD-Challenge-2.10.mp4) · [SRT](../videos/challenge-2.10/subtitles.srt) · [script](../videos/challenge-2.10/narration.txt) · [verification](../videos/challenge-2.10/VIDEO-VERIFICATION.md) | [MP4](../videos/challenge-1.12/AFM-TRIAD-Challenge-1.12.mp4) · [SRT](../videos/challenge-1.12/subtitles.srt) · [script](../videos/challenge-1.12/narration.txt) · [verification](../videos/challenge-1.12/VIDEO-VERIFICATION.md) | [MP4](../videos/challenge-1.14/AFM-TRIAD-Challenge-1.14.mp4) · [SRT](../videos/challenge-1.14/subtitles.srt) · [script](../videos/challenge-1.14/narration.txt) · [verification](../videos/challenge-1.14/VIDEO-VERIFICATION.md) |
| A0 poster (PDF / PNG) | [PDF](../poster/TRIAD-Challenge-2.10-A0.pdf) · [PNG](../poster/TRIAD-Challenge-2.10-A0.png) | [PDF](../poster/TRIAD-Challenge-1.12-A0.pdf) · [PNG](../poster/TRIAD-Challenge-1.12-A0.png) | [PDF](../poster/TRIAD-Challenge-1.14-A0.pdf) · [PNG](../poster/TRIAD-Challenge-1.14-A0.png) |
| A1 poster (original vector source) | [PDF](../presentation/posters/AFM-Thermal-Drift-2.10-A1.pdf) | [PDF](../presentation/posters/AFM-Image-Quality-1.12-A1.pdf) | [PDF](../presentation/posters/AFM-Force-Curve-1.14-A1.pdf) |
| Project summary (2-page PDF / source) | [PDF](../docs/project-summaries/AFM-TRIAD-Challenge-2.10-Project-Summary.pdf) · [MD](../challenges/challenge-2.10/submission/PROJECT_SUMMARY.md) | [PDF](../docs/project-summaries/AFM-TRIAD-Challenge-1.12-Project-Summary.pdf) · [MD](../challenges/challenge-1.12/submission/PROJECT_SUMMARY.md) | [PDF](../docs/project-summaries/AFM-TRIAD-Challenge-1.14-Project-Summary.pdf) · [MD](../challenges/challenge-1.14/submission/PROJECT_SUMMARY.md) |
| Expected Output assessment | [assessment](../challenges/challenge-2.10/docs/EXPECTED-OUTPUT-ASSESSMENT.md) · [mapping](../challenges/challenge-2.10/docs/03_requirements_mapping.md) | [assessment](../challenges/challenge-1.12/docs/EXPECTED-OUTPUT-ASSESSMENT.md) · [mapping](../challenges/challenge-1.12/docs/REQUIREMENT_COVERAGE.md) | [assessment](../challenges/challenge-1.14/docs/EXPECTED-OUTPUT-ASSESSMENT.md) · [mapping](../challenges/challenge-1.14/docs/REQUIREMENTS_MAPPING.md) |
| Scientific contribution | [doc](../challenges/challenge-2.10/docs/SCIENTIFIC-CONTRIBUTION.md) | [doc](../challenges/challenge-1.12/docs/SCIENTIFIC-CONTRIBUTION.md) | [doc](../challenges/challenge-1.14/docs/SCIENTIFIC-CONTRIBUTION.md) |
| Figure gallery | [figures](../challenges/challenge-2.10/figures/) | [figures](../challenges/challenge-1.12/figures/) | [figures](../challenges/challenge-1.14/figures/) |
| Notebook | [walkthrough.ipynb](../challenges/challenge-2.10/notebooks/walkthrough.ipynb) | [walkthrough.ipynb](../challenges/challenge-1.12/notebooks/walkthrough.ipynb) | [walkthrough.ipynb](../challenges/challenge-1.14/notebooks/force_curve_reconstruction_walkthrough.ipynb) |
| Challenge README | [README](../challenges/challenge-2.10/README.md) | [README](../challenges/challenge-1.12/README.md) | [README](../challenges/challenge-1.14/README.md) |

## Integrated TRIAD deliverables

| Deliverable | Link |
|---|---|
| Integrated A0 poster | [PDF](../poster/TRIAD-Integrated-A0.pdf) · [PNG](../poster/TRIAD-Integrated-A0.png) |
| Integrated results overview figure | [overview_triad.png](../presentation/figures/overview_triad.png) |
| Presentation deck | [PDF](../presentation/AFM-TRIAD-Presentation.pdf) · [PPTX](../presentation/AFM-TRIAD-Presentation.pptx) |
| Integrated 2-page write-up | [PDF](../presentation/reports/AFM-TRIAD-2-Page-Writeup.pdf) |
| Workbench | [workbench/](../workbench/) |

## Production notes (18 Dec 2026 final pass)

- A0 posters are the verified A1 vector posters scaled by √2 ([script](../poster/make_a0_from_a1.py)); scientific content is unchanged. Editable PPTX poster sources were **not** produced in this pass (NOT DONE).
- Project-summary PDFs are rendered verbatim from each `submission/PROJECT_SUMMARY.md` ([script](../docs/project-summaries/make_summary_pdfs.py)); no numbers were added.
- Videos use synthetic Windows SAPI text-to-speech. The voice is **not** a recording of the project owner. Each video was uniformly retimed to ~120 s (speech tempo ×1.19–1.38, pitch preserved; [report](../videos/retime_report.json)). Challenge 2.10 subtitles spell numbers as spoken words.
