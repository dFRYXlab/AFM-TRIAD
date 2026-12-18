"""Reproducible renderer for the AFM TRIAD Challenge 2.10 narrated submission video.

Builds 1920x1080 slides from real repository figures, synthesises narration per segment
with local Windows SAPI TTS (synthetic voice, not the owner), muxes each segment with
ffmpeg, concatenates, and writes an SRT sidecar from the actual segment durations.
Run:  python render_video.py   (from any directory; requires Windows, ffmpeg on PATH)
"""
import json, subprocess, wave, textwrap
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
FIG = REPO / "challenges" / "challenge-2.10" / "figures"
SHOT = REPO.parent / "deliverables" / "TRIAD-TEST-SCREENSHOTS" / "01_SIMULATE_completed_numeric.png"
OUT = HERE / "AFM-TRIAD-Challenge-2.10.mp4"
RATE = 0
PAD = 0.4

# (slide title, image path or None, subtitle text lines for text-only slides, narration)
SEGMENTS = [
    ("Challenge 2.10 \u2014 When Heat Bends the Image", None,
     ["A digital twin of thermal drift in atomic force microscopy",
      "AFM TRIAD  \u00b7  dFRYX LAB  \u00b7  Microscopy Hackathon 3",
      "All data shown are synthetic (illustrative assumed parameters)"],
     "AFM TRIAD, by d FRYX lab. Challenge two point ten: When Heat Bends the Image. "
     "A digital twin of thermal drift in atomic force microscopy. All data in this work are synthetic."),
    ("Problem: drift continues while temperature holds", FIG / "fig02_temperature_programme_internal_states.png", None,
     "In A F M, heating the sample stage makes a stable surface appear to move and change height. "
     "Stage, holder, scanner and enclosure respond at different rates, so drift continues even during a constant temperature hold, "
     "and a raster scan records it as shift, shear and height error."),
    ("Method: 4-node thermal RC network \u2192 XYZ drift \u2192 timed raster", FIG / "fig01_methodology_diagram.png", None,
     "We built a four node thermal R C network, propagated exactly with matrix exponentials; "
     "a linear thermomechanical map to x, y and z displacement; four virtual holder sensors with A R one readout noise; "
     "and a timed, two hundred fifty six pixel raster scan over a synthetic reference surface. "
     "Parameters are illustrative assumptions, not calibrated."),
    ("Result: continued drift during the plateau", FIG / "fig08_plateau_continued_drift.png", None,
     "In the nominal run, heating at three degrees per minute to thirty seven degrees, vertical drift rises by fifty six point eight nanometres "
     "during the flat, three hundred second plateau. Twenty seconds into the hold, the stage is within one degree of the setpoint, "
     "yet z drift still grows at zero point four five five nanometres per second."),
    ("Result: reference vs distorted AFM height map", FIG / "fig05_reference_vs_distorted_maps.png", None,
     "The distorted scan shows both a lateral shift and a height bias, with an image R M S E of seventy four point seven nanometres, "
     "and a mean bias of plus seventy point nine nanometres."),
    ("Held-out programme and parameter sweeps", FIG / "fig06_parameter_sweeps.png", None,
     "A held out heating programme, never used for setup, gives a peak z drift of two hundred ten nanometres. "
     "Sweeps show that faster heating raises the drift accumulated during the hold, from thirty one point six to eighty five point three nanometres."),
    ("Validation and AFM TRIAD Workbench (SIMULATE)", SHOT, None,
     "Twenty seven automated tests pass, including zero excitation, long time equilibrium, and an independent O D E solver check "
     "agreeing within about two times ten to the minus nine degrees. The same simulation runs interactively in the AFM TRIAD Workbench."),
    ("Expected Output and limitations", FIG / "fig09_model_validation_and_limitations.png", None,
     "All core outputs of the brief are delivered in synthetic scope: internal thermal states, four sensor readings, x y z drift, "
     "a distorted scan, a held out run, and sweeps. A repeated heating and cooling cycle and the optional extensions were not done. "
     "The model is not calibrated to any real instrument, so experimental validation is still needed."),
    ("github.com/dFRYXlab/AFM-TRIAD", None,
     ["Code, figures, tests and documentation: challenges/challenge-2.10",
      "Narration: synthetic Windows SAPI text-to-speech voice",
      "Synthetic data only \u2014 no experimental calibration"],
     "Code, figures, tests and documentation are available at github dot com, slash d FRYX lab, slash A F M dash TRIAD. Thank you."),
]


