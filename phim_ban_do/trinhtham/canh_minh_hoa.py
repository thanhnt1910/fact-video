# Cảnh minh họa dựng bằng mã (bóng người, tàu, nhà, sương, mưa...) cho video "Hồ sơ bí ẩn thế giới".
# render(tên_cảnh, t, cu) -> ảnh RGB float32 (VH, VW, 3). t = giây tính từ lúc cảnh bắt đầu.
# cu = dict các mốc thời gian (giây, cùng gốc với t) do bộ dựng truyền vào để khớp lời kể.
import math,os
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
VW,VH=480,410
R=os.environ.get('RAIZ','/home/claude/fact-video/')
def ease(u): u=min(1.0,max(0.0,u)); return u*u*(3-2*u)
def C(c): return np.array(c,np.float32)
def noise(seed,sh,sg,w=2*VW,h=VH):
    r=np.random.default_rng(seed);from scipy.ndimage import gaussian_filter
    n=gaussian_filter(r.normal(size=sh),sg,mode='wrap');n=(n-n.min())/(n.max()-n.min())
    return cv2.resize(n.astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)
FOG=[noise(21,(40,120),(5,9)),noise(22,(40,120),(7,12)),noise(23,(40,120),(4,6))]
GRAIN=np.random.default_rng(1).normal(0,1,(VH,VW,1)).astype(np.float32)
YY=np.arange(VH,dtype=np.float32)[:,None];XX=np.arange(VW,dtype=np.float32)[None,:]
_FONT={}
def font(sz):
    if sz not in _FONT:
        _FONT[sz]=ImageFont.truetype(R+'assets/bia/fonts/Oswald.ttf',sz);
        try: _FONT[sz].set_variation_by_axes([700])
        except Exception: pass
    return _FONT[sz]
def _fix(f):
    def g(self,xy,*a,**k):
        if len(xy)==2 and not isinstance(xy[0],(int,float)):
            (x0,y0),(x1,y1)=xy;xy=[(min(x0,x1),min(y0,y1)),(max(x0,x1),max(y0,y1))]
        return f(self,xy,*a,**k)
    return g
