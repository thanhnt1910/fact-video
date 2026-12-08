#!/bin/bash
cd /home/claude/ink
A=/home/claude/fact-video/assets/thu_giong_hai/puck
./runp.sh tl_r76c.json $A/t76.mp3 "Hà Tiến gọi Đổng Trác vào kinh: có thật không?" out/tq76.mp4 > b76.out 2>&1
./runp.sh tl_r77c.json $A/t77.mp3 "Đổng Trác bị thắp đèn ở rốn: có thật không?" out/tq77.mp4 > b77.out 2>&1
./runp.sh tl_r78c.json $A/t78.mp3 "Công Tôn Toản Bạch mã nghĩa tòng: có thật không?" out/tq78.mp4 > b78.out 2>&1
./runp.sh tl_r79c.json $A/t79.mp3 "Quách Gia và câu than ở Xích Bích: có thật không?" out/tq79.mp4 > b79.out 2>&1
./runp.sh tl_r80c.json $A/t80.mp3 "Lã Bố ở Bạch Môn Lâu: có thật không?" out/tq80.mp4 > b80.out 2>&1
./mkcover2.sh cnHook76 3 "HÀ TIẾN" "GỌI ĐỔNG TRÁC?" out/cover_tq76.jpg
./mkcover2.sh cnHook77 3 "ĐỔNG TRÁC" "ĐÈN RỐN?" out/cover_tq77.jpg
./mkcover2.sh cnHook78 3 "BẠCH MÃ" "NGHĨA TÒNG" out/cover_tq78.jpg
./mkcover2.sh cnHook79 3 "QUÁCH GIA" "PHỤNG HIẾU" out/cover_tq79.jpg
./mkcover2.sh cnHook80 3 "LÃ BỐ" "TRÓI HỔ?" out/cover_tq80.jpg
echo ALLDONE > batch16.done
