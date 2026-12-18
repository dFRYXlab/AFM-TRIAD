# Video verification - AFM TRIAD Challenge 2.10

Voice: synthetic Windows SAPI (System.Speech) text-to-speech, NOT the owner's voice. Data shown: synthetic only.

File size (bytes): 6361063

```
[STREAM]
index=0
codec_name=h264
profile=High
codec_type=video
width=1920
height=1080
pix_fmt=yuv420p
r_frame_rate=30/1
bit_rate=156569
[/STREAM]
[STREAM]
index=1
codec_name=aac
profile=LC
codec_type=audio
sample_rate=48000
channels=2
r_frame_rate=0/0
bit_rate=141774
[/STREAM]
[FORMAT]
duration=165.643359
size=6361063
bit_rate=307217
[/FORMAT]
```

Frames extracted: frames/frame_01s.png (t=1 s), frames/frame_mid.png (t=82.8217 s), frames/frame_end.png (t=164.643 s).

## Visual inspection (frames viewed)
- frame_mid.png: slide 5/9, Figure 5 (reference vs distorted maps) renders correctly.
- frame_end.png: slide 9/9. DEFECT: the large first text line ("Code, figures, tests and documentation: challenges/challenge-2.10") is cut off at both edges. The other lines and the title bar render correctly.
- Duration 165.6 s is longer than the 110–125 s target (SAPI Rate 0).

To fix, change the slide-9 first line to a shorter string (or a smaller font) and set RATE=1 or cut narration in render_video.py, then rerun the script and verify_video.sh.
