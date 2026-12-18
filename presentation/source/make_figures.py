"""Generate AFM TRIAD presentation-facing scientific figures from verified outputs.

Run from repository root (or anywhere):
    python presentation/source/make_figures.py [--refresh-1-12] [--no-tiff]

Outputs (presentation/figures):
  showcase_2_10_thermal_drift.{png,svg,pdf,tif}
  showcase_1_12_image_quality.{png,svg,pdf,tif}
  showcase_1_14_force_recovery.{png,svg,pdf,tif}
  overview_triad.{png,svg,pdf,tif}
  methodology_2_10.{png,svg,pdf}
  methodology_1_12.{png,svg,pdf}
  methodology_1_14.{png,svg,pdf}
  source_data/showcase_values.json  (all numbers annotated in figures)
  source_data/showcase_1_12_maps.npz (derived maps for reproducible plotting without raw NHF)

All numbers and arrays come from the frozen project outputs in challenges/*/results,
challenges/*/figures/source_data, and (for the Challenge 1.12 example maps) the real
Nanosurf NHF scan Bob_A_19.nhf processed by the project's own verified code.
No scientific algorithm, parameter, or frozen result is modified here.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.gridspec import GridSpec, GridSpecFromSubplotSpec
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Circle, Rectangle
from matplotlib.lines import Line2D
from matplotlib.ticker import NullLocator
import matplotlib.patheffects as pe
from PIL import Image

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
OUT = REPO / "presentation" / "figures"
SRC = OUT / "source_data"
OUT.mkdir(parents=True, exist_ok=True)
SRC.mkdir(parents=True, exist_ok=True)
C210 = REPO / "challenges" / "challenge-2.10"
C112 = REPO / "challenges" / "challenge-1.12"
C114 = REPO / "challenges" / "challenge-1.14"

# Okabe-Ito colorblind-accessible palette
BLUE = "#0072B2"
VERM = "#D55E00"
GREEN = "#009E73"
ORANGE = "#E69F00"
SKY = "#56B4E9"
PURPLE = "#CC79A7"
BLACK = "#1A1A1A"
GREY = "#6B7280"
LGREY = "#D1D5DB"
INK = "#111827"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "DejaVu Sans"],
    "font.size": 10.5,
    "axes.titlesize": 11.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 10.5,
    "axes.labelcolor": INK,
    "axes.edgecolor": "#374151",
    "axes.linewidth": 0.8,
    "xtick.labelsize": 9.5,
    "ytick.labelsize": 9.5,
    "xtick.color": "#374151",
    "ytick.color": "#374151",
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "svg.fonttype": "none",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "legend.frameon": False,
    "legend.fontsize": 9.2,
    "mathtext.fontset": "dejavusans",
})

VALUES: dict = {}


def rd(path: Path) -> pd.DataFrame:
    return pd.read_csv(path, comment="#")


def panel(ax, label: str, x: float = -0.085, y: float = 1.035):
    ax.text(x, y, label, transform=ax.transAxes, fontsize=12.5, fontweight="bold",
            color=INK, ha="left", va="bottom")


def save(fig: plt.Figure, stem: str, tiff: bool = True, png_dpi: int = 300):
    fig.savefig(OUT / f"{stem}.png", dpi=png_dpi, bbox_inches="tight", pad_inches=0.06)
    fig.savefig(OUT / f"{stem}.svg", bbox_inches="tight", pad_inches=0.06)
    fig.savefig(OUT / f"{stem}.pdf", bbox_inches="tight", pad_inches=0.06)
    if tiff:
        fig.savefig(OUT / f"{stem}.tif", dpi=600, bbox_inches="tight", pad_inches=0.06,
                    pil_kwargs={"compression": "tiff_lzw"})
    plt.close(fig)
    print("saved", stem)


def scale_bar(ax, length: float, x0: float, y0: float, label: str, color="white", lw=3.0, fs=9.5):
    ax.plot([x0, x0 + length], [y0, y0], color="black", lw=lw + 1.8, solid_capstyle="butt", zorder=20)
    ax.plot([x0, x0 + length], [y0, y0], color=color, lw=lw, solid_capstyle="butt", zorder=21)
    ax.text(x0 + length / 2, y0 + 0.025 * (ax.get_ylim()[1] - ax.get_ylim()[0]), label, color=color,
            fontsize=fs, fontweight="bold", ha="center", va="bottom", zorder=22,
            path_effects=[pe.withStroke(linewidth=2.6, foreground="black")])


# =====================================================================
# Challenge 2.10 showcase
# =====================================================================
def make_showcase_2_10(tiff=True):
    maps = rd(C210 / "results" / "figure_data" / "fig05_nominal_maps.csv")
    meta = json.loads((C210 / "results" / "figure_data" / "fig05_nominal_scan_meta.json").read_text())
    xs = np.sort(maps["x_um"].unique())
    ys = np.sort(maps["y_um"].unique())
    ref = maps.pivot(index="y_um", columns="x_um", values="reference_nm").to_numpy()
    dist = maps.pivot(index="y_um", columns="x_um", values="distorted_nm").to_numpy()
    diff = maps.pivot(index="y_um", columns="x_um", values="difference_nm").to_numpy()
    extent = [xs[0], xs[-1], ys[0], ys[-1]]
    th = rd(C210 / "results" / "figure_data" / "fig02_thermal_timeseries.csv")
    ts = rd(C210 / "results" / "figure_data" / "fig04_xyz_displacement.csv")
    ph = rd(C210 / "results" / "figure_data" / "fig08_plateau_hold_timeseries.csv")

    peaks = dict(dx_um=float(ts["dx_um"].abs().max()), dy_um=float(ts["dy_um"].abs().max()),
                 dz_nm=float(ts["dz_nm"].abs().max()))
    hold = dict(t0=float(ph["time_s"].iloc[0]), t1=float(ph["time_s"].iloc[-1]),
                dz0_nm=float(ph["dz_nm"].iloc[0]), dz1_nm=float(ph["dz_nm"].iloc[-1]),
                dz_delta_nm=float(ph["dz_nm"].iloc[-1] - ph["dz_nm"].iloc[0]),
                dx_delta_um=float(ph["dx_um"].iloc[-1] - ph["dx_um"].iloc[0]),
                dy_delta_um=float(ph["dy_um"].iloc[-1] - ph["dy_um"].iloc[0]),
                holder0=float(ph["T_holder_C"].iloc[0]), holder1=float(ph["T_holder_C"].iloc[-1]))
    VALUES["2.10"] = {"meta": {k: meta[k] for k in ["image_rmse_nm", "image_mean_bias_nm", "image_mae_nm", "applied_peak_abs_dx_um", "applied_peak_abs_dy_um", "applied_peak_abs_dz_nm", "recovered_dx_px", "recovered_dy_px"]},
                      "nominal_peaks": peaks, "hold": hold}

    fig = plt.figure(figsize=(14.8, 8.3))
    gs = GridSpec(2, 3, figure=fig, left=0.055, right=0.97, top=0.945, bottom=0.09, wspace=0.34, hspace=0.36)
    vmin, vmax = float(min(ref.min(), dist.min())), float(max(ref.max(), dist.max()))
    dlim = float(max(abs(np.percentile(diff, 0.5)), abs(np.percentile(diff, 99.5))))

    ax = fig.add_subplot(gs[0, 0]); im = ax.imshow(ref, origin="lower", extent=extent, cmap="afmhot", vmin=vmin, vmax=vmax, interpolation="nearest")
    cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.02); cb.set_label("Height (nm)", fontsize=9.5); cb.ax.tick_params(labelsize=8.5)
    ax.set_xlabel("x (µm)"); ax.set_ylabel("y (µm)"); ax.set_title("Reference topography", loc="left", pad=8); panel(ax, "(a)")
    scale_bar(ax, 1.0, 0.25, 0.32, "1 µm")
    ax.text(0.975, 0.965, "synthetic surface", transform=ax.transAxes, ha="right", va="top", fontsize=8.5, color="white", fontweight="bold",
            path_effects=[pe.withStroke(linewidth=2.2, foreground="black")])

    ax = fig.add_subplot(gs[0, 1]); ax.imshow(dist, origin="lower", extent=extent, cmap="afmhot", vmin=vmin, vmax=vmax, interpolation="nearest")
    ax.set_xlabel("x (µm)"); ax.set_ylabel("y (µm)"); ax.set_title("Distorted scan (same scale)", loc="left", pad=8); panel(ax, "(b)")
    scale_bar(ax, 1.0, 0.25, 0.32, "1 µm")
    ax.text(0.975, 0.965, f"RMSE {meta['image_rmse_nm']:.1f} nm", transform=ax.transAxes, ha="right", va="top", fontsize=8.8, color="white", fontweight="bold",
            path_effects=[pe.withStroke(linewidth=2.2, foreground="black")])

    ax = fig.add_subplot(gs[0, 2]); im = ax.imshow(diff, origin="lower", extent=extent, cmap="RdBu_r", vmin=-dlim, vmax=dlim, interpolation="nearest")
    cb = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.02); cb.set_label("Distorted − reference (nm)", fontsize=9.5); cb.ax.tick_params(labelsize=8.5)
    ax.set_xlabel("x (µm)"); ax.set_ylabel("y (µm)"); ax.set_title("Height difference", loc="left", pad=8); panel(ax, "(c)")
    ax.text(0.03, 0.965, f"mean bias +{meta['image_mean_bias_nm']:.1f} nm", transform=ax.transAxes, ha="left", va="top", fontsize=8.8, color=INK,
            bbox=dict(boxstyle="round,pad=0.28", fc="white", ec="#9CA3AF", lw=0.6, alpha=0.95))

    ax = fig.add_subplot(gs[1, 0])
    ax.axvspan(hold["t0"], hold["t1"], color="#E5E7EB", alpha=0.75, lw=0, zorder=0)
    for col, color, label, lw in [("T_programme_C", BLACK, "Programme", 1.8), ("T_stage_C", BLUE, "Stage", 1.5),
                                   ("T_holder_C", VERM, "Holder", 1.8), ("T_scanner_C", GREEN, "Scanner", 1.4),
                                   ("T_ambient_C", GREY, "Ambient", 1.4)]:
        ax.plot(th["time_s"], th[col], color=color, lw=lw, label=label)
    ax.set_xlabel("Time (s)"); ax.set_ylabel("Temperature (°C)"); ax.set_title("Thermal states lag the programme", loc="left", pad=8); panel(ax, "(d)")
    ax.legend(loc="lower right", ncol=2, handlelength=1.4, columnspacing=0.9, fontsize=8.3)
    ax.text((hold["t0"] + hold["t1"]) / 2, ax.get_ylim()[1] - 0.6, "300 s hold\n(programme flat)", ha="center", va="top", fontsize=8.3, color="#374151")
    ax.set_xlim(0, 720)

    ax = fig.add_subplot(gs[1, 1])
    ax.axvspan(hold["t0"], hold["t1"], color="#E5E7EB", alpha=0.75, lw=0, zorder=0)
    l1, = ax.plot(ts["time_s"], ts["dx_um"] * 1000, color=BLUE, lw=1.7, label="x drift (nm)")
    l2, = ax.plot(ts["time_s"], ts["dy_um"] * 1000, color=GREEN, lw=1.7, label="y drift (nm)")
    ax.set_xlabel("Time (s)"); ax.set_ylabel("Lateral drift (nm)"); ax.set_xlim(0, 720)
    ax2 = ax.twinx(); ax2.spines["top"].set_visible(False)
    l3, = ax2.plot(ts["time_s"], ts["dz_nm"], color=VERM, lw=2.0, label="z drift (nm)")
    ax2.set_ylabel("Vertical drift z (nm)", color=VERM); ax2.tick_params(axis="y", colors=VERM)
    ax.set_title("X, Y and Z drift over time", loc="left", pad=8); panel(ax, "(e)")
    ax.legend(handles=[l1, l2, l3], loc="upper left", fontsize=8.3, handlelength=1.5)
    ax.text(0.98, 0.05, f"peak |z| {peaks['dz_nm']:.1f} nm", transform=ax.transAxes, ha="right", va="bottom", fontsize=8.5, color=VERM, fontweight="bold")

    ax = fig.add_subplot(gs[1, 2])
    ax.axvspan(hold["t0"], hold["t1"], color="#E5E7EB", alpha=0.75, lw=0, zorder=0)
    ax.plot(ph["time_s"], ph["dz_nm"], color=VERM, lw=2.2)
    ax.fill_between(ph["time_s"], ph["dz_nm"].iloc[0], ph["dz_nm"], color=VERM, alpha=0.12)
    ax.plot([hold["t0"], hold["t1"]], [hold["dz0_nm"], hold["dz1_nm"]], "o", color=VERM, ms=5)
    ax.annotate("", xy=(hold["t1"] - 8, hold["dz1_nm"]), xytext=(hold["t1"] - 8, hold["dz0_nm"]),
                arrowprops=dict(arrowstyle="<->", color=BLACK, lw=1.3))
    ax.text(hold["t1"] - 22, (hold["dz0_nm"] + hold["dz1_nm"]) / 2,
            f"+{hold['dz_delta_nm']:.2f} nm\nin 300 s hold", ha="right", va="center", fontsize=9.4, fontweight="bold", color=INK)
    ax.set_xlim(hold["t0"], hold["t1"]); ax.set_ylim(hold["dz0_nm"] - 6, hold["dz1_nm"] + 6)
    ax.set_xlabel("Time (s)"); ax.set_ylabel("Vertical drift z (nm)"); ax.set_title("Drift continues on the plateau", loc="left", pad=8); panel(ax, "(f)")
    ax.text(0.03, 0.06, f"{hold['dz0_nm']:.1f} → {hold['dz1_nm']:.2f} nm", transform=ax.transAxes, ha="left", va="bottom", fontsize=8.8, color="#374151")

    fig.text(0.5, 0.012, "Challenge 2.10 SIMULATE · four-node coupled thermal RC digital twin with illustrative, uncalibrated parameters · synthetic surface, not experimental data",
             ha="center", va="bottom", fontsize=8.6, color="#4B5563")
    save(fig, "showcase_2_10_thermal_drift", tiff=tiff)


# =====================================================================
# Challenge 1.12 maps + showcase
# =====================================================================
def build_1_12_cache(refresh=False):
    npz = SRC / "showcase_1_12_maps.npz"
    meta_p = SRC / "showcase_values_1_12.json"
    if npz.exists() and meta_p.exists() and not refresh:
        return dict(np.load(npz)), json.loads(meta_p.read_text(encoding="utf-8"))
    data_dir = Path(os.environ.get("AFM_1_12_DATA_DIR", r"G:\michack-afm\datasets\1.12"))
    if not (data_dir / "Bob_A_19.nhf").exists():
        raise FileNotFoundError("For --refresh-1-12, set AFM_1_12_DATA_DIR to the folder with Bob_A_19.nhf")
    sys.path.insert(0, str(C112 / "src"))
    from afm_quality.figures import FigureData
    fd = FigureData(C112 / "results", data_dir=data_dir)
    _, _, T_clean, _ = fd.pair("Bob_A_19.nhf")
    arrs = {"clean": T_clean.astype(np.float32)}
    conds = {"clean": ("clean", 0.0)}
    for key, corr, lev in [("noise", "noise", 1.0), ("blur_mild", "blur", 0.75), ("blur_heavy", "blur", 6.0), ("shared_stripe", "shared_stripe", 0.4)]:
        _, Tc, _ = fd.corrupted_T("Bob_A_19.nhf", corr, lev)
        arrs[key] = Tc.astype(np.float32); conds[key] = (corr, lev)
    np.savez_compressed(npz, **arrs)
    meta = {"file": "Bob_A_19.nhf", "shape": [500, 500], "fov_um": 1.0, "conditions": {}}
    rclean = fd.clean("Bob_A_19.nhf")
    for key, (corr, lev) in conds.items():
        r = rclean if key == "clean" else fd.crow("Bob_A_19.nhf", corr, lev)
        meta["conditions"][key] = {"corruption": corr, "level": float(lev), "score": float(r["score"]),
                                   "detail": float(r["sub_detail"]), "noise": float(r["sub_noise"]),
                                   "line": float(r["sub_line"]), "consistency": float(r["sub_consistency"])}
    meta_p.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return arrs, meta


def make_showcase_1_12(tiff=True, refresh=False):
    arrs, meta = build_1_12_cache(refresh)
    real = rd(C112 / "results" / "real_scores.csv")
    cs = rd(C112 / "results" / "corruption_summary.csv")
    clean_img = arrs["clean"]
    lo, hi = [float(v) for v in np.percentile(clean_img, [1, 99])]
    ext = [0, meta["fov_um"], 0, meta["fov_um"]]
    qmed = float(real["score"].median()); qmin = float(real["score"].min()); qmax = float(real["score"].max())
    VALUES["1.12"] = {"file": meta["file"], "fov_um": meta["fov_um"], "cohort_n": int(len(real)),
                      "median_q": qmed, "min_q": qmin, "max_q": qmax,
                      "example_conditions": meta["conditions"],
                      "corruption_clean_median": float(cs.loc[(cs.corruption == "clean")].score_median.iloc[0]) if (cs.corruption == "clean").any() else None}
    clean_row = real[real["file"] == meta["file"]].iloc[0]
    VALUES["1.12"]["bob_a_19_real_row_score"] = float(clean_row["score"])

    fig = plt.figure(figsize=(14.8, 8.3))
    gs = GridSpec(2, 3, figure=fig, left=0.045, right=0.975, top=0.945, bottom=0.09, wspace=0.31, hspace=0.34)

    def img_panel(ax, key, title, label, scale=False):
        ax.imshow(arrs[key], origin="lower", extent=ext, cmap="gray", vmin=lo, vmax=hi, interpolation="nearest")
        ax.set_xlabel("x (µm)"); ax.set_ylabel("y (µm)")
        ax.set_title(title, loc="left", pad=8); panel(ax, label, x=-0.095)
        if scale:
            scale_bar(ax, 0.2, 0.06, 0.075, "200 nm", lw=2.6, fs=8.8)
        ax.tick_params(labelsize=8.3)

    c = meta["conditions"]
    img_panel(ax := fig.add_subplot(gs[0, 0]), "clean", f"Clean real scan · Q = {c['clean']['score']:.1f}", "(a)", scale=True)
    img_panel(fig.add_subplot(gs[0, 1]), "noise", f"Additive noise α = 1.0 · Q = {c['noise']['score']:.1f}", "(b)")
    img_panel(fig.add_subplot(gs[0, 2]), "blur_heavy", f"Heavy blur σ = 6 px · Q = {c['blur_heavy']['score']:.1f}", "(c)")

    ax = fig.add_subplot(gs[1, 0])
    ax.hist(real["score"], bins=np.arange(62, 82, 2), color=SKY, edgecolor="white", linewidth=1.2, alpha=0.9)
    rng = np.random.default_rng(7)
    ax.scatter(real["score"], np.full(len(real), -0.35) + rng.uniform(-0.12, 0.12, len(real)), s=14, color=BLUE, alpha=0.75, zorder=3, clip_on=False)
    ax.axvline(qmed, color=VERM, lw=1.8, linestyle="--")
    ax.text(qmed + 0.5, ax.get_ylim()[1] * 0.92, f"median {qmed:.2f}", color=VERM, fontsize=9.3, fontweight="bold")
    ax.set_xlim(62, 82); ax.set_ylim(0, max(6, ax.get_ylim()[1]))
    ax.set_xlabel("Quality score Q (0–100)"); ax.set_ylabel("Number of scans")
    ax.set_title(f"Cohort of {len(real)} real AFM scans", loc="left", pad=8); panel(ax, "(d)", x=-0.11)
    ax.text(0.03, 0.95, f"range {qmin:.2f}–{qmax:.2f}", transform=ax.transAxes, ha="left", va="top", fontsize=8.8, color="#374151")

    ax = fig.add_subplot(gs[1, 1])
    fams = [("noise", BLUE, "o", "Noise"), ("row_offsets", GREEN, "s", "Row offsets"), ("row_gain", SKY, "^", "Row gain"),
            ("spikes_density", PURPLE, "D", "Spikes (density)"), ("blur", ORANGE, "v", "Blur"), ("shared_stripe", VERM, "P", "Shared stripe")]
    for fam, color, marker, label in fams:
        sub = cs[cs["corruption"] == fam].sort_values("level")
        if len(sub):
            ax.plot(sub["level"], sub["score_median"], color=color, marker=marker, ms=4.5, lw=1.6, label=label)
    ax.set_xscale("log")
    ax.set_xlabel("Corruption level (family-specific units; log scale)")
    ax.set_ylabel("Median quality score Q")
    ax.set_title("Controlled corruption response (n = 40)", loc="left", pad=8); panel(ax, "(e)")
    ax.legend(loc="lower left", ncol=2, fontsize=7.6, handlelength=1.3, columnspacing=0.8, labelspacing=0.25)
    ax.set_ylim(12, 84)

    img_panel(fig.add_subplot(gs[1, 2]), "blur_mild", f"Mild blur σ = 0.75 px · Q = {c['blur_mild']['score']:.1f}", "(f)")
    ax = plt.gca()
    ax.text(0.03, 0.965, f"Failure case: above clean ({c['clean']['score']:.1f})", transform=ax.transAxes, ha="left", va="top",
            fontsize=8.2, color=INK, fontweight="bold", bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#9CA3AF", lw=0.6, alpha=0.95))

    fig.text(0.5, 0.012, "Challenge 1.12 ASSESS · real Nanosurf silicon NHF scan Bob_A_19 (500 × 500 px, 1 × 1 µm) with controlled synthetic corruptions · cohort-relative score, no verified quality labels",
             ha="center", va="bottom", fontsize=8.6, color="#4B5563")
    save(fig, "showcase_1_12_image_quality", tiff=tiff)


# =====================================================================
# Challenge 1.14 showcase
# =====================================================================
def make_showcase_1_14(tiff=True):
    f2 = rd(C114 / "figures" / "source_data" / "Fig02_force_curves.csv")
    f3 = rd(C114 / "figures" / "source_data" / "Fig03_error_vs_fraction.csv")
    f4 = rd(C114 / "figures" / "source_data" / "Fig04_measurement_vs_fraction.csv")
    f6 = rd(C114 / "figures" / "source_data" / "Fig06_failure_cases.csv")
    sm = rd(C114 / "results" / "summary_method.csv")

    # Values
    def val(df, method, sampling, frac, col):
        r = df[(df["method"] == method) & (df["sampling"] == sampling) & (np.isclose(df["fraction_target"], frac))].iloc[0]
        return float(r[col])
    curve_c = f2[(f2["panel"] == "c") & (np.isclose(f2["fraction_target"], 0.05))]
    pca_c = curve_c[curve_c["method"] == "pca"].sort_values("sample_index")
    orig_c = curve_c[curve_c["method"] == "original"].sort_values("sample_index")
    retained_idx = set(pca_c.loc[pca_c["is_retained_sample"] == 1, "sample_index"].astype(int))
    orig_ret = orig_c[orig_c["sample_index"].astype(int).isin(retained_idx)]

    fail = f6[f6["panel"] == "a"].sort_values(["flat_pixel_index", "sample_index"])
    # Fig06 panel a stores one representative worst-RMSE curve with original and reconstructed columns
    orig_f = fail.assign(force=pd.to_numeric(fail["original_nN"], errors="coerce"))
    pred_f = fail.assign(force=pd.to_numeric(fail["reconstructed_nN"], errors="coerce"))
    fail_x = np.arange(len(fail)) if fail["sample_index"].duplicated().any() else fail["sample_index"].to_numpy()
    orig_f = orig_f.assign(px=fail_x); pred_f = pred_f.assign(px=fail_x)
    fail_ret = orig_f[pred_f["is_retained_sample"].values == 1]

    VALUES["1.14"] = {
        "n_test_curves_per_condition": int(sm["n_test_curves"].iloc[0]),
        "at_5pct": {f"{s}_{m}": {"rmse_mean": val(sm, m, s, 0.05, "rmse_mean"), "nrmse_pct": val(sm, m, s, 0.05, "nrmse_pct_mean"),
                                 "peak_mae": val(sm, m, s, 0.05, "peak_mae_mean"), "adh_mae": val(sm, m, s, 0.05, "adh_mae_mean")}
                    for s, m in [("uniform", "pca"), ("importance", "pca"), ("uniform", "pchip"), ("uniform", "cubic"), ("importance", "cubic")]},
        "at_10pct": {f"{s}_{m}": {"rmse_mean": val(sm, m, s, 0.10, "rmse_mean"), "peak_mae": val(sm, m, s, 0.10, "peak_mae_mean"),
                                  "adh_mae": val(sm, m, s, 0.10, "adh_mae_mean")}
                     for s, m in [("uniform", "pca"), ("importance", "pca"), ("uniform", "pchip"), ("uniform", "cubic"), ("importance", "cubic")]},
        "at_25pct": {f"{s}_{m}": {"rmse_mean": val(sm, m, s, 0.25, "rmse_mean"), "peak_mae": val(sm, m, s, 0.25, "peak_mae_mean"),
                                  "adh_mae": val(sm, m, s, 0.25, "adh_mae_mean")}
                     for s, m in [("uniform", "pca"), ("importance", "pca"), ("uniform", "pchip"), ("uniform", "cubic"), ("importance", "cubic")]},
        "worst_rmse_case": {"panel": "a", "metric_value_nN": float(fail["metric_value"].iloc[0]),
                            "file_id": str(fail["file_id"].iloc[0]), "method": str(fail["method"].iloc[0]),
                            "sampling": str(fail["sampling"].iloc[0]), "fraction": float(fail["fraction_target"].iloc[0])},
        "payload_reduction_pct": {f"{int(round(f*100))}%": float((1 - val(sm, "pca", "uniform", f, "retained_fraction_actual")) * 100) for f in [0.05, 0.10, 0.25, 0.50]},
    }

    fig = plt.figure(figsize=(14.8, 8.3))
    gs = GridSpec(2, 3, figure=fig, left=0.06, right=0.975, top=0.945, bottom=0.09, wspace=0.33, hspace=0.38)

    ax = fig.add_subplot(gs[0, 0])
    for meth, color, ls, lw, label in [("original", BLACK, "-", 1.9, "Original"), ("pca", BLUE, "-", 1.7, "Ridge-PCA"), ("cubic", GREEN, ":", 1.6, "Cubic spline"), ("pchip", ORANGE, "--", 1.5, "PCHIP")]:
        sub = curve_c[curve_c["method"] == meth].sort_values("sample_index")
        ax.plot(sub["sample_index"], sub["force_nN"], color=color, ls=ls, lw=lw, label=label)
    ax.plot(orig_ret["sample_index"], orig_ret["force_nN"], "o", color=BLACK, ms=3.0, zorder=5, label="Retained (5%)")
    ax.axhline(0, color="#9CA3AF", lw=0.6, zorder=0)
    ax.set_xlabel("Sample index within wave period"); ax.set_ylabel("Force (nN)")
    ax.set_title("Held-out curve at 5% retained samples", loc="left", pad=8); panel(ax, "(a)")
    ax.legend(loc="upper left", fontsize=7.7, ncol=2, handlelength=1.4, columnspacing=0.8, labelspacing=0.25)
    ax.text(0.975, 0.04, f"RMSE 0.369 nN (PCA)\nvs 0.912 nN (PCHIP)", transform=ax.transAxes, ha="right", va="bottom", fontsize=8.4, color=INK,
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#9CA3AF", lw=0.6, alpha=0.95))

    def line_plot(ax, df, ycol, title, label, ylabel, methods, note=None):
        for meth, samp, color, ls, marker, mlabel in methods:
            sub = df[(df["method"] == meth) & (df["sampling"] == samp)].sort_values("fraction_target")
            if len(sub):
                ax.plot(sub["fraction_target"] * 100, sub[ycol], color=color, ls=ls, marker=marker, ms=4.5, lw=1.6, label=mlabel)
        ax.set_xscale("log"); ax.set_xticks([5, 10, 25, 50]); ax.set_xticklabels(["5%", "10%", "25%", "50%"])
        ax.xaxis.set_minor_locator(NullLocator())
        ax.set_xlabel("Samples retained per curve"); ax.set_ylabel(ylabel)
        ax.set_title(title, loc="left", pad=8); panel(ax, label)
        if note:
            ax.text(0.97, 0.96, note, transform=ax.transAxes, ha="right", va="top", fontsize=8.2, color="#374151",
                    bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#D1D5DB", lw=0.6, alpha=0.95))

    ax = fig.add_subplot(gs[0, 1])
    methods_rmse = [("pca", "uniform", BLUE, "-", "o", "PCA uniform"), ("pca", "importance", BLUE, "--", "o", "PCA importance"),
                    ("cubic", "uniform", GREEN, "-", "s", "Cubic uniform"), ("cubic", "importance", GREEN, "--", "s", "Cubic importance"),
                    ("pchip", "uniform", ORANGE, "-", "^", "PCHIP uniform"), ("linear", "uniform", GREY, ":", "v", "Linear uniform")]
    line_plot(ax, f3, "rmse_mean", "Curve reconstruction error", "(b)", "RMSE (nN, log scale)", methods_rmse)
    ax.set_yscale("log"); ax.legend(loc="lower left", fontsize=7.2, ncol=2, handlelength=1.5, columnspacing=0.7, labelspacing=0.25)

    methods_meas = [("pca", "uniform", BLUE, "-", "o", "PCA uniform"), ("pca", "importance", BLUE, "--", "o", "PCA importance"),
                    ("cubic", "uniform", GREEN, "-", "s", "Cubic uniform"), ("pchip", "uniform", ORANGE, "-", "^", "PCHIP uniform")]
    ax = fig.add_subplot(gs[0, 2])
    line_plot(ax, f4, "peak_mae_mean", "Peak repulsive force accuracy", "(c)", "Peak-force MAE (nN)", methods_meas)
    ax.legend(loc="upper right", fontsize=7.6, handlelength=1.5)
    ax.text(0.05, 0.06, "at 10%: cubic 0.093 nN\nvs PCA 0.111 nN", transform=ax.transAxes, ha="left", va="bottom", fontsize=8.3, color=INK)

    ax = fig.add_subplot(gs[1, 0])
    line_plot(ax, f4, "adh_mae_mean", "Adhesion magnitude accuracy", "(d)", "Adhesion MAE (nN)", methods_meas)
    ax.legend(loc="upper right", fontsize=7.6, handlelength=1.5)

    ax = fig.add_subplot(gs[1, 1])
    ax.plot(orig_f["px"], orig_f["force"], color=BLACK, lw=1.8, label="Original")
    ax.plot(pred_f["px"], pred_f["force"], color=BLUE, lw=1.6, label="PCA reconstruction")
    if len(fail_ret):
        ax.plot(fail_ret["px"], fail_ret["force"], "o", color=BLACK, ms=3.0, label="Retained (5%)")
    ax.axhline(0, color="#9CA3AF", lw=0.6, zorder=0)
    ax.set_xlabel("Sample index"); ax.set_ylabel("Force (nN)")
    ax.set_title("Worst-RMSE held-out curve (5%)", loc="left", pad=8); panel(ax, "(e)")
    ax.legend(loc="lower right", fontsize=7.8)
    ax.text(0.03, 0.96, f"RMSE {float(fail['metric_value'].iloc[0]):.2f} nN\n{str(fail['method'].iloc[0]).upper()} · {str(fail['sampling'].iloc[0])} · file {str(fail['file_id'].iloc[0])}",
            transform=ax.transAxes, ha="left", va="top", fontsize=8.2, color=INK,
            bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#9CA3AF", lw=0.6, alpha=0.95))

    ax = fig.add_subplot(gs[1, 2])
    fr = [0.05, 0.10, 0.25, 0.50]
    red = [(1 - val(sm, "pca", "uniform", f, "retained_fraction_actual")) * 100 for f in fr]
    kmean = [val(sm, "pca", "uniform", f, "k_retained") for f in fr]
    bars = ax.bar([f"{int(f*100)}%" for f in fr], red, color=SKY, edgecolor=BLUE, linewidth=0.9, width=0.62)
    for b, v, k in zip(bars, red, kmean):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.6, f"{v:.1f}%", ha="center", va="bottom", fontsize=9.2, fontweight="bold", color=INK)
    ax.set_ylim(0, 126); ax.set_xlabel("Target fraction of samples retained"); ax.set_ylabel("Raw int16 payload reduction (%)")
    ax.set_title("Offline data reduction potential", loc="left", pad=8); panel(ax, "(f)")
    ax.text(0.03, 0.97, "Sample-count estimate only\nNo instrument speed-up test", transform=ax.transAxes, ha="left", va="top", fontsize=8.0, color="#374151")

    fig.text(0.5, 0.012, "Challenge 1.14 RECONSTRUCT · all 9 official WaveMode NMA files · grouped row-band hold-out · 73,728 held-out curves per condition · offline evaluation, not an instrument speed-up claim",
             ha="center", va="bottom", fontsize=8.6, color="#4B5563")
    save(fig, "showcase_1_14_force_recovery", tiff=tiff)


# =====================================================================
# Integrated overview
# =====================================================================
def make_overview(tiff=True):
    maps = rd(C210 / "results" / "figure_data" / "fig05_nominal_maps.csv")
    meta = json.loads((C210 / "results" / "figure_data" / "fig05_nominal_scan_meta.json").read_text())
    xs = np.sort(maps["x_um"].unique()); ys = np.sort(maps["y_um"].unique())
    ref = maps.pivot(index="y_um", columns="x_um", values="reference_nm").to_numpy()
    dist = maps.pivot(index="y_um", columns="x_um", values="distorted_nm").to_numpy()
    ext = [xs[0], xs[-1], ys[0], ys[-1]]
    th = rd(C210 / "results" / "figure_data" / "fig02_thermal_timeseries.csv")
    ph = rd(C210 / "results" / "figure_data" / "fig08_plateau_hold_timeseries.csv")
    hold_delta = float(ph["dz_nm"].iloc[-1] - ph["dz_nm"].iloc[0])
    arrs, m12 = build_1_12_cache(False)
    f2 = rd(C114 / "figures" / "source_data" / "Fig02_force_curves.csv")
    curve_c = f2[(f2["panel"] == "c") & (np.isclose(f2["fraction_target"], 0.05))]

    fig = plt.figure(figsize=(16.0, 7.3))
    gs = GridSpec(1, 3, figure=fig, left=0.035, right=0.975, top=0.80, bottom=0.15, wspace=0.22)
    TITLE_Y, SUB_Y = 0.905, 0.877

    # (a) 2.10
    ax = fig.add_subplot(gs[0, 0])
    ax.imshow(dist, origin="lower", extent=ext, cmap="afmhot", interpolation="nearest")
    X, Y = np.meshgrid(xs, ys)
    levels = np.unique(np.round(np.quantile(ref, [0.35, 0.55, 0.72, 0.86]), 3))
    ax.contour(X, Y, ref, levels=levels, colors=[SKY], linewidths=1.0, alpha=0.95)
    ax.set_xlabel("x (µm)"); ax.set_ylabel("y (µm)")
    scale_bar(ax, 1.0, 0.25, 0.3, "1 µm", lw=2.8, fs=8.8)
    fig.text(0.035, TITLE_Y, "Challenge 2.10 · Thermal drift twin", ha="left", va="bottom", fontsize=12.5, fontweight="bold", color=INK)
    fig.text(0.035, SUB_Y, "Distorted simulated scan with reference contours (cyan)", ha="left", va="bottom", fontsize=9.2, color="#374151")
    ax.text(0.03, 0.97, f"SYNTHETIC surface · 256 × 256 px\nHolder warms +{ph['T_holder_C'].iloc[-1]-ph['T_holder_C'].iloc[0]:.2f} °C on the flat hold\nVertical drift +{hold_delta:.2f} nm during 300 s hold",
            transform=ax.transAxes, ha="left", va="top", fontsize=8.5, color=INK,
            bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#9CA3AF", lw=0.6, alpha=0.94))
    panel(ax, "(a)", x=-0.1, y=1.035)

    # (b) 1.12 split composite (left clean, right additive noise) to keep one title/axis
    ax = fig.add_subplot(gs[0, 1])
    clean_img = arrs["clean"]; lo, hi = np.percentile(clean_img, [1, 99]); ext12 = [0, 2, 0, 1]
    c = m12["conditions"]
    ax.imshow(np.hstack([clean_img, arrs["noise"]]), origin="lower", extent=ext12, cmap="gray", vmin=lo, vmax=hi, interpolation="nearest")
    ax.axvline(1.0, color="white", lw=2.2)
    ax.set_xticks([0.25, 0.75, 1.25, 1.75]); ax.set_xticklabels(["0", "0.5", "0", "0.5"])
    ax.set_yticks([0, 0.5, 1.0]); ax.set_xlabel("Two 1 × 1 µm scans: clean (left) | additive noise α = 1 (right)"); ax.set_ylabel("y (µm)")
    ax.text(0.05, 0.965, f"Clean · Q = {c['clean']['score']:.1f}", transform=ax.transAxes, ha="left", va="top", fontsize=9.3, color="white", fontweight="bold",
            path_effects=[pe.withStroke(linewidth=2.4, foreground="black")])
    ax.text(0.55, 0.965, f"Noise · Q = {c['noise']['score']:.1f}", transform=ax.transAxes, ha="left", va="top", fontsize=9.3, color="white", fontweight="bold",
            path_effects=[pe.withStroke(linewidth=2.4, foreground="black")])
    scale_bar(ax, 0.2, 0.07, 0.09, "200 nm", lw=2.5, fs=8.2)
    bpos = ax.get_position()
    fig.text(bpos.x0, TITLE_Y, "Challenge 1.12 · Image quality assessment", ha="left", va="bottom", fontsize=12.5, fontweight="bold", color=INK)
    fig.text(bpos.x0, SUB_Y, "Real AFM scan; one of 1,480 controlled corruptions", ha="left", va="bottom", fontsize=9.2, color="#374151")
    fig.text(bpos.x0, 0.075, "40 real scans · cohort median Q = 75.53 · all 6 corruption families reduce Q at maximum severity",
             ha="left", va="top", fontsize=8.4, color="#374151")
    panel(ax, "(b)", x=-0.1, y=1.035)

    # (c) 1.14
    ax = fig.add_subplot(gs[0, 2])
    for meth, color, ls, lw, label in [("original", BLACK, "-", 1.8, "Original"), ("pca", BLUE, "-", 1.7, "Ridge-PCA (5%)"), ("pchip", ORANGE, "--", 1.5, "PCHIP (5%)")]:
        s = curve_c[curve_c["method"] == meth].sort_values("sample_index")
        ax.plot(s["sample_index"], s["force_nN"], color=color, ls=ls, lw=lw, label=label)
    pca_s = curve_c[curve_c["method"] == "pca"].sort_values("sample_index")
    orig_s = curve_c[curve_c["method"] == "original"].sort_values("sample_index")
    ridx = set(pca_s.loc[pca_s["is_retained_sample"] == 1, "sample_index"].astype(int))
    dots = orig_s[orig_s["sample_index"].astype(int).isin(ridx)]
    ax.plot(dots["sample_index"], dots["force_nN"], "o", color=BLACK, ms=2.8)
    ax.axhline(0, color="#9CA3AF", lw=0.6, zorder=0)
    ax.set_xlabel("Sample index within wave period"); ax.set_ylabel("Force (nN)")
    cpos = ax.get_position()
    fig.text(cpos.x0, TITLE_Y, "Challenge 1.14 · Force-curve reconstruction", ha="left", va="bottom", fontsize=12.5, fontweight="bold", color=INK)
    fig.text(cpos.x0, SUB_Y, "Held-out force curve reconstructed from 5% of samples", ha="left", va="bottom", fontsize=9.2, color="#374151")
    ax.legend(loc="upper right", fontsize=8.4, handlelength=1.4)
    fig.text(cpos.x0, 0.075, "9 official files · 73,728 held-out curves per condition · RMSE 0.369 nN (PCA) vs 0.912 nN (PCHIP)",
             ha="left", va="top", fontsize=8.4, color="#374151")
    panel(ax, "(c)", x=-0.1, y=1.035)

    fig.text(0.5, 0.015, "AFM TRIAD · three independent scientific modules, one offline workbench · all panels use verified project outputs; 2.10 is synthetic, 1.12 uses real NHF data, 1.14 is an offline subsampling evaluation",
             ha="center", va="bottom", fontsize=8.5, color="#4B5563")
    save(fig, "overview_triad", tiff=tiff)


# =====================================================================
# Simplified methodology diagrams
# =====================================================================
def _stage(ax, x, y, w, h, num, title, accent):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.0,rounding_size=1.5",
                                facecolor="white", edgecolor="#9CA3AF", linewidth=1.1, zorder=2))
    ax.plot([x + 1.8, x + w - 1.8], [y + h - 0.9, y + h - 0.9], color=accent, lw=3.0, solid_capstyle="round", zorder=4)
    ax.text(x + 2.4, y + h - 3.4, f"{num:02d}", fontsize=10.5, fontweight="bold", color=accent, ha="left", va="top", zorder=5)
    ax.text(x + 7.2, y + h - 3.4, title, fontsize=12.2, fontweight="bold", color=INK, ha="left", va="top", zorder=5)


def _arrow(ax, x0, y0, x1, y1):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=17, linewidth=1.8, color="#374151", zorder=3))


def make_methodology_2_10():
    maps = rd(C210 / "results" / "figure_data" / "fig05_nominal_maps.csv")
    dist = maps.pivot(index="y_um", columns="x_um", values="distorted_nm").to_numpy()
    th = rd(C210 / "results" / "figure_data" / "fig02_thermal_timeseries.csv")
    ts = rd(C210 / "results" / "figure_data" / "fig04_xyz_displacement.csv")
    fig = plt.figure(figsize=(16.0, 5.2))
    ax = fig.add_axes([0.015, 0.04, 0.97, 0.92]); ax.set_xlim(0, 100); ax.set_ylim(0, 42); ax.axis("off")
    xs = [1.2, 21.0, 40.8, 60.6, 80.4]; w, h, y0 = 17.9, 34.5, 5.2
    titles = ["INPUT", "THERMAL MODEL", "PROCESSING", "OUTPUT", "VALIDATION"]
    for i, (x, t) in enumerate(zip(xs, titles)):
        _stage(ax, x, y0, w, h, i + 1, t, BLUE)
        if i < 4:
            _arrow(ax, x + w + 0.45, y0 + h / 2, xs[i + 1] - 0.45, y0 + h / 2)
    # Stage 1 icon: temperature programme schematic from actual data
    x = xs[0]
    ix0, ix1, iy0, iy1 = x + 2.2, x + w - 2.2, y0 + 13.0, y0 + 25.0
    t = th["time_s"].to_numpy(); T = th["T_programme_C"].to_numpy()
    ax.plot(ix0 + (ix1 - ix0) * t / t.max(), iy0 + (iy1 - iy0) * (T - T.min()) / (T.max() - T.min()), color=BLUE, lw=2.4)
    ax.text((ix0 + ix1) / 2, y0 + 9.6, "Stage programme 25 → 37 °C", ha="center", fontsize=9.4, color=INK, fontweight="bold")
    ax.text((ix0 + ix1) / 2, y0 + 6.8, "3 °C/min · 300 s hold · cool", ha="center", fontsize=8.9, color="#374151")
    # Stage 2 icon: 4-node network
    x = xs[1]; cx, cy = x + w / 2, y0 + 19.5
    nodes = [(cx - 4.6, cy + 3.0, "S"), (cx - 1.4, cy - 2.6, "H"), (cx + 2.0, cy + 2.6, "Sc"), (cx + 5.0, cy - 2.2, "A")]
    for k in range(len(nodes) - 1):
        ax.plot([nodes[k][0], nodes[k + 1][0]], [nodes[k][1], nodes[k + 1][1]], color="#6B7280", lw=1.3, zorder=4)
    for nx, ny, lab in nodes:
        ax.add_patch(Circle((nx, ny), 1.25, facecolor="#EFF6FF", edgecolor=BLUE, lw=1.2, zorder=5))
        ax.text(nx, ny, lab, ha="center", va="center", fontsize=7.2, color=BLUE, fontweight="bold", zorder=6)
    ax.text(cx, y0 + 9.8, "Four-node coupled RC network", ha="center", fontsize=9.4, color=INK, fontweight="bold")
    ax.text(cx, y0 + 6.9, "d(t) = u_surface − u_tip  →  x, y, z", ha="center", fontsize=8.7, color="#374151")
    # Stage 3 icon: raster grid with scan path
    x = xs[2]; gx0, gy0, gw, gh = x + 3.2, y0 + 12.6, 11.6, 12.0
    for k in range(5):
        ax.plot([gx0, gx0 + gw], [gy0 + gh * k / 4, gy0 + gh * k / 4], color="#D1D5DB", lw=0.8)
        ax.plot([gx0 + gw * k / 4, gx0 + gw * k / 4], [gy0, gy0 + gh], color="#D1D5DB", lw=0.8)
    path_y = [gy0 + gh * k / 4 for k in range(5)]
    ax.plot([gx0, gx0 + gw], [path_y[0], path_y[0]], color=BLUE, lw=1.5)
    for k in range(4):
        ax.annotate("", xy=(gx0 + gw if k % 2 == 0 else gx0, path_y[k + 1]), xytext=(gx0 + gw if k % 2 == 0 else gx0, path_y[k]),
                    arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.2, mutation_scale=10))
        ax.plot([gx0, gx0 + gw], [path_y[k + 1], path_y[k + 1]], color=BLUE, lw=1.5)
    ax.text(x + w / 2, y0 + 9.6, "256 × 256 timed raster", ha="center", fontsize=9.4, color=INK, fontweight="bold")
    ax.text(x + w / 2, y0 + 6.8, "z(x,y) = z_ref(x−dx, y−dy) + dz", ha="center", fontsize=8.5, color="#374151")
    # Stage 4 actual map thumbnail
    x = xs[3]; ax.imshow(dist, extent=[x + 2.6, x + 8.6, y0 + 11.3, y0 + 23.6], origin="lower", cmap="afmhot", aspect="auto", interpolation="bilinear", zorder=3)
    ax.text(x + w - 1.8, y0 + 20.0, "Distorted", ha="right", va="center", fontsize=9.1, color=INK, fontweight="bold")
    ax.text(x + w - 1.8, y0 + 16.4, "AFM map\n+ drift", ha="right", va="center", fontsize=8.4, color="#374151")
    ax.text(x + w / 2, y0 + 8.3, "Distorted image & motion", ha="center", fontsize=9.4, color=INK, fontweight="bold")
    # Stage 5 validation checks
    x = xs[4]; cx = x + w / 2
    ax.text(cx, y0 + 20.6, "27 automated tests", ha="center", fontsize=10.0, color=GREEN, fontweight="bold")
    ax.text(cx, y0 + 16.4, "DOP853 vs matrix exponential\nmax |ΔT| = $1.84 \\times 10^{-9}$ °C", ha="center", va="center", fontsize=8.6, color="#374151")
    ax.text(cx, y0 + 10.6, "Separate held-out programme\nnever used for tuning", ha="center", va="center", fontsize=8.6, color="#374151")
    fig.text(0.5, 0.015, "Challenge 2.10 SIMULATE · methodology overview · technical parameters and equations are in challenge-2.10/docs and configs",
             ha="center", va="bottom", fontsize=8.4, color="#4B5563")
    save(fig, "methodology_2_10", tiff=False)


def make_methodology_1_12():
    arrs, meta = build_1_12_cache(False)
    clean = arrs["clean"]; lo, hi = np.percentile(clean, [1, 99])
    real = rd(C112 / "results" / "real_scores.csv"); cs = rd(C112 / "results" / "corruption_summary.csv")
    fig = plt.figure(figsize=(16.0, 5.2))
    ax = fig.add_axes([0.015, 0.04, 0.97, 0.92]); ax.set_xlim(0, 100); ax.set_ylim(0, 42); ax.axis("off")
    xs = [1.2, 21.0, 40.8, 60.6, 80.4]; w, h, y0 = 17.9, 34.5, 5.2
    titles = ["INPUT", "SCIENTIFIC MODEL", "PROCESSING", "OUTPUT", "VALIDATION"]
    for i, (x, t) in enumerate(zip(xs, titles)):
        _stage(ax, x, y0, w, h, i + 1, t, GREEN)
        if i < 4:
            _arrow(ax, x + w + 0.45, y0 + h / 2, xs[i + 1] - 0.45, y0 + h / 2)
    # Stage 1: stack of 3 small scan tiles schematic (actual clean map thumbnails)
    x = xs[0]
    for k, dx in enumerate([0.0, 1.3, 2.6]):
        ax.imshow(clean, extent=[x + 3.0 + dx, x + 9.0 + dx, y0 + 11.7 + dx * 0.8, y0 + 24.0 + dx * 0.8], origin="lower", cmap="gray", vmin=lo, vmax=hi, aspect="auto",
                  interpolation="bilinear", zorder=3 + k)
    ax.text(x + w / 2, y0 + 8.8, "Real NHF scans + controlled", ha="center", fontsize=9.0, color=INK, fontweight="bold")
    ax.text(x + w / 2, y0 + 6.5, "noise, offsets, gain, spikes, blur, stripes", ha="center", fontsize=8.1, color="#374151")
    # Stage 2: four component boxes
    x = xs[1]; labels = [("Detail", "D"), ("Noise", "N"), ("Line / artifact", "L"), ("Consistency", "C")]
    for k, (nm, sym) in enumerate(labels):
        bx = x + 1.8 + (k % 2) * 7.4; by = y0 + 19.6 - (k // 2) * 5.5
        ax.add_patch(FancyBboxPatch((bx, by), 6.6, 4.4, boxstyle="round,pad=0.0,rounding_size=0.7", facecolor="#ECFDF5", edgecolor=GREEN, lw=1.0, zorder=4))
        ax.text(bx + 0.7, by + 2.2, sym, fontsize=11.5, color=GREEN, fontweight="bold", va="center", ha="left", zorder=5)
        ax.text(bx + 2.0, by + 2.2, nm if nm != "Line / artifact" else "Line", fontsize=8.0, color=INK, va="center", ha="left", zorder=5)
    ax.text(x + w / 2, y0 + 8.8, "Four complementary components", ha="center", fontsize=9.4, color=INK, fontweight="bold")
    ax.text(x + w / 2, y0 + 6.7, "interpretable features, no learned classifier", ha="center", fontsize=8.4, color="#374151")
    # Stage 3: formula box
    x = xs[2]
    ax.text(x + w / 2, y0 + 18.5, "Q = 100 · (D/100)⁰·⁴⁰\n× (N/100)⁰·²⁰\n× (L/100)⁰·¹⁵ × (C/100)⁰·⁶⁵", ha="center", va="center", fontsize=10.4, color=INK, fontweight="bold", linespacing=1.45)
    ax.text(x + w / 2, y0 + 8.9, "Cohort-median calibration only", ha="center", fontsize=9.4, color=INK, fontweight="bold")
    ax.text(x + w / 2, y0 + 6.7, "no ground-truth quality labels", ha="center", fontsize=8.5, color="#374151")
    # Stage 4: actual map thumbnail + score
    x = xs[3]; ax.imshow(clean, extent=[x + 2.4, x + 8.4, y0 + 11.5, y0 + 23.8], origin="lower", cmap="gray", vmin=lo, vmax=hi, aspect="auto", interpolation="bilinear", zorder=3)
    ax.text(x + 9.3, y0 + 20.6, "Q = 77.5", ha="left", va="center", fontsize=11.0, color=GREEN, fontweight="bold")
    ax.text(x + 9.3, y0 + 17.0, "clean real scan\nBob_A_19.nhf", ha="left", va="center", fontsize=8.2, color="#374151")
    ax.text(x + w / 2, y0 + 8.6, "Score Q (0–100) + sub-scores", ha="center", fontsize=9.2, color=INK, fontweight="bold")
    # Stage 5
    x = xs[4]; cx = x + w / 2
    qmed = float(real["score"].median())
    ax.text(cx, y0 + 20.7, "48 automated tests", ha="center", fontsize=10.0, color=GREEN, fontweight="bold")
    ax.text(cx, y0 + 16.4, f"40 real scans · cohort median Q = {qmed:.2f}\n1,480 controlled corruptions (6 families)", ha="center", va="center", fontsize=8.4, color="#374151")
    ax.text(cx, y0 + 10.5, "All 6 families reduce Q at max severity\nMild blur & shared-stripe failures disclosed", ha="center", va="center", fontsize=8.4, color="#374151")
    fig.text(0.5, 0.015, "Challenge 1.12 ASSESS · methodology overview · cohort-relative score; not a verified tip-degradation detector; details in challenge-1.12/docs",
             ha="center", va="bottom", fontsize=8.4, color="#4B5563")
    save(fig, "methodology_1_12", tiff=False)


def make_methodology_1_14():
    f2 = rd(C114 / "figures" / "source_data" / "Fig02_force_curves.csv")
    curve = f2[(f2["panel"] == "c") & (np.isclose(f2["fraction_target"], 0.05))]
    orig = curve[curve["method"] == "original"].sort_values("sample_index")
    pca = curve[curve["method"] == "pca"].sort_values("sample_index")
    sm = rd(C114 / "results" / "summary_method.csv")
    fig = plt.figure(figsize=(16.0, 5.2))
    ax = fig.add_axes([0.015, 0.04, 0.97, 0.92]); ax.set_xlim(0, 100); ax.set_ylim(0, 42); ax.axis("off")
    xs = [1.2, 21.0, 40.8, 60.6, 80.4]; w, h, y0 = 17.9, 34.5, 5.2
    titles = ["INPUT", "SAMPLING & MODEL", "PROCESSING", "OUTPUT", "VALIDATION"]
    for i, (x, t) in enumerate(zip(xs, titles)):
        _stage(ax, x, y0, w, h, i + 1, t, VERM)
        if i < 4:
            _arrow(ax, x + w + 0.45, y0 + h / 2, xs[i + 1] - 0.45, y0 + h / 2)
    # Stage 1: mini force curve
    x = xs[0]
    def mini_curve(x0, y0m, ww, hh, series, dots=None):
        sx = x0 + ww * series["sample_index"] / 165.0
        sy = y0m + hh * (series["force_nN"] - (-1.7)) / (3.4 - (-1.7))
        ax.plot(sx, sy, color=INK, lw=1.8)
        if dots is not None:
            dx = x0 + ww * dots["sample_index"] / 165.0
            dy = y0m + hh * (dots["force_nN"] - (-1.7)) / (3.4 - (-1.7))
            ax.plot(dx, dy, "o", color=VERM, ms=2.4)
    mini_curve(x + 3.4, y0 + 13.2, 10.4, 9.6, orig)
    ax.text(x + w / 2, y0 + 9.4, "Calibrated force curves", ha="center", fontsize=9.4, color=INK, fontweight="bold")
    ax.text(x + w / 2, y0 + 6.8, "WaveMode NMA · 166–612 samples", ha="center", fontsize=8.4, color="#374151")
    # Stage 2: retained sample dots on original curve
    x = xs[1]; pca_r = pca[pca["is_retained_sample"] == 1]
    ridx = set(pca_r["sample_index"].astype(int)); dots = orig[orig["sample_index"].astype(int).isin(ridx)]
    mini_curve(x + 3.4, y0 + 13.2, 10.4, 9.6, orig, dots=dots)
    ax.text(x + w / 2, y0 + 9.4, "Retain 5–50% of samples", ha="center", fontsize=9.4, color=INK, fontweight="bold")
    ax.text(x + w / 2, y0 + 6.8, "PCA basis or splines; mask from training only", ha="center", fontsize=8.2, color="#374151")
    # Stage 3: reconstructed curve overlay
    x = xs[2]
    mini_curve(x + 3.4, y0 + 13.2, 10.4, 9.6, orig)
    ax.plot(x + 3.4 + 10.4 * pca["sample_index"] / 165.0, y0 + 13.2 + 9.6 * (pca["force_nN"] - (-1.7)) / (3.4 - (-1.7)), color=BLUE, lw=1.6)
    ax.text(x + w / 2, y0 + 9.4, "Reconstruct full curve", ha="center", fontsize=9.4, color=INK, fontweight="bold")
    ax.text(x + w / 2, y0 + 6.8, "no test data used to choose samples", ha="center", fontsize=8.4, color="#374151")
    # Stage 4: metric mini bar chart from actual summary
    x = xs[3]; r05 = float(sm[(sm.method == "pca") & (sm.sampling == "uniform") & np.isclose(sm.fraction_target, 0.05)].rmse_mean.iloc[0])
    vals4 = [("PCA\nuniform", r05, BLUE), ("PCA\nimportance", 0.247, BLUE), ("PCHIP", 0.912, ORANGE), ("Cubic", 0.950, GREEN)]
    bw = 3.2
    for k, (lab, val, col) in enumerate(vals4):
        bx = x + 2.0 + k * 3.65; bh = 9.2 * val / 1.0
        ax.add_patch(Rectangle((bx, y0 + 12.8), bw, max(bh, 0.4), facecolor=col, alpha=0.85, edgecolor="none", zorder=4))
        ax.text(bx + bw / 2, y0 + 12.3, f"{val:.2f}", ha="center", va="bottom", fontsize=7.8, color=INK, fontweight="bold", zorder=6)
    ax.text(x + w / 2, y0 + 9.4, "Curve error, peak & adhesion", ha="center", fontsize=9.3, color=INK, fontweight="bold")
    ax.text(x + w / 2, y0 + 6.8, "RMSE at 5% retained samples (nN)", ha="center", fontsize=8.4, color="#374151")
    # Stage 5
    x = xs[4]; cx = x + w / 2
    ax.text(cx, y0 + 20.7, "45 automated tests", ha="center", fontsize=10.0, color=GREEN, fontweight="bold")
    ax.text(cx, y0 + 16.4, "9 files × 2 directions × 4 folds\n73,728 held-out curves per condition", ha="center", va="center", fontsize=8.5, color="#374151")
    ax.text(cx, y0 + 10.4, "Grouped row-band hold-out\nOffline study, no speed-up claim", ha="center", va="center", fontsize=8.5, color="#374151")
    fig.text(0.5, 0.015, "Challenge 1.14 RECONSTRUCT · methodology overview · evaluation details in challenge-1.14/docs · no algorithm or parameter was changed for presentation",
             ha="center", va="bottom", fontsize=8.4, color="#4B5563")
    save(fig, "methodology_1_14", tiff=False)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh-1-12", action="store_true", help="regenerate derived 1.12 maps from raw NHF (needs AFM_1_12_DATA_DIR)")
    ap.add_argument("--no-tiff", action="store_true", help="skip 600 dpi TIFF export (faster)")
    args = ap.parse_args(argv)
    tiff = not args.no_tiff
    make_showcase_2_10(tiff=tiff)
    make_showcase_1_12(tiff=tiff, refresh=args.refresh_1_12)
    make_showcase_1_14(tiff=tiff)
    make_overview(tiff=tiff)
    make_methodology_2_10()
    make_methodology_1_12()
    make_methodology_1_14()
    (SRC / "showcase_values.json").write_text(json.dumps(VALUES, indent=2), encoding="utf-8")
    print("values written; done")


if __name__ == "__main__":
    main()
