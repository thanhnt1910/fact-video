#!/bin/bash
cd /home/claude/ink
A=/home/claude/fact-video/assets/thu_giong_hai/puck
./runp.sh tl_r36.json $A/t36.mp3 "Cam Ninh trăm kỵ cướp trại: có thật không?" out/tq36.mp4 > b36.out 2>&1
./runp.sh tl_r37.json $A/t37.mp3 "Hứa Chử đấu Mã Siêu: có thật không?" out/tq37.mp4 > b37.out 2>&1
./runp.sh tl_r38.json $A/t38.mp3 "Bàng Thống chết Lạc Phượng Pha: có thật không?" out/tq38.mp4 > b38.out 2>&1
./runp.sh tl_r39.json $A/t39.mp3 "Sinh con như Tôn Trọng Mưu: có thật không?" out/tq39.mp4 > b39.out 2>&1
./runp.sh tl_r40.json $A/t40.mp3 "Cắt tóc thay đầu: có thật không?" out/tq40.mp4 > b40.out 2>&1
echo ALLDONE > batch8.done
