# bash xem.sh [tên cảnh regex] [tỷ lệ thời điểm] : tạo /tmp/x33.jpg
cd /tmp/hf/ep33; python3 - "$1" "${2:-.7}" > /tmp/x33.t <<'P'
import json,re,sys
print(','.join(str(round(q[1]+q[2]*float(f),2)) for q in json.load(open('timing.json'))['plan'] if re.search(sys.argv[1],q[3]) for f in sys.argv[2].split(',')))
P
rm -rf x33; node quay.cjs anh x33 $(cat /tmp/x33.t); n=$(ls x33|wc -l); c=${3:-7}; ffmpeg -v error -y -i x33/%03d.jpg -vf "scale=${4:-270}:-1,tile=${c}x$(( (n+c-1)/c ))" -frames:v 1 /tmp/x33.jpg; echo $n
