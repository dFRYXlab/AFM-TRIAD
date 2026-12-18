# Video Verification — Challenge 1.14

File: `AFM-TRIAD-Challenge-1.14.mp4`. Voice: synthetic Windows SAPI TTS (System.Speech, Rate 0), NOT the owner's voice. Rendered by `render_video.py`.

## ffprobe output
```
[STREAM]
codec_name=h264
profile=Constrained Baseline
width=1920
height=1080
pix_fmt=yuv420p
r_frame_rate=30/1
bit_rate=338978
[/STREAM]
[STREAM]
codec_name=aac
profile=LC
sample_rate=48000
channels=2
r_frame_rate=0/0
bit_rate=138709
[/STREAM]
[FORMAT]
duration=160.850854
size=9743966
bit_rate=484621
[/FORMAT]
```

## Frames
`frames/t001s.png`, `frames/t080s.png`, `frames/t159s.png` (extracted at 1 s, mid, end).

## Issues
- Duration 160.85 s exceeds the 110–125 s target; narration needs trimming and re-render to meet target.
