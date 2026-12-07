#!/bin/bash
# usage: runv.sh <tag a|b> <base> <endtitle>
cd /home/claude/ink
TAG=$1;BASE=$2;ENDT="$3"
cp tl_$TAG.json tl13.json
ENDT="$ENDT" python3 assemble13.py >/dev/null
python3 audio_tq3.py hai_dang_tq23 $BASE mix_$TAG.wav
rm -rf fr13;mkdir fr13
T=$(python3 -c "import json;print(int(json.load(open('tl13.json'))['total']*24))")
echo total $T
python3 render13.py 8131 full 0 $((T/2)) >r1.log 2>&1 &
python3 render13.py 8132 full $((T/2)) $T >r2.log 2>&1 &
wait
n=$(ls fr13/f*.jpg|wc -l);echo frames $n of $T
ffmpeg -y -loglevel error -framerate 24 -i fr13/f%04d.jpg -i mix_$TAG.wav -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart tq_$TAG.mp4
echo done $TAG
