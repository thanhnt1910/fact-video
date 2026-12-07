#!/bin/bash
cd /home/claude/ink
A=/home/claude/fact-video/assets/thu_giong_hai/puck
./runp.sh tl_r16.json $A/t16.mp3 "Tào Xung cân voi: có thật không?" out/tq16.mp4 > b16.out 2>&1
./runp.sh tl_r17.json $A/t17.mp3 "Quan Vũ tha Tào Tháo: có thật không?" out/tq17.mp4 > b17.out 2>&1
./runp.sh tl_r18.json $A/t18.mp3 "Liên hoàn kế: có thật không?" out/tq18.mp4 > b18.out 2>&1
./runp.sh tl_r19.json $A/t19.mp3 "Tư Mã Ý giả bệnh: có thật không?" out/tq19.mp4 > b19.out 2>&1
./runp.sh tl_r20.json $A/t20.mp3 "Lục Tốn đốt liên doanh: có thật không?" out/tq20.mp4 > b20.out 2>&1
echo ALLDONE > batch4.done
