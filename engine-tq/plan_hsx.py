import json,re,difflib,sys,math,subprocess
sys.path.insert(0,'/home/claude/ink')
from hs_data import EPS
k=int(sys.argv[1]);E=[e for e in EPS if e['k']==k][0]
S=[s for p in E['paras'] for s in p]
SH=[s for p in E.get('hparas',E['paras']) for s in p]
assert len(SH)==len(S)
pend=[];c=0
for p in E['paras']:c+=len(p);pend.append(c)
norm=lambda w:re.sub(r'[^\w]','',w.lower())
A=json.load(open(f'/home/claude/fact-video/assets/asr_tq/'+({101:'mpt1',102:'mpt10',103:'mpt13d',104:'mpt2d',105:'mpt19b',106:'mpt4c',107:'mpt20b',108:'mpt4v3',109:'mpt20v3',110:'mpt28v3',111:'mpt25v1',112:'mpt25v2b'}.get(k) or f'mhs{k}')+'.json'))
aw=[(norm(w),s,e) for s,e,w in A if norm(w)]
sw=[];sid=[]
for i,s in enumerate(S):
    for w in s.split():
        if norm(w):sw.append(norm(w));sid.append(i)
sm=difflib.SequenceMatcher(None,sw,[x[0] for x in aw],autojunk=False)
first={};last={}
for bl in sm.get_matching_blocks():
    for q in range(bl.size):
        i=sid[bl.a+q];j=bl.b+q;first.setdefault(i,aw[j][1]);last[i]=aw[j][2]
N=len(S);st=[first.get(i) for i in range(N)];en=[last.get(i) for i in range(N)]
for i in range(N):
    if st[i] is None:
        p=max([j for j in range(i) if st[j] is not None],default=None);q=min([j for j in range(i+1,N) if st[j] is not None],default=None)
        a=en[p] if p is not None else 0;b=st[q] if q is not None else a+1
        # chia theo số chữ
        st[i]=a+(b-a)*.05;en[i]=b-.05
LEAD=0.9
dur=aw[-1][2]+LEAD;T=round(dur+0.9,2)
sent=[[round(st[i]+LEAD,2),round(en[i]+LEAD+.05,2),SH[i]] for i in range(N)]
for i in range(N-1):
    if sent[i][1]>sent[i+1][0]-.03:sent[i][1]=round(sent[i+1][0]-.03,2)
# vùng mỗi câu: [bắt đầu, bắt đầu câu sau)
reg=[0.0]+[sent[i][0] for i in range(1,N)]+[T]
cnt=[max(1,math.ceil((reg[i+1]-reg[i])/(4.4 if k>=108 else 2.9))) for i in range(N)]
if k==108: cnt[12]=3
if len(sys.argv)==2:
    print('T',T,'matched',len(first),N,'tổng cảnh',sum(cnt))
    for i in range(N):print(i,cnt[i],round(reg[i+1]-reg[i],1),S[i])
    sys.exit()
SP=json.load(open(f'/home/claude/ink/specs/e{k}.json'))   # list theo câu: mỗi phần tử là list spec
assert len(SP)==N,(len(SP),N)
scenes=[];ids=[];flat=[]
for i in range(N):
    assert len(SP[i])==cnt[i],(i,len(SP[i]),cnt[i],S[i])
    d=(reg[i+1]-reg[i])/cnt[i]
    for j,sp in enumerate(SP[i]):
        a=reg[i]+j*d;b=reg[i]+(j+1)*d;assert b-a<=(4.6 if k>=108 else 3.0),(i,b-a)
        sp=dict(sp);sp['id']=f'e{k}s{len(flat)}';flat.append(sp)
        scenes.append({'a':round(a,3),'b':round(b,3),'scene':sp['id'],'p':{'nt':1},'label':'','dark':0,'cam':{'k':'wide','z0':1.0,'z1':1.06}})
        if k>=109:
            prev=flat[-2] if len(flat)>1 else None
            scenes[-1]['tr']=sp.get('tr') or ('cut' if prev and prev['o'][0]==sp['o'][0] else 'fade')
vi=pend[0]   # chỉ số câu đầu của đoạn 2 = câu "Có."/"Không có."
t0=sent[vi][0]
for sc in ([] if E.get('nomark') else scenes):
    if sc['a']<t0+2.8 and sc['b']>t0:sc['p']['mkw']=[round(t0,2),1 if E['ok'] else 0];sc['cam']={'k':'wide','z0':1.0,'z1':1.0}
    if sc['a']<=t0<sc['b']:sc['p'].setdefault('sfx',[]).append(['buzz' if not E['ok'] else 'ding',round(t0-sc['a'],2)])
paras=[];s0=0
for q in pend:paras.append({'s':sent[s0][0],'e':sent[q-1][1]});s0=q
json.dump({'title':E['title'],'labs':E.get('labs',[]),'src':E.get('src',''),'scenes':scenes,'sent':sent,'total':T,'paras':paras,'lead':LEAD},open(f'tl_hsx{k}.json','w'),ensure_ascii=False)
import os
ENV=('window.ENV='+open(f'env{k}.json').read()+';\n') if os.path.exists(f'env{k}.json') else ''
open('hsx_data.js','w').write(ENV+'HSX_SET('+json.dumps(flat,ensure_ascii=False)+');\nwindow.PT_HL='+json.dumps({f['id']:f.get('hl') for f in flat if f.get('hl')},ensure_ascii=False)+';\n')
print('ok',k,T,len(scenes),'mark',t0,'ok' if E['ok'] else 'sai')
