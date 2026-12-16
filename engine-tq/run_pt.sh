#!/bin/bash
cd /home/claude/ink; set -e
k=${1:-102}
python3 plan_hsx.py $k go >/dev/null
cp tl_hsx$k.json tl13.json
python3 -c "import json;d=json.load(open('tl13.json'));d['fx']=1 if $k>=106 else 0;d['full']=1 if $k>=110 else 0;json.dump(d,open('tl13.json','w'),ensure_ascii=False)"
python3 assemble_pt.py
case $k in 112) AU=c2573001; PH=0;; 111) AU=c2572001; PH=0;; 110) AU=c2571001; PH=0;; 109) AU=c2570001; PH=0;; 108) AU=c2569001; PH=0;; 107) AU=c2568001; PH=0;; 106) AU=c2566001; PH=0;; 105) AU=c2519101; PH=0;; 103) AU=c2513301; PH=0;; 104) AU=c2502301; PH=1;; *) AU=c2510001; PH=1;; esac
PHAO=$PH python3 audio_nx.py /home/claude/fact-video/assets/thu_giong_hai/puck/$AU.mp3 mix_pt.wav specs/e$k.json >/dev/null
rm -rf fr13;mkdir fr13
T=$(python3 -c "import json;print(int(json.load(open('tl13.json'))['total']*24))")
python3 render13.py 8461 full 0 $((T/2)) >r1.log 2>&1 &
python3 render13.py 8462 full $((T/2)) $T >r2.log 2>&1 &
wait
ffmpeg -y -loglevel error -framerate 24 -i fr13/f%04d.jpg -i mix_pt.wav -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart out/pt$((k-100))v2.mp4
echo done
