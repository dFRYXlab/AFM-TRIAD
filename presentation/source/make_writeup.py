"""Build the 2-page A4 AFM TRIAD documentation / write-up PDF."""
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

OUT = Path(__file__).resolve().parents[1] / "reports"
OUT.mkdir(parents=True, exist_ok=True)
PDF = OUT / "AFM-TRIAD-2-Page-Writeup.pdf"
R = "C:/Windows/Fonts/"
pdfmetrics.registerFont(TTFont("Arial", R + "arial.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Bold", R + "arialbd.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Italic", R + "ariali.ttf"))
NAVY = colors.HexColor("#1F3A5F")
INK = colors.HexColor("#111827")
GREY = colors.HexColor("#374151")
LIGHT = colors.HexColor("#F1F5F9")
RULE = colors.HexColor("#CBD5E1")

title = ParagraphStyle("title", fontName="Arial-Bold", fontSize=16.5, leading=19, textColor=NAVY, spaceAfter=1)
sub = ParagraphStyle("sub", fontName="Arial", fontSize=8.0, leading=10, textColor=GREY, spaceAfter=4)
h = ParagraphStyle("h", fontName="Arial-Bold", fontSize=9.6, leading=11.5, textColor=NAVY, spaceBefore=4.5, spaceAfter=1.5)
body = ParagraphStyle("body", fontName="Arial", fontSize=7.75, leading=9.85, textColor=INK, spaceAfter=1.8, alignment=4)
bul = ParagraphStyle("bul", parent=body, leftIndent=9, bulletIndent=1, spaceAfter=1.3)
cell = ParagraphStyle("cell", fontName="Arial", fontSize=7.0, leading=8.5, textColor=INK)
cellb = ParagraphStyle("cellb", fontName="Arial-Bold", fontSize=7.0, leading=8.5, textColor=INK)
cellh = ParagraphStyle("cellh", fontName="Arial-Bold", fontSize=7.2, leading=8.7, textColor=colors.white)
small = ParagraphStyle("small", fontName="Arial", fontSize=6.9, leading=8.6, textColor=GREY, spaceAfter=1)

story = []
story.append(Paragraph("AFM TRIAD — Documentation and Write-up", title))
story.append(Paragraph("Microscopy Hackathon 3 · team dFRYX LAB / MTC · 18 December 2026 · Repository: github.com/dFRYXlab/AFM-TRIAD · Release v1.0.0: github.com/dFRYXlab/AFM-TRIAD/releases/tag/v1.0.0", sub))

story.append(Paragraph("1. Project overview", h))
story.append(Paragraph("AFM TRIAD delivers three independent AFM scientific studies (Challenges 2.10, 1.12 and 1.14) plus an optional local offline workbench that runs their validated engines in one application. The modules are separate studies with different data and limitations; the platform is an integration layer, not a unified scientific pipeline. The project is tested, documented and publicly released, but <b>no official challenge submission has been performed</b> (owner-only action). Raw NHF datasets are not redistributed because redistribution permission is unestablished; synthetic data, real-scan derived results and offline evaluations are labelled separately throughout.", body))

data = [[Paragraph("Module / challenge", cellh), Paragraph("Scientific question", cellh), Paragraph("Data and scope", cellh), Paragraph("Headline verified result", cellh)],
        [Paragraph("<b>2.10 SIMULATE</b><br/>When Heat Bends the Image: A Digital Twin of Thermal Drift in AFM (D. Alikin, Univ. Aveiro)", cell), Paragraph("How do lagging internal thermal states distort an AFM image during a raster scan?", cell), Paragraph("Synthetic four-node RC digital twin; illustrative uncalibrated parameters; 256×256 raster; 27 tests", cell), Paragraph("Peak drift |dx| 0.214 µm, |dz| 166.99 nm; flat 300 s hold still adds <b>+56.81 nm</b> vertical drift; image RMSE 74.7 nm", cell)],
        [Paragraph("<b>1.12 ASSESS</b><br/>Data Quality: Distinguishing Genuine Surface Features from Noise and Artifacts (H. Corte-León &amp; H. Gunstheimer, Nanosurf)", cell), Paragraph("Can genuine detail be separated from noise/artifacts without quality labels?", cell), Paragraph("40 real silicon NHF scans + 1,480 controlled corruptions (6 families); cohort-median calibration; 48 tests", cell), Paragraph("Cohort median Q 75.53 (range 64.09–79.25); all 6 families reduce Q at maximum severity for 40/40 scans; failure modes disclosed", cell)],
        [Paragraph("<b>1.14 RECONSTRUCT</b><br/>Force Curve Reconstruction: Evaluating Measurement Preservation in Undersampled AFM Force-Curve Reconstruction (Nanosurf)", cell), Paragraph("How much curve data can be removed while preserving shape, peak force and adhesion?", cell), Paragraph("All 9 official WaveMode NMA files; grouped row-band hold-out; 73,728 held-out curves per condition; 45 tests", cell), Paragraph("At 5% samples: PCA RMSE 0.369 nN (uniform) or 0.247 nN (importance) vs PCHIP 0.912 / cubic 0.950 nN; ~95% payload reduction (offline)", cell)]]
