#!/bin/bash
cd /home/claude/ink
A=/home/claude/fact-video/assets/thu_giong_hai/puck
./runp.sh tl_r51.json $A/t51.mp3 "Hứa Du hiến kế Ô Sào: có thật không?" out/tq51.mp4 > b51.out 2>&1
./runp.sh tl_r52.json $A/t52.mp3 "Khổng Minh cưới vợ xấu: có thật không?" out/tq52.mp4 > b52.out 2>&1
./runp.sh tl_r53.json $A/t53.mp3 "Tào Tháo mượn đầu kho quan: có thật không?" out/tq53.mp4 > b53.out 2>&1
./runp.sh tl_r54.json $A/t54.mp3 "Đích Lư nhảy suối Đàn Khê: có thật không?" out/tq54.mp4 > b54.out 2>&1
./runp.sh tl_r55.json $A/t55.mp3 "Khổng Minh tặng khăn áo phụ nữ: có thật không?" out/tq55.mp4 > b55.out 2>&1
./mkcover2.sh cnDefect51 5 "HỨA DU" "BỎ VIÊN THIỆU" out/cover_tq51.jpg
./mkcover2.sh cnUgly52 4 "KHỔNG MINH" "CƯỚI VỢ XẤU?" out/cover_tq52.jpg
./mkcover2.sh cnDou53 4 "ĐẤU NHỎ" "ĐỔI MẠNG KHO QUAN" out/cover_tq53.jpg
./mkcover2.sh cnLeap54 5 "ĐÍCH LƯ NHẢY" "BA TRƯỢNG" out/cover_tq54.jpg
./mkcover2.sh cnGift55 4 "KHĂN ÁO PHỤ NỮ" "TẶNG TƯ MÃ Ý" out/cover_tq55.jpg
echo ALLDONE > batch11.done
