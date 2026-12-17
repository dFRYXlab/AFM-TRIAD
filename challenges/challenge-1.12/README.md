# Challenge 1.12 — Data Quality
## Distinguishing Genuine Surface Features from Noise and Artifacts in Atomic Force Microscopy

Microscopy Hackathon 3 · team **MTC** · official challenge **1.12 "Data Quality"** (Héctor Corte-León, Hans Gunstheimer, Nanosurf).

This project implements an interpretable, multicomponent **AFM image-quality score (0–100)** for line-based Nanosurf NHF scans and
evaluates it on **all 40 real experimental scans** plus **controlled corruptions of those scans** (noise, scan-line offsets, row-gain
stripes, spikes, Gaussian over-smoothing) and conventional baselines. Every number in this repository was produced by executed code on
real data; raw NHF files are read in place and never copied, modified or redistributed.

---

## Official Expected Output → what is delivered

| Official challenge statement | Delivered evidence |
|---|---|
| "An image-quality score" | `afm_quality.assess_image()` → `score` (0–100) + 4 sub-scores `detail`, `noise`, `line`, `consistency` + features/baselines/warnings. Example: `python run.py --image <file.nhf>`. |
| "examples showing that it distinguishes surface detail from noise or artifacts" | Figures 1, 3, 5–8 (`figures/`), per-scan tables (`results/real_scores.csv`, `results/corruption_runs.csv`), captions and `docs/EVALUATION_REPORT.md`. |
| "score can be used as a reward for optimization and as a criterion for tip degradation" | The score is a single scalar in [0,100] with fixed deterministic computation suitable as an optimization reward; **we do not claim verified tip-degradation detection** — no labelled tip-degradation data exist. Session/probe metadata are identical across all 40 scans (same probe model & UUID), so the score's behaviour is reported per acquisition session only. |
| Dataset (Nanosurf NHF 2.6, 40 × 500×500 WaveMode scans) | Read-only from `G:\michack-afm\datasets\1.12\*.nhf` via the shared `afm_nhf_io` reader (NSFopen 2.5.1). Orientation of Forward/Backward verified empirically (40/40 same-orientation best). |

---

## Quick start

Environment: existing venv `G:\michack-afm\.venv\Scripts\python.exe` (Python 3.11.9; versions in `requirements.txt`). No network, no new installs.

```powershell
cd G:\michack-afm\challenge-1.12

# 1) score a single real NHF scan (prints per-feature breakdown)
G:\michack-afm\.venv\Scripts\python.exe run.py --image G:\michack-afm\datasets\1.12\Albert_A_1.nhf

# 2) regenerate EVERYTHING: calibration (if needed) -> 40-scan cohort -> 37 corruption levels x 40 scans
#    -> all result tables -> 8 figures in PNG/TIFF(600 dpi)/PDF/SVG, captions, manifest, validation report
G:\michack-afm\.venv\Scripts\python.exe run.py --all

# 3) regenerate only figures/captions/manifest/validation from existing results (~3 min)
G:\michack-afm\.venv\Scripts\python.exe run.py --figures-only

# 4) re-verify exported figures and numerical consistency (fast)
G:\michack-afm\.venv\Scripts\python.exe run.py --validate-figures

# 5) tests
G:\michack-afm\.venv\Scripts\python.exe -m pytest tests -q
```

`run.py --all` takes ~20–25 min on the provided 6 GB machine (single process, modest RAM; the evaluation pass is ~18 min, figures ~3 min).
Useful options: `--out-dir <results_dir>`, `--figures-dir <dir>`, `--data-dir <nhf_dir>`, `--calibrate`, `--skip-figures`, `--image <file> [--json]`.
The data directory is resolved from `--data-dir`, `AFM_112_DATA_DIR`, `G:\michack-afm\datasets\1.12`, or `../datasets/1.12`.

---

## The score in one page

**Preprocessing (no smoothing):** raw Topography (metres → nm) is plane-detrended per scan direction by OLS; trace–retrace average
`T=(F+B)/2`, half-difference `H=(F−B)/2`; 12 px border excluded from all statistics.

