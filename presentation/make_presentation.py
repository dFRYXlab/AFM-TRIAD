"""Build editable 16:9 AFM TRIAD presentation with native PowerPoint animations and narration assets."""
from __future__ import annotations

import csv, json, re, shutil
from pathlib import Path
from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

AFM = Path(r"G:\michack-afm")
DELIV = AFM / "deliverables"
OUT = DELIV
ASSETS = DELIV / "TRIAD-Video-Assets"
DEMO = DELIV / "TRIAD-Workbench-Demo"
for d in (ASSETS, DEMO):
    d.mkdir(parents=True, exist_ok=True)
FONT = "Times New Roman"
BLACK = RGBColor(0, 0, 0)
DARK = RGBColor(25, 25, 25)
GREY = RGBColor(90, 90, 90)
P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"

prs = Presentation()
prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
SLIDE_W = 13.333; SLIDE_H = 7.5
SAFE_TOP = 6.12  # no essential content below this: bottom 15% subtitle-safe area


def add_text(slide, x, y, w, h, paras, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=1.0, space_after=4):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = Inches(0.02); tf.margin_right = Inches(0.02); tf.margin_top = Inches(0.02); tf.margin_bottom = Inches(0.02)
    first = True
    for item in paras:
        if isinstance(item, str):
            item = {"text": item}
        p = tf.paragraphs[0] if first else tf.add_paragraph(); first = False
        p.alignment = item.get("align", align)
        p.line_spacing = item.get("line_spacing", line_spacing)
        p.space_after = Pt(item.get("space_after", space_after))
        p.space_before = Pt(item.get("space_before", 0))
        p.level = item.get("level", 0)
        run = p.add_run(); run.text = item["text"]
        f = run.font; f.name = FONT; f.size = Pt(item.get("size", 18)); f.bold = item.get("bold", False); f.italic = item.get("italic", False)
        f.color.rgb = item.get("color", BLACK)
    return tb


def add_rule(slide, y=1.05, x0=0.55, x1=12.78, width=1.1):
    from pptx.util import Inches as I
    ln = slide.shapes.add_connector(1, I(x0), I(y), I(x1), I(y))
    ln.line.color.rgb = BLACK; ln.line.width = Pt(width)
    return ln


def add_pic(slide, path, x, y, w=None, h=None):
    with Image.open(path) as im:
        iw, ih = im.size
    if w is not None and h is None:
        h = w * ih / iw
    elif h is not None and w is None:
        w = h * iw / ih
    bottom = y + h
    if bottom > SAFE_TOP:
        scale = (SAFE_TOP - y) / h
        w *= scale; h *= scale
    pic = slide.shapes.add_picture(str(path), Inches(x), Inches(y), Inches(w), Inches(h))
    return pic, w, h


def add_title(slide, title, number, subtitle=None):
    tb = add_text(slide, 0.55, 0.28, 11.5, 0.7, [{"text": title, "size": 26, "bold": True, "color": BLACK}], anchor=MSO_ANCHOR.MIDDLE)
    if subtitle:
        add_text(slide, 0.55, 0.88, 11.8, 0.3, [{"text": subtitle, "size": 11.5, "color": GREY, "italic": True}])
        add_rule(slide, y=1.22)
    else:
        add_rule(slide, y=1.05)
    add_text(slide, 12.15, 0.30, 0.65, 0.3, [{"text": f"{number}/10", "size": 10, "color": GREY, "align": PP_ALIGN.RIGHT}])
    return tb


# ------------------------------------------------------------------ animation XML
def _ctn(id_, **attrs):
    el = etree.Element(f"{{{P_NS}}}cTn", nsmap={"p": P_NS})
    el.set("id", str(id_))
    for k, v in attrs.items():
        el.set(k, str(v))
    return el


def _cond(delay="0", evt=None):
    st = etree.Element(f"{{{P_NS}}}stCondLst")
    c = etree.SubElement(st, f"{{{P_NS}}}cond")
    if evt: c.set("evt", str(evt))
    c.set("delay", str(delay))
    return st


def _effect_par(shape_id, effect, cid):
    """Return (par_element, next_id)."""
    kind = {"appear": (1, "entr", 0), "fade": (10, "entr", 0), "wipe": (22, "entr", 4), "wipe_up": (22, "entr", 8), "pulse": (26, "emph", 0)}[effect]
    presetID, presetClass, subtype = kind
    par = etree.Element(f"{{{P_NS}}}par")
    ctn = _ctn(cid, presetID=presetID, presetClass=presetClass, presetSubtype=subtype, fill="hold", nodeType="clickEffect"); cid += 1
    par.append(ctn); ctn.append(_cond("0"))
    child = etree.SubElement(ctn, f"{{{P_NS}}}childTnLst")
    if effect == "pulse":
        anim = etree.SubElement(child, f"{{{P_NS}}}animScale")
        cb = etree.SubElement(anim, f"{{{P_NS}}}cBhvr")
        c2 = _ctn(cid, dur="450", autoRev="1"); cid += 1
        cb.append(c2); c2.append(_cond("0")); tgt = etree.SubElement(cb, f"{{{P_NS}}}tgtEl"); sp = etree.SubElement(tgt, f"{{{P_NS}}}spTgt"); sp.set("spid", str(shape_id))
        by = etree.SubElement(anim, f"{{{P_NS}}}by"); by.set("x", "106000"); by.set("y", "106000")
        return par, cid
    # entrance: set visibility
    st = etree.SubElement(child, f"{{{P_NS}}}set")
    cb = etree.SubElement(st, f"{{{P_NS}}}cBhvr")
    c2 = _ctn(cid, dur="1", fill="hold"); cid += 1
    cb.append(c2); c2.append(_cond("0")); tgt = etree.SubElement(cb, f"{{{P_NS}}}tgtEl"); sp = etree.SubElement(tgt, f"{{{P_NS}}}spTgt"); sp.set("spid", str(shape_id))
    attrs = etree.SubElement(cb, f"{{{P_NS}}}attrNameLst"); an = etree.SubElement(attrs, f"{{{P_NS}}}attrName"); an.text = "style.visibility"
    to = etree.SubElement(st, f"{{{P_NS}}}to"); sv = etree.SubElement(to, f"{{{P_NS}}}strVal"); sv.set("val", "visible")
    if effect in ("fade", "wipe", "wipe_up"):
        ae = etree.SubElement(child, f"{{{P_NS}}}animEffect"); ae.set("transition", "in")
        ae.set("filter", "fade" if effect == "fade" else ("wipe(right)" if effect == "wipe" else "wipe(up)"))
        cb = etree.SubElement(ae, f"{{{P_NS}}}cBhvr")
        c3 = _ctn(cid, dur="500"); cid += 1
        cb.append(c3); c2 = etree.SubElement(cb, f"{{{P_NS}}}tgtEl"); sp2 = etree.SubElement(c2, f"{{{P_NS}}}spTgt"); sp2.set("spid", str(shape_id))
    return par, cid


