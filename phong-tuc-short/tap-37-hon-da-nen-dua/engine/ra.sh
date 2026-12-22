# render + ghép: bash ra.sh
cd "$(dirname "$0")"; F=$(python3 -c "import json;print(int(json.load(open('timing.json'))['total']*30))"); H=$((F/2)); (node quay.cjs phim p1.mp4 0 $H >r1 2>&1 & node quay.cjs phim p2.mp4 $H $F >r2 2>&1; wait)
ffmpeg -v error -y -f concat -i l.txt -i assets/voice.mp3 -i assets/bed.wav -filter_complex "[1:a]aresample=44100,adelay=250:all=1,apad[v];[2:a]pan=mono|c0=c0[b];[v][b]amix=inputs=2:duration=shortest:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -movflags +faststart -shortest out.mp4
ffprobe -v error -show_entries stream=codec_type,width,height,duration,nb_frames -of csv=p=0 out.mp4; ls -la out.mp4; grep LỖI r1 r2; rm -f p1.mp4 p2.mp4 r1 r2
rm -rf vv; mkdir vv; i=100; for t in $(python3 -c "
import json
for q in json.load(open('timing.json'))['plan']: print(round(q[1]+q[2]*.6,2))"); do ffmpeg -v error -ss $t -i out.mp4 -frames:v 1 -vf scale=220:-1 vv/$i.jpg; i=$((i+1)); done; ffmpeg -v error -y -i bia.jpg -vf scale=220:-1 vv/$i.jpg; n=$((i-99)); ffmpeg -v error -y -start_number 100 -i vv/%03d.jpg -vf tile=9x$(((n+8)/9)) -frames:v 1 /tmp/xx.jpg; rm -rf vv
