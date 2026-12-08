#!/bin/bash
cd /home/claude/ink
A=/home/claude/fact-video/assets/thu_giong_hai/puck
./runp.sh tl_r56.json $A/t56.mp3 "Lưu Bị thác cô Bạch Đế: có thật không?" out/tq56.mp4 > b56.out 2>&1
./runp.sh tl_r61.json $A/t61.mp3 "Quan Vũ thủy yến thất quân: có thật không?" out/tq61.mp4 > b61.out 2>&1
./runp.sh tl_r62.json $A/t62.mp3 "Lã Mông sĩ biệt tam nhật: có thật không?" out/tq62.mp4 > b62.out 2>&1
./runp.sh tl_r64.json $A/t64.mp3 "Viên Thuật xin nước mật: có thật không?" out/tq64.mp4 > b64.out 2>&1
./runp.sh tl_r65.json $A/t65.mp3 "Nễ Hành đánh trống mắng Tháo: có thật không?" out/tq65.mp4 > b65.out 2>&1
./mkcover2.sh cnAdvise62 4 "SĨ BIỆT" "BA NGÀY?" out/cover_tq62.jpg
./mkcover2.sh cnFlood61 4 "QUAN VŨ" "THỦY YẾN" out/cover_tq61.jpg
./mkcover2.sh cnHoney64 4 "VIÊN THUẬT" "XIN NƯỚC MẬT" out/cover_tq64.jpg
./mkcover2.sh cnDrum65 4 "NỄ HÀNH" "ĐÁNH TRỐNG" out/cover_tq65.jpg
./mkcover2.sh cnPear63 4 "KHỔNG DUNG" "NHƯỜNG LÊ?" out/cover_tq63.jpg
echo ALLDONE > batch13.done
