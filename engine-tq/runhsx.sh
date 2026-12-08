#!/bin/bash
# usage: runhsx.sh k  -> out/hs$k.mp4
cd /home/claude/ink; set -e
k=$1
python3 plan_hsx.py $k go >/dev/null
cp tl_hsx$k.json tl13.json
TT=$(python3 -c "from hs_data import EPS;e=[e for e in EPS if e['k']==$k][0];print(e['card'])")
ENDT="$TT" python3 assemble_hs.py >/dev/null
python3 audio_hs.py /home/claude/fact-video/assets/thu_giong_hai/puck/c240$(printf %02d $k)01.mp3 x mix_hs$k.wav >/dev/null
rm -rf fr13;mkdir fr13
T=$(python3 -c "import json;print(int(json.load(open('tl13.json'))['total']*24))")
python3 render13.py 81$((50+k)) full 0 $((T/2)) >r1.log 2>&1 &
python3 render13.py 82$((50+k)) full $((T/2)) $T >r2.log 2>&1 &
wait
ffmpeg -y -loglevel error -framerate 24 -i fr13/f%04d.jpg -i mix_hs$k.wav -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart out/hs$k.mp4
echo done $k
