#!/bin/bash
cd /home/claude/ink
A=/home/claude/fact-video/assets/thu_giong_hai/puck
./runp.sh tl_r11.json $A/t11.mp3 "Mượn gió đông: có thật không?" out/tq11.mp4 > b11.out 2>&1
./runp.sh tl_r12.json $A/t12.mp3 "Thất cầm Mạnh Hoạch: có thật không?" out/tq12.mp4 > b12.out 2>&1
./runp.sh tl_r13.json $A/t13.mp3 "Triệu Vân cứu A Đẩu: có thật không?" out/tq13.mp4 > b13.out 2>&1
./runp.sh tl_r14.json $A/t14.mp3 "Quan Vũ cạo xương: có thật không?" out/tq14.mp4 > b14.out 2>&1
./runp.sh tl_r15.json $A/t15.mp3 "Mắng chết Vương Lãng: có thật không?" out/tq15.mp4 > b15.out 2>&1
echo ALLDONE > batch3.done
