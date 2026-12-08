#!/bin/bash
cd /home/claude/ink; set -e
A=/home/claude/fact-video/assets/thu_giong_hai/puck
for n in "$@"; do
 R=$(python3 rng6.py $n)
 [ -z "$R" ] && { echo skip $n; continue; }
 cp tl_mk.json tl13.json
 ENDT="x" python3 assemble13.py >/dev/null
 python3 audio_puck.py $A/t$n.mp3 x mix_run.wav >/dev/null
 rm -rf fr13;mkdir fr13
 ffmpeg -y -loglevel error -i out/tq$n.mp4 -qscale:v 2 -start_number 0 fr13/f%04d.jpg
 for rg in $R; do
  a=${rg%,*}; b=${rg#*,}; M=$(( (a+b)/2 ))
  python3 render13.py 8151 full $a $M >r1.log 2>&1 &
  python3 render13.py 8152 full $M $b >r2.log 2>&1 &
  wait
 done
 ffmpeg -y -loglevel error -framerate 24 -i fr13/f%04d.jpg -i mix_run.wav -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart out/tq${n}_v.mp4
 mv out/tq${n}_v.mp4 out/tq$n.mp4; echo ok $n $R
done
