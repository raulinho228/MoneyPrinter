#!/bin/bash
cd "$(dirname "$0")"; rm -f part*.mp4 done.flag; N=$(python3 -c "import json;print(int(json.load(open('timeline.json'))['duration']*30))"); S=$(( (N+3)/4 ))
for p in 0 1 2 3; do E=$(((p+1)*S)); FSTART=$((p*S)) FEND=$((E>N?N:E)) node capture.js timeline.json part$p.mp4 > r$p.log 2>&1 & done; wait
ffmpeg -v error -y -i part0.mp4 -i part1.mp4 -i part2.mp4 -i part3.mp4 -i mix_norm.wav -filter_complex "[0:v][1:v][2:v][3:v]concat=n=4:v=1:a=0,fps=30,format=yuv420p[v];[4:a]volume=2.2dB,aresample=192000,alimiter=limit=0.70:level=false,aresample=48000[a]" -map "[v]" -map "[a]" -c:v libx264 -preset fast -crf 20 -maxrate 11M -bufsize 22M -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest final.mp4 && touch done.flag
