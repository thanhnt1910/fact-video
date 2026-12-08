#!/bin/bash
cd /home/claude/ink; set -e
cp tl_hs1.json tl13.json
ENDT="Tập 1 · Ngu Cơ có chết như phim không?" python3 assemble_hs.py >/dev/null
python3 audio_hs.py /home/claude/fact-video/assets/thu_giong_hai/puck/c2300101.mp3 x mix_hs.wav >/dev/null
rm -rf fr13;mkdir fr13
T=$(python3 -c "import json;print(int(json.load(open('tl13.json'))['total']*24))")
python3 render13.py 8151 full 0 $((T/2)) >r1.log 2>&1 &
python3 render13.py 8152 full $((T/2)) $T >r2.log 2>&1 &
wait
ffmpeg -y -loglevel error -framerate 24 -i fr13/f%04d.jpg -i mix_hs.wav -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart out/hs1.mp4
echo done