for _n in ('ellipse','rectangle','pieslice'): setattr(ImageDraw.ImageDraw,_n,_fix(getattr(ImageDraw.ImageDraw,_n)))
class Cv:
    def __init__(s,t,cu=None): s.t=t;s.cu=cu or {};s.A=np.zeros((VH,VW,3),np.float32)
    # ---- nền
    def sky(s,top,mid,hor,yh):
        k=np.clip(YY/yh,0,1)[:,:,None]
        a=np.where(k<.55,C(top)+(C(mid)-C(top))*(k/.55),C(mid)+(C(hor)-C(mid))*((k-.55)/.45))
        s.A[:]=a
    def fill(s,y0,c0,c1=None,y1=VH):
        c1=c0 if c1 is None else c1;k=np.clip((YY[y0:y1]-y0)/max(1,y1-y0),0,1)[:,:,None];s.A[y0:y1]=C(c0)+(C(c1)-C(c0))*k
    def glow(s,x,y,r,c,a=1.0):
        d=np.sqrt((XX-x)**2+(YY-y)**2);s.A+=np.clip(1-d/r,0,1)[:,:,None]**2*C(c)*a
    def stars(s,n=60,seed=3,a=1.0,ymax=190):
        r=np.random.default_rng(seed)
        for i in range(n):
            x,y=int(r.uniform(0,VW)),int(r.uniform(0,ymax));b=(.5+.5*math.sin(s.t*r.uniform(1,3)+i))*r.uniform(.4,1)*a
            s.A[y,x]+=C((200,210,225))*b
    def sea(s,yh,c0,c1,sp=1.0,amp=1.0,glowx=None,glowc=(255,190,120)):
        y=YY[yh:];k=((y-yh)/(VH-yh))[:,:,None];s.A[yh:]=C(c0)+(C(c1)-C(c0))*k
        w=np.sin(XX*(.05+.4*k[:,:,0]**.5)+s.t*sp*1.4+y*.35)+.6*np.sin(XX*.11-s.t*sp+y*.9)
        s.A[yh:]+=(w[:,:,None]*(10+22*k)*amp)
        if glowx is not None:
            sw=(6+60*k[:,:,0])*(0.6+0.4*w);g=np.exp(-((XX-glowx)/sw)**2)*(1-k[:,:,0]*.6)
            s.A[yh:]+=g[:,:,None]*C(glowc)*.55
    def fog(s,yc,sg,al,sp,col=(120,132,142),i=0,wall=None):
        off=int((s.t*sp+i*170)%(2*VW));tex=np.hstack([FOG[i],FOG[i]])[:,off:off+VW]
        a=tex**1.2*al*np.exp(-((YY-yc)/sg)**2)
        if wall is not None: a=a+wall*tex
        a=np.clip(a,0,.95)[:,:,None];s.A=s.A*(1-a)+C(col)*a
    def rain(s,n=140,vx=-60,vy=380,al=.5,seed=9,c=(190,200,215)):
        r=np.random.default_rng(seed);ov=np.zeros((VH,VW),np.float32)
        for i in range(n):
            x=(r.uniform(0,VW)+s.t*vx)%VW;y=(r.uniform(0,VH)+s.t*vy*r.uniform(.8,1.2))%VH
            cv2.line(ov,(int(x),int(y)),(int(x+vx*.045),int(y+vy*.045)),1,1,cv2.LINE_AA)
        s.A+=ov[:,:,None]*C(c)*al
    def flash(s,times,dur=.35,a=.8):
        for t0 in times:
            u=(s.t-t0)/dur
            if 0<=u<1: s.A+=(1-u)**2*a*C((180,190,215))
    # ---- silhouette
    def sil(s,fn,c,a=1.0,rim=None,rimc=(120,130,150),ss=2):
        im=Image.new('L',(VW*ss,VH*ss),0);fn(ImageDraw.Draw(im),ss);m=np.asarray(im.resize((VW,VH),Image.LANCZOS),np.float32)/255
        s.A=s.A*(1-m[:,:,None]*a)+C(c)*m[:,:,None]*a
        if rim:
            e=np.clip(m-np.roll(np.roll(m,2,0),2,1),0,1)[:,:,None];s.A+=e*C(rimc)*rim
        return m
    def tint(s,c,a): s.A=s.A*(1-a)+C(c)*a
    def vignette(s,a=.55): 
        v=1-a*np.clip(((XX/VW-.5)**2*1.5+(YY/VH-.5)**2*1.3)*1.7,0,1);s.A*=v[:,:,None]
    def out(s,g=3.0): return np.clip(s.A+GRAIN*g,0,255)
# ---------------- hình khối (toạ độ cửa sổ, ss = hệ số siêu mẫu)
def P(ss,x,y): return (x*ss,y*ss)
def person(d,ss,x,y,h,t,walk=0,ph=0,face=1,kind='man',arm=None,bundle=False):
    u=h/60.0
    def p(px,py): return ((x+face*px*u)*ss,(y-py*u)*ss)
    sw=math.sin(t*6*walk+ph)*(.55 if walk else 0)
    for sg in (-1,1):
        a=sw*sg;fx=9*math.sin(a)*(1 if walk else 0)+sg*1.2;fy=0 if not walk else max(0,-4*math.cos(a)*.4)
        d.line([p(0,27),p(fx*.5+sg*.5,14),p(fx,fy)],fill=255,width=max(1,int(5*u*ss)),joint='curve')
    if kind=='woman': d.polygon([p(-10,1),p(10,1),p(5,34),p(-5,34)],fill=255)
    d.polygon([p(-6.5,26),p(6.5,26),p(7.5,47),p(-7.5,47)],fill=255)
    if kind=='man' or kind=='hat': d.polygon([p(-7,26),p(7,26),p(9,18),p(-9,18)],fill=255)
    if arm=='wave':
        a=math.sin(t*5+ph)*.35;d.line([p(0,45),p(8+6*math.sin(a),56),p(10+8*math.sin(a),67)],fill=255,width=max(1,int(4*u*ss)))
    elif arm=='carry': d.line([p(0,44),p(9,36),p(3,40)],fill=255,width=max(1,int(4*u*ss)))
    else: d.line([p(0,44),p(5,35),p(3+2*sw,27)],fill=255,width=max(1,int(4*u*ss)))
    if bundle: d.ellipse([p(-3,37),p(9,47)],fill=255)
    hx,hy=p(0,53);r=5.6*u*ss;d.ellipse([hx-r,hy-r,hx+r,hy+r],fill=255)
    if kind in('man','hat'):
        d.ellipse([p(-10,56.5),p(10,59.5)],fill=255);d.rectangle([p(-5.5,57),p(5.5,65)],fill=255)
    elif kind=='woman': d.pieslice([p(-7,46),p(7,62)],180,360,fill=255)
