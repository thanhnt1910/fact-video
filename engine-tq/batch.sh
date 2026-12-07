#!/bin/bash
cd /home/claude/ink
A=/home/claude/fact-video/assets/thu_giong_hai/puck
./runp.sh tl_tq6_puck.json $A/t6.mp3 "THẢO LƯ: CÓ THẬT?" out/tq6_puck.mp4 > b6.out 2>&1
./runp.sh tl_tq7_puck.json $A/t7.mp3 "VƯỜN ĐÀO: CÓ THẬT?" out/tq7_puck.mp4 > b7.out 2>&1
./runp.sh tl_tq8_puck.json $A/t8.mp3 "TRƯỜNG BẢN: CÓ THẬT?" out/tq8_puck.mp4 > b8.out 2>&1
./runp.sh tl_tq9_puck.json $A/t9.mp3 "LÃ BÁ XA: CÓ THẬT?" out/tq9_puck.mp4 > b9.out 2>&1
./runp.sh tl_tq10_puck.json $A/t10.mp3 "QUA NĂM ẢI: CÓ THẬT?" out/tq10_puck.mp4 > b10.out 2>&1
echo ALLDONE > batch.done
