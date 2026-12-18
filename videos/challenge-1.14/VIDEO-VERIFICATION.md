# Video verification — Challenge 1.14

[🏠 AFM TRIAD home](../../README.md) · [Challenge 1.14 page](../../challenges/challenge-1.14/README.md)

Final file: `AFM-TRIAD-Challenge-1.14.mp4` (4079893 bytes). Voice: **synthetic Windows SAPI text-to-speech**, not a recording of the project owner.

Retimed on 18 Dec 2026 with [`../retime_videos.py`](../retime_videos.py): uniform tempo factor applied to audio (atempo, pitch preserved) and video (setpts); SRT cues scaled by the same factor. Pre-retime SRT: `subtitles-original-long.srt`.

```
codec_name=h264
profile=High
codec_type=video
width=1920
height=1080
r_frame_rate=30/1
duration=120.066667
codec_name=aac
profile=LC
codec_type=audio
sample_rate=48000
channels=2
r_frame_rate=0/0
duration=120.165354
duration=120.165354
size=4079893
bit_rate=271618
mean_volume: -23.3 dB
max_volume: -3.2 dB
```

- Full decode with ffmpeg: 0 errors.
- Frames checked: `frames/retimed_t1s.png`, `frames/retimed_t60s.png`, `frames/retimed_t118s.png`.
- NOT TESTED: human listening of the audio; frame-accurate subtitle/speech sync (cue times derive from measured segment lengths).
