import json,re,os,sys
sys.path.insert(0,'.')
from plan_tq2 import PLAN
D=json.load(open('/home/claude/fact-video/ke-hoach/thu-giong-hai/tq1s_full.json'))
tp='/home/claude/fact-video/assets/thu_giong_hai/hai_dang_tq1s/thoi_luong.json'
TL=json.load(open(tp)) if os.path.exists(tp) else None
LEAD,GAP,OUT=1.0,0.8,3.0
t=LEAD;sent=[];paras=[]
for d in D:
    dur=float(TL[str(d['n'])]) if TL else len(d['text'].split())*.25
    ss=[s for s in re.split(r'(?<=[.?!])\s+',d['text']) if s]
    w=[len(s)+8 for s in ss];tot=sum(w);a=t
    for s,x in zip(ss,w):
        b=a+dur*x/tot;sent.append([round(a,3),round(b,3),s]);a=b
    paras.append({'s':round(t,3),'e':round(t+dur,3)});t+=dur+GAP
total=t-GAP+OUT
scenes=[]
for i,(f,l,sc,p) in enumerate(PLAN):
    a=sent[f][0];b=sent[l][1]
    if i+1<len(PLAN):b=sent[PLAN[i+1][0]][0]
    if i==0:a=0
    scenes.append({'a':round(a,3),'b':round(b,3),'scene':sc,'p':p,'label':'','dark':0})
scenes[-1]['b']=round(total,3)
json.dump({'scenes':scenes,'sent':sent,'total':round(total,3),'paras':paras},open('tl13.json','w'),ensure_ascii=False)
print(len(sent),len(scenes),round(total,2),'real' if TL else 'estimate')