def animate(slide, groups, transition="fade"):
    """groups: list of clicks; each click is list of (shape, effect). Native clickEffect XML."""
    sld = slide._element
    # remove existing timing/transition
    for tag in ["transition", "timing"]:
        for el in sld.findall(qn(f"p:{tag}")):
            sld.remove(el)
    # insert before extLst if present
    tr = etree.Element(qn("p:transition"), nsmap={"p": P_NS}); etree.SubElement(tr, qn("p:fade"))
    sld.append(tr)
    timing = etree.Element(qn("p:timing"), nsmap={"p": P_NS})
    tn = etree.SubElement(timing, qn("p:tnLst"))
    par0 = etree.SubElement(tn, qn("p:par"))
    c1 = _ctn(1, dur="indefinite", restart="never", nodeType="tmRoot"); par0.append(c1)
    ch1 = etree.SubElement(c1, qn("p:childTnLst"))
    seq = etree.SubElement(ch1, qn("p:seq"), concurrent="1", nextAc="seek")
    c2 = _ctn(2, dur="indefinite", nodeType="mainSeq"); seq.append(c2)
    main = etree.SubElement(c2, qn("p:childTnLst"))
    cid = 3
    for click in groups:
        # top-level click par (id 3,4,.. structure): par -> cTn(fill hold) -> stCond delay indefinite -> childTnLst -> par -> cTn(fill hold) delay0 -> childTnLst -> effect par(s)
        par_clk = etree.SubElement(main, qn("p:par"))
        c_clk = _ctn(cid, fill="hold"); cid += 1; par_clk.append(c_clk); c_clk.append(_cond("indefinite"))
        ch_clk = etree.SubElement(c_clk, qn("p:childTnLst"))
        par_in = etree.SubElement(ch_clk, qn("p:par"))
        c_in = _ctn(cid, fill="hold"); cid += 1; par_in.append(c_in); c_in.append(_cond("0"))
        ch_in = etree.SubElement(c_in, qn("p:childTnLst"))
        for j, (shape, effect) in enumerate(click):
            ep, cid = _effect_par(shape.shape_id, effect, cid)
            if j > 0:
                # make subsequent effects in same click "withEffect" via delay 0; keep clickEffect for first
                pass
            ch_in.append(ep)
    prev = etree.SubElement(seq, qn("p:prevCondLst")); pc = etree.SubElement(prev, qn("p:cond"), evt="onPrev", delay="0"); pt = etree.SubElement(pc, qn("p:tgtEl")); etree.SubElement(pt, qn("p:sldTgt"))
    nxt = etree.SubElement(seq, qn("p:nextCondLst")); nc = etree.SubElement(nxt, qn("p:cond"), evt="onNext", delay="0"); nt = etree.SubElement(nc, qn("p:tgtEl")); etree.SubElement(nt, qn("p:sldTgt"))
    sld.append(timing)


ANIM_CUES = []  # rows slide, click, shape, effect, cue text
def cue(slide_no, click_idx, shape, effect, text):
    ANIM_CUES.append({"slide": slide_no, "click": click_idx, "shape_id": shape.shape_id, "effect": effect, "cue": text})


# ====================================================================== SLIDES
# 1 — Title
s = prs.slides.add_slide(BLANK)
rule_top = add_text(s, 0.75, 0.55, 11.8, 0.35, [{"text": "MICROSCOPY HACKATHON 3  ·  AFM TRIAD  ·  dFRYX LAB", "size": 13.5, "bold": True, "color": GREY}])
t1 = add_text(s, 0.75, 1.45, 11.9, 1.85, [{"text": "AFM TRIAD", "size": 54, "bold": True, "color": BLACK, "space_after": 2},
                                             {"text": "An Integrated Workbench for Thermal Drift Simulation, Image Quality Assessment, and Force-Curve Reconstruction", "size": 25, "bold": False, "color": DARK}])
sub1 = add_text(s, 0.75, 3.65, 11.6, 1.35, [{"text": "Three independent scientific projects, one local offline workbench", "size": 22, "bold": True, "color": BLACK, "space_after": 8},
                                               {"text": "Challenge 2.10  ·  SIMULATE      Challenge 1.12  ·  ASSESS      Challenge 1.14  ·  RECONSTRUCT", "size": 19, "color": DARK, "space_after": 6},
                                               {"text": "Prepared for the owner's final review  ·  18 December 2026  ·  Internal research presentation", "size": 16, "color": GREY}])
add_rule(s, y=5.35); add_text(s, 0.75, 5.48, 11.8, 0.4, [{"text": "Free-model autonomous workstream  ·  No paid model APIs  ·  Raw datasets not redistributed  ·  Official submission remains owner-only", "size": 13.5, "color": GREY}])
animate(s, [[(sub1, "fade")], [(rule_top, "appear")]])
cue(1, 1, sub1, "fade", "Title subtitle and module list appear on click")
s.notes_slide.notes_text_frame.text = ("[00:00–00:10] Narration: AFM TRIAD is an integrated scientific workbench for three Microscopy Hackathon challenges: "
    "thermal drift simulation, image-quality assessment, and force-curve reconstruction.\n"
    "Animation click cues: Click 1 — Fade in subtitle/module overview. Click 2 — Appear header kicker.\n"
    "Design: 16:9, white background, Times New Roman, bottom 15% subtitle-safe.")

# 2 — Motivation & three challenges
s = prs.slides.add_slide(BLANK); add_title(s, "Three distinct scientific questions, one integrated workbench", 2)
q1 = add_text(s, 0.7, 1.45, 3.75, 3.9, [{"text": "Challenge 2.10  ·  SIMULATE", "size": 19, "bold": True, "space_after": 8},
    {"text": "When heat bends the image", "size": 17, "bold": True, "space_after": 6},
    {"text": "How does time-dependent thermal response produce relative tip–sample displacement and raster-scan distortion, including drift during a constant-temperature plateau?", "size": 16, "space_after": 8},
    {"text": "Output: runnable synthetic digital twin, sensor readings, X/Y/Z drift, reference vs distorted maps, separate programme, sweeps.", "size": 14.5, "color": DARK}])
