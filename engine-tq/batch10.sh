#!/bin/bash
cd /home/claude/ink
A=/home/claude/fact-video/assets/thu_giong_hai/puck
./runp.sh tl_r46.json $A/t46.mp3 "Triệu Vân mở cổng doanh: có thật không?" out/tq46.mp4 > b46.out 2>&1
./runp.sh tl_r47.json $A/t47.mp3 "Hoàng Trung chém Hạ Hầu Uyên: có thật không?" out/tq47.mp4 > b47.out 2>&1
./runp.sh tl_r48.json $A/t48.mp3 "Chu Du sinh Du sao còn sinh Lượng: có thật không?" out/tq48.mp4 > b48.out 2>&1
./runp.sh tl_r49.json $A/t49.mp3 "Dương Tu và lệnh gân gà: có thật không?" out/tq49.mp4 > b49.out 2>&1
./runp.sh tl_r50.json $A/t50.mp3 "Tôn Sách và Vu Cát: có thật không?" out/tq50.mp4 > b50.out 2>&1
echo ALLDONE > batch10.done
