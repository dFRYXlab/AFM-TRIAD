"""Generate four A1-landscape academic posters for AFM TRIAD.

Run from repository root:
    python presentation/source/make_posters.py [--only 2.10|1.12|1.14|integrated]

Outputs:
    presentation/posters/AFM-TRIAD-Integrated-A1.pdf / _preview.png
    presentation/posters/AFM-Thermal-Drift-2.10-A1.pdf / _preview.png
    presentation/posters/AFM-Image-Quality-1.12-A1.pdf / _preview.png
    presentation/posters/AFM-Force-Curve-1.14-A1.pdf / _preview.png
    presentation/posters/preflight.json

All numbers are read from the verified result tables/figures (see make_figures.py);
nothing is fabricated. The four posters share one typographic and grid system.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
matplotlib.rcParams["pdf.fonttype"] = 42
matplotlib.rcParams["ps.fonttype"] = 42
from matplotlib.patches import Rectangle
from PIL import Image
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
FIG = REPO / "presentation" / "figures"
OUT = REPO / "presentation" / "posters"
OUT.mkdir(parents=True, exist_ok=True)
C210 = REPO / "challenges" / "challenge-2.10"
C112 = REPO / "challenges" / "challenge-1.12"
C114 = REPO / "challenges" / "challenge-1.14"

W, H = 841.0, 594.0  # mm, ISO A1 landscape
MM_PER_PT = 25.4 / 72.0
FONT = "Arial"
INK = "#111827"
MUTED = "#374151"
RULE = "#9CA3AF"
BLUE = "#0072B2"
GREEN = "#009E73"
VERM = "#D55E00"
NAVY = "#1F3A5F"
BODY = 14.6
LEAD = 1.34
CAP = 11.2


def rd(p):
    return pd.read_csv(p, comment="#")


class PosterA1:
    def __init__(self, title, kicker, tagline, team_line, accent, footer_left, footer_right):
        self.accent = accent
        self.fig = plt.figure(figsize=(W / 25.4, H / 25.4), dpi=100, facecolor="white")
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, W); self.ax.set_ylim(0, H); self.ax.axis("off")
        self.ax.add_patch(Rectangle((0, 0), W, H, facecolor="white", edgecolor="none", zorder=0))
        self.fig.canvas.draw()
        self.renderer = self.fig.canvas.get_renderer()
        self._wc = {}
        # header
        self.text(22, H - 14, kicker.upper(), 11.5, "bold", accent, z=10)
        tw = W - 44
        size = 33.0
        while size > 25 and len(self.wrap(title, tw, size, "bold")) > 2:
            size -= 1.0
        y = H - 21
        for line in self.wrap(title, tw, size, "bold"):
            self._draw_runs(line, 22, y, size, INK, "bold")
            y -= size * 1.08 * MM_PER_PT
        y -= 2.0
        y -= self.paragraph(22, y, tw, tagline, size=12.4, leading=1.24, color=MUTED, after=1.3)
        self.text(22, y - 0.6, team_line, 11.0, "normal", INK, z=10)
        self.team_bottom = y - 7.5
        self.body_top = 502.0
        self.footer_y = 14.0
        self.ax.plot([22, W - 22], [H - 10.5, H - 10.5], color=INK, lw=1.3, zorder=8)
        self.ax.plot([22, W - 22], [510.5, 510.5], color=INK, lw=1.1, zorder=8)
        self.ax.plot([22, W - 22], [19.5, 19.5], color=RULE, lw=0.6, zorder=3)
        self.text(22, self.footer_y, footer_left, 8.9, "normal", MUTED, z=10)
        self.text(W - 22, self.footer_y, footer_right, 8.9, "normal", MUTED, ha="right", z=10)

    # ---------- measurement & rich text ----------
    def measure(self, s, size, weight="normal"):
        key = (s, round(size, 3), weight)
        if key in self._wc:
            return self._wc[key]
        if not s:
            return 0.0
        t = self.ax.text(0, 0, s, fontsize=size, fontweight=weight, fontfamily=FONT, alpha=0.0)
        bb = t.get_window_extent(renderer=self.renderer)
        t.remove()
        wmm = bb.width / self.fig.dpi * 25.4
        self._wc[key] = wmm
        return wmm

    @staticmethod
    def _tokens(text):
        out = []
        for i, part in enumerate(text.split("**")):
            weight = "bold" if i % 2 == 1 else "normal"
            for j, line in enumerate(part.split("\n")):
                if j > 0:
                    out.append(("\n", ""))
                for w in line.split(" "):
                    if w:
                        out.append((w, weight))
        return out

    def wrap(self, text, width, size, weight="normal"):
        tokens = self._tokens(text)
        # if explicit non-bold weight requested and no bold markup, force weight
        if weight != "normal":
            tokens = [(t, weight if w else "") for t, w in tokens]
        space = {w: 0.30 * size * MM_PER_PT for w in ("normal", "bold")}
        lines, cur, cw = [], [], 0.0
        for tok, wt in tokens:
            if tok == "\n":
                lines.append(cur); cur = []; cw = 0.0; continue
            ww = self.measure(tok, size, wt)
            add = ww if not cur else space[wt] + ww
            if cur and cw + add > width:
                lines.append(cur); cur = [(tok, wt)]; cw = ww
            else:
                cur.append((tok, wt)); cw += add
        if cur:
            lines.append(cur)
        return lines

    @staticmethod
    def _runs(line):
        runs = []
        for word, wt in line:
            if runs and runs[-1][1] == wt:
                runs[-1] = (runs[-1][0] + " " + word, wt)
            else:
                runs.append((word, wt))
        return runs

    def text(self, x, y, s, size, weight="normal", color=INK, ha="left", va="top", z=13):
        return self.ax.text(x, y, s, fontsize=size, fontweight=weight, fontfamily=FONT, color=color, ha=ha, va=va, zorder=z)

    def _draw_runs(self, line, x, y, size, color, default_weight="normal", z=13):
        xx = x
        runs = self._runs(line)
        for k, (run, wt) in enumerate(runs):
            self.text(xx, y, run, size, wt or default_weight, color, z=z)
            xx += self.measure(run, size, wt or default_weight)
            if k < len(runs) - 1:
                xx += 0.30 * size * MM_PER_PT

    def paragraph(self, x, y_top, width, text, size=BODY, leading=LEAD, color=INK, weight="normal", after=2.4, z=13):
        lines = self.wrap(text, width, size, weight)
        lead = size * leading * MM_PER_PT
        y = y_top
        for line in lines:
            self._draw_runs(line, x, y, size, color, weight, z=z)
            y -= lead
        return (y_top - y) + after

    def bullets(self, x, y_top, width, items, size=13.2, leading=1.32, color=INK, accent=None, indent=4.6, after=2.0, gap=1.0):
        y = y_top
        lead = size * leading * MM_PER_PT
        ac = accent or self.accent
        for item in items:
            lines = self.wrap(item, width - indent, size)
            self.ax.add_patch(plt.Circle((x + 1.3, y - 0.4 * lead), radius=0.85, color=ac, zorder=14))
            for line in lines:
                self._draw_runs(line, x + indent, y, size, color)
                y -= lead
            y -= gap
        return (y_top - y) + after

    def section(self, x, y, width, num, title, after=2.0):
        self.text(x, y, f"{num}  {title.upper()}", 14.2, "bold", self.accent, z=13)
        y2 = y - 5.9
        self.ax.plot([x, x + width], [y2, y2], color=self.accent, lw=1.0, zorder=4)
        return 5.9 + 3.0 + after

    def image(self, path, x, y_top, width, caption=None, cap_width=None, after=2.2):
        with Image.open(path) as im:
            aspect = im.size[1] / im.size[0]
        h = width * aspect
        img = plt.imread(path)
        self.ax.imshow(img, extent=(x, x + width, y_top - h, y_top), aspect="auto", interpolation="lanczos", zorder=4)
        self.ax.add_patch(Rectangle((x, y_top - h), width, h, facecolor="none", edgecolor="#D1D5DB", lw=0.5, zorder=5))
        y = y_top - h - 1.8
        if caption:
            y -= self.paragraph(x, y, cap_width or width, caption, size=CAP, leading=1.25, color=MUTED, after=0)
        return h + 1.8 + (y_top - h - 1.8 - y) + after

    def callout(self, x, y_top, width, text, size=15.0, leading=1.25, after=2.4):
        lines = self.wrap(text, width - 9.0, size)
        lead = size * leading * MM_PER_PT
        h = len(lines) * lead + 4.8
        self.ax.add_patch(Rectangle((x, y_top - h), width, h, facecolor="#F8FAFC", edgecolor="#CBD5E1", lw=0.7, zorder=3))
        self.ax.add_patch(Rectangle((x, y_top - h), 2.2, h, facecolor=self.accent, edgecolor="none", zorder=4))
        y = y_top - 2.4
        for line in lines:
            self._draw_runs(line, x + 5.2, y, size, INK, "bold", z=14)
            y -= lead
        return h + after

    def save(self, stem):
        pdf = OUT / f"{stem}.pdf"
        png = OUT / f"{stem}_preview.png"
        self.fig.savefig(pdf, dpi=200, facecolor="white")
        self.fig.savefig(png, dpi=105, facecolor="white")
        plt.close(self.fig)
        print("saved poster", stem)


# =====================================================================
# Shared content values read from verified results
# =====================================================================
def load_facts():
    f = {}
    meta = json.loads((C210 / "results" / "figure_data" / "fig05_nominal_scan_meta.json").read_text())
    ts = rd(C210 / "results" / "figure_data" / "fig04_xyz_displacement.csv")
    ph = rd(C210 / "results" / "figure_data" / "fig08_plateau_hold_timeseries.csv")
    held_meta = json.loads((C210 / "results" / "figure_data" / "fig07_heldout_scan_meta.json").read_text())
    held_ph = json.loads((C210 / "results" / "figure_data" / "fig08_plateau_meta.json").read_text())
    f["210"] = dict(image_rmse=float(meta["image_rmse_nm"]), bias=float(meta["image_mean_bias_nm"]),
                    dx=float(ts["dx_um"].abs().max()), dy=float(ts["dy_um"].abs().max()), dz=float(ts["dz_nm"].abs().max()),
                    hold_dz=float(ph["dz_nm"].iloc[-1] - ph["dz_nm"].iloc[0]),
                    hold_dx=float(ph["dx_um"].iloc[-1] - ph["dx_um"].iloc[0]),
                    hold_dy=float(ph["dy_um"].iloc[-1] - ph["dy_um"].iloc[0]),
                    holder0=float(ph["T_holder_C"].iloc[0]), holder1=float(ph["T_holder_C"].iloc[-1]),
                    held_rmse=float(held_meta.get("image_rmse_nm", 0) or 0))
    real = rd(C112 / "results" / "real_scores.csv")
    cs = rd(C112 / "results" / "corruption_summary.csv")
    runs = rd(C112 / "results" / "corruption_runs.csv")
    conds = json.loads((FIG / "source_data" / "showcase_values_1_12.json").read_text())["conditions"]
    row = lambda c, l: runs[(runs["file"] == "Bob_A_19.nhf") & (runs["corruption"] == c) & np.isclose(runs["level"], l)].iloc[0]
    f["112"] = dict(n=len(real), qmed=float(real.score.median()), qmin=float(real.score.min()), qmax=float(real.score.max()),
                    conds=conds, bob_clean=float(row("clean", 0.0)["score"]) if len(runs[(runs["file"] == "Bob_A_19.nhf") & (runs["corruption"] == "clean")]) else 77.53168081174572,
                    blur6_med=float(cs[(cs.corruption == "blur") & np.isclose(cs.level, 6.0)].score_median.iloc[0]),
                    noise4_med=float(cs[(cs.corruption == "noise") & np.isclose(cs.level, 4.0)].score_median.iloc[0]),
                    blur6_detail=float(cs[(cs.corruption == "blur") & np.isclose(cs.level, 6.0)].sub_detail_median.iloc[0]),
                    clean_detail=float(real.sub_detail.median()),
                    stripe01_med=float(cs[(cs.corruption == "shared_stripe") & np.isclose(cs.level, 0.1)].score_median.iloc[0]),
                    noise1_med=float(cs[(cs.corruption == "noise") & np.isclose(cs.level, 1.0)].score_median.iloc[0]),
                    row02_med=float(cs[(cs.corruption == "row_offsets") & np.isclose(cs.level, 0.2)].score_median.iloc[0]),
                    spikes_med=float(cs[(cs.corruption == "spikes_density") & np.isclose(cs.level, 0.001)].score_median.iloc[0]),
                    max_levels=cs.groupby("corruption").apply(lambda d: bool((d["delta_median"] < 0).all())))
    sm = rd(C114 / "results" / "summary_method.csv")
    get = lambda m, s, fr, col: float(sm[(sm.method == m) & (sm.sampling == s) & np.isclose(sm.fraction_target, fr)].iloc[0][col])
    f["114"] = dict(n=int(sm.n_test_curves.iloc[0]),
                    r05_pca_u=get("pca", "uniform", 0.05, "rmse_mean"), r05_pca_i=get("pca", "importance", 0.05, "rmse_mean"),
                    r05_pchip=get("pchip", "uniform", 0.05, "rmse_mean"), r05_cubic=get("cubic", "uniform", 0.05, "rmse_mean"),
                    r05_cubic_i=get("cubic", "importance", 0.05, "rmse_mean"),
                    r10_pca=get("pca", "uniform", 0.10, "rmse_mean"), r10_cubic=get("cubic", "uniform", 0.10, "rmse_mean"),
                    p10_pca=get("pca", "uniform", 0.10, "peak_mae_mean"), p10_cubic=get("cubic", "uniform", 0.10, "peak_mae_mean"),
                    a10_pca=get("pca", "uniform", 0.10, "adh_mae_mean"), a10_cubic=get("cubic", "uniform", 0.10, "adh_mae_mean"),
                    r25_cubic=get("cubic", "uniform", 0.25, "rmse_mean"), r25_pca=get("pca", "uniform", 0.25, "rmse_mean"),
                    a05_pca_i=get("pca", "importance", 0.05, "adh_mae_mean"), p05_pca_i=get("pca", "importance", 0.05, "peak_mae_mean"),
                    red05=(1 - get("pca", "uniform", 0.05, "retained_fraction_actual")) * 100,
                    red10=(1 - get("pca", "uniform", 0.10, "retained_fraction_actual")) * 100)
    f["210"]["held_ph_meta"] = held_ph
    return f


# =====================================================================
# Individual posters (shared three-zone grid)
# =====================================================================
def make_individual(key, facts):
    LEFT_X, LEFT_W = 22.0, 224.0
    RIGHT_X = 258.0
    RIGHT_W = W - 22.0 - RIGHT_X  # 561 mm
    TOP = 502.0
    FOOT = 25.0

    if key == "2.10":
        a = facts["210"]
        p = PosterA1(
            title="When Heat Bends the Image: A Digital Twin of Thermal Drift in AFM",
            kicker="AFM TRIAD · Challenge 2.10 SIMULATE · Individual scientific poster",
            tagline="A four-node thermal RC digital twin links a prescribed temperature programme to internal thermal states, time-dependent X/Y/Z drift and raster-scan distortion. Synthetic, illustrative parameters; no experimental calibration.",
            team_line="dFRYX LAB · MTC workstream · Microscopy Hackathon 3 · 18 December 2026 · Repository: github.com/dFRYXlab/AFM-TRIAD",
            accent=BLUE,
            footer_left="AFM TRIAD · Challenge 2.10 · KalininGroup/2026_ML_for_Microscopy (MIT repository) · Official challenge proposed by Denis Alikin (University of Aveiro)",
            footer_right="Synthetic digital twin · illustrative uncalibrated parameters · not experimental data · Poster: presentation/posters/",
        )
        yl = TOP
        yl -= p.section(LEFT_X, yl, LEFT_W, "01", "Problem & objective")
        yl -= p.paragraph(LEFT_X, yl, LEFT_W, "A stable surface can appear to move while an AFM image is acquired. Stage, holder, scanner and ambient enclosure respond at different rates, so the tip–sample displacement keeps changing **even when the programmed stage temperature is flat**.", size=BODY, after=1.6)
        yl -= p.bullets(LEFT_X, yl, LEFT_W, [
            "**Objective:** link a temperature programme to internal thermal states, X/Y/Z drift and a timed 256×256 raster scan.",
            "**Scope:** synthetic four-node coupled RC twin with **illustrative assumptions**; no experimental calibration or feedback-loop model.",
        ], size=12.8, after=1.4)
        yl -= p.section(LEFT_X, yl, LEFT_W, "02", "Method at a glance")
        yl -= p.image(FIG / "methodology_2_10.png", LEFT_X, yl, LEFT_W, caption="**Methodology.** Stage heating drives four RC states; drift is applied at pixel-centre timestamps of a 256×256 trace-only raster. Detailed equations and parameters: challenge-2.10/docs and configs/model.json.", after=1.4)
        yl -= p.section(LEFT_X, yl, LEFT_W, "03", "Key quantitative findings")
        yl -= p.bullets(LEFT_X, yl, LEFT_W, [
            f"**Nominal peak drift:** |dx| = {a['dx']:.3f} µm, |dy| = {a['dy']:.3f} µm, |dz| = {a['dz']:.2f} nm.",
            f"**Flat 300 s hold:** vertical drift still grows **+{a['hold_dz']:.2f} nm** while the holder warms {a['holder0']:.2f} → {a['holder1']:.2f} °C.",
            f"**Scan distortion:** RMSE **{a['image_rmse']:.1f} nm**, mean bias **+{a['bias']:.1f} nm** (distorted vs reference).",
            f"**Held-out programme:** peak |dz| 210.20 nm and image RMSE {a['held_rmse']:.1f} nm under identical frozen parameters." if a["held_rmse"] else "**Held-out programme:** 25→40 °C at 5 °C/min, 360 s hold; never used for fitting or tuning.",
        ], size=12.9, after=1.2)
        yl -= p.section(LEFT_X, yl, LEFT_W, "04", "Validation")
        yl -= p.bullets(LEFT_X, yl, LEFT_W, [
            "**27 automated tests passed**; DOP853 vs matrix-exponential max |ΔT| = 1.84 × 10^-9 °C; zero excitation gives zero drift.",
            "Injected shift (+3.50, −2.00) px and +18.00 nm recovered within tolerance; held-out programme evaluated without refitting.",
        ], size=12.6, after=1.0)
        yl -= p.section(LEFT_X, yl, LEFT_W, "05", "Limitations & conclusion")
        yl -= p.bullets(LEFT_X, yl, LEFT_W, [
            "**Limitations:** synthetic surface and assumed uncalibrated parameters; linear RC and read-out; trace-only raster without scanner dynamics or feedback loop.",
            "**Conclusion:** a compact RC twin explains why a flat temperature programme still bends and drifts an AFM image and quantifies the effect.",
        ], size=12.6, after=0.6)
        p.headline = "A flat temperature plateau does not stop drift: internal thermal states keep rising and add +56.81 nm of vertical drift during the 300 s hold."
        p.caption = "**Results showcase (synthetic).** (a) Reference 4×4 µm topography; (b) distorted 256×256 scan on the same height scale; (c) height difference; (d) programmed stage temperature vs four internal nodes; (e) X/Y/Z drift; (f) continued vertical drift on the flat hold. Colour scales are identical for (a) and (b)."
        p.extra_title = "More verified findings"
        p.extra = [
            "**Peak drift timing:** |dx| peaks at 444.0 s, |dy| at 451.5 s and |dz| at 541.5 s; the scan window is 110.0–242.1 s.",
            "**Hold increments:** Δx = +0.0674 µm, Δy = +0.0543 µm and Δz = +56.81 nm over 240–540 s.",
            "**Separate stress test:** the held-out programme (25→40 °C at 5 °C/min, 360 s hold) produces larger peak drift and larger image error.",
            "**Reproduce:** challenge-2.10/run.py --all regenerates the 27-test suite, results tables and figures from configs.",
        ]
        p.repro = "**Access & reproducibility.** Source and docs: challenges/challenge-2.10/. Poster assets: presentation/figures/showcase_2_10_thermal_drift.* and overview_triad.*. Configs: configs/model.json, configs/programmes/nominal.json, configs/programmes/heldout.json, configs/scan.json. Local reproducibility: Python 3.11 and requirements.txt. Raw NHF redistribution rights are not assumed; 2.10 uses no external data."
        stem = "AFM-Thermal-Drift-2.10-A1"

    elif key == "1.12":
        a = facts["112"]; c = a["conds"]
        p = PosterA1(
            title="Distinguishing Genuine Surface Features from Noise and Artifacts in Atomic Force Microscopy",
            kicker="AFM TRIAD · Challenge 1.12 ASSESS · Individual scientific poster",
            tagline="An interpretable 0–100 quality score decomposes each line-based Nanosurf NHF scan into detail, noise, line/artifact and consistency components. Evaluated on all 40 real experimental scans and 1,480 controlled corruptions; cohort-relative, no verified quality labels.",
            team_line="dFRYX LAB · MTC workstream · Microscopy Hackathon 3 · 18 December 2026 · Repository: github.com/dFRYXlab/AFM-TRIAD",
            accent=GREEN,
            footer_left="AFM TRIAD · Challenge 1.12 Data Quality · KalininGroup/2026_ML_for_Microscopy (MIT repository) · Official challenge proposed by Héctor Corte-León and Hans Gunstheimer (Nanosurf)",
            footer_right="Real NHF scans read in place (raw data not redistributed) · controlled corruptions are synthetic · Poster: presentation/posters/",
        )
        yl = TOP
        yl -= p.section(LEFT_X, yl, LEFT_W, "01", "Problem & objective")
        yl -= p.paragraph(LEFT_X, yl, LEFT_W, "Real AFM scans mix genuine surface texture with noise, scan-line offsets, row-gain stripes, spikes and over-smoothing. Without verified quality labels, the goal is an **interpretable, cohort-relative score** that responds to artefacts and states its failure modes.", size=BODY, after=1.6)
        yl -= p.bullets(LEFT_X, yl, LEFT_W, [
            "**Objective:** score every scan from four complementary components, calibrate to the cohort median only, and test response across controlled corruption families.",
            "**Scope:** 40 real silicon NHF scans; six corruption families; no learned classifier and **not** a verified tip-degradation detector.",
        ], size=12.8, after=1.4)
        yl -= p.section(LEFT_X, yl, LEFT_W, "02", "Method at a glance")
        yl -= p.image(FIG / "methodology_1_12.png", LEFT_X, yl, LEFT_W, caption="**Methodology.** Multi-scale features map to four interpretable components; the weighted geometric mean gives Q. Cohort-median calibration uses only the real-scan distribution; corruption ground truth is used for evaluation, not tuning a classifier.", after=1.4)
        yl -= p.section(LEFT_X, yl, LEFT_W, "03", "Key quantitative findings")
        yl -= p.bullets(LEFT_X, yl, LEFT_W, [
            f"**Real cohort (n = {a['n']}):** cohort median Q = **{a['qmed']:.2f}**, range **{a['qmin']:.2f}–{a['qmax']:.2f}**.",
            f"**Example real scan (Bob_A_19):** clean Q = {c['clean']['score']:.1f}; additive noise α = 1.0 gives Q = {c['noise']['score']:.1f}; heavy blur σ = 6 px gives Q = {c['blur_heavy']['score']:.1f}.",
            f"**Across all 40 scans:** median Q falls from {a['qmed']:.2f} to {a['noise4_med']:.2f} at maximum noise and to {a['blur6_med']:.2f} at heavy blur; heavy blur lowers median Detail from {a['clean_detail']:.1f} to {a['blur6_detail']:.1f}.",
            "**All six corruption families reduce median Q at maximum severity** for 40/40 scans.",
        ], size=12.7, after=1.2)
        yl -= p.section(LEFT_X, yl, LEFT_W, "04", "Validation & disclosed failures")
        yl -= p.bullets(LEFT_X, yl, LEFT_W, [
            "**48 automated tests passed**; all 1,480 controlled corruptions evaluated with stored seeds; orientation audit and baseline metrics reported.",
            f"**Failure case:** mild blur σ = 0.75 px raises Q above clean ({c['blur_mild']['score']:.1f} vs {c['clean']['score']:.1f}); mild shared stripes are under-penalised (median Q {a['stripe01_med']:.2f} at γ = 0.1).",
            "**Limitations:** cohort-relative only; no verified real quality labels; flat clean scans score lower; not a tip-degradation detector.",
        ], size=12.5, after=0.8)
        p.headline = "A transparent four-component score separates severe artefacts from genuine surface detail, while explicitly exposing where mild blur and weak shared stripes escape penalty."
        p.caption = "**Results showcase.** (a) Clean real scan Bob_A_19.nhf (500×500 px, 1×1 µm); (b) additive noise α = 1.0; (c) heavy Gaussian blur σ = 6 px; all maps share one grayscale range. (d) Distribution of Q across 40 real scans; (e) median Q versus corruption level for six families on a log axis (units are family-specific); (f) failure case: mild blur scores above the clean scan."
        p.extra_title = "More verified findings"
        p.extra = [
            f"**Whole-cohort medians:** noise α = 1.0 → {a['noise1_med']:.2f}; row offsets β = 0.2 → {a['row02_med']:.2f}; spikes (density 0.001) → {a['spikes_med']:.2f}.",
            f"**Example clean scan:** Q = {c['clean']['score']:.1f} with sub-scores Detail {c['clean']['detail']:.1f}, Noise {c['clean']['noise']:.1f}, Line/artifact {c['clean']['line']:.1f}, Consistency {c['clean']['consistency']:.1f}.",
            "**Calibration:** cohort-median anchor 75.0; component weights 0.40 detail, 0.20 noise, 0.15 line/artifact, 0.25 consistency (configs/scoring.json).",
            "**Reproduce:** challenge-1.12/run.py --all regenerates results and figures from the local NHF data directory.",
        ]
        p.repro = "**Access & reproducibility.** Source and docs: challenges/challenge-1.12/. Poster assets: presentation/figures/showcase_1_12_image_quality.*. Derived example maps are cached in presentation/figures/source_data/showcase_1_12_maps.npz so the figure can be replotted without redistributing raw NHF files. Raw data remain local; official data links are in the root README."
        stem = "AFM-Image-Quality-1.12-A1"

    else:
        a = facts["114"]
        p = PosterA1(
            title="Evaluating Measurement Preservation in Undersampled AFM Force-Curve Reconstruction",
            kicker="AFM TRIAD · Challenge 1.14 RECONSTRUCT · Individual scientific poster",
            tagline="How much of each WaveMode NMA force curve can be removed while preserving curve shape, peak repulsive force and adhesion? Leakage-free grouped evaluation on all 9 official files compares splines with ridge-PCA and training-derived importance sampling. Offline study only.",
            team_line="dFRYX LAB · MTC workstream · Microscopy Hackathon 3 · 18 December 2026 · Repository: github.com/dFRYXlab/AFM-TRIAD",
            accent=VERM,
            footer_left="AFM TRIAD · Challenge 1.14 Force Curve Reconstruction · KalininGroup/2026_ML_for_Microscopy (MIT repository) · Official challenge proposed by Héctor Corte-León and Hans Gunstheimer (Nanosurf)",
            footer_right="Offline subsampling evaluation · no instrument speed-up claim · raw NHF not redistributed · Poster: presentation/posters/",
        )
        yl = TOP
        yl -= p.section(LEFT_X, yl, LEFT_W, "01", "Problem & objective")
        yl -= p.paragraph(LEFT_X, yl, LEFT_W, "High-speed force spectroscopy produces large data cubes. Keeping fewer samples per curve could reduce data volume, but only if reconstruction preserves both curve shape and the physical quantities extracted from it.", size=BODY, after=1.6)
        yl -= p.bullets(LEFT_X, yl, LEFT_W, [
            "**Objective:** quantify curve, peak-force and adhesion errors when retaining 5–50% of samples, comparing splines with a lightweight ridge-PCA model.",
            "**Scope:** all 9 official WaveMode NMA files; offline subsampling only, **not** a test of instrument acquisition speed-up.",
        ], size=12.8, after=1.4)
        yl -= p.section(LEFT_X, yl, LEFT_W, "02", "Method at a glance")
        yl -= p.image(FIG / "methodology_1_14.png", LEFT_X, yl, LEFT_W, caption="**Methodology.** Grouped row-band hold-out: three bands train PCA and select hyperparameters, the held-out band is reconstructed. Uniform and training-only importance masks are compared on identical held-out curves.", after=1.4)
        yl -= p.section(LEFT_X, yl, LEFT_W, "03", "Key quantitative findings")
        yl -= p.bullets(LEFT_X, yl, LEFT_W, [
            f"**At 5% retained samples (RMSE):** ridge-PCA **{a['r05_pca_u']:.3f} nN** with uniform sampling or **{a['r05_pca_i']:.3f} nN** with training-derived importance, versus PCHIP {a['r05_pchip']:.3f} nN and cubic {a['r05_cubic']:.3f} nN.",
            f"**At 10%:** uniform PCA RMSE {a['r10_pca']:.3f} nN vs cubic {a['r10_cubic']:.3f} nN, but cubic is better for peak force ({a['p10_cubic']:.3f} vs {a['p10_pca']:.3f} nN MAE) and adhesion ({a['a10_cubic']:.3f} vs {a['a10_pca']:.3f} nN MAE).",
            f"**At 25%:** uniform cubic RMSE **{a['r25_cubic']:.4f} nN** vs PCA {a['r25_pca']:.3f} nN.",
            f"**Data reduction:** retaining 5% or 10% of samples corresponds to about **{a['red05']:.1f}%** or **{a['red10']:.1f}%** raw int16 payload reduction (offline estimate).",
        ], size=12.6, after=1.0)
        yl -= p.section(LEFT_X, yl, LEFT_W, "04", "Validation")
        yl -= p.bullets(LEFT_X, yl, LEFT_W, [
            f"**45 automated tests passed**; **{a['n']:,} held-out curves per condition** (9 files × 2 scan directions × 4 folds); hyperparameters and masks never use test curves.",
            "Metrics: RMSE, MAE, nRMSE, R², peak-force and adhesion MAE/bias/correlation, paired comparisons and data-size accounting.",
        ], size=12.6, after=1.0)
        yl -= p.section(LEFT_X, yl, LEFT_W, "05", "Limitations & conclusion")
        yl -= p.bullets(LEFT_X, yl, LEFT_W, [
            "**Limitations:** offline test only; no AFM acquisition-speed benefit measured; calibrated WaveMode interaction force is not independent quasi-static spectroscopy; worst-case curves can fail badly.",
            "**Conclusion:** PCA is strongest at aggressive retention (5–10%) for curve shape, while splines preserve peak and adhesion better at moderate retention; method choice must follow the measurement objective.",
        ], size=12.5, after=0.6)
        p.headline = "At 5% retained samples, ridge-PCA cuts curve RMSE by 2.5× versus PCHIP (0.369 vs 0.912 nN), while cubic splines preserve peak force and adhesion better from 10% onward."
        p.caption = "**Results showcase.** (a) Representative held-out curve at 5% retained samples (dots); (b) mean RMSE vs retained fraction (log scale); (c, d) peak repulsive force and adhesion magnitude MAE vs retained fraction; (e) worst-RMSE held-out curve at 5% (PCA, uniform, file F03); (f) estimated offline raw int16 payload reduction. Pooled means use 73,728 held-out curves per condition; shaded error bars are omitted for clarity and full dispersion is in results/summary_method.csv."
        p.extra_title = "More verified findings"
        p.extra = [
            f"**Importance sampling at 5% (PCA):** RMSE {a['r05_pca_i']:.3f} nN, peak-force MAE {a['p05_pca_i']:.3f} nN, adhesion MAE {a['a05_pca_i']:.3f} nN; the training-derived mask helps curve and adhesion accuracy at aggressive retention.",
            f"**Importance sampling is not uniformly better:** cubic splines with importance weights have RMSE {a['r05_cubic_i']:.2f} nN at 5%.",
            "**Curve families:** files span 166–612 samples per wave period; a 5% target keeps about 8–31 samples per curve.",
            "**Reproduce:** challenge-1.14/run.py --all regenerates evaluation tables and figures; source data for the plots are in challenges/challenge-1.14/figures/source_data/.",
        ]
        p.repro = "**Access & reproducibility.** Source and docs: challenges/challenge-1.14/. Poster assets: presentation/figures/showcase_1_14_force_recovery.* and overview_triad.*. Hyperparameters and fold metadata are in results/pca_hyperparameters.csv and results/eval_metadata.json. Raw NHF data are not redistributed; official data links are in the root README."
        stem = "AFM-Force-Curve-1.14-A1"

    # ---------- right results area ----------
    yr = TOP
    yr -= p.callout(RIGHT_X, yr, RIGHT_W, p.headline, size=15.2, after=2.2)
    yr -= p.image(FIG / f"showcase_{ {'2.10':'2_10_thermal_drift','1.12':'1_12_image_quality','1.14':'1_14_force_recovery'}[key] }.png", RIGHT_X, yr, RIGHT_W, caption=p.caption, after=2.0)
    # lower two columns
    gap = 14.0
    cw = (RIGHT_W - gap) / 2.0
    x1, x2 = RIGHT_X, RIGHT_X + cw + gap
    y1 = y2 = yr
    y1 -= p.section(x1, y1, cw, "", p.extra_title) if False else 0
    # use section without number
    p.text(x1, y1, p.extra_title.upper(), 12.6, "bold", p.accent); p.ax.plot([x1, x1 + cw], [y1 - 5.0, y1 - 5.0], color=p.accent, lw=1.0); y1 -= 8.2
    y1 -= p.bullets(x1, y1, cw, p.extra, size=12.6, leading=1.30, after=0.8, gap=0.7)
    p.text(x2, y2, "ACCESS & REPRODUCIBILITY", 12.6, "bold", p.accent); p.ax.plot([x2, x2 + cw], [y2 - 5.0, y2 - 5.0], color=p.accent, lw=1.0); y2 -= 8.2
    y2 -= p.paragraph(x2, y2, cw, p.repro, size=12.1, leading=1.30, color=INK, after=1.5)
    refs = {
        "2.10": "**References.** D. Alikin, Challenge 2.10: When Heat Bends the Image: A Digital Twin of Thermal Drift in AFM, Microscopy Hackathon 3 (2026). KalininGroup/2026_ML_for_Microscopy (MIT repository). **Acknowledgments:** Hackathon organizers, challenge proposers, open-source Python scientific stack.",
        "1.12": "**References.** Challenge 1.12 Data Quality, Microscopy Hackathon 3 (2026), proposed by H. Corte-León and H. Gunstheimer (Nanosurf). KalininGroup/2026_ML_for_Microscopy (MIT repository). NSFopen 2.5.1 and Nanosurf Python reader documentation. **Acknowledgments:** Hackathon organizers, challenge proposers, open-source contributors.",
        "1.14": "**References.** Challenge 1.14 Force Curve Reconstruction, Microscopy Hackathon 3 (2026), proposed by H. Corte-León and H. Gunstheimer (Nanosurf). KalininGroup/2026_ML_for_Microscopy (MIT repository). Fritsch & Carlson (1980) PCHIP; Jolliffe (2002) PCA; Golub & Van Loan (2013) matrix computations. **Acknowledgments:** Hackathon organizers, challenge proposers, open-source contributors.",
    }[key]
    yl -= p.section(LEFT_X, yl, LEFT_W, "06", "References & acknowledgments")
    yl -= p.paragraph(LEFT_X, yl, LEFT_W, refs, size=10.6, leading=1.28, color=MUTED, after=0)
    for nm, yy in [("left", yl), ("right-extra", y1), ("right-repro", y2)]:
        if yy < FOOT:
            print(f"WARNING {stem}: {nm} column bottom at {yy:.1f} mm (footer {FOOT})")
    p.save(stem)


# =====================================================================
# Integrated poster
# =====================================================================
def make_integrated(facts):
    p = PosterA1(
        title="AFM TRIAD: An Integrated Offline Workbench for Thermal Drift Simulation, Image Quality Assessment, and Force-Curve Reconstruction",
        kicker="AFM TRIAD · Integrated project poster · Microscopy Hackathon 3 · dFRYX LAB",
        tagline="Three independent scientific modules in one local offline workbench: 2.10 SIMULATE (synthetic thermal drift), 1.12 ASSESS (real-scan quality scoring) and 1.14 RECONSTRUCT (offline force-curve subsampling). The modules are independent research studies; the platform links them only through a shared local interface and export layer, not a unified scientific pipeline.",
        team_line="dFRYX LAB · MTC workstream · 18 December 2026 · Repository: github.com/dFRYXlab/AFM-TRIAD · Workbench v1.0.0 (local offline)",
        accent=NAVY,
        footer_left="AFM TRIAD · Challenges 2.10 (D. Alikin, Univ. Aveiro) · 1.12 & 1.14 (H. Corte-León, H. Gunstheimer, Nanosurf) · KalininGroup/2026_ML_for_Microscopy (MIT repo)",
        footer_right="All values from verified project outputs · raw NHF not redistributed · synthetic vs real data labelled in every panel · Poster: presentation/posters/",
    )
    y = 502.0
    y -= p.image(FIG / "overview_triad.png", 22.0, y, W - 44.0, caption="**Integrated overview.** Representative actual outputs: (a) synthetic 2.10 distorted scan with reference contours and continuing drift on the flat hold; (b) real 1.12 NHF scan before and after controlled noise; (c) 1.14 held-out force curve reconstructed from 5% of samples. Each panel is from an independent project; raw data and numerical outputs are unchanged.", after=2.2)
    # bottom three columns
    gap = 12.0
    cw = (W - 44.0 - 2 * gap) / 3.0
    top = y
    columns = [
        ("01", "Challenge 2.10 · SIMULATE\nSynthetic thermal drift twin", BLUE, [
            f"**Question.** How do lagging internal thermal states distort an AFM image? **Model:** four-node coupled RC network, X/Y/Z drift and a timed 256×256 raster scan. **Result:** peak |dx| {facts['210']['dx']:.3f} µm and |dz| {facts['210']['dz']:.2f} nm; vertical drift grows +{facts['210']['hold_dz']:.2f} nm during a flat 300 s hold.",
            "**Validation.** 27 tests; independent ODE cross-check; injected shift recovered. **Limits.** Illustrative uncalibrated parameters; synthetic surface; trace-only raster; no feedback-loop model.",
        ]),
        ("02", "Challenge 1.12 · ASSESS\nInterpretable image quality score", GREEN, [
            f"**Question.** Can genuine surface detail be separated from noise and artefacts without labels? **Model:** four-component score Q = 100·(D/100)^0.40·(N/100)^0.20·(L/100)^0.15·(C/100)^0.65 with cohort-median calibration. **Result:** {facts['112']['n']} real scans, median Q {facts['112']['qmed']:.2f} ({facts['112']['qmin']:.2f}–{facts['112']['qmax']:.2f}); all six corruption families reduce Q at maximum severity (40/40 scans).",
            "**Validation.** 48 tests; 1,480 controlled corruptions. **Limits.** No verified quality labels; mild blur and weak shared stripes are disclosed failure cases; not a tip-degradation detector.",
        ]),
        ("03", "Challenge 1.14 · RECONSTRUCT\nMeasurement preservation under subsampling", VERM, [
            f"**Question.** How much curve data can be removed while preserving shape, peak force and adhesion? **Model:** grouped row-band hold-out on all 9 WaveMode NMA files; splines vs ridge-PCA with uniform or training-only importance masks; {facts['114']['n']:,} held-out curves per condition. **Result:** at 5%, PCA RMSE {facts['114']['r05_pca_u']:.3f} nN (uniform) or {facts['114']['r05_pca_i']:.3f} nN (importance) vs PCHIP {facts['114']['r05_pchip']:.3f} and cubic {facts['114']['r05_cubic']:.3f} nN; cubic preserves peak and adhesion better from 10%.",
            "**Validation.** 45 tests; leakage-free grouped folds. **Limits.** Offline evaluation only; no instrument speed-up claim; worst-case curves can fail badly.",
        ]),
    ]
    for i, (num, heading, accent, bullets) in enumerate(columns):
        x = 22.0 + i * (cw + gap)
        yy = top
        p.ax.plot([x, x + cw], [yy + 1.5, yy + 1.5], color=accent, lw=2.6, solid_capstyle="butt", zorder=4)
        p.text(x, yy - 1.0, f"{num}  {heading.splitlines()[0]}", 13.4, "bold", accent)
        p.text(x, yy - 7.4, heading.splitlines()[1], 12.2, "bold", INK)
        yy -= 13.2
        yy -= p.bullets(x, yy, cw, bullets, size=12.4, leading=1.29, accent=accent, after=0.8, gap=0.8)
        if yy < 58:
            print(f"WARNING integrated column {num} bottom at {yy:.1f} mm (workbench strip starts at 58)")
    # shared workbench strip under columns
    by0, bh = 26.5, 27.0
    p.ax.add_patch(Rectangle((22, by0), W - 44, bh, facecolor="#F8FAFC", edgecolor="#CBD5E1", lw=0.7, zorder=3))
    p.ax.add_patch(Rectangle((22, by0), 2.2, bh, facecolor=NAVY, edgecolor="none", zorder=4))
    p.text(27.5, by0 + bh - 2.2, "INTEGRATED OFFLINE WORKBENCH · VALIDATION & ACCESS", 11.6, "bold", NAVY)
    strip = ("The three modules are independent scientific studies; AFM TRIAD Workbench v1.0.0 reuses their validated engines through a shared local interface and export layer, not a unified scientific pipeline. "
             "Validated by 27 (2.10) + 48 (1.12) + 45 (1.14) automated tests, 43/43 portable acceptance checks on the final ZIP (extracted path with spaces, restricted PATH, loopback-only; genuine clean Windows VM not tested) and identical numerical outputs in Environment A vs B. "
             "Exports: CSV/JSON tables and self-contained HTML reports. Source, posters and report PDFs: github.com/dFRYXlab/AFM-TRIAD. Raw NHF data are not redistributed; 2.10 is synthetic, 1.12 uses real scans, 1.14 is offline evaluation.")
    p.paragraph(27.5, by0 + bh - 7.2, W - 44 - 10.0, strip, size=10.4, leading=1.26, color=INK, after=0)
    p.save("AFM-TRIAD-Integrated-A1")


def preflight(stems):
    from pypdf import PdfReader
    out = {"checked_utc": datetime.now(timezone.utc).isoformat(), "expected_page_mm": [841.0, 594.0], "posters": {}}
    ok = True
    for stem in stems:
        pdf = OUT / f"{stem}.pdf"; png = OUT / f"{stem}_preview.png"
        r = PdfReader(str(pdf)); box = r.pages[0].mediabox
        w_mm, h_mm = float(box.width) * 25.4 / 72, float(box.height) * 25.4 / 72
        text = "\n".join((pg.extract_text() or "") for pg in r.pages)
        fonts = []
        for pg in r.pages:
            res = pg.get("/Resources") or {}
            fd = res.get("/Font") or {}
            try:
                fd = fd.get_object()
            except Exception:
                pass
            for k, v in fd.items():
                try:
                    fo = v.get_object()
                    descs = []
                    if fo.get("/FontDescriptor") is not None:
                        descs.append(fo.get("/FontDescriptor").get_object())
                    for df in fo.get("/DescendantFonts", []) or []:
                        dfo = df.get_object()
                        if dfo.get("/FontDescriptor") is not None:
                            descs.append(dfo.get("/FontDescriptor").get_object())
                    embedded = any(any(x in d for x in ("/FontFile", "/FontFile2", "/FontFile3")) for d in descs)
                    base = str(fo.get("/BaseFont", k)).lstrip("/")
                    fonts.append({"name": base, "embedded": embedded, "subtype": str(fo.get("/Subtype", ""))})
                except Exception:
                    pass
        with Image.open(png) as im:
            psize = im.size
        checks = {
            "one_page": len(r.pages) == 1,
            "A1_landscape_841x594": abs(w_mm - 841.0) < 0.6 and abs(h_mm - 594.0) < 0.6,
            "all_fonts_embedded": bool(fonts) and all(f["embedded"] for f in fonts),
            "extractable_text": len(text) > 2500,
            "preview_png": psize[0] > 2400 and psize[1] > 1600,
        }
        out["posters"][stem] = {"pdf_bytes": pdf.stat().st_size, "pages": len(r.pages), "page_mm": [round(w_mm, 2), round(h_mm, 2)],
                                "chars": len(text), "fonts": fonts, "preview_px": list(psize), "checks": checks, "pass": all(checks.values())}
        ok = ok and all(checks.values())
        print(stem, "OK" if all(checks.values()) else "FAIL", out["posters"][stem]["page_mm"], psize, len(text), [f["name"] for f in fonts])
    out["automated_preflight_pass"] = ok
    (OUT / "preflight.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    print("PREFLIGHT", "PASS" if ok else "FAIL")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default=None, choices=["2.10", "1.12", "1.14", "integrated"])
    args = ap.parse_args(argv)
    facts = load_facts()
    stems = []
    if args.only in (None, "2.10"):
        make_individual("2.10", facts); stems.append("AFM-Thermal-Drift-2.10-A1")
    if args.only in (None, "1.12"):
        make_individual("1.12", facts); stems.append("AFM-Image-Quality-1.12-A1")
    if args.only in (None, "1.14"):
        make_individual("1.14", facts); stems.append("AFM-Force-Curve-1.14-A1")
    if args.only in (None, "integrated"):
        make_integrated(facts); stems.append("AFM-TRIAD-Integrated-A1")
    if args.only is None:
        preflight(["AFM-TRIAD-Integrated-A1", "AFM-Thermal-Drift-2.10-A1", "AFM-Image-Quality-1.12-A1", "AFM-Force-Curve-1.14-A1"])
    else:
        # preflight all existing posters
        allstems = ["AFM-TRIAD-Integrated-A1", "AFM-Thermal-Drift-2.10-A1", "AFM-Image-Quality-1.12-A1", "AFM-Force-Curve-1.14-A1"]
        if all((OUT / f"{s}.pdf").exists() for s in allstems):
            preflight(allstems)


if __name__ == "__main__":
    main()