def galleon(d,ss,x,y,s,face=1,t=0,sails=True,heel=0):
    b=math.sin(t*1.1+x*.1)*1.2*s;y=y+b
    def p(px,py): return ((x+face*px*s)*ss,(y+py*s)*ss)
    d.polygon([p(-34,5),p(-31,-5),p(26,-5),p(38,2),p(32,9),p(-30,9)],fill=255)
    d.polygon([p(-34,5),p(-35,-15),p(-21,-15),p(-20,-5)],fill=255)
    d.polygon([p(26,-5),p(42,-7),p(34,1)],fill=255)
    for mx,mh in ((-9,48),(9,42),(-23,26)):
        d.line([p(mx,-5),p(mx,-mh)],fill=255,width=max(1,int(1.6*s*ss)))
    if sails:
        for mx,mh,w in ((-9,48,10),(9,42,9)):
            for lv in (0,1):
                y1=-mh+3+lv*19;y2=y1+15;bl=3*(1 if sails is True else 0)
                d.polygon([p(mx-w,y1),p(mx+w,y1),p(mx+w+bl,(y1+y2)/2),p(mx+w,y2),p(mx-w,y2),p(mx-w-bl,(y1+y2)/2)],fill=255)
        d.polygon([p(-23,-26),p(-23,-10),p(-35,-12)],fill=255)
    d.polygon([p(-9,-48),p(-9,-52),p(-1,-51)],fill=255)
def boat(d,ss,x,y,s,t=0,face=1,n=4):
    def p(px,py): return ((x+face*px*s)*ss,(y+py*s)*ss)
    d.polygon([p(-16,0),p(16,0),p(20,-4),p(-20,-4)],fill=255);d.polygon([p(-16,0),p(-12,3),p(12,3),p(16,0)],fill=255)
    for i in range(n):
        px=-10+i*7;d.line([p(px,-4),p(px+2,-9)],fill=255,width=max(1,int(2*s*ss)))
        d.ellipse([p(px-2,-14),p(px+2,-9)],fill=255)
        a=math.sin(t*3+i*.4)*5;d.line([p(px,-6),p(px-4+a,6)],fill=255,width=max(1,int(1.2*s*ss)))
def hut(d,ss,x,y,w,h,roof=.45):
    d.rectangle([P(ss,x-w/2,y-h*(1-roof)),P(ss,x+w/2,y)],fill=255)
    d.polygon([P(ss,x-w/2-3,y-h*(1-roof)),P(ss,x+w/2+3,y-h*(1-roof)),P(ss,x,y-h)],fill=255)
    d.rectangle([P(ss,x+w*.15,y-h*.92),P(ss,x+w*.28,y-h*(1-roof))],fill=255)
def palisade(d,ss,x0,x1,y,h,seed=1,gap=5):
    r=np.random.default_rng(seed);x=x0
    while x<x1:
        hh=h*r.uniform(.9,1.1);d.rectangle([P(ss,x,y-hh),P(ss,x+3,y)],fill=255);d.polygon([P(ss,x,y-hh),P(ss,x+3,y-hh),P(ss,x+1.5,y-hh-4)],fill=255);x+=gap
def pine(d,ss,x,y,h):
    for i in range(3):
        w=h*(.28-.06*i);yy=y-h*(.25+.27*i);d.polygon([P(ss,x-w,yy),P(ss,x+w,yy),P(ss,x,yy-h*.42)],fill=255)
    d.rectangle([P(ss,x-1.5,y-h*.25),P(ss,x+1.5,y)],fill=255)
