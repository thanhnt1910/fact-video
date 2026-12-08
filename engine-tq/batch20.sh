#!/bin/bash
cd /home/claude/ink
while [ ! -f batch19.done ]; do sleep 10; done
A=/home/claude/fact-video/assets/thu_giong_hai/puck
./runp.sh tl_r96c.json $A/t96.mp3 "Chu Du và Tưởng Cán trộm thư giả: có thật không?" out/tq96.mp4 > b96.out 2>&1
./runp.sh tl_r97c.json $A/t97.mp3 "Vương Tuấn đốt xích sắt chặn sông: có thật không?" out/tq97.mp4 > b97.out 2>&1
./runp.sh tl_r98c.json $A/t98.mp3 "Tôn Hạo khiêng quan tài đầu hàng: có thật không?" out/tq98.mp4 > b98.out 2>&1
./runp.sh tl_r99c.json $A/t99.mp3 "Khổng Minh thắp đèn kéo dài mạng: có thật không?" out/tq99.mp4 > b99.out 2>&1
./runp.sh tl_r100c.json $A/t100.mp3 "Hợp lâu ắt phân, phân lâu ắt hợp: có thật không?" out/tq100.mp4 > b100.out 2>&1
./mkcover2.sh cnHook96 3 "CHU DU" "TRỘM THƯ GIẢ" out/cover_tq96.jpg
./mkcover2.sh cnHook97 3 "XÍCH SẮT" "CHẶN SÔNG" out/cover_tq97.jpg
./mkcover2.sh cnHook98 3 "TÔN HẠO" "KHIÊNG QUAN TÀI" out/cover_tq98.jpg
./mkcover2.sh cnHook99 3 "KHỔNG MINH" "THẮP ĐÈN" out/cover_tq99.jpg
./mkcover2.sh cnHook100 3 "HỢP LÂU" "ẮT PHÂN" out/cover_tq100.jpg
echo ALLDONE > batch20.done
