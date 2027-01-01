# bash xom_no_code/tap.sh <lệnh> <tập, vd s3t1> [thêm]: dựng một tập theo đúng thứ tự. Đồ tạm ở $XN_TAM (mặc định output/_tap). PY = python có numpy, scipy.
#   kiem  soát mã (lỗi vẽ, cảnh ngắn, trống), tự đổi tên hàm trùng thư viện      goc  thử mọi góc, chọn bộ góc không trùng ("còn quá gần: 0")
#   soi   chụp mọi cảnh -> <tập>-a.jpg, -b.jpg …   x <giây,giây> chụp lẻ -> xx.jpg   ra  xuất + kiểm (chạy nền)   chot  qua cổng giao.sh, chép vào dang/
cd "$(dirname "$0")/.." || exit 1
L=$1; T=${2:?thiếu tên tập}; PY=${PY:-python3}; O=${XN_TAM:-$PWD/output/_tap}/$T; mkdir -p "$O"; J=xom_no_code/$T.js; N=${T##*t}; G=assets/xom_no/$T; V=$O/$T.mp4
case $L in
kiem) for i in 1 2 3 4 5 6 7 8 9; do R=$(node xom_no_code/dung.js $J kiem "$O/moc.json" 2>&1); E=$(echo "$R" | grep -oP "Identifier '\K[^']+"); [ -z "$E" ] && break; echo "trùng $E"; sed -i "s/\b$E\b/${E}_${T}/g" $J; done; echo "$R" | cut -c1-1500 ;;
anh) node xom_no_code/dung.js $J goc "$O/goc" && node xom_no_code/dung.js $J dau "$O/goc/ds.json" && XN_TAM=$(dirname "$O") $PY xom_no_code/doi_trung.py $T && XN_TAM=$(dirname "$O") $PY xom_no_code/doi_gan.py $T && XN_TAM=$(dirname "$O") $PY xom_no_code/go_cap.py $T ;;   # giữ góc đã chọn, chỉ đổi cảnh cụt đầu hoặc hao hao nhau
goc) node xom_no_code/dung.js $J goc "$O/goc" && node xom_no_code/dung.js $J dau "$O/goc/ds.json" && $PY xom_no_code/chon_goc.py "$O/goc" xom_no_code/${T}_goc.json && XN_TAM=$(dirname "$O") $PY xom_no_code/doi_trung.py $T && XN_TAM=$(dirname "$O") $PY xom_no_code/doi_gan.py $T && XN_TAM=$(dirname "$O") $PY xom_no_code/go_cap.py $T && node xom_no_code/dung.js $J lui ;;
soi) M=$O/soi_$(date +%s); mkdir -p "$M"; $PY - "$O/moc.json" <<'P' > "$M/l"
import json,sys
L=json.load(open(sys.argv[1]));n=len(L)
for a in range(3):print(','.join(map(str,L[a*n//3:(a+1)*n//3])))
P
  i=0; while read l; do i=$((i+1)); node xom_no_code/dung.js $J still $l "$M/$i" & done < "$M/l"; wait
  ls "$M"/*/*.jpg | split -l 24 - "$M/ds."; k=0; for f in "$M"/ds.*; do k=$((k+1)); montage $(cat $f) -tile 4x -geometry 480x270+3+3 "$M/p$k.jpg"; done
  set -- "$M"/p?.jpg; for c in a b c d; do [ $# -gt 0 ] || break; montage $1 $2 -tile 2x -geometry +3+3 -gravity north "$O/$c.jpg"; echo "$O/$c.jpg"; shift; [ $# -gt 0 ] && shift; done ;;
x) M=$O/x_$(date +%s); node xom_no_code/dung.js $J still $3 "$M"; montage "$M"/*.jpg -tile 3x -geometry 800x450+4+4 "$O/xx.jpg"; echo "$O/xx.jpg" ;;
ra) # góc phải chọn SAU lần sửa mã cuối, và không có lượt chọn góc nào đang chạy
  [ "xom_no_code/${T}_goc.json" -nt "$J" ] || { echo "CHƯA XUẤT: $J sửa sau lần chọn góc, chạy lại 'goc $T'"; exit 1; }
  pgrep -f "dung.js $J goc" > /dev/null && { echo "CHƯA XUẤT: đang chọn góc $T"; exit 1; }
  : > "$O/kiem.log"; ( nohup flock /tmp/xomno.khoa bash xom_no_code/tap.sh _ra $T > "$O/ra.log" 2>&1 & ) ;;
_ra) set -e; K=$O/khung; mkdir -p "$K" "$O/enc"; find "${K:?}" -maxdepth 1 -name '[0-9]*.jpg' -delete
  node xom_no_code/dung.js $J tieng "$O/tieng.json"; $PY xom_no_code/am_thanh.py $G/fm93-tap-$N-fenrir.mp3 "$O/am.wav" "$O/tieng.json"; node xom_no_code/dung.js $J video "$K"
  S=$(ls "$K" | wc -l); Q=$(( (S+3)/4 )); : > "$O/enc/l.txt"
  for i in 0 1 2 3; do ffmpeg -v error -y -framerate 24 -start_number $((i*Q)) -i "$K/%05d.jpg" -frames:v $Q -threads 1 -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p "$O/enc/p$i.mp4" & echo "file p$i.mp4" >> "$O/enc/l.txt"; done; wait
  ffmpeg -v error -y -f concat -safe 0 -i "$O/enc/l.txt" -i "$O/am.wav" -c:v copy -c:a aac -aac_pns 0 -b:a 192k -shortest -movflags +faststart "$V"; find "${K:?}" -maxdepth 1 -name '[0-9]*.jpg' -delete; bash xom_no_code/tap.sh _kiem $T > "$O/kiem.log" 2>&1 ;;
_kiem) $PY -I xom_no_code/kiem_nhay.py "$V" > "$O/k1" 2>&1 & ffmpeg -hide_banner -i "$V" -vn -af loudnorm=print_format=summary -f null - 2>&1 | grep "Input [IT]" > "$O/k2" & $PY xom_no_code/kiem_canh.py "$V" > "$O/k3" 2>&1 & wait
  cat "$O/k1" "$O/k2" "$O/k3" | cut -c1-600; ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$V"; echo "HẾT KIỂM $T" ;;
chot) grep -q "HẾT KIỂM" "$O/kiem.log" || { echo "chưa kiểm xong"; exit 1; }; D=$(ls $G/dang/*.mp4 | head -1); PY=$PY bash xom_no_code/giao.sh "$V" "$D" ;;
esac