| Sub-score (0–100, higher = better) | Feature | Mapping (cohort medians → anchor 75) |
|---|---|---|
| **Detail / Information** | coherent reproducible RMS in band-pass mid (DoG 1–4 px ≈ 2–8 nm) and coarse (DoG 4–12 px ≈ 8–24 nm) scales, estimated from cross-direction products `mean(F_k B_k)` so independent noise cancels | `D_k = 100[1 − 0.25^(coh_k/c50_k)]`, `D = 100 (D_mid/100)^0.8 (D_coarse/100)^0.2` |
| **Noise penalty** | robust σ of `H` after row/column-median removal: `σ_n = 1.4826·MAD(H_hp)` | `N = 100 n_ref²/(n_ref²+σ_n²)`, `n_ref = n50·√3` |
| **Line / Artifact penalty** | direction-specific row-offset and column-offset excess (robust RMS beyond white-noise sampling) + fraction of `|H_hp| > 6σ_n` pixels (spikes) | `L = 100/[1 + (1/3)·odds]`, `odds = 0.5(σ_row/row50)² + 0.5(σ_col/col50)² + (f_spike/10⁻⁴)²` |
| **Trace–retrace consistency** | zero-mean NCC of mid-band Forward vs Backward | `C = 100·clip(NCC)^p`, `p = ln 0.75 / ln NCC50 = 0.967` |

**Total:** weighted **geometric mean** `Q = 100·(D/100)^0.40·(N/100)^0.20·(L/100)^0.15·(C/100)^0.25`.
Geometric combination makes every pillar necessary: over-smoothed scans cannot buy quality with low noise and high agreement while
their detail is gone. Weights and anchors are fixed a priori; reference constants are the **medians of the 40 clean real scans**
(`configs/calibration.json`) — **no quality labels, no synthetic data for calibration, no fitting to corruption labels**.

**Measured on the 40 real scans:** Q median **75.5** (range **64.1–79.3**); session medians Albert **69.9**, Bob **71.5**, Clara **75.5**,
Diana **77.9**; noise σ_n 0.080–0.099 nm; reproducible mid-band detail 0.078–0.179 nm; mid-band NCC 0.51–0.82.
All 40 scans have identical orientation (same-orientation mid-band NCC median 0.74 vs 0.00/0.19/0.00 for row/col/both flips).

**Controlled corruptions (40 scans per level):** median Q and fraction of scans with clean > corrupted at the highest level —

| Family (levels) | Score range (lowest → highest level) | Worst-level median Δ | clean > corrupted |
|---|---|---|---|
| Additive Gaussian noise α=0.25…4 × Rq | 70.5 → 17.3 | −76.1% | 40/40 |
| Row offsets β=0.05…0.8 × Rq | 73.3 → 40.3 | −45.4% | 40/40 |
| Row-gain stripes γ=0.05…0.4 | 74.0 → 49.0 | −31.8% | 40/40 |
| Spikes density 10⁻⁴…10⁻² (amp 8 Rq) | 72.9 → 22.1 | −70.1% | 40/40 |
| Spikes amplitude 1…16 Rq (density 10⁻³) | 75.2 → 44.8 | −39.5% | 40/40 (undetected ≤2 Rq) |
| Gaussian blur σ=0.5…8 px | 76.6 → 77.5 (peak at 1 px, +3.5%) → 46.6 | −37.1% | 0/40 for σ≤1.5, 16/40 at 2 px, 24/40 at 3 px, 38/40 at 4 px, 40/40 at 6–8 px |

**Detail preservation:** median sub-score Detail falls 75 → 70 → 57 → 45 → 35 → 23 → 15 for σ = 0, 1, 2, 3, 4, 6, 8 px while Noise rises
75 → 87 → 96 → 98 → 99 → 100 → 100 and Consistency 75 → 80 → 87 → 91 → 94 → 97 → 99. Independent reference metrics at σ=8 px:
mid-band SSIM 0.011, mid-band RMS ratio 0.082, full-band SSIM 0.143; roughness Rq falls 0.387 → 0.255 nm, so a "smoother is better"
baseline keeps improving while detail is destroyed.

**Baselines (median Spearman ρ of severity vs oriented metric; negative = correct penalty):**
Proposed Q: noise/row offsets/row gain/spike density/spike amplitude **−1.00** (spike amplitude −1.00, 98% of scans ≤ −0.8) and blur **−0.65**
(non-monotonic by design; 40/40 clean > corrupted at σ=6–8 px). Roughness (−Rq) fails blur (**+1.00**); SNR fails row offsets (+0.94),
spikes (+0.83/+1.00) and blur (+1.00); Laplacian variance and Brenner gradient score noise/spikes/offsets as "sharper" (**+1.00**)
and only respond correctly to blur (−1.00).

