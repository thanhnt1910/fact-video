#!/bin/bash
# usage: runp.sh <tl.json> <audio.mp3> <endtitle> <out.mp4>
cd /home/claude/ink; set -e
cp $1 tl13.json
ENDT="$3" python3 assemble13.py >/dev/null
python3 audio_puck.py $2 x mix_run.wav
rm -rf fr13;mkdir fr13
T=$(python3 -c "import json;print(int(json.load(open('tl13.json'))['total']*24))")
python3 render13.py 8151 full 0 $((T/2)) >r1.log 2>&1 &
python3 render13.py 8152 full $((T/2)) $T >r2.log 2>&1 &
wait
echo frames $(ls fr13/f*.jpg|wc -l) of $T
ffmpeg -y -loglevel error -framerate 24 -i fr13/f%04d.jpg -i mix_run.wav -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart $4
echo done $4
