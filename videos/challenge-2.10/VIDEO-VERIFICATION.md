# Video verification — Challenge 2.10

[🏠 AFM TRIAD home](../../README.md) · [Challenge 2.10 page](../../challenges/challenge-2.10/README.md)

Final file: `AFM-TRIAD-Challenge-2.10.mp4` (4491165 bytes). Voice: **synthetic Windows SAPI text-to-speech**, not a recording of the project owner.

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
duration=120.163438
duration=120.163438
size=4491165
bit_rate=299003
mean_volume: -23.4 dB
max_volume: -2.9 dB
```

- Full decode with ffmpeg: 0 errors.
- Frames checked: `frames/retimed_t1s.png`, `frames/retimed_t60s.png`, `frames/retimed_t118s.png`.
- NOT TESTED: human listening of the audio; frame-accurate subtitle/speech sync (cue times derive from measured segment lengths).
