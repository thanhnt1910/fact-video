# bash xom_no_code/giao.sh <video.mp4> <nơi lưu>: CỔNG GIAO VIDEO. Chỉ chép vào thư mục đăng khi kiem_canh.py sạch (không nháy, không chen ngắn, không trùng cảnh). PY = python có numpy
PY=${PY:-python3}; "$PY" "$(dirname "$0")/kiem_canh.py" "$1" || { echo "KHÔNG GIAO: video còn lỗi hình, sửa xong mới chép được"; exit 1; }
mkdir -p "$(dirname "$2")" && cp "$1" "$2" && echo "ĐÃ CHÉP $2"
