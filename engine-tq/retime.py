import json,re,sys,difflib,importlib
def norm(w):return re.sub(r'[^\w]','',w.lower())
n,tlin,pm,tlout=sys.argv[1:5]
A=json.load(open(f'/home/claude/fact-video/assets/asr_tq/t{n}.json'));T=json.load(open(tlin))
aw=[(norm(w),s,e) for s,e,w in A if norm(w)]
sw=[];sid=[]
for i,(a,b,t) in enumerate(T['sent']):
    for w in t.split():
        if norm(w):sw.append(norm(w));sid.append(i)
sm=difflib.SequenceMatcher(None,sw,[x[0] for x in aw],autojunk=False)
first={};last={}
for bl in sm.get_matching_blocks():
    for k in range(bl.size):
        i=sid[bl.a+k];j=bl.b+k;first.setdefault(i,aw[j][1]);last[i]=aw[j][2]
S=T['sent'];N=len(S)
st=[first.get(i) for i in range(N)];en=[last.get(i) for i in range(N)]
for i in range(N):
    if st[i] is None:
        p=max([j for j in range(i) if st[j] is not None],default=None);q=min([j for j in range(i+1,N) if st[j] is not None],default=None)
        a=en[p] if p is not None else 0.8;b=st[q] if q is not None else a+1
        st[i]=a+(b-a)*0.05;en[i]=b-0.05
new=[]
for i in range(N):
    a=max(0,st[i]-0.06);b=en[i]+0.12
    if i+1<N:b=min(b,st[i+1]-0.06)
    new.append([round(a,3),round(max(b,a+.3),3),S[i][2]])
T['sent']=new
paras=[];k=0
# giữ ranh đoạn theo số câu mỗi đoạn cũ
for p in T['paras']:
    idx=[i for i,s in enumerate(S) if p['s']-1e-3<=s[0]<=p['e']+1e-3]
    paras.append({'s':new[idx[0]][0],'e':new[idx[-1]][1]})
T['paras']=paras
PLAN=importlib.import_module(pm).PLAN
sc=[]
for i,(fi,name,p) in enumerate(PLAN):
    a=0 if i==0 else new[fi][0]
    b=new[PLAN[i+1][0]][0] if i+1<len(PLAN) else T['total']
    sc.append({'a':round(a,3),'b':round(b,3),'scene':name,'p':p,'label':'','dark':0})
T['scenes']=sc
json.dump(T,open(tlout,'w'),ensure_ascii=False)
print(n,'ok',sum(1 for i in range(N) if i in first),'/',N)