def oak(d,ss,x,y,h):
    d.rectangle([P(ss,x-2,y-h*.55),P(ss,x+2,y)],fill=255)
    for dx,dy,r in ((0,.7,.28),(-.2,.58,.22),(.2,.6,.22),(0,.9,.2)):
        d.ellipse([P(ss,x+dx*h-r*h,y-dy*h-r*h*.8),P(ss,x+dx*h+r*h,y-dy*h+r*h*.8)],fill=255)
def treeline(d,ss,y,seed,n=22,hmin=18,hmax=42,kind='pine',x0=-10,x1=VW+10):
    r=np.random.default_rng(seed)
    for x in sorted(r.uniform(x0,x1,n)):
        (pine if kind=='pine' or r.random()<.5 else oak)(d,ss,x,y+r.uniform(-3,3),r.uniform(hmin,hmax))
def hills(d,ss,y,amp,seed,c=1):
    r=np.random.default_rng(seed);ph=r.uniform(0,6.28,4);pts=[P(ss,0,VH)]
    for x in range(0,VW+8,8):
        v=sum(a*math.sin(x/VW*2*math.pi*f+p) for a,f,p in ((1,1.1,ph[0]),(.5,2.7,ph[1]),(.25,5.9,ph[2])))
        pts.append(P(ss,x,y-amp*v/1.75))
    pts.append(P(ss,VW,VH));d.polygon(pts,fill=255)
def ground(d,ss,y0,y1=VH): d.rectangle([P(ss,0,y0),P(ss,VW,y1)],fill=255)
def stake_rect(d,ss,x0,y0,x1,y1): d.rectangle([P(ss,x0,y0),P(ss,x1,y1)],fill=255)
def smoke(c,x,y,t,n=9,a=.18,col=(120,124,128),spread=8,h=11):
    for k in range(n):
        u=((t*.5+k/n)%1.0);cx=x+math.sin(t*.9+k)*spread*u*1.4+u*12;cy=y-u*h*n*.9;r=3+u*13
        d=np.sqrt((XX-cx)**2+(YY-cy)**2);c.A=c.A*(1-np.clip(1-d/r,0,1)[:,:,None]*a*(1-u))+C(col)*np.clip(1-d/r,0,1)[:,:,None]*a*(1-u)
def fire(c,x,y,s,t):
    c.glow(x,y-8*s,50*s,(255,130,40),.9)
    def fl(d,ss):
        for i,(dx,hh) in enumerate(((-4,16),(0,24),(4,14))):
            hh=hh*s*(.85+.25*math.sin(t*13+i*2));d.polygon([P(ss,x+dx*s-4*s,y),P(ss,x+dx*s+4*s,y),P(ss,x+dx*s+math.sin(t*9+i)*2,y-hh)],fill=255)
    m=c.sil(fl,(255,176,60),.95);c.glow(x,y-10*s,16*s,(255,220,140),.7)
def carve_text(c,x,y,text,prog,size=15,col=(236,214,170),gap=1.0,vertical=True):
    f=font(size);n=int(len(text)*prog+1e-6);fr=len(text)*prog-n
    im=Image.new('RGBA',(VW*2,VH*2),(0,0,0,0));d=ImageDraw.Draw(im)
    for i,ch in enumerate(text[:n+1]):
        if i>n: break
        a=255 if i<n else int(255*fr)
        if i==n and a<=0: break
        w=d.textlength(ch,font=f);d.text(((x-w/2)*2,(y+i*size*gap)*2),ch,font=f,fill=col+(a,))
    a=np.asarray(im.resize((VW,VH),Image.LANCZOS),np.float32)/255;c.A=c.A*(1-a[...,3:4])+a[...,:3]*255*a[...,3:4]
def post(d,ss,x,y,h,w=12):
    d.rectangle([P(ss,x-w/2,y-h),P(ss,x+w/2,y)],fill=255);d.ellipse([P(ss,x-w/2,y-h-w*.4),P(ss,x+w/2,y-h+w*.4)],fill=255)
def cross(d,ss,x,y,s,w=3):
    d.line([P(ss,x,y-s),P(ss,x,y+s)],fill=255,width=int(w*ss));d.line([P(ss,x-s*.7,y-s*.3),P(ss,x+s*.7,y-s*.3)],fill=255,width=int(w*ss))