q2 = add_text(s, 4.78, 1.45, 3.75, 3.9, [{"text": "Challenge 1.12  ·  ASSESS", "size": 19, "bold": True, "space_after": 8},
    {"text": "Data quality", "size": 17, "bold": True, "space_after": 6},
    {"text": "Can genuine AFM surface information be distinguished from noise and imaging artifacts by an interpretable image-quality score, without simply rewarding smoothness?", "size": 16, "space_after": 8},
    {"text": "Output: score Q (0–100), complementary subscores, controlled-corruption evidence and failure cases on 40 real scans.", "size": 14.5, "color": DARK}])
q3 = add_text(s, 8.86, 1.45, 3.75, 3.9, [{"text": "Challenge 1.14  ·  RECONSTRUCT", "size": 19, "bold": True, "space_after": 8},
    {"text": "Force-curve reconstruction", "size": 17, "bold": True, "space_after": 6},
    {"text": "How much force-curve data can be removed while preserving reconstruction accuracy and a scientifically meaningful curve-derived measurement?", "size": 16, "space_after": 8},
    {"text": "Output: reconstructed curves, data-size/error comparisons, peak-force and adhesion accuracy across all 9 official NHF files.", "size": 14.5, "color": DARK}])
shared = add_text(s, 0.7, 5.48, 11.95, 0.45, [{"text": "Shared principle: official Expected Output first · scientific correctness · actual evidence · grouped leakage-free evaluation · explicit limitations", "size": 15.5, "bold": True}])
animate(s, [[(q1, "fade")], [(q2, "wipe")], [(q3, "wipe")], [(shared, "appear")]])
for i, (x, n) in enumerate([(q1, "Challenge 2.10 question"), (q2, "Challenge 1.12 question"), (q3, "Challenge 1.14 question"), (shared, "Shared principle")], 1): cue(2, i, x, "fade/wipe" if i < 3 else "wipe/appear", n + " appears on click")
s.notes_slide.notes_text_frame.text = ("[00:10–00:26] Narration: Each challenge asks a distinct question. Challenge 2.10 asks how heat bends an AFM image. "
    "Challenge 1.12 asks how to tell real surface detail from noise and artifacts. Challenge 1.14 asks how much force-curve data can be removed while preserving scientific measurements.\n"
    "Animation cues: Click 1 Fade Challenge 2.10; Click 2 Wipe Challenge 1.12; Click 3 Wipe Challenge 1.14; Click 4 Appear shared principle.")

# 3 — SIMULATE methodology
s = prs.slides.add_slide(BLANK); add_title(s, "SIMULATE — a compact four-node thermal RC digital twin", 3, "Challenge 2.10 · Modeling Time-Dependent Thermal Drift and Raster-Scan Distortion in Atomic Force Microscopy")
pic, w, h = add_pic(s, AFM / "challenge-2.10/figures/fig01_methodology_diagram.png", 0.55, 1.38, w=6.7)
add_text(s, 0.55, 1.38 + h + 0.05, 6.7, 0.5, [{"text": "Synthetic methodology diagram: separate programmed temperature input, coupled RC states, four virtual sensors, timed raster scan and distortion metrics.", "size": 12, "color": GREY, "italic": True}])
b1 = add_text(s, 7.5, 1.45, 5.2, 1.55, [{"text": "Model: four lumped thermal nodes", "size": 19, "bold": True, "space_after": 4},
    {"text": "heater/stage · sample+holder · scanner/cantilever environment · ambient enclosure. Heat capacities illustrative: 18, 30, 2, 80 J/K; time constants 7.73–495.05 s.", "size": 16}])
b2 = add_text(s, 7.5, 3.08, 5.2, 1.35, [{"text": "Read-out: linear thermomechanics", "size": 19, "bold": True, "space_after": 4},
    {"text": "Relative displacement d(t) = Σ αᵢ ΔTᵢ(t) in X, Y and Z; illustrative coefficients in µm/K; positive displacement shifts apparent features toward +x/+y and raises apparent height for positive dz.", "size": 16}])
b3 = add_text(s, 7.5, 4.55, 5.2, 1.5, [{"text": "Synthetic input and timed raster scan", "size": 19, "bold": True, "space_after": 4},
    {"text": "Deterministic 4×4 µm² surface; 256×256 trace-only pixels, 2 ms dwell, 4 ms flyback; z_dist(x,y) = z_ref(x−dx(t), y−dy(t)) + dz(t). Programmes live in separate JSON files from the model and scan.", "size": 16}])
animate(s, [[(pic, "fade")], [(b1, "wipe")], [(b2, "wipe")], [(b3, "wipe")]])
for i, (o, t) in enumerate([(pic, "Methodology figure Fade"), (b1, "Four-node RC model Wipe"), (b2, "Thermomechanical read-out Wipe"), (b3, "Raster scan timing Wipe")], 1): cue(3, i, o, "fade/wipe", t)
s.notes_slide.notes_text_frame.text = ("[00:26–00:38] Narration: For thermal drift, the digital twin couples four lumped thermal RC nodes: stage, holder, scanner environment and ambient enclosure. "
    "A timed raster scan applies the resulting X, Y and Z displacement at every pixel timestamp.\n"
    "Animation cues: Click 1 Fade methodology figure; Click 2 Wipe four-node model; Click 3 Wipe read-out; Click 4 Wipe raster timing. "
    "Limitation: illustrative uncalibrated parameters, synthetic surface, trace-only scan.")

# 4 — SIMULATE results
s = prs.slides.add_slide(BLANK); add_title(s, "SIMULATE — drift continues while the programmed temperature is flat", 4, "Synthetic digital twin; illustrative assumed parameters, not calibrated to an instrument")
pic, w, h = add_pic(s, AFM / "challenge-2.10/figures/fig04_xyz_displacement.png", 0.55, 1.38, h=4.35)
r1 = add_text(s, 7.2, 1.42, 5.5, 1.25, [{"text": "Nominal run: peak drift over full programme", "size": 19, "bold": True, "space_after": 4},
    {"text": "Lateral |dx| = 0.214 µm, |dy| = 0.164 µm; vertical |dz| = 166.99 nm. Raster image RMSE 74.7 nm in the full 256×256 study.", "size": 16}])
