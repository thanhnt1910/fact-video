"""Tự tìm cảnh quay thật trong kho Pixabay (chạy trên GitHub Actions, khóa PIXABAY_API_KEY).
  kho.py tim <thư mục tập>  đọc tim.json [[nhãn, từ khóa], ...] -> kho/ung_vien.json + kho/bang_N.jpg để soi
  kho.py tai <thư mục tập>  đọc cau_hinh.json, tải đúng các cảnh đã chọn về <tam>/clip, nhạc về <tam>/nhac"""
import io,json,os,sys,time,urllib.parse,urllib.request
def lay(u):
  for k in range(4):
    try:return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 stock-video-tool'}),timeout=90).read()
    except Exception as e:
      if k==3:raise SystemExit('LỖI tải '+u.split('?')[0]+' '+type(e).__name__+' '+str(getattr(e,'code','')))
      time.sleep(8*(k+1))
KHOA=os.environ.get('PIXABAY_API_KEY','').strip()
def api(**p):return json.loads(lay('https://pixabay.com/api/videos/?'+urllib.parse.urlencode(dict(key=KHOA,safesearch='true',**p))))
def tim(D):
  from PIL import Image,ImageDraw
  os.makedirs(D+'/kho',exist_ok=True);co={};H=[]
  for nhan,q in json.load(open(D+'/tim.json')):
    r=api(q=q,per_page=40,video_type='film');n=0;hang=[]
    for h in r['hits']:
      m=h['videos'].get('large') or {};m=m if m.get('url') else h['videos']['medium']
      if h['id'] in co or h['duration']<6 or min(m['width'],m['height'])<1080:continue
      co[h['id']]=dict(nhan=nhan,q=q,giay=h['duration'],w=m['width'],h=m['height'],tags=h['tags'],nguoi=h['user'],trang=h['pageURL'],url=m['url']);hang.append((h['id'],h['videos']['medium'].get('thumbnail') or h['videos']['tiny']['thumbnail']));n+=1
      if n==10:break
    print(nhan,'|',q,'| có',r['totalHits'],'| lấy',n,flush=True);H.append((q,hang));time.sleep(1)
  json.dump(co,open(D+'/kho/ung_vien.json','w'),ensure_ascii=False,indent=1)
  for b in range(0,len(H),6):
    o=Image.new('RGB',(2000,6*260));d=ImageDraw.Draw(o)
    for y,(q,hang) in enumerate(H[b:b+6]):
      d.text((4,y*260+2),q,fill='white')
      for x,(i,u) in enumerate(hang):
        im=Image.open(io.BytesIO(lay(u))).convert('RGB');im.thumbnail((198,225));o.paste(im,(x*200,y*260+16));d.text((x*200+2,y*260+245),f"{i} {co[i]['giay']}s",fill='yellow')
    o.save(f'{D}/kho/bang_{b//6+1}.jpg',quality=82)
def tai(D):
  C=json.load(open(D+'/cau_hinh.json'));T=C['tam'];U=json.load(open(D+'/kho/ung_vien.json'));os.makedirs(T+'/clip',exist_ok=True);os.makedirs(T+'/nhac',exist_ok=True)
  for f in [c[1] for c in C['canh']]+[C['ket'][0]]:
    r=api(id=f)['hits'][0]['videos'];m=r['large'] if r['large'].get('url') else r['medium']
    open(f'{T}/clip/{f}.mp4','wb').write(lay(m['url']));print('tải',f,m['width'],m['height'],flush=True);time.sleep(1)
  open(f"{T}/nhac/{C['nhac']}.mp3",'wb').write(lay(f"https://assets.mixkit.co/music/{C['nhac']}/{C['nhac']}.mp3"))
  with open(D+'/nguon.txt','w') as o:
    for f in [c[1] for c in C['canh']]+[C['ket'][0]]:o.write(f"{U[str(f)]['trang']} | {U[str(f)]['nguoi']} | https://pixabay.com/service/license-summary/\n")
    o.write(f"https://assets.mixkit.co/music/{C['nhac']}/{C['nhac']}.mp3 | https://mixkit.co/license/#musicFree\n")
if not KHOA:raise SystemExit('THIẾU KHÓA PIXABAY_API_KEY')
dict(tim=tim,tai=tai)[sys.argv[1]](sys.argv[2])
