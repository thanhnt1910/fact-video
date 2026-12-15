# python3 mk_env.py <k> <tên mp3>: đường bao âm lượng giọng đọc (24 khung/giây, lệch LEAD) cho miệng nhép
import subprocess,wave,struct,json,math,sys
k,au=sys.argv[1],sys.argv[2];LEAD=0.9
subprocess.run(f"ffmpeg -y -v error -i /home/claude/fact-video/assets/thu_giong_hai/puck/{au}.mp3 -ar 8000 -ac 1 /tmp/venv.wav",shell=True,check=True)
w=wave.open('/tmp/venv.wav');n=w.getnframes();d=struct.unpack('<%dh'%n,w.readframes(n));step=8000//24
E=[math.sqrt(sum(x*x for x in d[i:i+step])/step) for i in range(0,n-step,step)]
q=sorted(E)[int(len(E)*.95)];E=[0]*int(LEAD*24)+[round(min(1,e/q),2) for e in E]
json.dump(E,open(f'env{k}.json','w'));print(len(E)/24)
