# bash xem.sh [tên cảnh regex] [tỷ lệ thời điểm] : tạo /tmp/x32.jpg
cd /tmp/hf/ep32; python3 - "$1" "${2:-.7}" > /tmp/x32.t <<'P'
import json,re,sys
print(','.join(str(round(q[1]+q[2]*float(f),2)) for q in json.load(open('timing.json'))['plan'] if re.search(sys.argv[1],q[3]) for f in sys.argv[2].split(',')))
P
rm -rf x32; node quay.cjs anh x32 $(cat /tmp/x32.t); n=$(ls x32|wc -l); c=${3:-7}; ffmpeg -v error -y -i x32/%03d.jpg -vf "scale=${4:-270}:-1,tile=${c}x$(( (n+c-1)/c ))" -frames:v 1 /tmp/x32.jpg; echo $n
