# Ghép âm thanh bản hỏi đáp tm29: người kể (2 nửa đọc liền) cắt theo đoạn, chèn câu hỏi người nghe; xuất tm29h_timeline.json và tm29h.m4a
import json,re,subprocess,numpy as np,sys,os
MA=os.environ.get('HD','hd1');C=json.load(open(f'ke-hoach/hoi-dap/{MA}.json'))
d=json.load(open(C['ke_json']));q=json.load(open(C['nghe_json']));asr=json.load(open(C['asr']))
norm=lambda w:re.sub(r'[^\wÀ-ỹ]','',w.lower())
SR=24000
def wav(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
half=[(k,d[a:b],p) for k,a,b,p in C['halves']]
# 1) mốc đầu/cuối từng đoạn người kể (căn theo chữ đầu, đoạn cuối căn theo chữ cuối)
P={}
import difflib
for key,L,_ in half:
    w=asr[str(key)];nw=[norm(x[0]) for x in w];sw=[];own=[]
    for x in L:
        for t in x['text'].split(): sw.append(norm(t));own.append(x['n'])
    mp=[None]*len(sw)
    for m in difflib.SequenceMatcher(None,sw,nw,autojunk=False).get_matching_blocks():
        for k in range(m.size): mp[m.a+k]=m.b+k
    # điền chỗ chưa khớp: gần nhất phía trước/sau
    last=None
    for i in range(len(mp)):
        if mp[i] is None: continue
        last=i
    first={}
    for i,n in enumerate(own): first.setdefault(n,i);
    lastw={};[lastw.__setitem__(n,i) for i,n in enumerate(own)]
    def near(i,dr):
        j=i
        while 0<=j<len(mp):
            if mp[j] is not None: return mp[j]-(j-i)*(-1 if False else 1) if dr else mp[j]
            j+=dr
        return None
    for x in L:
        n=x['n'];i0=first[n];i1=lastw[n]
        s0=next((mp[j] for j in range(i0,i1+1) if mp[j] is not None),None);e0=next((mp[j] for j in range(i1,i0-1,-1) if mp[j] is not None),None)
        if s0 is None or e0 is None: print('KHÔNG KHỚP',n);continue
        P[n]=(key,w[s0][1],w[e0][2])
# 2) cắt điểm chuyển giữa các đoạn = giữa cuối đoạn trước và đầu đoạn sau (cùng nửa)
ns=[x['n'] for x in d];cut={}
for i,n in enumerate(ns):
    key,a,e=P[n]
    if i+1<len(ns) and P[ns[i+1]][0]==key: cut[n]=(e+P[ns[i+1]][1])/2
    else: cut[n]=None
audio={k:wav(p) for k,_,p in half};qa={x['n']:wav(f"{C['nghe_dir']}/{x['n']}.mp3") for x in q}
ins={x['sau']:x['n'] for x in q};GAP=int(.38*SR);out=[];T=0.;TL=[]
prev={k:0. for k,_,_ in half};cur=None
for n in ns:
    key,a,e=P[n];seg0=prev[key] if cur==key else (0. if prev[key]==0. else prev[key]);cur=key
    c=cut[n] if cut[n] is not None else len(audio[key])/SR
    s=audio[key][int(prev[key]*SR):int(c*SR)];st=T+(a-prev[key]);en=T+(e-prev[key])
    TL.append({'n':n,'tu':'ke','bat_dau':round(st,3),'ket_thuc':round(en,3),'text':next(x.get('hien',x['text']) for x in d if x['n']==n)})
    out.append(s);T+=len(s)/SR;prev[key]=c
    if n in ins:
        out.append(np.zeros(GAP,np.float32));T+=GAP/SR;qq=qa[ins[n]];qt=next(x['text'] for x in q if x['n']==ins[n])
        TL.append({'n':ins[n],'tu':'nghe','bat_dau':round(T,3),'ket_thuc':round(T+len(qq)/SR,3),'text':qt});out.append(qq);T+=len(qq)/SR
        out.append(np.zeros(GAP,np.float32));T+=GAP/SR
y=np.concatenate(out);json.dump({'tong':round(T,3),'doan':TL},open('phim_ban_do/%s_timeline.json'%MA+'','w'),ensure_ascii=False,indent=1)
pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-c:a','aac','-b:a','128k',C['am']],stdin=subprocess.PIPE)
pr.stdin.write((np.clip(y,-1,1)*32767).astype(np.int16).tobytes());pr.stdin.close();pr.wait();print('tổng',round(T,1),'s',len(TL),'đoạn')
