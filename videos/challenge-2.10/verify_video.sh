#!/bin/sh
# Generates VIDEO-VERIFICATION.md with real ffprobe output and extracts frames (1 s, mid, end).
cd "$(dirname "$0")" || exit 1
V=AFM-TRIAD-Challenge-2.10.mp4
mkdir -p frames
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
MID=$(awk "BEGIN{print $D/2}"); END=$(awk "BEGIN{print $D-1}")
ffmpeg -y -loglevel error -ss 1 -i "$V" -frames:v 1 frames/frame_01s.png
ffmpeg -y -loglevel error -ss "$MID" -i "$V" -frames:v 1 frames/frame_mid.png
ffmpeg -y -loglevel error -ss "$END" -i "$V" -frames:v 1 frames/frame_end.png
{
echo "# Video verification - AFM TRIAD Challenge 2.10"
echo
echo "Voice: synthetic Windows SAPI (System.Speech) text-to-speech, NOT the owner's voice. Data shown: synthetic only."
echo
echo "File size (bytes): $(stat -c %s "$V")"
echo
echo '```'
ffprobe -v error -show_entries format=duration,size,bit_rate:stream=index,codec_type,codec_name,profile,width,height,pix_fmt,r_frame_rate,sample_rate,channels,bit_rate -of default=nw=0 "$V"
echo '```'
echo
echo "Frames extracted: frames/frame_01s.png (t=1 s), frames/frame_mid.png (t=$MID s), frames/frame_end.png (t=$END s)."
} > VIDEO-VERIFICATION.md
cat VIDEO-VERIFICATION.md
