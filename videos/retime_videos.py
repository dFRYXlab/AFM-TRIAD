"""Uniformly retime each narrated video to ~120 s (speech tempo via atempo, pitch preserved; video via setpts)
and rescale its SRT cues by the same factor. The pre-retime render is kept locally as original-long.mp4 (gitignored)."""
import json, re, shutil, subprocess, sys
from pathlib import Path
TARGET = 120.0
V = Path(__file__).resolve().parent
def dur(p): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(p)]).decode())
def ts(s):
    h,m,r = s.split(":"); sec,ms = r.split(","); return int(h)*3600+int(m)*60+int(sec)+int(ms)/1000
def fmt(t):
    ms = round(t*1000); h,ms = divmod(ms,3600000); m,ms = divmod(ms,60000); s,ms = divmod(ms,1000); return f"{h:02}:{m:02}:{s:02},{ms:03}"
report = {}
for c in sys.argv[1:] or ["2.10","1.12","1.14"]:
    d = V/f"challenge-{c}"; mp4 = d/f"AFM-TRIAD-Challenge-{c}.mp4"; orig = d/"original-long.mp4"
    if not orig.exists(): shutil.copy2(mp4, orig)
    f = dur(orig)/TARGET
    subprocess.run(["ffmpeg","-v","error","-y","-i",str(orig),"-filter_complex",f"[0:v]setpts=PTS/{f:.6f}[v];[0:a]atempo={f:.6f}[a]",
        "-map","[v]","-map","[a]","-r","30","-c:v","libx264","-preset","veryfast","-tune","stillimage","-crf","22","-pix_fmt","yuv420p",
        "-c:a","aac","-b:a","160k","-ar","48000","-movflags","+faststart",str(mp4)], check=True)
    srt = d/"subtitles.srt"; long_srt = d/"subtitles-original-long.srt"
    if not long_srt.exists(): shutil.copy2(srt, long_srt)
    txt = re.sub(r"(\d\d:\d\d:\d\d,\d\d\d) --> (\d\d:\d\d:\d\d,\d\d\d)", lambda m: f"{fmt(ts(m.group(1))/f)} --> {fmt(ts(m.group(2))/f)}", long_srt.read_text(encoding="utf-8"))
    srt.write_text(txt, encoding="utf-8")
    report[c] = {"original_s": round(dur(orig),2), "tempo_factor": round(f,4), "final_s": round(dur(mp4),2)}
    print(c, report[c], flush=True)
(V/"retime_report.json").write_text(json.dumps(report, indent=2))