t = Table(data, colWidths=[67*mm, 40*mm, 35*mm, 40*mm], repeatRows=1)
t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), NAVY), ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
                        ("GRID", (0, 0), (-1, -1), 0.35, RULE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3), ("TOPPADDING", (0, 0), (-1, -1), 2.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2)]))
story.append(t)

story.append(Paragraph("2. Challenge 2.10 — SIMULATE (thermal drift digital twin, synthetic)", h))
story.append(Paragraph("<b>Method.</b> A four-node coupled thermal RC network (stage, holder, scanner, ambient; time constants 7.73–495 s) is propagated by matrix exponentials for piecewise-linear temperature programmes. Linear effective thermomechanics converts nodal temperatures to relative displacement d(t) = u_surface − u_tip in X/Y/Z. Four virtual sample-holder sensors add stationary AR(1) readout noise. A deterministic synthetic 4×4 µm surface is sampled with a 256×256 trace-only raster (2 ms pixel dwell, 4 ms flyback); z_dist(x,y) = z_ref(x − dx(t), y − dy(t)) + dz(t). Nominal programme: 25→37 °C at 3 °C/min, 300 s hold, cool at 3 °C/min; scan 110.0–242.1 s.", body))
story.append(Paragraph("<b>Actual results.</b> Nominal peak drift: |dx| = 0.214 µm (at 444 s), |dy| = 0.164 µm (at 452 s), |dz| = 166.99 nm (at 542 s). During the flat hold (240–540 s), holder temperature rises 30.52→34.84 °C and vertical drift grows <b>+56.81 nm</b> (110.15→166.96 nm); Δx = +0.0674 µm, Δy = +0.0543 µm. Scan distortion: RMSE 74.68 nm, mean bias +70.89 nm; phase-correlation shift (+4.90, +3.23) px vs mean applied (+5.57, +4.19) px. A separate held-out programme (25→40 °C at 5 °C/min, 360 s hold, never used for tuning) gives peak |dx| 0.2695 µm, |dz| 210.20 nm, image RMSE 138.67 nm.", body))
story.append(Paragraph("<b>Validation and limitations.</b> 27 automated tests passed; independent DOP853 ODE cross-check max |ΔT| = 1.84×10<super>−9</super> °C; output-step invariance 3.57×10<super>−12</super> nm; zero excitation gives zero drift; injected (+3.50, −2.00) px and +18.00 nm shift recovered within tolerance. Limitations: synthetic surface and illustrative, uncalibrated parameters; linear RC and read-out; additive stationary noise only; trace-only raster without scanner feedback or Z-feedback; not a full instrument model and not experimentally validated. <b>Conclusion:</b> a compact RC twin explains why a flat temperature programme still bends and drifts an AFM image.", body))