# =============== CÁC CẢNH ===============
def sc_coast(t,cu):          # chiều tà, người đàn ông bước vào khu làng trống
    c=Cv(t);c.sky((28,44,64),(112,96,104),(236,150,96),215);c.glow(300,205,170,(255,150,80),.8)
    c.sea(215,(120,100,104),(24,38,52),sp=.6,glowx=300,glowc=(255,170,110))
    c.sil(lambda d,ss:galleon(d,ss,110,214,1.5,1,t,sails=False),(26,26,34),.9)
    c.sil(lambda d,ss:(hills(d,ss,238,14,3),ground(d,ss,300)),(30,34,38),1.0,rim=.15)
    c.fog(235,40,.5,6,i=0,col=(150,140,140))
    def vil(d,ss):
        palisade(d,ss,240,452,318,22,3)
        for x in (268,318,372,420): hut(d,ss,x,318,38,30)
        treeline(d,ss,250,7,16,22,40,'pine',235,480)
    c.sil(vil,(14,16,20),1.0,rim=.22,rimc=(150,100,80))
    wx=30+max(0,t-1.0)*13.0
    c.sil(lambda d,ss:person(d,ss,wx,380,100,t,walk=1,kind='hat'),(8,8,10),1.0,rim=.3,rimc=(180,120,80))
    c.fill(372,(42,40,36),(18,18,18))   # bờ cát
    c.fog(380,40,.45,9,i=1,col=(150,140,136));c.vignette(.5);return c.out()
def sc_camp(t,cu):           # 1585: trại toàn đàn ông, thiếu lương thực
    c=Cv(t);c.sky((70,84,96),(128,138,142),(176,176,170),215);c.glow(240,200,200,(255,240,200),.35)
    c.sea(215,(108,118,120),(52,62,66),sp=.5,amp=.5)
    c.sil(lambda d,ss:(hills(d,ss,240,12,5),ground(d,ss,300)),(44,52,52),1.0)
    def vil(d,ss):
        palisade(d,ss,60,420,330,20,8);[hut(d,ss,x,330,40,32) for x in (110,170,300,380)]
        treeline(d,ss,255,11,10,26,48,'pine',0,480)
    c.sil(vil,(22,26,28),1.0)
    for i,x in enumerate((140,215,255,335)):
        xx=x+math.sin(t*.5+i)*26;c.sil(lambda d,ss,xx=xx,i=i:person(d,ss,xx,380,84,t,walk=.8,ph=i*1.7,face=1 if math.sin(t*.5+i)>0 else -1),(10,12,14),1.0)
    smoke(c,235,330,t,col=(132,134,134),a=.2);fire(c,236,346,.9,t)
    c.fill(372,(60,62,52),(24,26,22));c.fog(300,70,.35,5,i=0);
    k=ease((t-(cu.get('war',9e9)))/1.5)
    if k>0: c.tint((90,40,36),.28*k)
    c.vignette(.55);return c.out()
def sc_land(t,cu):           # 1587: White đến, xuồng cập bờ
    c=Cv(t);c.sky((70,100,128),(150,170,180),(238,214,176),200);c.glow(380,196,150,(255,226,170),.6)
    c.sea(200,(160,176,178),(52,84,96),sp=.8,glowx=380,glowc=(255,226,170))
    c.sil(lambda d,ss:galleon(d,ss,120,204,1.8,1,t,sails=False),(28,32,38),.95)
    bx=max(150,420-t*18);c.sil(lambda d,ss:boat(d,ss,bx,290,2.2,t,-1,4),(10,12,14),1.0)
    c.sil(lambda d,ss:(hills(d,ss,300,8,9),ground(d,ss,332)),(40,46,40),1.0)
    c.sil(lambda d,ss:[person(d,ss,x,360,74+(i%2)*6,t,walk=0,face=1,arm='wave' if i==1 else None,kind='hat') for i,x in enumerate((60,92,122))],(8,9,11),1.0)
    c.sil(lambda d,ss:treeline(d,ss,300,5,18,24,50,'oak',0,480),(14,22,16),1.0)
    c.fill(340,(70,64,48),(30,28,22));c.fog(325,40,.35,5,i=0);c.vignette(.5);return c.out()
