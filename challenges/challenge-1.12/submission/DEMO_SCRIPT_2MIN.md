# DEMO SCRIPT — 2 minutes (Challenge 1.12, team MTC)

**Title:** Distinguishing Genuine Surface Features from Noise and Artifacts in Atomic Force Microscopy
**Format:** screen-recorded walkthrough of this repository + figures. Target length 1:55–2:00. Spoken words ≈ 260–280.
*Status: script only — video recording is human-only and NOT done.*

---

### 0:00–0:12 — Hook & problem
**Screen:** `README.md` title block + Figure 1 (four real scans, Forward/Backward/half-difference + score bars).
**Say:** "An AFM image of silicon mixes real surface texture with noise, line glitches and spikes. Smoothing hides noise but erases
detail; sharpness metrics reward noise. We built a 0–100 quality score that rewards reproducible surface detail and penalises noise,
line artefacts, spikes — and over-smoothing."

### 0:12–0:30 — Data & orientation check
**Screen:** `docs/DATA_AUDIT.md` table + Figure 4d (orientation audit).
**Say:** "All 40 real Nanosurf NHF scans, 1 µm, 500 by 500 pixels, four sessions, one probe, no quality labels. Before scoring we verified
the Forward/Backward orientation empirically: the same orientation wins for 40 of 40 scans, median mid-band agreement 0.74 versus 0.00
for a row flip."

### 0:30–1:00 — How the score works
**Screen:** Figure 2 schematic; highlight Figure 1 breakdown panel (e.g. Bob_C_26 Q 79.2).
**Say:** "We remove only a tilt plane per direction and form the trace–retrace average T and half-difference H. Four interpretable
pillars, anchored at 75 for the cohort median: Detail from coherent cross-direction band-pass amplitudes at two scales — noise cancels
in the cross-product; Noise from the robust spread of H; Line/Artifact from direction-specific row and column offsets plus 6-sigma
outliers; and Consistency from mid-band trace–retrace correlation. Q is a weighted geometric mean with weights 0.40, 0.20, 0.15, 0.25 —
so losing detail cannot be compensated by looking smooth."

### 1:00–1:25 — Controlled corruption results
**Screen:** Figure 5 (six curves).
**Say:** "We corrupted every real scan at 37 levels with stored seeds. Noise drops median Q from 75 to 17; row offsets to 40; spikes to
22; and at the worst level all 40 scans drop. Gaussian blur is the interesting one: mild blur up to 1.5 pixels slightly raises Q because
it removes noise — but from 4 pixels Q falls, reaching 46.6 at sigma 8, 37% below clean, with 40 of 40 scans below clean."

### 1:25–1:45 — Detail preservation & baselines
**Screen:** Figure 7f/7g then Figure 6 heatmaps.
**Say:** "Detail falls monotonically from 75 to 15 while Noise, Line and Consistency rise to near 100 — the geometric mean forces Q down.
Roughness keeps falling, so a 'smoother is better' baseline prefers the destroyed image. In the baseline matrix, the proposed score is
minus 1.0 on noise, line offsets, row gain and spikes, while Laplacian and Brenner reward noise as sharper, and Rq and SNR reward blur."

### 1:45–2:00 — Failure cases, limitations, takeaway
**Screen:** Figure 8 panels (a), (c), (d).
**Say:** "We also show where it fails: a stripe shared identically by both directions is not penalised at mild severity; a flat clean scan
scores below median for lacking detail; and spikes below about one to two times roughness stay under the 6-sigma threshold. No labels
exist, so the score is cohort-relative — not verified tip-degradation detection. But it is deterministic, fast and comes with full code,
tests and a validation report. Thank you."

---

### Optional live commands (if recording a terminal instead of slides)

```powershell
cd G:\michack-afm\challenge-1.12
# 0:35  score one real file and show the per-feature breakdown (~3 s)
G:\michack-afm\.venv\Scripts\python.exe run.py --image G:\michack-afm\datasets\1.12\Bob_A_19.nhf
# 1:00  show headline tables
G:\michack-afm\.venv\Scripts\python.exe -c "import pandas as pd; d=pd.read_csv('results/corruption_summary.csv'); print(d[d.corruption.isin(['noise','blur'])][['corruption','level','score_median','rel_delta_median_pct','frac_clean_gt_corrupted']].round(2).to_string(index=False))"
# 1:25  open figures/fig05_corruption_response.png and figures/fig07_detail_preservation.png
# 1:45  run tests (~1 min) or show figures/FIGURE-VALIDATION-REPORT.md status PASS
G:\michack-afm\.venv\Scripts\python.exe -m pytest tests -q
```

**Do not claim in the video:** verified tip-degradation detection, absolute quality grades, or that shared artefacts are detected.
**Human-only remaining after recording:** upload/export of video, official challenge submission.
