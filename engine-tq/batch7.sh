#!/bin/bash
cd /home/claude/ink
A=/home/claude/fact-video/assets/thu_giong_hai/puck
./runp.sh tl_r31.json $A/t31.mp3 "Hoa Đà bị Tào Tháo giết: có thật không?" out/tq31.mp4 > b31.out 2>&1
./runp.sh tl_r32.json $A/t32.mp3 "Lạc bất tư Thục: có thật không?" out/tq32.mp4 > b32.out 2>&1
./runp.sh tl_r33.json $A/t33.mp3 "Thất bộ thi: có thật không?" out/tq33.mp4 > b33.out 2>&1
./runp.sh tl_r34.json $A/t34.mp3 "Mộc ngưu lưu mã: có thật không?" out/tq34.mp4 > b34.out 2>&1
./runp.sh tl_r35.json $A/t35.mp3 "Thất tinh đăng: có thật không?" out/tq35.mp4 > b35.out 2>&1
echo ALLDONE > batch7.done
