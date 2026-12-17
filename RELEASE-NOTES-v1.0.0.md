# AFM TRIAD v1.0.0 — Microscopy Hackathon 3

First public release of the three independent AFM scientific projects and the integrated offline AFM TRIAD workbench (Challenges 2.10, 1.12, 1.14).

## Highlights
- **Challenge 2.10 — SIMULATE:** four-node thermal RC digital twin, four virtual sensors, X/Y/Z drift, timed raster distortion, separate held-out programme and sweeps; synthetic illustrative parameters only; 27 tests passed.
- **Challenge 1.12 — ASSESS:** interpretable 0–100 quality score from four complementary components on 40 real silicon NHF scans plus 1,480 controlled corruptions; 48 tests passed; documented failure cases.
- **Challenge 1.14 — RECONSTRUCT:** grouped leakage-free evaluation across all 9 official WaveMode NMA files (73,728 held-out curves per condition); linear/PCHIP/cubic vs low-rank ridge-PCA; uniform vs training-derived importance sampling; 45 tests passed.
- **AFM TRIAD Workbench v1.0.0:** local offline Python workbench (`SIMULATE`, `ASSESS`, `RECONSTRUCT`) reusing the validated engines; portable Windows x64 ZIP; extracted acceptance tests **43/43 PASS**; Environment A vs B numerical outputs identical.
- **Academic materials:** three ISO A0 posters (PDF + preview + editable source), editable 16:9 PowerPoint with native animations verified by Microsoft PowerPoint COM (effects parsed on every slide; PDF exported by PowerPoint), voiceover script, provisional SRT/VTT subtitles, timeline/cues, 1080p30 silent base video.

## Assets
- `AFM-TRIAD-Windows-x64-Portable.zip` — extract and double-click `AFM-TRIAD.exe`; no Python/Node install, no API key, no internet required. Synthetic demo inputs only; load your own authorized NHF files.
- `TRIAD-Presentation.pptx` / `.pdf`, `TRIAD-Presentation-NoSubtitles.mp4`.
- `TRIAD-Workbench-Execution-Report.pdf`, `TRIAD-Portable-Acceptance-Report.md`, `TRIAD-Scientific-Consistency-Report.md`.
- Academic A0 posters (Challenge 2.10, 1.12, 1.14) PDF + preview PNG.

## Scope, limitations and rights
- Raw NHF datasets are **not** bundled or redistributed (dataset redistribution permission unestablished); download from official challenge links. Portable ZIP bundles synthetic demo inputs only plus derived evaluation-example figures.
- 2.10 is a synthetic digital twin with assumed uncalibrated parameters. 1.12 has no verified real quality labels and is not a tip-degradation detector. 1.14 is offline subsampling only and does not claim instrument speed-up.
- No genuine clean Windows VM/Sandbox test was possible; restricted-PATH portable testing passed. No voiceover audio was recorded; subtitle timings are provisional. Demo montage is built from actual captured UI screenshots, not continuous screen capture.
- Official submission forms, final human video recording and eligibility/permission confirmation are owner-only and were not performed.

**SHA-256 (portable ZIP):** `01629a510b8be62506869227d27f79c0c14cf46c8388dd93a66390c346f6a9a6`
