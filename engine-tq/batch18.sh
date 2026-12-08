#!/bin/bash
cd /home/claude/ink
A=/home/claude/fact-video/assets/thu_giong_hai/puck
./runp.sh tl_r86c.json $A/t86.mp3 "Bàng Đức khiêng quan tài ra trận: có thật không?" out/tq86.mp4 > b86.out 2>&1
./runp.sh tl_r87c.json $A/t87.mp3 "Đầu Quan Vũ dọa Tào Tháo: có thật không?" out/tq87.mp4 > b87.out 2>&1
./runp.sh tl_r88c.json $A/t88.mp3 "Lưu Bị ép Lưu Phong tự sát: có thật không?" out/tq88.mp4 > b88.out 2>&1
./runp.sh tl_r89c.json $A/t89.mp3 "Ngụy Diên và kế Tử Ngọ cốc: có thật không?" out/tq89.mp4 > b89.out 2>&1
./runp.sh tl_r90c.json $A/t90.mp3 "Trương Hợp chết ở Mộc Môn: có thật không?" out/tq90.mp4 > b90.out 2>&1
./mkcover2.sh cnHook86 3 "BÀNG ĐỨC" "KHIÊNG QUAN TÀI" out/cover_tq86.jpg
./mkcover2.sh cnHook87 3 "ĐẦU QUAN VŨ" "DỌA TÀO THÁO?" out/cover_tq87.jpg
./mkcover2.sh cnHook88 3 "LƯU BỊ" "ÉP CON NUÔI?" out/cover_tq88.jpg
./mkcover2.sh cnHook89 3 "NGỤY DIÊN" "TỬ NGỌ CỐC" out/cover_tq89.jpg
./mkcover2.sh cnHook90 3 "TRƯƠNG HỢP" "MỘC MÔN" out/cover_tq90.jpg
echo ALLDONE > batch18.done