story.append(Paragraph("3. Challenge 1.12 — ASSESS (interpretable image quality score, real scans)", h))
story.append(Paragraph("<b>Method.</b> Interpretable score <b>Q = 100·(D/100)<super>0.40</super>·(N/100)<super>0.20</super>·(L/100)<super>0.15</super>·(C/100)<super>0.65</super></b> from multi-scale coherent Detail (D), noise (N), line/artifact/consistency components (L, C) estimated from trace–retrace statistics. Calibration uses cohort medians only; no learned classifier and no corruption data are used to tune the score. Evaluated on all 40 real silicon NHF scans and 1,480 controlled corruptions across six families (noise, row offsets, row gain, spikes, blur, shared stripe), with roughness/SNR baselines.", body))
story.append(Paragraph("<b>Actual results.</b> Real cohort (n = 40): median Q <b>75.53</b>, range 64.09–79.25 (mean 73.19, SD 5.01). Example real scan Bob_A_19.nhf (500×500 px, 1×1 µm): clean Q 77.5; additive noise α = 1.0 gives Q 33.6; heavy blur σ = 6 px gives Q 67.0 and lowers Detail to 39.0. Across all 40 scans, all six corruption families reduce median Q at maximum severity for <b>40/40 scans</b>: noise α = 4.0 → median Q 17.30; row offsets β = 0.8 → 40.26; heavy blur σ = 8 px → 46.65 with median Detail 15.35 (from 74.9 clean); shared stripe γ = 0.8 → 20.63. <b>Disclosed failure modes:</b> mild blur σ ≤ 1.5 px can raise Q above clean (σ = 0.75 px: 80.6 vs 77.5); mild shared stripes γ = 0.1–0.2 are under-penalised (median Q 76.1–76.3); flat clean scans score lower.", body))
story.append(Paragraph("<b>Validation and limitations.</b> 48 automated tests passed; all 40 scans audited; 1,480 corruptions regenerated from stored seeds; orientation audit and conventional baselines reported. Limitations: no verified real quality labels; cohort-relative score, not an absolute grade and <b>not a verified tip-degradation detector</b>; calibration tied to this silicon cohort; synthetic corruptions are sensitivity tests, not measured instrument failure frequencies. <b>Conclusion:</b> a transparent four-component score separates severe artifacts from genuine detail while exposing its blind spots.", body))

story.append(Paragraph("4. Challenge 1.14 — RECONSTRUCT (measurement preservation under subsampling, offline)", h))
story.append(Paragraph("<b>Method.</b> All 9 official Polymer WMNMA WaveMode files (4,947,850,798 bytes; 166–612 samples per wave period; two directions) were evaluated with grouped row-band hold-out: each force map is split into four contiguous row bands, one band is held out, and three bands supply PCA-training and internal-validation curves. Across 9 files × 2 directions × 4 folds this yields <b>73,728 held-out curves per method/mask/fraction condition</b>. Retained fractions: 50%, 25%, 10%, 5% (plus 100% identity). Methods: linear, PCHIP, natural cubic spline, and low-rank ridge-PCA (rank {4,8,12,16}, ridge {1e-6,1e-4,1e-2,1e-1} chosen on training-only validation). Masks: uniform grid including endpoints, or training-derived D-optimal importance mask from pivoted QR of the training PCA basis. Targets: curve RMSE/nRMSE/R², peak repulsive force and adhesion magnitude errors. No test curve ever enters training, hyperparameter selection or mask construction.", body))
story.append(Paragraph("<b>Actual results (pooled held-out means, 73,728 curves per row).</b> At 5% retained samples, ridge-PCA reaches <b>RMSE 0.369 nN</b> (uniform) or <b>0.247 nN</b> (training-derived importance) vs PCHIP 0.912 nN and cubic 0.950 nN; importance PCA also gives adhesion MAE 0.177 nN vs 0.413 nN uniform. At 10%, uniform PCA RMSE 0.182 nN is slightly better than cubic 0.188 nN, but cubic is better for peak force (0.093 vs 0.111 nN MAE) and adhesion (0.056 vs 0.140 nN MAE). At 25%, uniform cubic RMSE 0.0757 nN beats PCA 0.162 nN, with peak MAE 0.050 nN and adhesion MAE 0.024 nN. Importance sampling is not uniformly better (cubic importance RMSE 3.57 nN at 5%). Worst-RMSE held-out curve (PCA uniform 5%, file F03) has RMSE 7.03 nN. Retained 5%/10%/25%/50% corresponds to about 95.0%/90.0%/75.0%/50.0% estimated raw int16 payload reduction.", body))
story.append(Paragraph("<b>Validation and limitations.</b> 45 automated tests passed; grouped folds prevent within-map leakage; metrics stored with pooled standard deviations, stratum standard errors and paired comparisons. Limitations: offline subsampling only — <b>no AFM instrument speed-up or memory benefit was measured</b>; calibrated WaveMode interaction force is not independent quasi-static spectroscopy; worst-case curves can fail badly; data reduction is a payload estimate. <b>Conclusion:</b> PCA is strongest at aggressive 5–10% retention for curve shape, while splines preserve peak force and adhesion better from 10% onward; method choice must follow the measurement objective.", body))

