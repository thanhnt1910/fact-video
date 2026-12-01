# Ghép giọng đọc từng đoạn (đã nhận dạng) thành một file, cắt khoảng lặng đầu cuối, tạo bi1_timeline.json (mốc từng đoạn và từng chữ)
import json,subprocess,numpy as np,sys,os,re,difflib
MA=os.environ.get('BI','bi1');SR=24000
d=json.load(open(f'ke-hoach/thu-giong-hai/{MA}_full.json'));asr=json.load(open(f'phim_ban_do/asr_{MA}.json'))
def wav(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
out=[];T=0.;TL=[];lead=.06;tail=.10
for i,x in enumerate(d):
    n=str(x['n']);w=asr[n]
    y=wav(f'assets/thu_giong_hai/'+os.environ.get('VOICE_DIR','rasalgethi')+f'/{n}.mp3')
    nz=lambda q:re.sub(r'[^\w\s]','',q.lower()).split()
    if difflib.SequenceMatcher(None,nz(x['text']),nz(' '.join(t[0] for t in w))).ratio()<.8:
        # nhận dạng sai đoạn này: lấy phần có tiếng thật, chia đều mốc theo chữ của lời kể
        idx=np.where(np.abs(y)>.02)[0];t0=idx[0]/SR;t1=idx[-1]/SR;tk=x['text'].split();L=t1-t0
        w=[[c,round(t0+i*L/len(tk),3),round(t0+(i+1)*L/len(tk),3)] for i,c in enumerate(tk)];print('mốc chia đều',n)
    a=max(0,w[0][1]-lead);e=w[-1][2]+tail
    seg=y[int(a*SR):int(e*SR)]
    TL.append({'n':x['n'],'doan':x['doan'],'text':x.get('hien',x['text']),'t0':round(T+lead,3),'t1':round(T+(w[-1][2]-a),3),'words':[[t[0],round(T+t[1]-a,3),round(T+t[2]-a,3)] for t in w]})
    out.append(seg);T+=len(seg)/SR
    nxt=d[i+1]['doan'] if i+1<len(d) else None
    g=.28 if nxt==x['doan'] else .8
    if i+1==len(d): g=1.2
    out.append(np.zeros(int(g*SR),np.float32));T+=g
y=np.concatenate(out)
json.dump({'tong':round(T,3),'doan':TL},open(f'phim_ban_do/{MA}_timeline.json','w'),ensure_ascii=False)
pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-c:a','aac','-b:a','128k',f'assets/thu_giong_hai/{MA}_voice.m4a'],stdin=subprocess.PIPE)
pr.stdin.write((np.clip(y,-1,1)*32767).astype(np.int16).tobytes());pr.stdin.close();pr.wait();print('tổng',round(T,1),'s',len(TL),'đoạn')
