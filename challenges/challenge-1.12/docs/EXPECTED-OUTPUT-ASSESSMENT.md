# Expected Output Assessment — Challenge 1.12 (Data Quality)

Derived from `docs/REQUIREMENT_COVERAGE.md`, `docs/EVALUATION_REPORT.md` and `docs/LIMITATIONS.md`. All numbers are copied from those
files (generated from `results/`). Real data = 40 Nanosurf NHF scans; all corruptions are **synthetic perturbations of those real scans**.
PASS = delivered and evaluated with evidence; PARTIAL = delivered with a documented gap; NOT TESTED = not evaluated.

| ID | Official requirement (paraphrased) | Capability | Evidence file | Verification | Status | Limitation |
|---|---|---|---|---|---|---|
| EO-1 | Lightweight, interpretable, multicomponent quality score | 4 sub-scores (Detail 0.40, Noise 0.20, Line/Artifact 0.15, Consistency 0.25) → weighted geometric mean 0–100 | `src/afm_quality/scoring.py`, `docs/METHODOLOGY.md`, `results/real_scores.csv` | Unit tests; all 40 real scans scored | PASS | Cohort-relative (75 = cohort median), not absolute |
| EO-2 | Reward reproducible genuine detail | Coherent Forward/Backward DoG-band RMS (Detail) | `results/corruption_summary.csv`, Fig. 3, 5, 7 | Noise sweep: Detail Δ ≈ 0 (noise not confused with detail) | PASS | Shared F/B artefacts look "reproducible" (see EO-6) |
| EO-3 | Penalise noise | MAD of half-difference (Noise) + Consistency | `EVALUATION_REPORT.md` §3.1 | α = 0.25…4 × Rq; clean > corrupted 1.00 at every level; median Q 17.3 at α = 4 | PASS | Synthetic Gaussian noise only |
| EO-4 | Penalise scan-line artifacts | Row/column offset excess (Line/Artifact) | §3.2, §3.3, Fig. 5b,c | Offsets β 0.05–0.8: clean > corrupted 1.00; row gain γ 0.05: 0.975, γ ≥ 0.1: 1.00 | PASS | Direction-specific stripes only |
| EO-5 | Penalise spikes / local artefacts | 6σ_n outlier fraction | §3.4 | Density 10⁻⁴…10⁻²: 1.00; amplitude 1·Rq: 0.775, 2·Rq: 0.95, ≥4·Rq: 1.00 | PARTIAL | Detection limit ≈ 12σ_n (≈ 1.1 nm at median noise) |
| EO-6 | Robustness to directional / shared artefacts | Diagnostic shared-stripe family | §3.7 | Shared stripe γ ≤ 0.2: clean > corrupted only 0.05–0.125 (median Q rises) | PARTIAL | Stripes identical on F and B are treated as structure at mild levels |
| EO-7 | Penalise over-smoothing; detail preservation check | Geometric Detail term; independent SSIM / RMS-ratio metrics | §3.5, `results/detail_preservation.csv`, Fig. 7 | σ = 8 px: Detail 74.9 → 15.4, Q −37.1%, 40/40 clean > blurred; ρ(Q, mid-band RMS ratio) = 0.62 | PARTIAL | Mild blur σ 0.5–1.5 px raises Q (+1.6% to +3.5%) for all 40 scans |
| EO-8 | Baseline comparison | −Rq, SNR, Laplacian variance, Brenner on same experiments | `results/corruption_metric_summary.csv`, Fig. 6 | Rq decreases with blur (0.387 → 0.255 nm) so smoothness baseline calls blur "better" | PASS | Baselines are simple single-metric references |
| EO-9 | Per-scan breakdown / interpretability | `explain_score`, `run.py --image`, Workbench ASSESS | `results/cases.json`, Fig. 1, Workbench screenshots | CLI + screenshots `deliverables/TRIAD-TEST-SCREENSHOTS/04–08_ASSESS_*` | PASS | — |
| EO-10 | Constants not leaked from corruption labels | Calibration = medians of 40 clean scans | `configs/calibration.json` | Tests verify equality with medians | PASS | Calibrated on one instrument/probe cohort |
| EO-11 | Consistency across sessions | Per-session summaries | `results/corruption_summary_by_session.csv` | Highest level of each primary family: 1.00 in all 4 sessions | PASS | Sessions are metadata, not quality labels |
| EO-12 | Success and failure cases | Fig. 8 (6 cases) | `figures/fig08_success_failure_cases.png`, `docs/LIMITATIONS.md` | Visually inspected figures | PASS | — |
| EO-13 | Agreement with expert/physical quality ground truth | — | — | No labels exist in dataset | NOT TESTED | Requires expert-graded or tip-state-labelled scans |