def make_slide(i, title, img, lines, path):
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100, facecolor="white")
    fig.patches.append(plt.Rectangle((0, 0.935), 1, 0.065, transform=fig.transFigure, color="#0f5f5c"))
    fig.text(0.03, 0.967, title, fontsize=30, fontweight="bold", color="white", va="center", family="DejaVu Sans")
    fig.text(0.97, 0.967, "AFM TRIAD \u00b7 Challenge 2.10", fontsize=16, color="white", va="center", ha="right", family="DejaVu Sans")
    fig.text(0.03, 0.02, "dFRYX LAB \u00b7 synthetic data \u00b7 illustrative parameters", fontsize=14, color="#555", family="DejaVu Sans")
    fig.text(0.97, 0.02, f"{i+1}/{len(SEGMENTS)}", fontsize=14, color="#555", ha="right", family="DejaVu Sans")
    if img is not None:
        from PIL import Image
        pim = Image.open(img).convert("RGB"); pim.thumbnail((1800, 920), Image.LANCZOS)
        import numpy as np; im = np.asarray(pim)
        h, w = im.shape[:2]
        box_w, box_h = 0.94, 0.85
        ar_fig = 19.2 / 10.8
        ww = box_w; hh = ww * (h / w) * ar_fig
        if hh > box_h:
            hh = box_h; ww = hh * (w / h) / ar_fig
        ax = fig.add_axes([0.5 - ww / 2, 0.06 + (box_h - hh) / 2, ww, hh])
        ax.imshow(im, interpolation="antialiased"); ax.axis("off")
        if img == SHOT:
            fig.text(0.5, 0.055, "Actual AFM TRIAD Workbench screenshot (SIMULATE run, synthetic twin)", ha="center", fontsize=14, color="#333")
    else:
        y = 0.62
        for k, ln in enumerate(lines):
            fig.text(0.5, y, ln, ha="center", fontsize=40 if k == 0 else 28,
                     fontweight="bold" if k == 0 else "normal", color="#111" if k == 0 else "#333", family="DejaVu Sans")
            y -= 0.12
    fig.savefig(path, dpi=100, facecolor="white")
    plt.close(fig)


def tts(text, wav):
    txt = wav.with_suffix(".txt"); txt.write_text(text, encoding="utf-8")
    ps = ("Add-Type -AssemblyName System.Speech; $s=New-Object System.Speech.Synthesis.SpeechSynthesizer; "
          f"$s.Rate={RATE}; $s.SetOutputToWaveFile('{wav}'); $s.Speak([IO.File]::ReadAllText('{txt}')); $s.Dispose()")
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)


def wav_len(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


def srt_time(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    sl = HERE / "slides"; au = HERE / "audio"; sg = HERE / "segments"
    for d in (sl, au, sg): d.mkdir(exist_ok=True)
    (HERE / "narration.txt").write_text(
        "\n\n".join(f"[Segment {i+1}: {s[0]}]\n{s[3]}" for i, s in enumerate(SEGMENTS)) + "\n", encoding="utf-8")
    durs = []
    for i, (title, img, lines, narr) in enumerate(SEGMENTS):
        png = sl / f"slide_{i+1:02d}.png"; wav = au / f"seg_{i+1:02d}.wav"; mp4 = sg / f"seg_{i+1:02d}.mp4"
        make_slide(i, title, img, lines, png)
        tts(narr, wav)
        d = wav_len(wav) + PAD; durs.append(d)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-i", str(png), "-i", str(wav),
                        "-af", f"apad=pad_dur={PAD}", "-t", f"{d:.3f}", "-c:v", "libx264", "-tune", "stillimage",
                        "-pix_fmt", "yuv420p", "-r", "30", "-vf", "scale=1920:1080",
                        "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", str(mp4)], check=True)
    lst = sg / "list.txt"; lst.write_text("".join(f"file 'seg_{i+1:02d}.mp4'\n" for i in range(len(SEGMENTS))))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy",
                    "-movflags", "+faststart", str(OUT)], check=True)
    # SRT: split each segment into <=2-line cues of ~84 chars, time proportional to characters
    cues, t0, n = [], 0.0, 1
    for (title, img, lines, narr), d in zip(SEGMENTS, durs):
        speak = d - PAD
        chunks = textwrap.wrap(narr, 84)
        total = sum(len(c) for c in chunks); t = t0
        for c in chunks:
            dt = speak * len(c) / total
            cues.append(f"{n}\n{srt_time(t)} --> {srt_time(t+dt)}\n" + "\n".join(textwrap.wrap(c, 42)) + "\n")
            t += dt; n += 1
        t0 += d
    (HERE / "subtitles.srt").write_text("\n".join(cues), encoding="utf-8")
    (sl / "slide_01.png").replace(HERE / "thumbnail.png") if False else None
    import shutil; shutil.copy(sl / "slide_01.png", HERE / "thumbnail.png")
    json.dump({"segment_durations_s": durs, "total_s": sum(durs), "tts": "Windows SAPI System.Speech (synthetic voice)", "rate": RATE},
              open(HERE / "render_log.json", "w"), indent=2)
    print("total", sum(durs))


if __name__ == "__main__":
    main()