**Known failure / limit cases (Figure 8):** (i) a flat, low-detail clean scan (Bob_B_2, Q 65.2) scores below the cohort median
because reproducible detail is weak, not because it is noisy; (ii) a row stripe reproduced identically in both directions
(shared stripe γ=0.2) is not penalised (median Q 76.3 vs 75.5; only 5/40 scans lower; at γ=0.4 Q falls to 46.1 via heteroscedastic
outliers/consistency) — trace–retrace logic cannot distinguish shared artifacts from real corrugation; (iii) mild blur σ≈1 px slightly
raises Q (+3.5%) on noisy scans; (iv) spikes ≤ 2·Rq at density 10⁻³ are below the 6σ_n half-difference threshold (median ΔQ 0.0/−0.5%).

## Limitations in brief (details in `docs/LIMITATIONS.md`)

- **No quality labels exist** for this dataset: the score is cohort-calibrated (anchor 75 = median of the 40 real scans), not an absolute
  metrological grade. Corruptions are controlled perturbations of real images, not proof of absolute experimental quality.
- **No claim of verified tip-degradation detection.** All 40 files share one probe model/UUID and four acquisition calibration sets
  (sessions); filename prefixes/suffixes A/B/C are not verified labels and are not used as ground truth.
- **Shared artifacts** reproduced identically in both scan directions are indistinguishable from genuine topography by trace–retrace tests;
  very flat clean scans are deliberately penalised by the detail pillar; mild smoothing can improve noisy scans slightly.
- Raw NHF files (0.903 GB) are not redistributed; figures/data contain derived tables only.

---

## Repository layout

```
challenge-1.12/
├── run.py                      CLI: --all | --image | --figures-only | --validate-figures | --calibrate
├── requirements.txt
├── configs/                    scoring.json, calibration.json (cohort medians), corruptions.json (levels + seed rule),
│                               visual_inspection.json (human/agent visual inspection record)
├── src/afm_quality/            reusable engine: preprocessing, features, scoring, corruptions, baselines,
│                               evaluation, plotting, figures (8 figures + captions/manifest/validation)
├── tests/                      pytest suite (unit + synthetic controlled patterns + real-data smoke tests)
├── results/                    actual CSV/JSON outputs of the 40-scan + 1,480-corruption evaluation
├── figures/                    8 figures × {png, tiff, pdf, svg} + captions/ + data/ + FIGURE-MANIFEST.csv,
│                               provenance.json, export_verification.json, font_verification.json,
│                               FIGURE-VALIDATION-REPORT.md, FIGURE-DESIGN-STANDARD.md, DATA-DICTIONARY.md, README.md
├── docs/                       METHODOLOGY.md, DATA_AUDIT.md, EVALUATION_REPORT.md, LIMITATIONS.md,
│                               REQUIREMENT_COVERAGE.md, REPRODUCIBILITY.md
├── notebooks/walkthrough.ipynb runnable executed walkthrough (loads result tables + scores one real scan)
└── submission/                 PROJECT_SUMMARY.md, DEMO_SCRIPT_2MIN.md, SUBMISSION_CHECKLIST.md
```

## Dataset access (read-only; not redistributed)

The 40 experimental files are the official Challenge 1.12 dataset linked from the challenge README
(`execution-tracking/official/1.12_README.md`: Google Drive folder `1ALy8IA1uBxepjo69RjkSTxgJgrN24MXO`). For this run they were already
present at `G:\michack-afm\datasets\1.12\*.nhf` (40 × 22,562,562 bytes = 902,502,480 bytes). This project only **reads** them.
No raw NHF data are copied into this directory or its figures.

## Status legend

- **IMPLEMENTED & TESTED:** engine, corruptions, evaluation pipeline, figures/exports, CLI (`pytest`: see final report).
- **SCIENTIFICALLY EVALUATED ON CONTROLLED PERTURBATIONS:** cohort behaviour of the 40 real scans; all corruption families; baselines.
- **NOT CLAIMED / HUMAN-ONLY REMAINING:** absolute quality labelling, verified tip-degradation detection, demo-video recording,
  official submission upload.
