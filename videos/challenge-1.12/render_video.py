"""Reproducible renderer for the AFM TRIAD Challenge 1.12 narrated submission video.

Steps: build 1920x1080 slides from real repository figures -> Windows SAPI TTS per segment
-> ffmpeg still+audio clips -> concat -> subtitles.srt, thumbnail.png.
Voice: synthetic Windows SAPI (System.Speech) TTS, not the project owner.
Run: python render_video.py   (Windows, ffmpeg/ffprobe on PATH)
"""
import json, shutil, subprocess, wave
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
FIG = REPO / "challenges" / "challenge-1.12" / "figures"
SHOT = REPO.parent / "deliverables" / "TRIAD-TEST-SCREENSHOTS"
SEG, SLD, AUD, CLP = (HERE / d for d in ("segments", "slides", "audio", "clips"))
OUT = HERE / "AFM-TRIAD-Challenge-1.12.mp4"
PAD = 0.4
# phonetic TTS spellings -> display spellings for subtitles
DISPLAY = {"A F M dash TRIAD": "AFM-TRIAD", "github dot com, slash d-F-R-Y-X-lab, slash": "github.com/dFRYXlab/",
           "A F M": "AFM", "d-Fryx Lab": "dFRYX LAB", "one point twelve": "1.12", "Triad": "TRIAD"}

SLIDES = [
    ("Challenge 1.12 - Data Quality",
     "Genuine surface features vs noise and artifacts in AFM  |  AFM TRIAD  |  dFRYX LAB",
     FIG / "fig01_real_afm_examples.png"),
    ("The problem", "40 real Nanosurf NHF scans (500 x 500 px, 1 um), no quality labels",
     FIG / "fig03_genuine_vs_artifacts.png"),
    ("Method: four sub-scores, one 0-100 score",
     "Detail - Noise - Line/Artifact - Consistency (Forward/Backward), weighted geometric mean",
     FIG / "fig02_methodology_schematic.png"),
    ("Real cohort (40 scans)", "Median Q 75.5, range 64.1-79.3",
     FIG / "fig04_cohort_distribution.png"),
    ("1,480 synthetic corruptions of real scans",
     "Strongest level of each primary family: clean > corrupted in 40/40",
     FIG / "fig05_corruption_response.png"),
    ("Detail preservation vs baselines",
     "Blur 8 px: Detail 74.9 -> 15.4, Q -37.1%; mild blur raises Q (+1.6 to +3.5%)",
     FIG / "fig07_detail_preservation.png"),
    ("Software: ASSESS module in TRIAD Workbench",
     "Real Workbench screenshot - per-scan breakdown, exported report, 48 tests",
     SHOT / "07_ASSESS_figures_indicators.png"),
    ("Expected Output and limitations",
     "Cohort-relative, synthetic corruptions, shared stripes, spike detection limit",
     FIG / "fig08_success_failure_cases.png"),
    ("github.com/dFRYXlab/AFM-TRIAD",
     "challenges/challenge-1.12  |  AFM TRIAD  |  dFRYX LAB  |  Microscopy Hackathon 3",
     FIG / "fig06_baseline_comparison.png"),
]


def make_slide(i, title, sub, img):
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100, facecolor="white")
    fig.text(0.04, 0.935, title, fontsize=40, weight="bold", family="sans-serif", color="#1a1a2e")
    fig.text(0.04, 0.885, sub, fontsize=22, family="sans-serif", color="#444444")
    fig.text(0.96, 0.02, "AFM TRIAD | Challenge 1.12 | dFRYX LAB", fontsize=14, ha="right", color="#888888")
    ax = fig.add_axes([0.03, 0.06, 0.94, 0.80])
    from PIL import Image
    im = Image.open(img).convert("RGB")
    im.thumbnail((2000, 1000), Image.LANCZOS)  # figures are 600 dpi; downscale for speed
    ax.imshow(im)
    ax.axis("off")
    p = SLD / f"slide{i:02d}.png"
    fig.savefig(p, dpi=100, facecolor="white")
    plt.close(fig)
    return p


def tts(txt, wav):
    ps = ("Add-Type -AssemblyName System.Speech; $s=New-Object System.Speech.Synthesis.SpeechSynthesizer; "
          f"$s.Rate=0; $s.SetOutputToWaveFile('{wav}'); $s.Speak([IO.File]::ReadAllText('{txt}')); $s.Dispose()")
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)


def wav_len(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


def ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def wrap2(text, width=60):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width and cur:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    return lines


def main():
    for d in (SLD, AUD, CLP):
        d.mkdir(exist_ok=True)
    clips, durs = [], []
    for i, (t, s, img) in enumerate(SLIDES, 1):
        slide = SLD / f"slide{i:02d}.png"
        if not slide.exists():
            slide = make_slide(i, t, s, img)
        wav = AUD / f"seg{i:02d}.wav"
        if not wav.exists():
            tts(str(SEG / f"s{i}.txt"), str(wav))
        d = wav_len(wav) + PAD
        durs.append(d)
        clip = CLP / f"clip{i:02d}.mp4"
        if not (clip.exists() and clip.stat().st_size > 1000):
          subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-i", str(slide),
                        "-i", str(wav), "-af", f"apad=pad_dur={PAD}", "-t", f"{d:.3f}",
                        "-c:v", "libx264", "-tune", "stillimage", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-r", "30",
                        "-vf", "scale=1920:1080", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
                        str(clip)], check=True)  # noqa
        clips.append(clip)
    lst = CLP / "list.txt"
    lst.write_text("".join(f"file '{c.as_posix()}'\n" for c in clips))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c", "copy", "-movflags", "+faststart", str(OUT)], check=True)
    # subtitles: split each segment into <=2-line cues proportional to word count
    cues, t0, n = [], 0.0, 1
    for i, d in enumerate(durs, 1):
        text = (SEG / f"s{i}.txt").read_text().strip()
        for a, b in DISPLAY.items():
            text = text.replace(a, b)
        lines = wrap2(text)
        chunks = [lines[k:k + 2] for k in range(0, len(lines), 2)]
        total = sum(len(" ".join(c)) for c in chunks)
        tt = t0
        for c in chunks:
            dd = (d - PAD) * len(" ".join(c)) / total
            cues.append(f"{n}\n{ts(tt)} --> {ts(tt + dd)}\n" + "\n".join(c) + "\n")
            tt += dd; n += 1
        t0 += d
    (HERE / "subtitles.srt").write_text("\n".join(cues), encoding="utf-8")
    shutil.copy(SLD / "slide01.png", HERE / "thumbnail.png")
    (HERE / "segment_durations.json").write_text(json.dumps([round(x, 3) for x in durs], indent=1))
    (HERE / "narration.txt").write_text("\n\n".join(
        f"[Segment {i} / slide {i:02d}]\n" + (SEG / f"s{i}.txt").read_text().strip() for i in range(1, len(SLIDES) + 1)) + "\n")
    print("total", round(sum(durs), 2), "s")


if __name__ == "__main__":
    main()
