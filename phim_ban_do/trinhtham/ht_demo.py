# Bản thử hình ảnh "Hồ sơ bí ẩn thế giới": bảng điều tra, thẻ nguồn, hàng giả thuyết bị gạch. Chữ giữ chỗ, chưa có lời kể.
# Chạy: python ht_demo.py render out.mp4 f0 f1 | tong | sfx out.wav
import numpy as np,cv2,sys,os,math,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,FPS,DUR=1080,1920,24,25.5
NF=int(DUR*FPS);R=os.environ.get('RAIZ','.')+'/'
MONO=R+'assets/fonts/Lora-Variable.ttf';OSW=R+'assets/bia/fonts/Oswald.ttf';BVN=R+'assets/bia/fonts/BeVietnamPro-Bold.ttf'
def fo(p,s,v=None):
    f=ImageFont.truetype(p,s)
    if v:
        try: f.set_variation_by_axes([v])
        except Exception: pass
    return f
INK=(34,28,24,255);RED=(176,28,28,255);GOLD=(236,190,90,255);PAPER=(226,214,188)
EV=[]  # sự kiện âm thanh (t,loại)
class Ty:
    def __init__(s,text,t0,cps=14,kind='type'): s.text,s.t0,s.cps,s.kind=text,t0,cps,kind
    def n(s,t): return max(0,min(len(s.text),int((t-s.t0)*s.cps)+ (1 if t>=s.t0 else 0)))
    def events(s):
        for i,c in enumerate(s.text):
            if c!=' ': EV.append((s.t0+i/s.cps,s.kind))
def ease(u): u=min(1,max(0,u));return u*u*(3-2*u)
# ---------- nền bàn và đèn
rng=np.random.default_rng(3)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
noise=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),1.2)
BASE=np.stack([46+noise*4,52+noise*4,46+noise*4],-1)+np.array([0,0,0],np.float32)
def lamp(t):
    fl=1+.03*math.sin(t*23)+.02*math.sin(t*7.3)
    cx,cy=260,-80;d=np.sqrt(((xx-cx)/950)**2+((yy-cy)/1500)**2)
    return (.30+1.0*np.clip(1-d,0,1)**1.3)[...,None]*fl
DUST=[(rng.uniform(0,W),rng.uniform(0,H),rng.uniform(.3,1),rng.uniform(5,25),rng.uniform(0,6.28)) for _ in range(110)]
# ---------- thẻ giấy
def paper(w,h,seed):
    r=np.random.default_rng(seed);n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),1.5)*5
    a=np.stack([PAPER[0]+n,PAPER[1]+n,PAPER[2]+n],-1).astype(np.float32)
    for _ in range(3):
        cx_,cy_=int(r.uniform(0,w)),int(r.uniform(0,h));rad=max(8,int(r.uniform(.12,.3)*min(w,h)))
        m_=np.zeros((h,w),np.float32);cv2.circle(m_,(cx_,cy_),rad,1.0,-1);m_=cv2.GaussianBlur(m_,(0,0),rad*.45)*r.uniform(.06,.14)
        a=a*(1-m_[...,None]*np.array([.12,.30,.55],np.float32))
    fy=int(h*r.uniform(.35,.65));a[fy:fy+2]*=.93;a[fy+2:fy+4]*=1.04
    a=np.clip(a,0,255).astype(np.uint8)
    im=Image.fromarray(a).convert('RGBA');d=ImageDraw.Draw(im);d.rectangle((0,0,w-1,h-1),outline=(120,100,70,255),width=3);return im
def ct(d,w,y,txt,f,col):
    d.text(((w-d.textlength(txt,font=f))/2,y),txt,font=f,fill=col)
def silhouette(d,cx,cy,s,col=(70,62,56,255)):
    d.ellipse((cx-.55*s,cy-1.1*s,cx+.55*s,cy+.05*s),fill=col);d.pieslice((cx-1.3*s,cy+.15*s,cx+1.3*s,cy+2.7*s),180,360,fill=col)
PH={}
def photo(path,bw,bh,fy):
    k=(path,bw,bh,fy)
    if k in PH: return PH[k]
    im=Image.open(path).convert('RGB');sc=max(bw/im.width,bh/im.height);im=im.resize((int(im.width*sc)+1,int(im.height*sc)+1),Image.LANCZOS)
    y0=int(max(0,min(im.height-bh,fy*im.height-bh/2)));x0=(im.width-bw)//2;im=im.crop((x0,y0,x0+bw,y0+bh))
    a=np.asarray(im).astype(np.float32);a=a*.92+np.array([14,10,4],np.float32)  # hơi ngả sepia
    PH[k]=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert('RGBA');return PH[k]