def sc_part(t,cu):           # 27/8: White rời đảo, người nhà vẫy tay
    c=Cv(t);c.sky((32,44,76),(150,100,110),(250,170,96),205);c.glow(120,205,200,(255,150,70),.9)
    c.sea(205,(190,120,100),(30,34,56),sp=.6,glowx=120,glowc=(255,170,100))
    sx=300-max(0,t-.5)*7;c.sil(lambda d,ss:galleon(d,ss,sx,206,1.9,-1,t,sails=True),(16,18,28),1.0,rim=.2,rimc=(255,160,100))
    c.sil(lambda d,ss:(hills(d,ss,300,7,2),ground(d,ss,330)),(22,22,26),1.0,rim=.12)
    c.sil(lambda d,ss:[person(d,ss,310,362,86,t,kind='woman',arm='wave',face=-1,ph=0,bundle=True),person(d,ss,375,364,84,t,kind='hat',arm='wave',face=-1,ph=1.3),person(d,ss,430,366,64,t,kind='woman',face=-1,arm='wave',ph=2)],(6,6,8),1.0,rim=.4,rimc=(255,150,90))
    c.fill(340,(60,44,34),(14,12,12));c.fog(330,30,.3,6,i=1,col=(180,130,110));c.vignette(.55);return c.out()
def sc_carve(t,cu):          # mật mã: khắc tên nơi đến, chữ thập khi gặp nguy
    c=Cv(t);c.sky((36,50,72),(118,100,104),(220,150,100),200);c.glow(240,200,160,(255,160,90),.6)
    c.sea(200,(130,100,100),(30,42,56),sp=.5,glowx=240)
    c.sil(lambda d,ss:(hills(d,ss,260,10,4),ground(d,ss,300)),(26,30,30),1.0)
    c.sil(lambda d,ss:treeline(d,ss,262,6,14,26,50,'pine',0,480),(14,18,20),1.0)
    c.fill(300,(60,52,40),(22,20,18))
    c.sil(lambda d,ss:post(d,ss,240,330,200,36),(54,38,26),1.0,rim=.3,rimc=(200,130,80))
    carve_text(c,240,148,'CROATOAN',ease((t-cu.get('place',1.0))/3.2),size=19,gap=1.12)
    k=ease((t-cu.get('danger',9e9))/1.2)
    if k>0:
        c.sil(lambda d,ss:cross(d,ss,240,112,12,3.5),(206,40,34),k)
    c.fog(335,45,.3,5,i=2,col=(150,132,120));c.vignette(.55);return c.out()
def sc_armada(t,cu):         # 1588: Armada, bão, tàu bị giữ ở nhà
    c=Cv(t);c.sky((20,26,34),(58,68,76),(110,116,118),210)
    c.sea(210,(70,80,84),(14,20,26),sp=1.6,amp=1.4)
    for i,(x,y,s) in enumerate(((110,216,1.3),(250,224,1.6),(380,218,1.2))):
        c.sil(lambda d,ss,x=x,y=y,s=s,i=i:galleon(d,ss,x+math.sin(t*.4+i)*6,y,s,1 if i%2==0 else -1,t+i,sails=True),(10,12,16),.95)
    for tm in cu.get('flash',[1.5,4.0,6.5,9.0]): c.flash([tm],.3,.55)
    for k,(x,y) in enumerate(((130,200),(250,208),(380,204))):
        u=(t*1.2+k*.37)%1.8
        if u<.12: c.glow(x,y,26,(255,190,100),1.0*(1-u/.12))
    c.rain(170,-50,420,.4);c.fog(235,60,.55,10,i=0,col=(96,104,108));c.vignette(.6);return c.out()
