#!/bin/bash
cd /home/claude/ink; set -e
A=/home/claude/fact-video/assets/thu_giong_hai/puck
for n in $(seq $1 $2); do
 python3 mkmk.py $n > rng.txt
 read A1 B1 A2 B2 < rng.txt
 cp tl_mk.json tl13.json
 ENDT="x" python3 assemble13.py >/dev/null
 AU=$A/t$n.mp3; [ $n = 3 ] && AU=$A/c460001.mp3; [ $n = 4 ] && AU=$A/c480001.mp3; [ $n = 5 ] && AU=$A/c490001.mp3
 OUT=out/tq$n.mp4; [ $n -le 10 ] && OUT=out/tq${n}_v2.mp4
 python3 audio_puck.py $AU x mix_run.wav >/dev/null
 rm -rf fr13;mkdir fr13
 ffmpeg -y -loglevel error -i $OUT -qscale:v 2 -start_number 0 fr13/f%04d.jpg
 python3 render13.py 8151 full $A1 $B1 >r1.log 2>&1 &
 if [ -n "$A2" ]; then python3 render13.py 8152 full $A2 $B2 >r2.log 2>&1 & fi
 wait
 ffmpeg -y -loglevel error -framerate 24 -i fr13/f%04d.jpg -i mix_run.wav -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart out/tq${n}_v.mp4
 mv out/tq${n}_v.mp4 $OUT; echo ok $n $A1 $B1 $A2 $B2
done