CACHE={}
def card(spec,t):
    w,h=spec['w'],spec['h'];cnt=tuple(r['ty'].n(t) if 'ty' in r else 0 for r in spec['rows']);bar=tuple(1 if ('bar' in r and t>=r['bar']) else 0 for r in spec['rows'])
    key=(spec['id'],cnt,bar)
    if key in CACHE: return CACHE[key]
    im=paper(w,h,spec['seed']);d=ImageDraw.Draw(im)
    if spec.get('dark'):
        im=Image.new('RGBA',(w,h),tuple(spec['dark']));d=ImageDraw.Draw(im);d.rectangle((0,0,w-1,h-1),outline=(214,172,84,255),width=3)
    if spec.get('img'):
        d.rectangle((24,24,w-24,24+spec['sil']),fill=(30,28,24,255));ph=photo(spec['img'][0],w-48,spec['sil'],spec['img'][1]);im.paste(ph,(24,24))
        d=ImageDraw.Draw(im);d.rectangle((24,24,w-24,24+spec['sil']),outline=(90,76,56,255),width=2)
    elif spec.get('sil'):
        d.rectangle((24,24,w-24,24+spec['sil']),fill=(168,156,132,255),outline=(90,76,56,255),width=2);silhouette(d,w/2,24+spec['sil']*.45,spec['sil']*.2)
    for r,c in zip(spec['rows'],cnt):
        f=r['font'];txt=r['ty'].text[:c]
        if r.get('center'): ct(d,w,r['y'],txt,f,r['col'])
        else: d.text((r.get('x',34),r['y']),txt,font=f,fill=r['col'])
    for r,b in zip(spec['rows'],bar):
        if b: d.rectangle((r.get('barx',26),r['y']-4,w-26,r['y']+r['font'].size+8),fill=(14,12,10,255))
    if not spec.get('dark'): d.ellipse((w/2-13,-2,w/2+13,24),fill=(160,20,20,255));d.ellipse((w/2-7,3,w/2-1,9),fill=(240,150,140,255))
    ang=spec['tilt'];m=cv2.getRotationMatrix2D((w/2,h/2),ang,1.0);cw,ch=int(w*1.12)+20,int(h*1.12)+20
    m[0,2]+=(cw-w)/2;m[1,2]+=(ch-h)/2
    arr=cv2.warpAffine(np.asarray(im),m,(cw,ch),flags=cv2.INTER_LINEAR,borderValue=(0,0,0,0))
    a=arr[...,3].astype(np.float32)/255;sh=cv2.GaussianBlur(a,(0,0),12)*.65
    out=(arr[...,:3].astype(np.float32),a,sh)
    if len(CACHE)>40: CACHE.clear()
    CACHE[key]=out;return out
def put(S,spec,t,t0,dy0=-140,glow=0):
    if t<t0: return
    u=ease((t-t0)/.45);rgb,a,sh=card(spec,t);ch,cw=a.shape;x=int(spec['cx']-cw/2);y=int(spec['cy']-ch/2+dy0*(1-u))
    if y<-ch or y>H: return
    y0,y1,x0,x1=max(0,y),min(H,y+ch),max(0,x),min(W,x+cw)
    if y1<=y0 or x1<=x0: return
    sy,sx=y0-y,x0-x;sh2=sh[sy:sy+y1-y0,sx:sx+x1-x0][...,None]*u;sub=S[y0:y1,x0:x1];sub*=1-sh2*np.ones((1,1,3),np.float32)*.9
    al=a[sy:sy+y1-y0,sx:sx+x1-x0][...,None]*u;sub[:]=sub*(1-al)+rgb[sy:sy+y1-y0,sx:sx+x1-x0]*al
    if glow>0:
        ring=cv2.dilate((a*255).astype(np.uint8),np.ones((21,21),np.uint8))-cv2.erode((a*255).astype(np.uint8),np.ones((3,3),np.uint8))
        g=cv2.GaussianBlur(ring.astype(np.float32)/255,(0,0),9)[sy:sy+y1-y0,sx:sx+x1-x0][...,None]*glow
        sub[:]=sub+g*np.array([90,160,230],np.float32)*.9  # RGB vàng ấm (BGR không dùng): R lớn
