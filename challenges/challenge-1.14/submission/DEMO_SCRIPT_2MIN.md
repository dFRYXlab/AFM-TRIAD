# Two-minute demonstration script — Challenge 1.14

**Title:** Evaluating Measurement Preservation in Undersampled AFM Force-Curve Reconstruction
**Format:** spoken script with screen cues; approximate timing 2:00. Do not claim a recording exists; none was recorded.

| Time | Screen / visual | Narration |
|---|---|---|
| 0:00–0:15 | Title + Fig. 1 (protocol schematic) | "WaveMode force maps contain hundreds of thousands of force curves per scan. We asked how much of each curve can be removed while still preserving the curve and the physical numbers we extract from it." |
| 0:15–0:35 | Fig. 1 panels (a)–(c) | "We evaluated all nine official Nanosurf NHF files, 4.95 gigabytes. Each curve is calibrated to force in nanonewtons using the stored deflection sensitivity and spring constant. We split every force map into four row bands, held out one band completely, and fitted PCA, masks and validation only on the other three. So no related curves and no test values leak into training." |
| 0:35–0:55 | Fig. 2, panels (a), (c), (e) | "We kept 50, 25, 10 and 5 percent of samples. At 50 percent, cubic spline interpolation is essentially exact. At 5 percent, look at panel (c): linear, PCHIP and cubic interpolation miss the repulsive peak. Low-rank PCA, shown in blue, uses its training-only basis to recover the peak shape." |
| 0:55–1:15 | Fig. 3 | "Across 73,728 held-out curves per condition, PCA RMSE at 5 percent is 0.37 nanonewtons, versus 0.91 to 0.95 for the interpolation baselines. But at 10 percent and above, the story changes: cubic spline is at least as good, and it is better for physical measurements." |
| 1:15–1:35 | Fig. 4 | "We did not stop at curve error. Peak repulsive force and adhesion magnitude matter scientifically. At 5 percent uniform sampling, PCA keeps peak-force error at 0.14 nanonewtons, while its adhesion error is still 0.41 nanonewtons, no better than baselines. Training-derived importance sampling, shown in the lower row, lowers adhesion error to 0.18 nanonewtons and curve RMSE to 0.25. It only helps at this aggressive fraction, not at higher retention." |
| 1:35–1:50 | Fig. 5 + Fig. 6 | "The trade-off is practical: 95 percent fewer curve bytes at 5 percent, with clear accuracy differences between peak force and adhesion. Failure cases also matter: PCHIP can miss an adhesion dip by almost 3 nanonewtons even when its global RMSE looks modest, and an anomalous pixel can produce extreme errors, so we report worst cases alongside means." |
| 1:50–2:00 | Closing slide: files/links | "Everything is reproducible from the included script, configuration and pinned environment. This is offline reconstruction evidence, not an instrument-speed test. Thank you." |

**One-line takeaway:** At 5% retained samples, low-rank PCA preserves curves and peak force far better than interpolation, and training-derived importance sampling additionally recovers adhesion; at 10% or more, cubic spline remains a strong, often better choice.
