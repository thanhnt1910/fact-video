#!/bin/bash
cd /home/claude/ink
A=/home/claude/fact-video/assets/thu_giong_hai/puck
for n in $(seq $1 $2); do
 [ -f tl_r${n}c.json ] && [ -f $A/t$n.mp3 ] || { echo skip $n; continue; }
 cp tl_r${n}c.json tl13.json
 python3 audio_puck.py $A/t$n.mp3 x mix_$n.wav >/dev/null
 ffmpeg -y -loglevel error -i out/tq$n.mp4 -i mix_$n.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest out/tq${n}_m.mp4 && mv out/tq${n}_m.mp4 out/tq$n.mp4
 echo ok $n
done
