import json,sys,re
src,dst=sys.argv[1],sys.argv[2]
d=json.load(open(src));out=[]
NOCLOSE=re.compile(r'Verdict|Ask|Book|Doubt|Novel|Answer|Reply|Officer|Memorial')
for k,sc in enumerate(d['scenes']):
    dur=sc['b']-sc['a'];n=max(1,min(3,round(dur/4.6)))
    if NOCLOSE.search(sc['scene']) or dur<5.5: n=1
    pat=[('wide',1.0,1.1),('L',1.45,1.6),('R',1.45,1.6),('wide',1.12,1.0)]
    if n==1: cams=[{'k':'wide','z0':1.0,'z1':1.07}]
    else:
        seq=[('wide',1.0,1.07),('L',1.35,1.42),('R',1.35,1.42)][:n]
        cams=[{'k':a,'z0':b,'z1':c} for a,b,c in seq]
    for i in range(n):
        s=dict(sc);s['a']=round(sc['a']+dur*i/n,3);s['b']=round(sc['a']+dur*(i+1)/n,3);s['cam']=cams[i];s['u0']=i/n;s['u1']=(i+1)/n
        out.append(s)
d['scenes']=out;json.dump(d,open(dst,'w'),ensure_ascii=False)
print(len(d['scenes']),'shots')
