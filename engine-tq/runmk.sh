#!/bin/bash
# usage: runmk.sh <n> <audio.mp3> <title> <out.mp4>   (dựng đủ video với dấu đúng/sai)
cd /home/claude/ink; set -e
python3 mkmk.py $1 >/dev/null
cp tl_mk.json tl13.json
ENDT="$3" python3 assemble13.py >/dev/null
python3 audio_puck.py $2 x mix_run.wav >/dev/null
rm -rf fr13;mkdir fr13
T=$(python3 -c "import json;print(int(json.load(open('tl13.json'))['total']*24))")
python3 render13.py 8151 full 0 $((T/2)) >r1.log 2>&1 &
python3 render13.py 8152 full $((T/2)) $T >r2.log 2>&1 &
wait
ffmpeg -y -loglevel error -framerate 24 -i fr13/f%04d.jpg -i mix_run.wav -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart $4
echo done $4
