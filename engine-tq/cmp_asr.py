import json,re,sys,difflib
def norm(w):return re.sub(r'[^\w]','',w.lower())
def run(n,tl):
    A=json.load(open(f'/home/claude/fact-video/assets/asr_tq/t{n}.json'));T=json.load(open(tl))
    aw=[(norm(w),s,e) for s,e,w in A if norm(w)]
    sw=[];sid=[]
    for i,(a,b,t) in enumerate(T['sent']):
        for w in t.split():
            if norm(w):sw.append(norm(w));sid.append(i)
    sm=difflib.SequenceMatcher(None,sw,[x[0] for x in aw],autojunk=False)
    m={}
    for bl in sm.get_matching_blocks():
        for k in range(bl.size):m[bl.a+k]=bl.b+k
    print(f'== tập {n}: audio last word end {aw[-1][2]:.1f}, sub total {T["total"]:.1f}, matched {len(m)}/{len(sw)}')
    first={};last={}
    for k,j in m.items():
        i=sid[k];first.setdefault(i,aw[j][1]);last[i]=aw[j][2]
    bad=0
    for i,(a,b,t) in enumerate(T['sent']):
        if i in first:
            ds=first[i]-a;de=last[i]-b
            flag='  <<<' if abs(ds)>0.6 or abs(de)>0.9 else ''
            if flag:bad+=1
            print(f'{i:2d} sub {a:5.1f}-{b:5.1f} asr {first[i]:5.1f}-{last[i]:5.1f} d={ds:+.1f}/{de:+.1f}{flag} {t[:30]}')
        else:print(f'{i:2d} sub {a:5.1f}-{b:5.1f} asr ? {t[:30]}')
    print('lệch:',bad)
for n,tl in [(3,'tl_b_puck.json'),(4,'tl_d_puck.json'),(5,'tl_e_puck.json'),(6,'tl_tq6_puck.json'),(7,'tl_tq7_puck.json'),(8,'tl_tq8_puck.json'),(9,'tl_tq9_puck.json'),(10,'tl_tq10_puck.json')]:
    run(n,tl)
