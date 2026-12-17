# 2-Minute Demo Script — Challenge 2.10 (team MTC)

**Project:** Modeling Time-Dependent Thermal Drift and Raster-Scan Distortion in Atomic Force Microscopy  
**Format:** live screen demo or recorded video script (≈2:00; **video NOT recorded by this workstream**)  
**Before recording:** open `figures/` previews or run `python run.py --all` and `python -m pytest`; keep `figures/fig01…fig09` previews or `results/figure_previews/` ready. Do not claim experimental calibration.

---

### 0:00–0:15 — Hook and identity

**Say:** “This is Challenge 2.10, *When Heat Bends the Image*, from team MTC. Our project is *Modeling Time-Dependent Thermal Drift and Raster-Scan Distortion in Atomic Force Microscopy*: a compact, runnable thermal digital twin that links a stage-heating programme to x, y, z tip–sample drift and to a distorted AFM scan.”

**Show:** `figures/fig01_methodology_diagram.png` (methodology schematic). Point along the five boxes: heating programme → four-node RC network → sensors/thermomechanical read-out → timed raster → distorted map.

---

### 0:15–0:35 — Model and scope

**Say:** “We use four lumped thermal nodes — stage, sample-plus-holder, scanner/cantilever environment and ambient enclosure — with four time constants from 7.7 to 495 seconds. Their temperatures map linearly to x, y and z drift via assumed effective coefficients in micrometres per kelvin. Four virtual holder sensors add seeded AR(1) readout noise. Everything is synthetic and the parameters are illustrative; we do not claim experimental calibration.”

**Show:** `figures/fig02_temperature_programme_internal_states.png` and `figures/fig03_virtual_sensor_readings.png`.

---

### 0:35–0:55 — Why drift continues on a flat plateau

**Say:** “Here is the central result. The stage programme is flat at 37 degrees for 300 seconds, but the internal nodes are not in equilibrium. The holder rises from 30.5 to 34.8 degrees. Vertical drift keeps growing from 110 to 167 nanometres — a 56.8 nanometre change during the hold. Twenty seconds after hold onset the stage node is already at 92 percent of its step, yet dz over dt is still plus 0.455 nanometres per second. Lateral drift even reverses sign inside the hold.”

**Show:** `figures/fig08_plateau_continued_drift.png`.

---

### 0:55–1:15 — From drift to image distortion

**Say:** “We scan 256 by 256 pixels over four micrometres in 132 seconds, with explicit pixel-centre timestamps and flyback. At each pixel time the reference surface is sampled at x minus dx, y minus dy, then vertical drift is added. The nominal scan has an RMSE of 74.7 nanometres, a mean bias of plus 70.9 nanometres, and a phase-correlation shift of about 4.9 by 3.2 pixels. The difference map and zoom overlay show both the lateral shift and the raised apparent height.”

**Show:** `figures/fig04_xyz_displacement.png`, then `figures/fig05_reference_vs_distorted_maps.png` (point to panels a–c, then zoom and contour overlay).

---

### 1:15–1:35 — Held-out programme and sweeps

**Say:** “The held-out programme — 5 degrees per minute to 40 degrees, 360-second hold — was never used to fit or select parameters. With the same model it gives peak drift of 0.27 micrometres in x, 0.21 micrometres in y and 210 nanometres in z, and image RMSE of 138.7 nanometres. In the sweeps, raising heating rate from 1.5 to 6 degrees per minute increases hold drift rate from 0.284 to 0.771 nanometres per second and hold-integrated vertical drift from 31.6 to 85.3 nanometres. Hold duration changes the timing and peak; the 300- and 600-second scans are identical only because both are still in the same early-hold state at our fixed scan window.”

**Show:** `figures/fig07_heldout_programme_evaluation.png`, then `figures/fig06_parameter_sweeps.png`.

---

### 1:35–1:50 — Validation and limitations

**Say:** “Validation passes 27 automated tests. The exact piecewise-linear matrix exponential agrees with an independent DOP853 ODE solver to 1.8 times 10 to the minus 9 degrees Celsius, zero excitation gives exactly zero drift, and a known 3.5-pixel, minus 2-pixel, plus 18-nanometre injection is recovered within 0.21 and 0.04 pixels with the offset recovered exactly. Limitations are explicit: reduced linear model, synthetic inputs, no experimental calibration, no full AFM controller or tip–sample physics.”

**Show:** `figures/fig09_model_validation_and_limitations.png` (point to panels a, c, d).

---

### 1:50–2:00 — Reproducibility and close

**Say:** “Everything regenerates with `python run.py --all`, all nine figures export as 600-dpi PNG and TIFF plus PDF and SVG, and the audit files, captions and provenance are in the repository. Thank you — questions welcome.”

**Show:** `README.md` quick-start block or `figures/FIGURE-MANIFEST.csv` summary. End on figure 1 or the nominal reference-vs-distorted comparison.

---

### Backup talking points (if asked)

- **Is this calibrated?** No. Parameters are illustrative; validation is numerical/procedural/synthetic only.
- **Why is phase-correlation shift smaller than mean applied drift?** Drift changes during the scan, so features are sheared/bent rather than uniformly translated; uniform injection tests verify estimator accuracy.
- **Why does faster heating lower early-plateau image RMSE despite larger hold drift?** At the fixed scan start (hold+5 s), slower internal nodes lag further behind for faster heating, so absolute displacement during that early scan is smaller even though the hold-phase drift rate and integrated hold change are larger.
- **Why are 300 s and 600 s hold images identical?** With the common scan window at 330–462 s, both runs are in the identical early-hold thermal state; differences appear later in the hold/cooling (peak |dz| 167.0 vs 170.7 nm).
