import json,sys,urllib.request,urllib.parse,os,re
API='https://commons.wikimedia.org/w/api.php'
UA={'User-Agent':'nguoigacsu-bot/1.0 (https://github.com/thanhnt1910/fact-video)'}
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
def api(**p):
    p['format']='json';return json.loads(get(API+'?'+urllib.parse.urlencode(p)))
_L=open('ke-hoach/thu-giong-hai/lay_anh.txt').read().splitlines();_H=_L[0].split();BIX=_H[1] if len(_H)>1 else 'bi1'
out=f'assets/tu_lieu/{BIX}/ung_vien';os.makedirs(out,exist_ok=True)
Q=[l.strip() for l in _L[1:] if l.strip()]
mp=f'assets/tu_lieu/{BIX}/ung_vien.json'
man=json.load(open(mp)) if os.path.exists(mp) else []
for q in Q:
    r=api(action='query',list='search',srsearch=q,srnamespace=6,srlimit=6)
    for s in r['query']['search']:
        t=s['title']
        try:
            i=api(action='query',titles=t,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=1100)['query']['pages']
            ii=list(i.values())[0]['imageinfo'][0]
            em=ii.get('extmetadata',{})
            fn=re.sub(r'[^A-Za-z0-9._-]','_',t[5:])[:70]
            if not fn.lower().endswith(('.jpg','.jpeg','.png')): fn+='.jpg'
            open(f'{out}/{fn}','wb').write(get(ii.get('thumburl') or ii['url']))
            man.append(dict(q=q,title=t,file=fn,w=ii['width'],h=ii['height'],lic=em.get('LicenseShortName',{}).get('value'),artist=re.sub('<[^>]+>','',em.get('Artist',{}).get('value',''))[:80],date=re.sub('<[^>]+>','',em.get('DateTimeOriginal',{}).get('value',''))[:60],url=ii.get('descriptionurl')))
            print('ok',t)
        except Exception as ex: print('lỗi',t,ex)
json.dump(man,open(mp,'w'),ensure_ascii=False,indent=1)
