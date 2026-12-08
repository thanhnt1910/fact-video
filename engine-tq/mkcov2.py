import json,subprocess,shutil
from hs_data import EPS
for e in EPS:
    k=e['k'];tl=json.load(open(f'tl_hsx{k}.json'));pend=len(e['paras'][0])
    t0=tl['sent'][pend-1][0];sc=[s for s in tl['scenes'] if s['a']<=t0+.5<s['b']][0];tm=(sc['a']+sc['b'])/2
    subprocess.run(['python3','plan_hsx.py',str(k),'go'],check=True,capture_output=True)
    subprocess.run(['python3','assemble_hs.py'],check=True,capture_output=True,env={**__import__('os').environ,'ENDT':e['card']})
    tl['sent']=[];json.dump(tl,open('tl13.json','w'))
    subprocess.run(['python3','render13.py',str(8300+k),'prev',str(round(tm,2))],check=True,capture_output=True)
    shutil.copy('fr13/p0000.jpg',f'/tmp/q{k}.jpg');print(k,round(tm,1))
