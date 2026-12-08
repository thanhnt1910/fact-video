#!/bin/bash
cd /home/claude/ink
A=/home/claude/fact-video/assets/thu_giong_hai/puck
./runp.sh tl_r26.json $A/t26.mp3 "Vọng mai chỉ khát: có thật không?" out/tq26.mp4 > b26.out 2>&1
./runp.sh tl_r27.json $A/t27.mp3 "Tào Tháo luận anh hùng: có thật không?" out/tq27.mp4 > b27.out 2>&1
./runp.sh tl_r28.json $A/t28.mp3 "Lã Bố bắn kích viên môn: có thật không?" out/tq28.mp4 > b28.out 2>&1
./runp.sh tl_r29.json $A/t29.mp3 "Gia Cát chết dọa Tư Mã Ý: có thật không?" out/tq29.mp4 > b29.out 2>&1
./runp.sh tl_r30.json $A/t30.mp3 "Trương Phi bị giết: có thật không?" out/tq30.mp4 > b30.out 2>&1
echo ALLDONE > batch6.done
