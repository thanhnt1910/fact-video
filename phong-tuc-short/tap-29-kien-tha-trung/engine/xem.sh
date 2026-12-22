# bash xem.sh [tên cảnh regex] [tỷ lệ thời điểm] : tạo /tmp/x31.jpg
cd /tmp/hf/ep31; python3 - "$1" "${2:-.7}" > /tmp/x31.t <<'P'
import json,re,sys
print(','.join(str(round(q[1]+q[2]*float(f),2)) for q in json.load(open('timing.json'))['plan'] if re.search(sys.argv[1],q[3]) for f in sys.argv[2].split(',')))
P
rm -rf x31; node quay.cjs anh x31 $(cat /tmp/x31.t); n=$(ls x31|wc -l); c=${3:-7}; ffmpeg -v error -y -i x31/%03d.jpg -vf "scale=${4:-270}:-1,tile=${c}x$(( (n+c-1)/c ))" -frames:v 1 /tmp/x31.jpg; echo $n
