#!/bin/bash
cd "$(dirname "$0")"; rm -f part*.mp4 done.flag; N=$(python3 -c "import json,math;print(math.ceil(json.load(open('timeline.json'))['duration']*30))"); S=$(( (N+3)/4 ))
for p in 0 1 2 3; do FSTART=$((p*S)) FEND=$(((p+1)*S)) node capture.js timeline.json part$p.mp4 > r$p.log 2>&1 & done; wait
printf "file part%d.mp4\n" 0 1 2 3 > parts.txt
ffmpeg -v error -y -f concat -i parts.txt -i mix_norm.wav -map 0:v -map 1:a -af "volume=1.4dB,alimiter=limit=0.84:level=false" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest final.mp4 && touch done.flag
