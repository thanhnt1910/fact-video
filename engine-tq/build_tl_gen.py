import json,re,subprocess,sys
V,JS,CH,PM,TAG=sys.argv[1:6]
D=json.load(open('/home/claude/fact-video/ke-hoach/thu-giong-hai/'+JS+'_full.json'))
f='/home/claude/fact-video/assets/thu_giong_hai/'+V+'/'+CH+'.mp3'
out=subprocess.run(['ffmpeg','-i',f,'-af','silencedetect=noise=-35dB:d=0.18','-f','null','-'],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',out)];en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',out)]
gaps=[(a+b)/2 for a,b in zip(st,en)]
S0=en[0] if st[0]<0.5 else 0.05;S1=st[-1] if st[-1]>20 else 0
ss=[];pi=[]
for k,d in enumerate(D):
    for s in re.split(r'(?<=[.?!])\s+',d['text']):
        if s:ss.append(s);pi.append(k)
w=[len(s)+6 for s in ss];tot=sum(w);c=0;bounds=[S0]
for x in w[:-1]:
    c+=x;est=S0+(S1-S0)*c/tot
    g=min(gaps,key=lambda y:abs(y-est));bounds.append(g if abs(g-est)<1.5 else est)
for kv in (sys.argv[6].split(',') if len(sys.argv)>6 else []):
    k,v=kv.split('=');bounds[int(k)]=float(v)
bounds.append(S1)
LEAD=1.0-S0+0.0
sent=[[round(bounds[i]+LEAD,3),round(bounds[i+1]+LEAD-.12,3),s] for i,s in enumerate(ss)]
paras=[]
for k in range(len(D)):
    idx=[i for i,p in enumerate(pi) if p==k];paras.append({'s':sent[idx[0]][0],'e':sent[idx[-1]][1]})
total=sent[-1][1]+3.0
import importlib;PLAN=importlib.import_module(PM).PLAN
scenes=[]
for i,(fi,sc,p) in enumerate(PLAN):
    a=sent[fi][0];b=sent[PLAN[i+1][0]][0] if i+1<len(PLAN) else total
    if i==0:a=0
    scenes.append({'a':round(a,3),'b':round(b,3),'scene':sc,'p':p,'label':'','dark':0})
json.dump({'scenes':scenes,'sent':sent,'total':round(total,3),'paras':paras,'lead':LEAD},open('tl_'+TAG+'_'+V+'.json','w'),ensure_ascii=False)
print(round(total,2),[round(b,1) for b in bounds]);print(*[round(x,1) for x in gaps]);[print(s[0],s[2][:40]) for s in sent]
