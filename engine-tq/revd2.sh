#!/bin/bash
cd /home/claude/ink; set -e
A=/home/claude/fact-video/assets/thu_giong_hai/puck
for n in $(seq $1 $2); do
 cp tl_r${n}c.json tl13.json
 python3 -c "
import json;d=json.load(open('tl13.json'))
r=[(int(s['a']*24),int(s['b']*24)+1) for s in d['scenes'] if s['scene'] in ('cnBook$n','cnVerdict$n')]
print(*[x for p in r for x in p])" > rng.txt
 read A1 B1 A2 B2 < rng.txt
 ENDT="x" python3 assemble13.py >/dev/null
 python3 audio_puck.py $A/t$n.mp3 x mix_run.wav >/dev/null
 rm -rf fr13;mkdir fr13
 ffmpeg -y -loglevel error -i out/tq$n.mp4 -qscale:v 2 -start_number 0 fr13/f%04d.jpg
 python3 render13.py 8151 full $A1 $B1 >r1.log 2>&1 &
 python3 render13.py 8152 full $A2 $B2 >r2.log 2>&1 &
 wait
 ffmpeg -y -loglevel error -framerate 24 -i fr13/f%04d.jpg -i mix_run.wav -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart out/tq${n}_v.mp4
 mv out/tq${n}_v.mp4 out/tq$n.mp4; echo ok $n $A1 $B1 $A2 $B2
done