r2 = add_text(s, 7.2, 2.85, 5.5, 1.4, [{"text": "Plateau 240–540 s: programmed T is constant", "size": 19, "bold": True, "space_after": 4},
    {"text": "Internal holder keeps rising: +4.33 °C. Drift changes by Δx +0.0674 µm, Δy +0.0543 µm, Δz +56.81 nm during the hold; at hold+20 s rates are still +0.753, +0.589 and +0.455 nm/s.", "size": 16}])
r3 = add_text(s, 7.2, 4.02, 5.5, 1.6, [{"text": "Separate programmes and sweeps", "size": 19, "bold": True, "space_after": 4},
    {"text": "Held-out 25→40 °C at 5 °C/min: peak |dx| 0.270 µm, |dz| 210.2 nm, hold Δz +88.6 nm. Faster heating 1.5→6 °C/min raises hold Δz 31.6→85.3 nm and hold+10 s dz/dt 0.284→0.771 nm/s, but lowers early-plateau image RMSE 151.4→121.3 nm.", "size": 14.8}])
anim = add_text(s, 7.2, 5.80, 5.5, 0.28, [{"text": "Essential take-away: thermal lag, not programmed temperature alone, sustains drift.", "size": 12.6, "bold": True}])
animate(s, [[(pic, "fade")], [(r1, "wipe")], [(r2, "wipe")], [(anim, "pulse")], [(r3, "wipe")]])
for i, (o, eff, t) in enumerate([(pic, "fade", "Figure 4 XYZ drift Fade"), (r1, "wipe", "Nominal peak drift Wipe"), (r2, "wipe", "Plateau continuation Wipe"), (anim, "pulse", "Emphasis pulse on take-away"), (r3, "wipe", "Held-out and sweeps Wipe")], 1): cue(4, i, o, eff, t)
s.notes_slide.notes_text_frame.text = ("[00:38–00:54] Narration: In the nominal run, lateral drift peaks at 0.214 micrometres and vertical drift at 167 nanometres. "
    "The stage programme is flat during a 300-second hold, yet vertical drift still grows by 56.8 nanometres. A separate held-out programme produces larger drift, "
    "and faster heating increases hold-phase drift rate while lowering early-plateau image error.\n"
    "Animation cues: Click 1 Fade figure; Click 2 Wipe nominal drift numbers; Click 3 Wipe plateau continuation; Click 4 Pulse take-away; Click 5 Wipe held-out/sweeps. "
    "Caveat: common early-hold scan window makes 300 s and 600 s hold images coincide.")

# 5 — ASSESS methodology
s = prs.slides.add_slide(BLANK); add_title(s, "ASSESS — interpretable image-quality scoring beyond smoothness", 5, "Challenge 1.12 · Distinguishing Genuine Surface Features from Noise and Artifacts in Atomic Force Microscopy")
pic, w, h = add_pic(s, AFM / "challenge-1.12/figures/fig02_methodology_schematic.png", 0.55, 1.42, w=6.55)
add_text(s, 0.55, 1.42 + h + 0.06, 6.55, 0.45, [{"text": "Four complementary, orientation-safe components computed from paired Forward/Backward real topography, calibrated to cohort medians only.", "size": 12, "color": GREY, "italic": True}])
b1 = add_text(s, 7.35, 1.4, 5.4, 1.45, [{"text": "Four components of Q (0–100)", "size": 19, "bold": True, "space_after": 4},
    {"text": "Detail 0.40 · Noise 0.20 · Line/artifact 0.15 · Consistency 0.25. Overall Q is a weighted geometric mean; any weak dimension lowers the score.", "size": 16}])
b2 = add_text(s, 7.35, 2.98, 5.4, 1.65, [{"text": "Preprocessing and calibration", "size": 19, "bold": True, "space_after": 4},
    {"text": "Topography metres→nm; per-direction OLS plane removal without smoothing; 12 px trim. Calibration uses only cohort medians (e.g. n50 = 0.0895 nm, NCC50 = 0.743, anchor subscore 75); no quality labels and no synthetic fitting.", "size": 15.6}])
b3 = add_text(s, 7.35, 4.8, 5.4, 1.1, [{"text": "Why this matters", "size": 19, "bold": True, "space_after": 4},
    {"text": "Reproducible detail appears in both trace directions and across scales; noise and line glitches are direction-inconsistent; over-smoothing removes real detail even though it looks clean.", "size": 15.6}])
animate(s, [[(pic, "fade")], [(b1, "wipe")], [(b2, "wipe")], [(b3, "wipe")]])
for i, (o, eff, t) in enumerate([(pic, "fade", "Methodology schematic Fade"), (b1, "wipe", "Four components Wipe"), (b2, "wipe", "Calibration Wipe"), (b3, "wipe", "Why it matters Wipe")], 1): cue(5, i, o, eff, t)
s.notes_slide.notes_text_frame.text = ("[00:54–01:06] Narration: For image quality, Q combines four complementary measurements: reproducible multiscale detail, robust noise, scan-line artifacts and forward-backward consistency. "
    "Calibration uses cohort medians only; no quality labels are assumed.\n"
    "Animation cues: Click 1 Fade schematic; Click 2 Wipe components; Click 3 Wipe preprocessing/calibration; Click 4 Wipe rationale. "
    "Limitation: no verified real quality labels; score is cohort-relative, not a tip-degradation detector.")

# 6 — ASSESS results
s = prs.slides.add_slide(BLANK); add_title(s, "ASSESS — controlled corruption evidence on 40 real silicon AFM scans", 6, "1,480 corruption assessments across six families; cohort-relative interpretation, no absolute quality labels")
pic, w, h = add_pic(s, AFM / "challenge-1.12/figures/fig05_corruption_response.png", 0.55, 1.4, h=4.55)
r1 = add_text(s, 7.35, 1.38, 5.4, 1.35, [{"text": "Real cohort (n = 40): Q median 75.53", "size": 19, "bold": True, "space_after": 4},
    {"text": "Mean 73.19 ± 5.01, range 64.09–79.25. Session medians: Albert 69.9, Bob 71.5, Clara 75.5, Diana 77.9. These sessions are acquisition groups, not quality labels.", "size": 15.4}])
