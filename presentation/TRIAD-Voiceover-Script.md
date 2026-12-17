# AFM TRIAD — Voiceover Script (English)

**Target duration:** 2 minutes (1:55–2:05 acceptable). **Status:** script prepared; provisional subtitles unless actual audio timing is verified.  
**Word count:** 270 words (approximately 2.08 minutes at 130 words/min).

## Narration with provisional timecodes

- **0:00–0:05** — AFM TRIAD is one offline workbench for three Microscopy Hackathon challenges.
- **0:05–0:10** — thermal drift, image quality, and force-curve reconstruction.
- **0:10–0:16** — Challenge 2.10 asks how heat bends an AFM image.
- **0:16–0:21** — Challenge 1.12 asks how to separate real detail from noise and artifacts.
- **0:21–0:26** — Challenge 1.14 asks how much force-curve data can be removed while preserving measurements.
- **0:26–0:33** — For thermal drift, a four-node RC twin couples stage, holder, scanner and ambient enclosure.
- **0:33–0:38** — A timed raster scan applies XYZ displacement at each pixel timestamp.
- **0:38–0:44** — Nominal lateral drift peaks at 0.214 micrometres; vertical drift reaches 167 nanometres.
- **0:44–0:51** — During a flat 300-second hold, vertical drift still grows 56.8 nanometres.
- **0:51–0:54** — A held-out programme produces larger drift,
- **0:54–0:59** — and faster heating raises hold drift rate while lowering early-plateau image error.
- **0:59–1:05** — For image quality, Q combines reproducible multiscale detail, noise,
- **1:05–1:09** — line artifacts and consistency, calibrated without quality labels.
- **1:09–1:14** — Across 40 scans and 1,480 corruptions, Q falls for noise, lines and spikes,
- **1:14–1:19** — and penalises over-smoothing where roughness and sharpness baselines fail.
- **1:19–1:22** — Mild blur and shared stripes remain documented failures.
- **1:22–1:27** — For force curves, each map is split into held-out row bands.
- **1:27–1:32** — We compare interpolation with low-rank PCA and training-derived sampling.
- **1:32–1:38** — At five percent retained samples, PCA cuts curve error to 0.37 nanonewtons, or 0.25 with importance sampling,
- **1:38–1:44** — versus about 0.9 for interpolation. At ten percent or more, cubic spline remains strong.
- **1:44–1:48** — Payload falls by roughly ninety to ninety-five percent offline.
- **1:48–1:53** — AFM TRIAD puts all three validated engines in one local workbench.
- **1:53–1:58** — Portable acceptance passed forty-three of forty-three checks with identical numerical outputs.
- **1:58–2:02** — Limits remain synthetic or retrospective,
- **2:02–2:06** — with offline payload estimates, not instrument speed-up claims.
- **2:06–2:10** — All three projects are reproducible and ready for human review.

## Delivery notes
- Clear pronunciation: AFM, RC, PCHIP, PCA, NG, nN, µm. Pauses at slide boundaries; do not read slide titles verbatim.
- Combined TRIAD presentation does not replace any mandatory challenge-specific submission video; separate challenge scripts are in each challenge `submission/` folder.
- If a voiceover is recorded, verify subtitle sync against the actual audio duration and update timings; current SRT/VTT timings are provisional estimates.
