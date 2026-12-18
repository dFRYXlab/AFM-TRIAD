"""Reproducible renderer for the AFM TRIAD Challenge 1.14 narrated video.
Slides: matplotlib (1920x1080). Voice: local Windows SAPI TTS (synthetic voice).
Video: ffmpeg (H.264 + AAC). Run: python render_video.py
"""
import json, subprocess, wave, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
FIG = REPO / "challenges" / "challenge-1.14" / "figures"
WB = pathlib.Path(r"G:\michack-afm\deliverables\TRIAD-TEST-SCREENSHOTS")
OUT = HERE / "AFM-TRIAD-Challenge-1.14.mp4"
(HERE / "slides").mkdir(exist_ok=True); (HERE / "audio").mkdir(exist_ok=True); (HERE / "segments").mkdir(exist_ok=True)

# (slide title, subtitle, image path or None, narration text)
SEGS = [
 ("Challenge 1.14 — Force Curve Reconstruction", "AFM TRIAD · dFRYX LAB · Microscopy Hackathon 3", FIG/"Fig01_methodology.png",
  "A F M TRIAD, by d FRYX LAB, for Microscopy Hackathon 3. Challenge one point fourteen: force curve reconstruction. "
  "We ask how much force curve data can be removed, while still preserving curve shape and the physical measurements extracted from it."),
 ("Real data: 9 official Nanosurf WaveMode files", "4.948 GB · calibrated force in nN from file metadata", FIG/"Fig02_force_curves.png",
  "We used all nine official Nanosurf WaveMode files, about four point nine gigabytes of real polymer force maps. "
  "Force is calibrated in nanonewtons from the file metadata. No constants were invented."),
 ("Leakage-free evaluation design", "Row-band hold-out · 50/25/10/5% retained · 73,728 held-out curves per condition", FIG/"Fig01_methodology.png",
  "Each map is split into contiguous row bands, and one band is held out for testing. Curves are subsampled to fifty, twenty five, ten and five percent. "
  "We compare linear, P CHIP and cubic spline interpolation with a low rank P C A model, using uniform or training derived importance sampling. "
  "Seventy three thousand, seven hundred twenty eight held out curves are evaluated per condition."),
 ("Reconstruction error vs retained fraction", "5%: PCA 0.369 nN · PCA + importance 0.247 nN · PCHIP 0.912 nN", FIG/"Fig03_error_vs_fraction.png",
  "At twenty five to fifty percent retained, cubic spline gives the lowest error. At ten percent, results are mixed. "
  "At five percent, P C A cuts curve error from about zero point nine one nanonewtons to zero point three seven, and importance sampling lowers it to zero point two five."),
 ("Physical measurements: peak force and adhesion", "5%: peak MAE PCA 0.143 nN vs 0.342–0.438 nN baselines", FIG/"Fig04_measurement_accuracy.png",
  "For peak repulsive force at five percent, P C A error is zero point one four nanonewtons, versus zero point three four to zero point four four for interpolation. "
  "Importance sampling also reduces adhesion error, to about zero point one eight nanonewtons."),
 ("Baseline comparison and data size", "5% retained ≈ 95% smaller raw curve payload (estimated)", FIG/"Fig05_baseline_comparison.png",
  "Keeping five percent of samples reduces the estimated raw curve payload by about ninety five percent. "
  "No single method wins everywhere: spline is best at high retention, P C A at very low retention."),
 ("AFM TRIAD Workbench — RECONSTRUCT workflow", "Actual Workbench screenshot", WB/"11_RECONSTRUCT_completed_numeric.png",
  "The same engine runs in the A F M TRIAD Workbench reconstruct workflow. "
  "All four official expected outputs are delivered: reconstructed force curves, a data size comparison, a reconstruction error comparison, and peak force and adhesion accuracy."),
 ("Limitations and failure cases", "Offline subsampling only · no instrument test · payload savings estimated", FIG/"Fig06_failure_cases.png",
  "Limitations. This is offline subsampling only, with no instrument acquisition test, and payload savings are estimated. "
  "Sharp peaks, missed adhesion dips and anomalous pixels cause extreme failures, shown here."),
 ("github.com/dFRYXlab/AFM-TRIAD", "Code · figures · results · reproducible notebook", None,
  "Code, figures and results are available at github dot com, slash d FRYX lab, slash A F M dash TRIAD. Thank you."),
]