r2 = add_text(s, 7.35, 2.85, 5.4, 1.45, [{"text": "Clear response to noise, lines and spikes", "size": 19, "bold": True, "space_after": 4},
    {"text": "Median Q drops −76.1% for noise, −45.4% for row offsets, −31.8% for row gain, −70.1% for spike density and −39.5% for spike amplitude. At maximum severity every family is worse than clean for 40/40 scans.", "size": 15.2}])
r3 = add_text(s, 7.35, 4.32, 5.4, 1.5, [{"text": "Over-smoothing and baselines", "size": 19, "bold": True, "space_after": 4},
    {"text": "Blur σ = 8 px cuts median Detail 74.9→15.4 and Q to 46.6 (−37.1%) while Noise/Consistency rise. Q is the only metric worse than clean for 100% of scans in all six families; sharpness rewards noise/spikes, Rq/SNR reward blur.", "size": 14.6}])
anim = add_text(s, 7.35, 5.88, 5.4, 0.28, [{"text": "Disclosed failure cases: mild blur σ≤1.5 px raises Q; mild shared stripe is undetected.", "size": 12.4, "bold": True}])
animate(s, [[(pic, "fade")], [(r1, "wipe")], [(r2, "wipe")], [(anim, "pulse")], [(r3, "wipe")]])
for i, (o, eff, t) in enumerate([(pic, "fade", "Corruption response figure Fade"), (r1, "wipe", "Cohort Q Wipe"), (r2, "wipe", "Corruption drops Wipe"), (anim, "pulse", "Emphasis pulse on failure cases"), (r3, "wipe", "Over-smoothing/baselines Wipe")], 1): cue(6, i, o, eff, t)
s.notes_slide.notes_text_frame.text = ("[01:06–01:20] Narration: Across forty real scans and 1,480 controlled corruptions, Q falls strongly for noise, line artifacts and spikes, "
    "and penalises heavy over-smoothing where roughness and sharpness baselines fail. Shared stripes and mild blur remain documented failure cases.\n"
    "Animation cues: Click 1 Fade corruption figure; Click 2 Wipe cohort numbers; Click 3 Wipe corruption drops; Click 4 Pulse failure disclosure; Click 5 Wipe over-smoothing/baselines.")

# 7 — RECONSTRUCT methodology
s = prs.slides.add_slide(BLANK); add_title(s, "RECONSTRUCT — grouped, leakage-free force-curve evaluation", 7, "Challenge 1.14 · Evaluating Measurement Preservation in Undersampled AFM Force-Curve Reconstruction")
pic, w, h = add_pic(s, AFM / "challenge-1.14/figures/Fig01_methodology.png", 0.55, 1.4, w=6.8)
add_text(s, 0.55, 1.4 + h + 0.06, 6.8, 0.45, [{"text": "All 9 official WaveMode NMA NHF files (4.948 GB) audited; calibrated force = interaction × sensitivity × spring constant; 166–612 samples per wave period.", "size": 12, "color": GREY, "italic": True}])
b1 = add_text(s, 7.6, 1.4, 5.2, 1.4, [{"text": "Grouped force-map hold-out", "size": 19, "bold": True, "space_after": 4},
    {"text": "Each map split into four contiguous row bands; one band held out completely. PCA, masks and validation use only the other three bands: 8,192 training + 1,024 validation curves; 1,024 test curves per fold.", "size": 15.6}])
b2 = add_text(s, 7.6, 2.93, 5.2, 1.45, [{"text": "Sampling and reconstruction methods", "size": 19, "bold": True, "space_after": 4},
    {"text": "Retain 50%, 25%, 10%, 5% of samples. Uniform grid vs training-derived D-optimal pivoted-QR mask (training basis only, endpoints anchored). Baselines: linear, PCHIP, natural cubic spline; ML: low-rank ridge-PCA (rank 4–16, ridge chosen on validation only).", "size": 15.2}])
b3 = add_text(s, 7.6, 4.52, 5.2, 1.4, [{"text": "Physical measurements and metrics", "size": 19, "bold": True, "space_after": 4},
    {"text": "Peak repulsive force on approach and adhesion magnitude on retract (calibrated nN), with identical definitions for original and reconstruction. Curve RMSE/MAE/nRMSE/R²; payload bytes; paired win rates; worst-case failure analysis.", "size": 15.2}])
animate(s, [[(pic, "fade")], [(b1, "wipe")], [(b2, "wipe")], [(b3, "wipe")]])
for i, (o, eff, t) in enumerate([(pic, "fade", "Methodology figure Fade"), (b1, "wipe", "Grouped hold-out Wipe"), (b2, "wipe", "Sampling and methods Wipe"), (b3, "wipe", "Measurements and metrics Wipe")], 1): cue(7, i, o, eff, t)
s.notes_slide.notes_text_frame.text = ("[01:20–01:32] Narration: For force-curve reconstruction, each force map is split into held-out row bands. "
    "We compare linear, PCHIP and cubic interpolation with low-rank ridge PCA, using uniform or training-derived importance sampling.\n"
    "Animation cues: Click 1 Fade methodology figure; Click 2 Wipe grouped hold-out; Click 3 Wipe sampling/methods; Click 4 Wipe physical measurements. "
    "Scope: offline subsampling only; no instrument speed-up claim.")

# 8 — RECONSTRUCT results
s = prs.slides.add_slide(BLANK); add_title(s, "RECONSTRUCT — low-rank PCA is valuable at 5% retained samples", 8, "73,728 held-out curves per method × mask × fraction; pooled means; offline subsampling evidence")
pic, w, h = add_pic(s, AFM / "challenge-1.14/figures/Fig03_error_vs_fraction.png", 0.55, 1.42, w=6.7)
add_text(s, 0.55, 1.42 + h + 0.06, 6.7, 0.45, [{"text": "Curve reconstruction RMSE versus retained fraction: uniform sampling (top) vs training-derived importance sampling (bottom).", "size": 12, "color": GREY, "italic": True}])
r1 = add_text(s, 7.5, 1.38, 5.3, 1.4, [{"text": "Curve error at 5% retained", "size": 19, "bold": True, "space_after": 4},
    {"text": "PCA RMSE 0.369 nN (uniform) or 0.247 nN (importance), versus 0.912 nN PCHIP and 0.950 nN cubic. PCA wins 92.2% of curves against uniform PCHIP. At 10% uniform, PCA 0.182 nN and cubic 0.188 nN are close.", "size": 15.0}])
