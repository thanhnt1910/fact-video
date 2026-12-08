import json,os,sys
n=int(sys.argv[1])
src=f'tl_r{n}c.json' if os.path.exists(f'tl_r{n}c.json') and n>=65 else f'tl_r{n}.json'
if n>=76: src=f'tl_r{n}c.json'
src_js=open('scenes_cn19.js').read()
import re
VM=eval('{'+re.search(r'const VM19=\{(.*?)\};',src_js).group(1).replace(':',':')+'}',{}) if False else None
m=re.search(r'const VM19=\{(.*?)\};',src_js).group(1)
VM={int(k):int(v) for k,v in (x.split(':') for x in m.split(','))}
d=json.load(open(src));S=d['scenes'];ok=VM[n]
sf=[['ding',0.35],['sparkle',0.4]] if ok else [['buzz',0.35]]
SE=d['sent'];qi=[k for k,s in enumerate(SE) if ('có thật không' in s[2])]
t0=SE[(qi[0] if qi else 1)+1][0]
for s in S:
    s.setdefault('p',{})
    if s['a']<t0+2.8 and s['b']>t0:s['p']['mkw']=[t0,ok]
mi=[i for i,s in enumerate(S) if s['a']<=t0<s['b']][0]
S[mi]['p']['sfx']=[x for x in (S[mi]['p'].get('sfx') or []) if isinstance(x,list)]+[[nm,round(o+t0-S[mi]['a'],2)] for nm,o in sf]
vi=[i for i,s in enumerate(S) if s['scene']==f'cnVerdict{n}']
rng=[(int(t0*24),int((t0+2.8)*24)+1)]
if vi:
    v=S[vi[0]];v.setdefault('p',{});v['p']['sfx']=[x for x in (v['p'].get('sfx') or []) if isinstance(x,list) and x[0] not in ('ding','sparkle','buzz')];rng.append((int(v['a']*24),int(v['b']*24)+1))
for s in S:
    if s['scene'] in ('cnHook100','cnThree100','cnUnify100'):s['cam']={'k':'wide','z0':1.0,'z1':1.04}
for s in S:s.setdefault('p',{})['nt']=1
json.dump(d,open('tl_mk.json','w'))
print(*[x for r in rng for x in r])
