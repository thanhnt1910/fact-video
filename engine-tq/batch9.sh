#!/bin/bash
cd /home/claude/ink
A=/home/claude/fact-video/assets/thu_giong_hai/puck
./runp.sh tl_r41.json $A/t41.mp3 "Quan Vũ đơn đao phó hội: có thật không?" out/tq41.mp4 > b41.out 2>&1
./runp.sh tl_r42.json $A/t42.mp3 "Trương Liêu tám trăm phá mười vạn: có thật không?" out/tq42.mp4 > b42.out 2>&1
./runp.sh tl_r43.json $A/t43.mp3 "Từ Thứ vào Tào doanh: có thật không?" out/tq43.mp4 > b43.out 2>&1
./runp.sh tl_r44.json $A/t44.mp3 "Đồng Tước đài khóa Nhị Kiều: có thật không?" out/tq44.mp4 > b44.out 2>&1
./runp.sh tl_r45.json $A/t45.mp3 "Tuân Úc và chiếc hộp rỗng: có thật không?" out/tq45.mp4 > b45.out 2>&1
echo ALLDONE > batch9.done
