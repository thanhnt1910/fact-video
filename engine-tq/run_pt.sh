#!/bin/bash
cd /home/claude/ink; set -e
k=${1:-102}
python3 plan_hsx.py $k go >/dev/null
cp tl_hsx$k.json tl13.json
python3 assemble_pt.py
python3 audio_hs.py /home/claude/fact-video/assets/thu_giong_hai/puck/c2509001.mp3 x mix_pt.wav >/dev/null
rm -rf fr13;mkdir fr13
T=$(python3 -c "import json;print(int(json.load(open('tl13.json'))['total']*24))")
python3 render13.py 8461 full 0 $((T/2)) >r1.log 2>&1 &
python3 render13.py 8462 full $((T/2)) $T >r2.log 2>&1 &
wait
ffmpeg -y -loglevel error -framerate 24 -i fr13/f%04d.jpg -i mix_pt.wav -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart out/pt$((k-100))v2.mp4
echo done
