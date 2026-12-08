import json,sys,subprocess,re
n=int(sys.argv[1])
subprocess.run(['python3','mkmk.py',str(n)],stdout=subprocess.DEVNULL,check=True)
d=json.load(open('tl_mk.json'));T=int(d['total']*24)
tk=json.load(open('tickscenes.json')).get(str(n),[])
r=[(int(s['a']*24),min(T,int(s['b']*24)+1)) for s in d['scenes'] if re.match(r'cnBook',s['scene']) or s['scene'] in tk]
r.sort();m=[]
for a,b in r:
    if m and a<=m[-1][1]:m[-1]=(m[-1][0],max(m[-1][1],b))
    else:m.append((a,b))
print(' '.join(f'{a},{b}' for a,b in m))