def make_slide(i, title, sub, img, path):
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100, facecolor="white")
    fig.text(0.04, 0.93, title, fontsize=40, fontweight="bold", family="DejaVu Sans", color="#1a2a44", va="center")
    fig.text(0.04, 0.875, sub, fontsize=24, family="DejaVu Sans", color="#444444", va="center")
    fig.add_artist(plt.Line2D([0.04, 0.96], [0.84, 0.84], color="#1f5fa8", lw=3))
    fig.text(0.96, 0.025, f"AFM TRIAD · Challenge 1.14 · {i+1}/{len(SEGS)}", fontsize=16, ha="right", color="#777777")
    fig.text(0.04, 0.025, "dFRYX LAB · Microscopy Hackathon 3", fontsize=16, ha="left", color="#777777")
    if img is not None:
        from PIL import Image
        Image.MAX_IMAGE_PIXELS = None
        im = Image.open(img).convert("RGB"); im.thumbnail((1800, 830), Image.LANCZOS)
        ax = fig.add_axes([0.04, 0.06, 0.92, 0.76]); ax.imshow(im); ax.axis("off")
    else:
        fig.text(0.5, 0.5, "github.com/dFRYXlab/AFM-TRIAD", fontsize=60, ha="center", fontweight="bold", color="#1f5fa8")
        fig.text(0.5, 0.38, "challenges/challenge-1.14", fontsize=34, ha="center", color="#444444")
    fig.savefig(path, dpi=100, facecolor="white"); plt.close(fig)

def tts(text_file, wav):
    ps = ("Add-Type -AssemblyName System.Speech; $s=New-Object System.Speech.Synthesis.SpeechSynthesizer; $s.Rate=0; "
          f"$s.SetOutputToWaveFile('{wav}'); $s.Speak([IO.File]::ReadAllText('{text_file}')); $s.Dispose()")
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)

def wav_len(p):
    with wave.open(str(p)) as w: return w.getnframes() / w.getframerate()

def srt_t(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def main():
    PAD = 0.4; durs = []; lst = []; jobs = []
    (HERE / "narration.txt").write_text("\n\n".join(f"[{i+1}] {s[3]}" for i, s in enumerate(SEGS)) + "\n", encoding="utf-8")
    for i, (title, sub, img, text) in enumerate(SEGS):
        n = f"{i+1:02d}"; slide = HERE/"slides"/f"slide_{n}.png"; txt = HERE/"audio"/f"seg_{n}.txt"; wav = HERE/"audio"/f"seg_{n}.wav"
        make_slide(i, title, sub, img, slide); txt.write_text(text, encoding="utf-8"); tts(txt, wav)
        d = wav_len(wav) + PAD; durs.append(d); seg = HERE/"segments"/f"seg_{n}.mp4"
        jobs.append(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-i", str(slide), "-i", str(wav),
                        "-af", f"apad=pad_dur={PAD}", "-t", f"{d:.3f}", "-c:v", "libx264", "-tune", "stillimage", "-preset", "ultrafast", "-crf", "20", "-pix_fmt", "yuv420p",
                        "-r", "30", "-vf", "scale=1920:1080", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", str(seg)])
        lst.append(f"file '{seg.as_posix()}'")
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(9) as ex: list(ex.map(lambda c: subprocess.run(c, check=True), jobs))
    (HERE/"segments"/"list.txt").write_text("\n".join(lst) + "\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(HERE/"segments"/"list.txt"),
                    "-c", "copy", "-movflags", "+faststart", str(OUT)], check=True)
    # subtitles: split each segment into sentence cues, time proportional to characters
    cues = []; t0 = 0.0
    import re, textwrap
    for (title, sub, img, text), d in zip(SEGS, durs):
        sents = [s.strip() for s in re.split(r"(?<=[.:])\s+", text) if s.strip()]
        total = sum(len(s) for s in sents); t = t0; speak = d - PAD
        for s in sents:
            dt = speak * len(s) / total
            lines = textwrap.wrap(s, 60)
            # chunk to <=2 lines per cue
            chunks = [lines[k:k+2] for k in range(0, len(lines), 2)]; cl = sum(len(" ".join(c)) for c in chunks); tt = t
            for c in chunks:
                cd = dt * len(" ".join(c)) / cl; cues.append((tt, tt + cd, "\n".join(c))); tt += cd
            t += dt
        t0 += d
    (HERE/"subtitles.srt").write_text("".join(f"{k+1}\n{srt_t(a)} --> {srt_t(b)}\n{x}\n\n" for k, (a, b, x) in enumerate(cues)), encoding="utf-8")
    import shutil; shutil.copy(HERE/"slides"/"slide_01.png", HERE/"thumbnail.png")
    json.dump({"segment_durations_s": durs, "total_s": sum(durs)}, open(HERE/"segment_durations.json", "w"), indent=2)
    print("total", sum(durs))

if __name__ == "__main__":
    main()