story.append(Paragraph("5. Integrated AFM TRIAD Workbench v1.0.0", h))
story.append(Paragraph("Local offline Python workbench with SIMULATE, ASSESS and RECONSTRUCT modules, loopback-only server, synthetic demo inputs plus authorised NHF upload, and CSV/JSON/HTML scientific-report exports. <b>Portable Windows x64 ZIP:</b> 94,592,853 bytes, SHA-256 01629a510b8be62506869227d27f79c0c14cf46c8388dd93a66390c346f6a9a6; extracted acceptance <b>43/43 PASS</b> (fresh path with spaces, restricted PATH, loopback-only, all modules, numerical consistency, exports, validation errors, clean shutdown). Environment A (Python launcher) vs B (frozen portable exe): 18/18 benchmark runs OK and numerically identical for all three modules; ASSESS 69.47 matches standalone 69.4727. <b>Limitations:</b> genuine clean Windows VM/Sandbox validation was <b>not tested</b> (the restricted-PATH extracted-ZIP test is separate evidence, not equivalent); in-app SIMULATE preview is 160×160 vs standalone 256×256; interactive uploaded-NHF RECONSTRUCT is a small-subset demonstration, not the full grouped study.", body))

story.append(Paragraph("6. Deliverables and links", h))
links = [
    ["GitHub repository", "https://github.com/dFRYXlab/AFM-TRIAD"],
    ["GitHub Release v1.0.0 (portable ZIP, reports, earlier presentation/video assets)", "https://github.com/dFRYXlab/AFM-TRIAD/releases/tag/v1.0.0"],
    ["Google Drive — AFM TRIAD final deliverables", "https://drive.google.com/drive/folders/16gixZJ5R5G-vpjtQcm1hztn05NmfkF3W"],
    ["A1 posters (integrated + 2.10 / 1.12 / 1.14) and 10-slide presentation", "github.com/dFRYXlab/AFM-TRIAD/tree/main/presentation (posters/, slides/, figures/, PRESENTATION-INDEX.md)"],
    ["Workbench execution report (5 pages, PDF) and acceptance report", "github.com/dFRYXlab/AFM-TRIAD/tree/main/reports (or Release assets)"],
    ["Raw datasets (not redistributed) via official challenge repository", "https://github.com/KalininGroup/2026_ML_for_Microscopy"],
]
ld = [[Paragraph("<b>Resource</b>", cellh), Paragraph("<b>Where</b>", cellh)]] + [[Paragraph(a, cellb), Paragraph(b, cell)] for a, b in links]
lt = Table(ld, colWidths=[72*mm, 110*mm], repeatRows=1)
lt.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), NAVY), ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
                        ("GRID", (0, 0), (-1, -1), 0.35, RULE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3), ("TOPPADDING", (0, 0), (-1, -1), 1.8), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.8)]))
story.append(lt)
story.append(Spacer(1, 2.5))
story.append(Paragraph("Scope, integrity and owner-only actions: all displayed numbers are from frozen project outputs, tables or tests; no algorithm, parameter or held-out result was changed for presentation. The workbench does not claim clean-machine Windows validation or experimental calibration for 2.10. Earlier v1.0.0 animated presentation and silent base video remain available; no new video was produced in this pass. Official submission forms, final human video recording/approval, eligibility and dataset redistribution permissions remain owner-only and were <b>not performed</b>.", small))
story.append(Paragraph("Poster and figure provenance: challenge-2.10 is synthetic; Challenge 1.12 uses real Nanosurf NHF scans read in place and releases only derived arrays/tables; Challenge 1.14 is an offline grouped hold-out study on the 9 official files. Licence: MIT for original code/documentation/derived figures to the extent permitted by dataset terms. Acknowledgments: Microscopy Hackathon 3 organisers; challenge proposers Denis Alikin (University of Aveiro), Héctor Corte-León and Hans Gunstheimer (Nanosurf); open-source scientific Python contributors.", small))

doc = SimpleDocTemplate(str(PDF), pagesize=A4, leftMargin=12*mm, rightMargin=12*mm, topMargin=10*mm, bottomMargin=9*mm,
                        title="AFM TRIAD — Documentation and Write-up (2 pages)", author="dFRYX LAB / MTC")
doc.build(story)
print("wrote", PDF, PDF.stat().st_size)