r2 = add_text(s, 7.5, 2.68, 5.3, 1.3, [{"text": "Physical measurements and trade-offs", "size": 18.5, "bold": True, "space_after": 3},
    {"text": "At 5% uniform, PCA peak-force MAE is 0.143 nN vs 0.342–0.438 for baselines, but adhesion MAE 0.413 nN is not improved. At 5% importance: peak 0.161 nN, adhesion 0.177 nN. At ≥10% uniform, cubic spline is stronger for physical measurements.", "size": 14.0}])
r3 = add_text(s, 7.5, 4.32, 5.3, 1.4, [{"text": "Data size and failure cases", "size": 18.5, "bold": True, "space_after": 3},
    {"text": "At 5% retained, raw int16 curve payload falls ~95% (e.g. 641.7→32.5 MB for 612-sample maps, plus ~34 kB PCA model). Worst held-out pixels include missed peaks and adhesion dips; an extreme pixel gave 34.93 nN adhesion error.", "size": 13.8}])
anim = add_text(s, 7.5, 5.88, 5.3, 0.28, [{"text": "Working point depends on downstream measurement tolerance.", "size": 12.4, "bold": True}])
animate(s, [[(pic, "fade")], [(r1, "wipe")], [(r2, "wipe")], [(anim, "pulse")], [(r3, "wipe")]])
for i, (o, eff, t) in enumerate([(pic, "fade", "Error vs fraction figure Fade"), (r1, "wipe", "Curve error at 5% Wipe"), (r2, "wipe", "Physical measurement trade-offs Wipe"), (anim, "pulse", "Emphasis pulse on working point"), (r3, "wipe", "Data size/failure cases Wipe")], 1): cue(8, i, o, eff, t)
s.notes_slide.notes_text_frame.text = ("[01:32–01:46] Narration: At five percent retained samples, PCA cuts curve error to 0.37 nanonewtons, or 0.25 with importance sampling, versus about 0.9 for interpolation. "
    "At ten percent or more, cubic spline remains strong. Payload falls by roughly ninety to ninety-five percent in this offline study.\n"
    "Animation cues: Click 1 Fade error plot; Click 2 Wipe 5% curve errors; Click 3 Wipe measurement trade-offs; Click 4 Pulse working-point statement; Click 5 Wipe payload/failure cases.")

# 9 — Workbench integration & execution
s = prs.slides.add_slide(BLANK); add_title(s, "AFM TRIAD — three validated engines in one offline local workbench", 9, "Actual Workbench execution evidence: screened modules, actual challenge files, numerical consistency, export reports")
# native editable architecture boxes + arrows
def box(x, y, w, h, text, size=12.5, bold=False, fill=None):
    shp = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid(); shp.fill.fore_color.rgb = RGBColor(255, 255, 255)
    shp.line.color.rgb = BLACK; shp.line.width = Pt(1.1)
    tf = shp.text_frame; tf.word_wrap = True; tf.margin_left = tf.margin_right = Inches(0.05); tf.margin_top = tf.margin_bottom = Inches(0.03)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r = p.add_run(); r.text = text; r.font.name = FONT; r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = BLACK
    return shp
bx1 = box(0.6, 1.38, 2.95, 0.9, "Standalone validated engines\nthermal_drift · afm_quality · force_recon", size=12.5)
bx2 = box(3.95, 1.38, 2.55, 0.9, "AFM TRIAD local server\n127.0.0.1 · stdlib HTTP · no cloud", size=12.5)
bx3 = box(6.9, 1.38, 2.7, 0.9, "Browser workbench UI\nSIMULATE · ASSESS · RECONSTRUCT", size=12.5)
bx4 = box(10.0, 1.38, 2.75, 0.9, "Scientific exports\nHTML report + CSV + JSON + figures", size=12.5)
arrows = []
for x0, x1 in [(3.57, 3.93), (6.52, 6.88), (9.62, 9.98)]:
    ar = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x0 + 0.06), Inches(1.68), Inches(0.24), Inches(0.28)); ar.fill.solid(); ar.fill.fore_color.rgb = BLACK; ar.line.color.rgb = BLACK; arrows.append(ar)
# actual app screenshots
ss1, _, _ = add_pic(s, DELIV / "TRIAD-TEST-SCREENSHOTS/01_SIMULATE_completed_numeric.png", 0.6, 2.55, w=3.95)
ss2, _, _ = add_pic(s, DELIV / "TRIAD-TEST-SCREENSHOTS/06_ASSESS_completed_numeric.png", 4.69, 2.55, w=3.95)
ss3, _, _ = add_pic(s, DELIV / "TRIAD-TEST-SCREENSHOTS/11_RECONSTRUCT_completed_numeric.png", 8.78, 2.55, w=3.95)
lbl1 = add_text(s, 0.6, 2.55 + 3.95 * 616 / 1264 + 0.04, 3.95, 0.3, [{"text": "SIMULATE — synthetic nominal twin", "size": 11.5, "color": GREY, "align": PP_ALIGN.CENTER}])
lbl2 = add_text(s, 4.69, 2.55 + 3.95 * 616 / 1264 + 0.04, 3.95, 0.3, [{"text": "ASSESS — Albert_A_1.nhf (real NHF)", "size": 11.5, "color": GREY, "align": PP_ALIGN.CENTER}])
lbl3 = add_text(s, 8.78, 2.55 + 3.95 * 616 / 1264 + 0.04, 3.95, 0.3, [{"text": "RECONSTRUCT — F01 WaveMode NMA (real NHF)", "size": 11.5, "color": GREY, "align": PP_ALIGN.CENTER}])
txt9 = add_text(s, 0.6, 5.42, 12.1, 0.65, [{"text": "Portable Windows x64 ZIP: 90.2 MB (extracted 204.1 MB) · Acceptance test 43/43 PASS: fresh path with spaces, restricted PATH, loopback-only, all three modules, input validation, exports, clean shutdown.", "size": 13.4, "color": DARK, "space_after": 2},
    {"text": "Environment A vs B: identical numerical outputs (SIMULATE exact to 1e-9 vs standalone; ASSESS score 69.47 matches standalone 69.4727; RECONSTRUCT identical metrics). Launch: 3.63 s vs 9.27 s; module median APIs 3.5–8.3 s vs 4.8–6.5 s.", "size": 13.4, "color": DARK}])
