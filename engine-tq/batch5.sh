#!/bin/bash
cd /home/claude/ink
A=/home/claude/fact-video/assets/thu_giong_hai/puck
./runp.sh tl_r21.json $A/t21.mp3 "Tam cố mao lư: có thật không?" out/tq21.mp4 > b21.out 2>&1
./runp.sh tl_r22.json $A/t22.mp3 "Khóc chém Mã Tốc: có thật không?" out/tq22.mp4 > b22.out 2>&1
./runp.sh tl_r23.json $A/t23.mp3 "Bạch y độ giang: có thật không?" out/tq23.mp4 > b23.out 2>&1
./runp.sh tl_r24.json $A/t24.mp3 "Đặng Ngải vượt Âm Bình: có thật không?" out/tq24.mp4 > b24.out 2>&1
./runp.sh tl_r25.json $A/t25.mp3 "Hạ Hầu Đôn ăn mắt: có thật không?" out/tq25.mp4 > b25.out 2>&1
echo ALLDONE > batch5.done
