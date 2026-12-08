#!/bin/bash
cd /home/claude/ink
A=/home/claude/fact-video/assets/thu_giong_hai/puck
./runp.sh tl_r91c.json $A/t91.mp3 "Tào Tháo nghe tin mượn Kinh Châu rơi bút: có thật không?" out/tq91.mp4 > b91.out 2>&1
./runp.sh tl_r92c.json $A/t92.mp3 "Tào Tháo mơ ba ngựa chung máng: có thật không?" out/tq92.mp4 > b92.out 2>&1
./runp.sh tl_r93c.json $A/t93.mp3 "Hỏa thiêu Bác Vọng của Khổng Minh: có thật không?" out/tq93.mp4 > b93.out 2>&1
./runp.sh tl_r94c.json $A/t94.mp3 "Tào Mão: lòng Tư Mã Chiêu ai cũng biết: có thật không?" out/tq94.mp4 > b94.out 2>&1
./runp.sh tl_r95c.json $A/t95.mp3 "Khương Duy giả hàng Chung Hội: có thật không?" out/tq95.mp4 > b95.out 2>&1
./mkcover2.sh cnHook91 3 "THÁO RƠI BÚT" "VÌ KINH CHÂU" out/cover_tq91.jpg
./mkcover2.sh cnHook92 3 "BA NGỰA" "CHUNG MÁNG" out/cover_tq92.jpg
./mkcover2.sh cnHook93 3 "HỎA THIÊU" "BÁC VỌNG" out/cover_tq93.jpg
./mkcover2.sh cnHook94 3 "LÒNG TƯ MÃ" "AI CŨNG BIẾT" out/cover_tq94.jpg
./mkcover2.sh cnHook95 3 "KHƯƠNG DUY" "GIẢ HÀNG" out/cover_tq95.jpg
echo ALLDONE > batch19.done