animate(s, [[(bx1, "appear"), (bx2, "appear")], [(arrows[0], "wipe"), (bx3, "fade")], [(arrows[1], "wipe"), (bx4, "fade")], [(ss1, "fade")], [(ss2, "wipe")], [(ss3, "wipe")], [(txt9, "fade")]])
for i, (o, eff, t) in enumerate([(bx1, "appear", "Engine boxes Appear"), (bx3, "fade", "UI box Fade after arrow Wipe"), (bx4, "fade", "Export box Fade"), (ss1, "fade", "SIMULATE screenshot Fade"), (ss2, "wipe", "ASSESS screenshot Wipe"), (ss3, "wipe", "RECONSTRUCT screenshot Wipe"), (txt9, "fade", "Execution evidence summary Fade")], 1): cue(9, i, o, eff, t)
s.notes_slide.notes_text_frame.text = ("[01:46–01:56] Narration: AFM TRIAD exposes all three validated engines in one offline local workbench. "
    "Portable acceptance passed forty-three of forty-three checks, with identical numerical outputs across environments.\n"
    "Animation cues: Click 1 Appear engines/server boxes; Click 2 Wipe arrow + Fade UI box; Click 3 Wipe arrow + Fade export box; Click 4 Fade SIMULATE screenshot; Click 5 Wipe ASSESS screenshot; Click 6 Wipe RECONSTRUCT screenshot; Click 7 Fade execution numbers. "
    "Screenshots are actual rendered Workbench UI from the extracted portable release on real NHF files.")

# 10 — Contributions, limitations & readiness
s = prs.slides.add_slide(BLANK); add_title(s, "Contributions, limitations and readiness for human review", 10, "Three independent scientific submission packages plus an integrated offline workbench; owner-only final submission remains")
c1 = add_text(s, 0.65, 1.4, 3.9, 3.9, [{"text": "Scientific contributions", "size": 19, "bold": True, "space_after": 6},
    {"text": "2.10: physically interpretable four-node RC twin explains continued drift during a flat temperature plateau and maps it to single-scan distortion; validated within synthetic scope.", "size": 14.8, "space_after": 5},
    {"text": "1.12: interpretable multicomponent Q with explicit detail reward, tested on 40 real scans and 1,480 corruptions; failure cases disclosed.", "size": 14.8, "space_after": 5},
    {"text": "1.14: grouped leakage-free comparison across all 9 official files (73,728 held-out curves per condition); identifies when PCA and importance sampling help.", "size": 14.8}])
c2 = add_text(s, 4.78, 1.4, 3.9, 3.9, [{"text": "Limitations and status", "size": 19, "bold": True, "space_after": 6},
    {"text": "SIMULATE: synthetic assumed parameters, no experimental calibration; trace-only preview raster.", "size": 14.8, "space_after": 5},
    {"text": "ASSESS: no verified quality labels or tip-degradation detection; mild blurs/shared stripes can fail.", "size": 14.8, "space_after": 5},
    {"text": "RECONSTRUCT: offline payload estimates, not instrument speed-up; interactive uploaded-file mode is a subset demonstration.", "size": 14.8, "space_after": 5},
    {"text": "Portable runtime tested under restricted PATH; genuine clean Windows VM NOT TESTED. Raw NHF redistribution rights unestablished.", "size": 14.8}])
c3 = add_text(s, 8.91, 1.4, 3.85, 3.9, [{"text": "Ready for owner review", "size": 19, "bold": True, "space_after": 6},
    {"text": "Standalone projects: tests passed (2.10: 27; 1.12: 48; 1.14: 45); figures verified; notebooks executed; A0 academic posters and editable sources.", "size": 14.8, "space_after": 5},
    {"text": "Workbench: portable ZIP, acceptance 43/43, execution and consistency reports, demo recording assets, presentation and subtitles.", "size": 14.8, "space_after": 5},
    {"text": "Owner-only: review scientific claims, confirm dataset/redistribution permissions, record/approve final videos, complete official forms and press final submit before 18 Dec 11:59 ICT.", "size": 14.8}])
cites = add_text(s, 0.65, 5.5, 12.05, 0.5, [{"text": "References: KalininGroup/2026_ML_for_Microscopy official challenge READMEs (MIT repository) · Nanosurf datasets (Roughness silicon, Polymer WMNMA; accessed 17 Dec 2026) · NSFopen 2.5.1 · Nanosurf Python 2.0.7 · Fritsch & Carlson (1980) · Jolliffe (2002).", "size": 11.4, "color": GREY}])
animate(s, [[(c1, "fade")], [(c2, "wipe")], [(c3, "fade")], [(cites, "appear")]])
for i, (o, eff, t) in enumerate([(c1, "fade", "Scientific contributions Fade"), (c2, "wipe", "Limitations and status Wipe"), (c3, "fade", "Ready for owner review Fade"), (cites, "appear", "References Appear")], 1): cue(10, i, o, eff, t)
s.notes_slide.notes_text_frame.text = ("[01:56–02:05] Narration: The work remains synthetic or retrospective within stated limits, with offline payload estimates rather than instrument speed-up claims. "
    "All three projects are reproducible, documented, and ready for human review and submission.\n"
    "Animation cues: Click 1 Fade contributions; Click 2 Wipe limitations/status; Click 3 Fade owner-review actions; Click 4 Appear references.")