def sc_return(t,cu):         # 1590: tàu neo, khói, lửa lớn ban đêm, sáng hôm sau cỏ cháy
    night=ease((t-cu.get('night',9e9))/1.5);dawn=ease((t-cu.get('dawn',9e9))/1.5)
    c=Cv(t);top=C((54,76,106))*(1-night)+C((8,10,20))*night;mid=C((160,150,150))*(1-night)+C((22,24,36))*night
    top=top*(1-dawn)+C((70,88,110))*dawn;mid=mid*(1-dawn)+C((176,150,140))*dawn
    hor=C((240,170,110))*(1-night)+C((34,30,40))*night;hor=hor*(1-dawn)+C((250,190,150))*dawn
    c.sky(top,mid,hor,205);
    if night>0 and dawn<1: c.stars(50,4,night*(1-dawn))
    c.sea(205,C((150,120,110))*(1-night)+C((14,16,26))*night,C((36,46,60))*(1-night)+C((6,8,14))*night,sp=.7)
    sx=max(80,330-t*12)
    c.sil(lambda d,ss:galleon(d,ss,sx,208,1.7,-1,t,sails=night<.5),(14,16,22),1.0)
    c.sil(lambda d,ss:(hills(d,ss,290,10,6),ground(d,ss,320)),(24,28,28),1.0)
    c.sil(lambda d,ss:treeline(d,ss,292,12,18,24,46,'pine',0,480),(12,16,18),1.0)
    fk=night*(1-dawn)
    if t>cu.get('smoke',2.0) and dawn<.5: smoke(c,180,300,t,n=10,a=.3,col=(110,112,116),h=13)
    if fk>.05:
        c.glow(150,292,150,(255,120,40),fk*.9);fire(c,150,300,1.0+.4*fk,t)
    c.fill(318,(58,52,40),(20,18,16))
    c.fog(300,40,.4,6,i=0,col=(150,140,132));c.vignette(.55);return c.out()
def sc_post(t,cu):           # cột rào có chữ CROATOAN, không có chữ thập
    c=Cv(t);c.sky((70,88,110),(176,150,140),(240,190,150),190)
    c.sil(lambda d,ss:(hills(d,ss,230,10,3),ground(d,ss,260)),(46,50,50),1.0)
    c.sil(lambda d,ss:treeline(d,ss,232,2,20,20,40,'pine',0,480),(22,28,30),1.0)
    c.fill(262,(72,62,46),(26,24,20))
    c.sil(lambda d,ss:(palisade(d,ss,0,150,300,120,4,12),palisade(d,ss,330,480,300,120,5,12)),(40,28,20),1.0)
    c.sil(lambda d,ss:post(d,ss,240,360,270,60),(62,42,28),1.0,rim=.35,rimc=(220,160,110))
    carve_text(c,240,100,'CROATOAN',1.0,size=26,gap=1.12)
    k=ease((t-cu.get('nocross',9e9))/.8)
    if k>0:
        def dash(d,ss):
            for i in range(0,16,4): d.line([P(ss,240,70-i-3),P(ss,240,70-i-1)],fill=255,width=3*ss)
        c.sil(lambda d,ss:(d.line([P(ss,240,40),P(ss,240,72)],fill=255,width=5*ss),d.line([P(ss,226,50),P(ss,254,50)],fill=255,width=5*ss)),(206,40,34),.35*k)
    c.fog(340,50,.45,7,i=1,col=(150,140,130));c.vignette(.55);return c.out()
def sc_ruins(t,cu):          # khu làng không còn nhà, rào cọc, rương bị đào
    rain=ease((t-cu.get('rain',9e9))/1.5)
    c=Cv(t);c.sky((74,84,94),(130,132,132),(180,168,152),200)
    c.sea(200,(120,124,124),(50,60,64),sp=.4,amp=.5)
    c.sil(lambda d,ss:(hills(d,ss,265,9,7),ground(d,ss,300)),(40,46,44),1.0)
    c.sil(lambda d,ss:treeline(d,ss,268,9,16,24,48,'pine',0,480),(20,26,28),1.0)
    c.fill(300,(68,62,50),(26,24,20))
    pan=-min(60,t*3.0)
    def pal(d,ss): palisade(d,ss,40+pan,440+pan,330,30,9,6)
    c.sil(pal,(20,16,12),1.0)
    def found(d,ss):
        for x in (110,180,270,350): d.rectangle([P(ss,x+pan,334),P(ss,x+pan+36,336)],fill=255);d.rectangle([P(ss,x+pan,336),P(ss,x+pan+2,344)],fill=255);d.rectangle([P(ss,x+pan+34,336),P(ss,x+pan+36,344)],fill=255)
        for i,(x,w) in enumerate(((140,24),(228,18),(300,28))): d.rectangle([P(ss,x+pan,346+i%2*3),P(ss,x+pan+w,349+i%2*3)],fill=255)
    c.sil(found,(24,18,14),1.0)
    kx=cu.get('chest',9e9)
    if t>kx-.5:
        u=ease((t-kx)/1.0)
        def chests(d,ss):
            for i,x in enumerate((130,175,225)):
                d.rectangle([P(ss,x+pan,380),P(ss,x+pan+26,394)],fill=255);d.polygon([P(ss,x+pan-2,380),P(ss,x+pan+28,380),P(ss,x+pan+22,372+u*-6),P(ss,x+pan+4,372+u*-6)],fill=255)
                d.ellipse([P(ss,x+pan-8,396),P(ss,x+pan+34,402)],fill=255)
        c.sil(chests,(30,22,16),u)
    c.fog(330,50,.45,5,i=0,col=(150,148,142));
    if rain>0: c.rain(150,-40,360,.5*rain);c.tint((70,78,86),.25*rain)
    c.vignette(.55);return c.out()
