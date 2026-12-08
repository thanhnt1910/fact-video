import json,re,sys,difflib,subprocess,importlib
def norm(w):return re.sub(r'[^\w]','',w.lower())
JS,AS,first_n,plans=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4].split(',')
D=json.load(open(f'/home/claude/fact-video/ke-hoach/thu-giong-hai/{JS}_full.json'))
A=json.load(open(f'/home/claude/fact-video/assets/asr_tq/{AS}.json'))
aw=[(norm(w),s,e) for s,e,w in A if norm(w)]
sents=[];sv=[];sp=[]
for k,d in enumerate(D):
    for s in re.split(r'(?<=[.?!])\s+',d['text']):
        if s:sents.append(s);sv.append(k//5);sp.append(k)
sw=[];sid=[]
for i,s in enumerate(sents):
    for w in s.split():
        if norm(w):sw.append(norm(w));sid.append(i)
sm=difflib.SequenceMatcher(None,sw,[x[0] for x in aw],autojunk=False)
first={};last={}
for bl in sm.get_matching_blocks():
    for k in range(bl.size):
        i=sid[bl.a+k];j=bl.b+k;first.setdefault(i,aw[j][1]);last[i]=aw[j][2]
N=len(sents);st=[first.get(i) for i in range(N)];en=[last.get(i) for i in range(N)]
for i in range(N):
    if st[i] is None:
        p=max([j for j in range(i) if st[j] is not None],default=None);q=min([j for j in range(i+1,N) if st[j] is not None],default=None)
        a=en[p] if p is not None else 0.5;b=st[q] if q is not None else a+1
        st[i]=a+(b-a)*.05;en[i]=b-.05
print('matched',len(first),'/',N)
LEAD=0.9
TAGS=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else None
nv=max(sv)+1
cuts=[0]
for v in range(1,nv):
    i=min(j for j in range(N) if sv[j]==v);cuts.append((en[i-1]+st[i])/2)
dur=ffd=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'/home/claude/fact-video/assets/thu_giong_hai/puck/c{D[0]["n"]}.mp3'],capture_output=True,text=True).stdout)
cuts.append(dur)
print('cuts',[round(c,2) for c in cuts])
for v in range(nv):
    idx=[i for i in range(N) if sv[i]==v];c0=cuts[v];c1=cuts[v+1]
    tag=TAGS[v] if TAGS else first_n+v;out=f'/home/claude/fact-video/assets/thu_giong_hai/puck/t{tag}.mp3'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(c0),'-to',str(c1),'-i',f'/home/claude/fact-video/assets/thu_giong_hai/puck/c{D[0]["n"]}.mp3','-c:a','libmp3lame','-q:a','3',out],check=True)
    ss=[];
    for k,i in enumerate(idx):
        a=max(0,st[i]-c0-.06)+LEAD;b=en[i]-c0+.12+LEAD
        if k+1<len(idx):b=min(b,st[idx[k+1]]-c0-.06+LEAD)
        ss.append([round(a,3),round(max(b,a+.3),3),sents[i]])
    paras=[]
    for k in sorted(set(sp[i] for i in idx)):
        ii=[x for x,i in enumerate(idx) if sp[i]==k];paras.append({'s':ss[ii[0]][0],'e':ss[ii[-1]][1]})
    total=ss[-1][1]+3.0
    PLAN=importlib.import_module(plans[v]).PLAN
    sc=[]
    for i,(fi,name,p) in enumerate(PLAN):
        a=0 if i==0 else ss[fi][0];b=ss[PLAN[i+1][0]][0] if i+1<len(PLAN) else total
        sc.append({'a':round(a,3),'b':round(b,3),'scene':name,'p':p,'label':'','dark':0})
    json.dump({'scenes':sc,'sent':ss,'total':round(total,3),'paras':paras,'lead':LEAD},open(f'tl_r{tag}.json','w'),ensure_ascii=False)
    print(tag,len(ss),'sentences, dur',round(total,1))