# save
pptx_path = DELIV / "TRIAD-Presentation.pptx"
prs.save(str(pptx_path))
print("saved", pptx_path, pptx_path.stat().st_size, "slides", len(prs.slides))
with open(DELIV / "TRIAD-Animation-Cues.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=["slide", "click", "shape_id", "effect", "cue"]); w.writeheader(); w.writerows(ANIM_CUES)

# ---------------------------------------------------------------- narration / subtitles / timeline
SCRIPT_SENTENCES = [
    (0.0, 5.0, "AFM TRIAD is one offline workbench for three Microscopy Hackathon challenges."),
    (5.0, 10.5, "thermal drift, image quality, and force-curve reconstruction."),
    (10.5, 16.5, "Challenge 2.10 asks how heat bends an AFM image."),
    (16.5, 21.0, "Challenge 1.12 asks how to separate real detail from noise and artifacts."),
    (21.0, 26.5, "Challenge 1.14 asks how much force-curve data can be removed while preserving measurements."),
    (26.5, 33.5, "For thermal drift, a four-node RC twin couples stage, holder, scanner and ambient enclosure."),
    (33.5, 38.5, "A timed raster scan applies XYZ displacement at each pixel timestamp."),
    (38.5, 44.5, "Nominal lateral drift peaks at 0.214 micrometres; vertical drift reaches 167 nanometres."),
    (44.5, 51.0, "During a flat 300-second hold, vertical drift still grows 56.8 nanometres."),
    (51.0, 54.5, "A held-out programme produces larger drift,"),
    (54.5, 59.5, "and faster heating raises hold drift rate while lowering early-plateau image error."),
    (59.5, 65.0, "For image quality, Q combines reproducible multiscale detail, noise,"),
    (65.0, 69.0, "line artifacts and consistency, calibrated without quality labels."),
    (69.0, 74.0, "Across 40 scans and 1,480 corruptions, Q falls for noise, lines and spikes,"),
    (74.0, 79.5, "and penalises over-smoothing where roughness and sharpness baselines fail."),
    (79.5, 82.5, "Mild blur and shared stripes remain documented failures."),
    (82.5, 87.0, "For force curves, each map is split into held-out row bands."),
    (87.0, 92.5, "We compare interpolation with low-rank PCA and training-derived sampling."),
    (92.5, 98.5, "At five percent retained samples, PCA cuts curve error to 0.37 nanonewtons, or 0.25 with importance sampling,"),
    (98.5, 104.0, "versus about 0.9 for interpolation. At ten percent or more, cubic spline remains strong."),
    (104.0, 108.5, "Payload falls by roughly ninety to ninety-five percent offline."),
    (108.5, 113.0, "AFM TRIAD puts all three validated engines in one local workbench."),
    (113.0, 118.5, "Portable acceptance passed forty-three of forty-three checks with identical numerical outputs."),
    (118.5, 122.0, "Limits remain synthetic or retrospective,"),
    (122.0, 126.0, "with offline payload estimates, not instrument speed-up claims."),
    (126.0, 130.0, "All three projects are reproducible and ready for human review."),
]
words = " ".join(s[2] for s in SCRIPT_SENTENCES).split()
word_count = len(words)
script_md = "# AFM TRIAD — Voiceover Script (English)\n\n" + \
    "**Target duration:** 2 minutes (1:55–2:05 acceptable). **Status:** script prepared; provisional subtitles unless actual audio timing is verified.  \n" + \
    f"**Word count:** {word_count} words (approximately {word_count/130:.2f} minutes at 130 words/min).\n\n" + \
    "## Narration with provisional timecodes\n\n" + "\n".join(f"- **{int(s[0]//60)}:{int(s[0]%60):02d}–{int(s[1]//60)}:{int(s[1]%60):02d}** — {s[2]}" for s in SCRIPT_SENTENCES) + "\n\n" + \
    "## Delivery notes\n- Clear pronunciation: AFM, RC, PCHIP, PCA, NG, nN, µm. Pauses at slide boundaries; do not read slide titles verbatim.\n- Combined TRIAD presentation does not replace any mandatory challenge-specific submission video; separate challenge scripts are in each challenge `submission/` folder.\n- If a voiceover is recorded, verify subtitle sync against the actual audio duration and update timings; current SRT/VTT timings are provisional estimates.\n"
(DELIV / "TRIAD-Voiceover-Script.md").write_text(script_md, encoding="utf-8")
(DELIV / "TRIAD-Voiceover-Script.txt").write_text("AFM TRIAD — Voiceover Script (English)\nTarget ~2 minutes; provisional timing; word count " + str(word_count) + "\n\n" + "\n".join(f"[{int(s[0]//60)}:{int(s[0]%60):02d}-{int(s[1]//60)}:{int(s[1]%60):02d}] {s[2]}" for s in SCRIPT_SENTENCES) + "\n", encoding="utf-8")


def ts(sec, sep=","):
    h = int(sec // 3600); m = int((sec % 3600) // 60); s = int(sec % 60); ms = int(round((sec - int(sec)) * 1000))
    if ms == 1000: s += 1; ms = 0
    return f"{h:02d}:{m:02d}:{s:02d}{sep}{ms:03d}"


# group some short sentences into two-line readable subtitles (max 2 lines, <= ~42 chars per line)
cues = []
for i in range(0, len(SCRIPT_SENTENCES), 1):
    st, en, txt = SCRIPT_SENTENCES[i]
    cues.append((st, en, txt))
srt_lines = []
for i, (st, en, txt) in enumerate(cues, 1):
    # wrap text into max 2 lines of <= 46 chars
    words_t = txt.split(); lines = []; cur = ""
    for w_ in words_t:
        if len(cur) + len(w_) + (1 if cur else 0) <= 46:
            cur = (cur + " " + w_).strip()
        else:
            lines.append(cur); cur = w_
    if cur: lines.append(cur)
    if len(lines) > 2:
        lines = [" ".join(words_t[:len(words_t)//2]), " ".join(words_t[len(words_t)//2:])]
    srt_lines.append(f"{i}\n{ts(st, ',')} --> {ts(en, ',')}\n" + "\n".join(lines) + "\n")
(DELIV / "TRIAD-Subtitles.srt").write_text("\n".join(srt_lines), encoding="utf-8")
vtt = "WEBVTT\n\n" + "\n".join(f"{i}\n{ts(st, '.')} --> {ts(en, '.')}\n" + srt_lines[i-1].split("\n", 2)[2] for i, (st, en, txt) in enumerate(cues, 1))
(DELIV / "TRIAD-Subtitles.vtt").write_text(vtt, encoding="utf-8")
# timeline
slide_timing = {1: (0, 10), 2: (10, 26), 3: (26, 38), 4: (38, 59), 5: (59, 69), 6: (69, 82), 7: (82, 92), 8: (92, 108), 9: (108, 118), 10: (118, 132)}
timeline_rows = [{"slide": k, "start_s": v[0], "end_s": v[1], "start_time": ts(v[0], ".")[:-4], "end_time": ts(v[1], ".")[:-4], "section": title} for (k, v), title in zip(slide_timing.items(), ["Title", "Motivation and three challenges", "SIMULATE methodology", "SIMULATE results", "ASSESS methodology", "ASSESS results", "RECONSTRUCT methodology", "RECONSTRUCT results", "Workbench integration and execution evidence", "Contributions, limitations and readiness"])]
with open(DELIV / "TRIAD-Video-Timeline.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(timeline_rows[0].keys())); w.writeheader(); w.writerows(timeline_rows)
print("narration words", word_count, "cues", len(ANIM_CUES))
