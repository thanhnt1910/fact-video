#!/bin/bash
cd /home/claude/ink
A=/home/claude/fact-video/assets/thu_giong_hai/puck
./runp.sh tl_r81c.json $A/t81.mp3 "Huyết thư trong đai áo Đổng Thừa: có thật không?" out/tq81.mp4 > b81.out 2>&1
./runp.sh tl_r82c.json $A/t82.mp3 "Tôn Sách và bóng ma Vu Cát: có thật không?" out/tq82.mp4 > b82.out 2>&1
./runp.sh tl_r83c.json $A/t83.mp3 "Quan Vũ đơn đao phó hội: có thật không?" out/tq83.mp4 > b83.out 2>&1
./runp.sh tl_r84c.json $A/t84.mp3 "Tào Phi ép Hiến đế nhường ngôi: có thật không?" out/tq84.mp4 > b84.out 2>&1
./runp.sh tl_r85c.json $A/t85.mp3 "Lữ Mông bạch y độ giang: có thật không?" out/tq85.mp4 > b85.out 2>&1
./mkcover2.sh cnHook81 3 "HUYẾT THƯ" "TRONG ĐAI ÁO" out/cover_tq81.jpg
./mkcover2.sh cnHook82 3 "TÔN SÁCH" "MA TRONG GƯƠNG?" out/cover_tq82.jpg
./mkcover2.sh cnHook83 3 "QUAN VŨ" "ĐƠN ĐAO PHÓ HỘI" out/cover_tq83.jpg
./mkcover2.sh cnHook84 3 "TÀO PHI" "TỪ CHỐI 3 LẦN" out/cover_tq84.jpg
./mkcover2.sh cnHook85 3 "BẠCH Y" "ĐỘ GIANG" out/cover_tq85.jpg
echo ALLDONE > batch17.done
