import json,sys,subprocess
n=int(sys.argv[1])
subprocess.run(['python3','mkmk.py',str(n)],stdout=subprocess.DEVNULL,check=True)
d=json.load(open('tl_mk.json'));T=int(d['total']*24)
names={f'cnAsk{n}',f'cnBook{n}',f'cnVerdict{n}',f'cnAsk{n}b'}
if n==100:names|={'cnHook100','cnThree100','cnUnify100'}
r=[(int(s['a']*24),min(T,int(s['b']*24)+1)) for s in d['scenes'] if s['scene'] in names]
r.sort();m=[]
for a,b in r:
    if m and a<=m[-1][1]:m[-1]=(m[-1][0],max(m[-1][1],b))
    else:m.append((a,b))
# mark window
t0=[s['p']['mkw'][0] for s in d['scenes'] if s['p'].get('mkw')][0]
print(' '.join(f'{a},{b}' for a,b in m))