def sc_storm(t,cu):          # bão: dây neo đứt, tàu suýt mắc cạn
    c=Cv(t);c.sky((14,18,26),(40,46,58),(78,84,92),205)
    c.sea(205,(52,60,68),(10,14,20),sp=2.0,amp=1.6)
    c.flash(cu.get('flash',[1.0,3.5,6.0,8.0,11.0]),.4,.7)
    k=ease((t-cu.get('snap',4.0))/3.0)
    sx=250-k*60;sy=222+math.sin(t*1.6)*3
    def anchor_line(d,ss):
        if t<cu.get('snap',4.0): d.line([P(ss,sx-8,sy+6),P(ss,sx-30,300)],fill=255,width=ss)
        else:
            u=min(1,(t-cu.get('snap',4.0))/1.2);d.line([P(ss,sx-8,sy+6),P(ss,sx-8-14*u,sy+30*u)],fill=255,width=ss)
    c.sil(lambda d,ss:(galleon(d,ss,sx,sy,2.0,1,t*1.5,sails=False,heel=0),anchor_line(d,ss)),(8,10,14),1.0,rim=.25,rimc=(150,160,190))
    c.sil(lambda d,ss:(hills(d,ss,340,6,3),ground(d,ss,372)),(16,18,18),1.0)
    c.rain(240,-90,460,.45);c.fog(250,70,.5,12,i=0,col=(80,88,96));c.vignette(.65);return c.out()
def sc_end(t,cu):            # kết: cột CROATOAN dưới trời sao
    c=Cv(t);c.sky((6,8,18),(14,18,34),(36,40,60),215);c.stars(90,8,1.0,200);c.glow(380,90,130,(190,200,230),.35)
    c.sea(215,(26,32,50),(6,8,14),sp=.4,amp=.5,glowx=380,glowc=(170,180,210))
    c.sil(lambda d,ss:(hills(d,ss,270,8,2),ground(d,ss,300)),(10,12,14),1.0)
    c.sil(lambda d,ss:post(d,ss,240,330,200,32),(24,18,14),1.0,rim=.4,rimc=(120,130,170))
    carve_text(c,240,150,'CROATOAN',1.0,size=17,col=(150,160,190),gap=1.12)
    c.fill(300,(16,16,18),(5,5,6));c.fog(330,40,.3,4,i=2,col=(60,66,86));c.vignette(.65);return c.out()
SCENES=dict(coast=sc_coast,camp=sc_camp,land=sc_land,part=sc_part,carve=sc_carve,armada=sc_armada,ret=sc_return,post=sc_post,ruins=sc_ruins,storm=sc_storm,end=sc_end)
def render(name,t,cu=None): return SCENES[name](max(0.0,t),cu or {})
if __name__=='__main__':
    import sys
    names=sys.argv[1].split(',') if len(sys.argv)>1 else list(SCENES)
    rows=[]
    for n in names:
        rows.append(np.hstack([render(n,t,{'war':3,'place':.5,'danger':8,'night':4,'dawn':8,'smoke':1,'chest':3,'rain':4,'nocross':3,'snap':3}).astype(np.uint8) for t in (1,5,10)]))
    cv2.imwrite('/tmp/v3/scenes.png',cv2.cvtColor(np.vstack(rows),cv2.COLOR_RGB2BGR));print('ok')
