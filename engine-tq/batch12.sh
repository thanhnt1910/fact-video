#!/bin/bash
cd /home/claude/ink
A=/home/claude/fact-video/assets/thu_giong_hai/puck
./runp.sh tl_r57.json $A/t57.mp3 "Tào Tháo cắt râu bỏ áo: có thật không?" out/tq57.mp4 > b57.out 2>&1
./runp.sh tl_r58.json $A/t58.mp3 "Nghiêm Nhan tướng chặt đầu: có thật không?" out/tq58.mp4 > b58.out 2>&1
./runp.sh tl_r59.json $A/t59.mp3 "Tôn Phu nhân trăm thị tỳ: có thật không?" out/tq59.mp4 > b59.out 2>&1
./runp.sh tl_r60.json $A/t60.mp3 "Hoàng Cái khổ nhục kế: có thật không?" out/tq60.mp4 > b60.out 2>&1
./mkcover2.sh cnDeath56 4 "LƯU BỊ" "THÁC CÔ?" out/cover_tq56.jpg
./mkcover2.sh cnNoBeard57 4 "CẮT RÂU" "BỎ ÁO GẤM?" out/cover_tq57.jpg
./mkcover2.sh cnAnswer58 4 "TƯỚNG CHẶT ĐẦU" "KHÔNG TƯỚNG HÀNG" out/cover_tq58.jpg
./mkcover2.sh cnMaids59 4 "TRĂM THỊ TỲ" "CẦM ĐAO" out/cover_tq59.jpg
./mkcover2.sh cnToilet60 4 "HOÀNG CÁI" "BỊ BỎ NHÀ XÍ" out/cover_tq60.jpg
echo ALLDONE > batch12.done