# ---------- dấu LOẠI
def stamp_img(txt,fs=110):
    f=fo(OSW,fs,700);tw=int(f.getlength(txt))+60;th=fs+50;im=Image.new('RGBA',(tw+20,th+20),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle((10,10,tw+10,th+10),radius=14,outline=RED,width=9);d.text((40,10+20),txt,font=f,fill=RED)
    m=cv2.getRotationMatrix2D((im.width/2,im.height/2),14,1.0);return cv2.warpAffine(np.asarray(im),m,im.size,borderValue=(0,0,0,0))
STAMP=None
def draw_stamp(S,cx,cy,t,t0):
    global STAMP
    if t<t0: return
    if STAMP is None: STAMP=stamp_img('LOẠI')
    u=(t-t0)/.16;sc=1+1.2*max(0,1-u) if u<1 else 1;a0=min(1,u*2)*.9
    s=cv2.resize(STAMP,None,fx=sc,fy=sc,interpolation=cv2.INTER_LINEAR);h,w=s.shape[:2];x,y=int(cx-w/2),int(cy-h/2)
    y0,y1,x0,x1=max(0,y),min(H,y+h),max(0,x),min(W,x+w)
    if y1<=y0 or x1<=x0: return
    ss=s[y0-y:y1-y,x0-x:x1-x];al=(ss[...,3:4].astype(np.float32)/255)*a0;sub=S[y0:y1,x0:x1];sub[:]=sub*(1-al)+ss[...,:3].astype(np.float32)*al
def line_pts(a,b,p,sag=36):
    pts=[];
    for i in range(21):
        u=i/20*p;x=a[0]+(b[0]-a[0])*u;y=a[1]+(b[1]-a[1])*u+sag*math.sin(math.pi*u)*(1 if True else 0);pts.append((int(x),int(y)))
    return pts
# ---------- bố cục
FH=fo(OSW,44,700);FM=fo(BVN,32);FMs=fo(BVN,27);FMb=fo(BVN,38)
NOB=dict(id='nob',cx=300,cy=560,w=400,h=520,tilt=-4,seed=1,sil=290,rows=[dict(ty=Ty('ODA NOBUNAGA',4.3,16),font=fo(OSW,40,700),col=INK,y=345,center=1),dict(ty=Ty('chết tại Honnō-ji',4.9,14),font=FMs,col=(90,30,30,255),y=415,center=1)])
MIT=dict(id='mit',cx=770,cy=540,w=400,h=520,tilt=3.5,seed=2,sil=290,rows=[dict(ty=Ty('AKECHI MITSUHIDE',4.9,16),font=fo(OSW,40,700),col=INK,y=345,center=1),dict(ty=Ty('ra lệnh tấn công',5.5,14),font=FMs,col=(90,30,30,255),y=415,center=1)])
MOT=dict(id='mot',cx=540,cy=1210,w=920,h=400,tilt=-1.2,seed=3,rows=[
 dict(ty=Ty('ĐỘNG CƠ',6.6,14),font=fo(OSW,50,700),col=INK,y=26,center=1),
 dict(ty=Ty('Diễn biến ............. có',7.0,22),font=FM,col=INK,y=118),
 dict(ty=Ty('Người ra lệnh .......... có',7.9,22),font=FM,col=INK,y=190),
 dict(ty=Ty('Lý do ................. ghi trong nguồn?',8.8,22),font=FM,col=INK,y=262,bar=9.6)])
def lcard(i,head,sub,t0,hs):
    return dict(id=f'l{i}',cx=[300,780,300,780][i],cy=[600,600,1130,1130][i],w=440,h=470,tilt=[-2,2,2.2,-1.6][i],seed=10+i,sil=190,rows=[
      dict(ty=Ty(head,t0,16),font=fo(OSW,hs,700),col=INK,y=232,center=1),dict(ty=Ty(sub,t0+.5,22),font=FMs,col=(70,48,36,255),y=312,center=1)])
LN=[lcard(0,'OÁN HẬN','nguồn viết sau',11.4,40),lcard(1,'THAM VỌNG','suy từ chỗ trống',11.8,40),lcard(2,'HẮC MẠC','thiếu chứng cứ',12.2,40),lcard(3,'ĐỔI CHÍNH SÁCH','thư cùng thời',12.6,34)]
CAL=[dict(id='c1',cx=300,cy=820,w=420,h=520,tilt=-2,seed=21,rows=[dict(ty=Ty('2',21.3,5),font=fo(OSW,200,700),col=INK,y=60,center=1),dict(ty=Ty('THÁNG 6',21.3,16),font=fo(OSW,52,700),col=RED,y=300,center=1),dict(ty=Ty('Mitsuhide ra tay',21.6,18),font=FMs,col=INK,y=390,center=1)]),
     dict(id='c2',cx=780,cy=820,w=420,h=520,tilt=2,seed=22,rows=[dict(ty=Ty('3',22.1,5),font=fo(OSW,200,700),col=INK,y=60,center=1),dict(ty=Ty('THÁNG 6',22.1,16),font=fo(OSW,52,700),col=RED,y=300,center=1),dict(ty=Ty('quân ra Shikoku',22.4,18),font=FMs,col=INK,y=390,center=1)])]
CAPS=[(Ty('Người ra tay đã rõ.',4.4,18),None),(Ty('Người chết đã rõ.',5.7,18),None)]
def tx(S,txt,f,x,y,col,center=True,sc=1.0,al=1.0):
    im=Image.new('RGBA',(W,int(f.size*1.6)),(0,0,0,0));d=ImageDraw.Draw(im);w=d.textlength(txt,font=f);d.text(((W-w)/2 if center else x,4),txt,font=f,fill=col,stroke_width=3,stroke_fill=(8,8,8,255))
    a=np.asarray(im,np.float32)/255;h=a.shape[0];y0=int(y);
    if y0+h>H: return
    sub=S[y0:y0+h];al_=a[...,3:4]*al;sub[:]=sub*(1-al_)+a[...,:3]*255*al_
# lịch chữ chạy
TY=[]  # (Ty,font,y,col,fadeout_t)
def T(txt,t0,cps,f,y,col,t1=None): ty=Ty(txt,t0,cps);TY.append((ty,f,y,col,t1));return ty
T('HỒ SƠ SỐ 01',.6,12,fo(OSW,92,700),800,(236,230,214,255),3.4)
T('ĐÊM 1 RẠNG 2.6.1582',1.7,20,FMb,930,(214,200,168,255),3.4)
T('KINH ĐÔ · HONNŌ-JI',2.5,22,FMs,1000,(170,156,128,255),3.4)
T('Người ra tay đã rõ. Người chết đã rõ.',4.6,26,fo(BVN,32),1520,(236,230,214,255),8.7)
T('Chỉ lý do thì không có trong nguồn.',8.0,26,fo(BVN,32),1580,(255,214,120,255),11.0)
T('Bốn lời giải thích. Từng cái bị hỏi cung.',11.6,26,fo(BVN,32),1530,(236,230,214,255),19.0)
T('Còn một thuyết chưa thể loại.',19.4,24,fo(BVN,34),1600,(255,214,120,255),20.9)
T('CHỈ CÁCH NHAU MỘT NGÀY',23.0,22,fo(OSW,64,700),1260,(236,230,214,255),None)
T('VÌ SAO MITSUHIDE PHẢN NOBUNAGA?',23.9,28,fo(BVN,40),1380,GOLD,None)
T('HỒ SƠ BÍ ẨN THẾ GIỚI · TẬP 1',24.4,30,FMs,1470,(190,176,148,255),None)
for ty,*_ in TY: ty.events()
for c in [NOB,MIT,MOT]+LN+CAL:
    for r in c['rows']: r['ty'].events()
for t,_ in [(4.0,0),(4.6,0),(6.2,0),(11.2,0),(11.6,0),(12.0,0),(12.4,0),(21.0,0),(21.8,0)]: EV.append((t,'paper'))
for t in (14.0,15.6,17.2): EV.append((t,'stamp'))
EV.append((9.8,'stinger'));EV.append((19.0,'rise'));EV.append((23.0,'thud'))
LOGO=np.asarray(Image.open(R+'assets/logo/nguoi-gac-su.png').convert('RGBA').resize((130,130)),np.float32)/255
def cam(t):
    z,cx,cy=1.0,540.,960.
    if 8.3<=t<9.9:
        u=ease((t-8.3)/1.0) if t<9.3 else 1;z=1+.2*u;cx=540;cy=960+(1290-960)*u
    elif 9.9<=t<11.0:
        u=ease((t-9.9)/1.1);z=1.2-.2*u;cy=1290-(330)*u
    for ts in (14.0,15.6,17.2):
        if ts<=t<ts+.22: cx+=7*math.sin((t-ts)*90);cy+=5*math.cos((t-ts)*70)
    return z,cx,cy
def khung(f):
    t=f/FPS;L=lamp(t);S=BASE.copy()
    S=S*L
    # bảng hiện dần
    bu=ease((t-3.0)/1.2)
    S2=S.copy()
    if t>=3.0:
        fadecards=1.0
        if t>=10.6: fadecards=1-ease((t-10.6)/.7)
        # lớp chung chỉ là bàn; thẻ vẽ bằng put
        if fadecards>0.01 and t<11.4:
            Sa=S.copy()
            put(Sa,NOB,t,4.0);put(Sa,MIT,t,4.6)
            p=(t-5.5)/1.0
            if p>0:
                pts=line_pts((300,300),(770,282),min(1,p));cv2.polylines(Sa,[np.array(pts,np.int32)],False,(170,30,30),4,cv2.LINE_AA)
            put(Sa,MOT,t,6.2)
            if 9.6<=t<=10.9:
                q=fo(OSW,260,700);im=Image.new('RGBA',(300,360),(0,0,0,0));ImageDraw.Draw(im).text((70,0),'?',font=q,fill=(176,28,28,255));a=np.asarray(im,np.float32)/255
                s=1+.08*math.sin((t-9.6)*14);qq=cv2.resize(a,None,fx=s,fy=s);hh,ww=qq.shape[:2];x0,y0=800-ww//2,1250-hh//2
                sub=Sa[y0:y0+hh,x0:x0+ww];sub[:]=sub*(1-qq[...,3:4]*.9)+qq[...,:3]*255*qq[...,3:4]*.9
            S=S*(1-fadecards)+Sa*fadecards if fadecards<1 else Sa
        if t>=11.0:
            for c in LN: put(S,c,t,c['rows'][0]['ty'].t0-.4)
            for k,ts in enumerate((14.0,15.6,17.2)): draw_stamp(S,[300,780,300][k]+10,[600,600,1130][k]-120,t,ts)
            if t>=19.0:
                put(S,LN[3],t,12.2,0,glow=.55+.35*math.sin((t-19)*6)) if False else None
                g=.5+.3*math.sin((t-19)*6);ca=LN[3]
                # vòng sáng quanh thẻ 4
                x0,y0=ca['cx']-ca['w']//2-10,ca['cy']-ca['h']//2-10
                ov=np.zeros((H,W),np.float32);cv2.rectangle(ov,(x0,y0),(x0+ca['w']+20,y0+ca['h']+20),1,10)
                ov=cv2.GaussianBlur(ov,(0,0),10)[...,None]*g;S=S+ov*np.array([255,205,110],np.float32)*.9
        if t>=20.9:
            dk=ease((t-20.9)/.6);S=S*(1-.75*dk)
            for c in CAL: put(S,c,t,c['rows'][0]['ty'].t0-.3)
            if t>=22.8:
                p=min(1,(t-22.8)/.5);cv2.line(S,(300,1100),(int(300+480*p),1100),(170,30,30),5,cv2.LINE_AA)
    S=S*(.62+.55*np.clip((L-.30)/1.0,0,1))
    # bụi trong chùm đèn
    dl=np.zeros((H,W,1),np.float32)
    for x,y,b,sp,ph in DUST:
        px=int((x+30*math.sin(t*.3+ph))%W);py=int((y+t*sp)%H);v=float(L[py,px,0])*b;cv2.circle(dl,(px,py),2,v*.6,-1,cv2.LINE_AA)
    S=S+dl*np.array([220,210,180],np.float32)
    # mở đầu: chữ trên nền đen
    # camera
    z,cx,cy=cam(t)
    if abs(z-1)>1e-3 or True:
        m=np.float32([[z,0,W/2-z*cx],[0,z,H/2-z*cy]]);S=cv2.warpAffine(S,m,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    # chữ chạy
    for ty,fnt,y,col,t1 in TY:
        n=ty.n(t)
        if n<=0: continue
        al=1.0
        if t1 and t>t1: al=max(0,1-(t-t1)/.5)
        if al<=0: continue
        txt=ty.text[:n]+('_' if (int(t*3)%2==0 and n<len(ty.text)) else '')
        tx(S,txt,fnt,0,y,col,True,al=al)
    # đen đầu, đen cuối
    if t<3.2:
        d=1-ease((t-3.0)/1.2) if t>=3.0 else 1;S=S*(0.12+0.88*d*0)+S*0  # giữ nền tối, đèn mờ
        S=S*0+BASE*lamp(t)*.35
        for ty,fnt,y,col,t1 in TY[:3]:
            n=ty.n(t)
            if n>0: tx(S,ty.text[:n]+('_' if (int(t*3)%2==0 and n<len(ty.text)) else ''),fnt,0,y,col,True,al=1)
    if t<3.6 and t>=3.0: pass
    # logo
    y,x=150,W-44-130;S[y:y+130,x:x+130]=S[y:y+130,x:x+130]*(1-LOGO[...,3:4]*.8)+LOGO[...,:3]*255*LOGO[...,3:4]*.8
    # nhãn bản thử
    tx(S,'BẢN THỬ HÌNH ẢNH · chưa có lời kể',fo(BVN,24),0,1660,(150,140,120,255),True,al=.8)
    # hạt phim, vignette
    r=np.random.default_rng(f);S=S+r.normal(0,5,(H,W,1)).astype(np.float32)
    return np.clip(S,0,255).astype(np.uint8)
# ---------- âm thanh
TICKS=list(np.arange(4.0,8.7,1.0))+list(np.arange(22.0,24.5,.5));DUCK=(8.85,9.8)
def sfx(path):
    sr=44100;n=int(DUR*sr);t=np.arange(n)/sr;r=np.random.default_rng(5);out=np.zeros(n,np.float32)
    drone=(np.sin(2*np.pi*55*t)+.6*np.sin(2*np.pi*55.4*t)+.35*np.sin(2*np.pi*82.5*t+1))*(.045+.02*np.sin(2*np.pi*t/9));out+=drone
    def add(t0,x,g=1.0):
        i=int(t0*sr);j=min(n,i+len(x));
        if i<n: out[i:j]+=x[:j-i]*g
    def click(f=1800,d=.018):
        k=np.arange(int(d*sr))/sr;return (r.normal(0,1,len(k))*np.exp(-k*260)*.7+np.sin(2*np.pi*f*k)*np.exp(-k*300)*.3)
    def thump(d=.5):
        k=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(62-30*k)*k)*np.exp(-k*9)+r.normal(0,1,len(k))*np.exp(-k*40)*.25
    for te,kd in EV:
        if kd=='type': add(te,click(1500+r.integers(0,500),.014),.16)
        elif kd=='paper':
            k=np.arange(int(.35*sr))/sr;x=r.normal(0,1,len(k))*np.sin(np.pi*k/.35)**2;x=np.convolve(x,np.ones(8)/8,'same');add(te,x,.16)
        elif kd=='stamp':
            k=np.arange(int(.5*sr))/sr
            knock=np.sin(2*np.pi*(150-60*k)*k)*np.exp(-k*34)           # tiếng dập thân gỗ
            slap=r.normal(0,1,len(k));slap=slap-np.convolve(slap,np.ones(14)/14,'same');slap*=np.exp(-k*160)  # cao tần: mặt cao su đập giấy
            tail=np.sin(2*np.pi*52*k)*np.exp(-k*14)*.5                    # dư âm trầm trên bàn
            add(te+.12,knock*.9+slap*.55+tail,1.0)
        elif kd=='stinger':
            k=np.arange(int(1.6*sr))/sr;x=np.sin(2*np.pi*(46+10*k)*k)*np.exp(-k*2.2)+.4*np.sin(2*np.pi*(184+40*k)*k)*np.exp(-k*3);add(te,x,.7)
        elif kd=='rise':
            k=np.arange(int(1.4*sr))/sr;x=np.sin(2*np.pi*(220+180*k)*k)*(k/1.4)*np.exp(-k*.9);add(te,x,.12)
        elif kd=='thud': add(te,thump(.7),.8)
        elif kd=='tick': add(te,click(3000,.03),.30)
    for s0 in TICKS: add(s0,click(3000,.03),.35)
    env=np.ones(n,np.float32);a,b=int(DUCK[0]*sr),int(DUCK[1]*sr);env[a:b]=.04;env[a-2000:a]=np.linspace(1,.04,2000);env[b-300:b]=np.linspace(.04,1,300)
    out*=env
    # bù tiếng ồn xung quanh nhỏ
    out=np.tanh(out*1.6)*.8
    import wave
    w=wave.open(path,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((out*32767).astype(np.int16).tobytes());w.close()
if __name__=='__main__':
    c=sys.argv[1]
    if c=='tong': print(NF)
    elif c=='sfx': sfx(sys.argv[2])
    else:
        out,f0,f1=sys.argv[2],int(sys.argv[3]),min(int(sys.argv[4]),NF)
        wr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-crf','21',out],stdin=subprocess.PIPE)
        for f in range(f0,f1): wr.stdin.write(khung(f).tobytes())
        wr.stdin.close();wr.wait()
