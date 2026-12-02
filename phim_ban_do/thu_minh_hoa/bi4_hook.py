# Bản thử "minh họa bằng bóng người và cảnh" cho mở đầu tập 4 (18 giây, dọc 1080x1920).
# python3 bi4_hook.py out.mp4
import os,sys,json,math,subprocess
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import gaussian_filter,shift as ndshift
R='/home/claude/fact-video/';W,H=1080,1920;FPS=30;DUR=18.0
OUT=sys.argv[1] if len(sys.argv)>1 else '/tmp/pilot4.mp4'
rng=np.random.default_rng(7)
T=json.load(open(R+'phim_ban_do/bi4_timeline.json'))['doan'][0]['words']
def fnt(sz,bold=True):
    return ImageFont.truetype(R+'assets/bia/fonts/'+('BeVietnamPro-Bold.ttf' if bold else 'BeVietnamPro-Regular.ttf'),sz)
try: fnt(30)
except Exception: 
    import glob;_f=glob.glob(R+'assets/bia/fonts/*');print(_f);raise
# ---------- nền tĩnh
yy=np.linspace(0,1,H)[:,None];xx=np.linspace(0,1,W)[None,:]
sky=np.zeros((H,W,3),np.float32)
top=np.array([16,22,32]);hor=np.array([104,116,126])
k=np.clip(yy/0.62,0,1)**1.6
sky[:]=(top+(hor-top)*k)[...,None,:].reshape(H,1,3) if False else (top[None,None,:]+(hor-top)[None,None,:]*k[...,None])
mx,my=760,520;d=np.sqrt((xx*W-mx)**2+(yy*H-my)**2)
sky+=np.clip(1-d/380,0,1)[...,None]**2*np.array([95,100,100])*0.8
def ridge(base,amp,seed,col,hi=0):
    r=np.random.default_rng(seed);x=np.arange(W)/W;y=np.zeros(W)
    for f,a in ((1.3,1),(2.9,.55),(6.1,.3),(13.7,.12)):
        y+=a*np.sin(2*np.pi*f*x+r.uniform(0,6.28))
    y=base-amp*(y/2)
    img=sky
    for i in range(W):
        img[int(y[i]):,i,:]=col
for b,a,sd,c in ((760,170,1,(70,80,92)),(850,130,2,(52,60,70)),(930,90,3,(40,46,54))): ridge(b,a,sd,np.array(c,np.float32),0)
gy=960
ground=np.linspace(0,1,H-gy)[:,None,None]
sky[gy:]=np.array([72,80,86])*(1-ground*.82)+np.array([6,7,7])*ground*.82
BG=sky.copy()
import cv2
def noise_tex(seed,s):
    r=np.random.default_rng(seed);n=gaussian_filter(r.normal(size=(120,270)),s,mode='wrap');n=(n-n.min())/(n.max()-n.min())
    return cv2.resize(n.astype(np.float32),(2160,960),interpolation=cv2.INTER_CUBIC)
fogs=[noise_tex(11,(5,9)),noise_tex(12,(7,12)),noise_tex(13,(4,6))]
def vprof(yc,sg): return np.exp(-((np.arange(H)-yc)/sg)**2).astype(np.float32)[:,None]
fogcol=np.array([124,136,146],np.float32)
# ---------- bóng lính La Mã (nhìn nghiêng, quay sang trái)
def sprite(ph,sc):
    S=3;w,h=320*S,430*S;im=Image.new('L',(w,h),0);d=ImageDraw.Draw(im)
    P=lambda x,y:(x*S,y*S)
    hip=(150,240)
    def leg(a,bend):
        k=(hip[0]+78*math.sin(a),hip[1]+78*math.cos(a));b=a-bend;f=(k[0]+80*math.sin(b),k[1]+80*math.cos(b))
        d.line([P(*hip),P(*k)],fill=255,width=28*S);d.line([P(*k),P(*f)],fill=255,width=22*S)
        d.polygon([P(f[0]-26,f[1]-4),P(f[0]+8,f[1]-8),P(f[0]+10,f[1]+10),P(f[0]-26,f[1]+10)],fill=255)
    a1=0.55*math.sin(ph);a2=0.55*math.sin(ph+math.pi)
    leg(a2,max(0,-math.sin(ph+math.pi+.7))*.8);
    # thân, giáp, khiên
    d.polygon([P(134,240),P(170,240),P(176,128),P(126,128)],fill=255)
    d.rounded_rectangle([P(118,118),P(184,196)],radius=16*S,fill=255)
    leg(a1,max(0,-math.sin(ph+.7))*.8)
    d.ellipse([P(130,72),P(170,112)],fill=255)                       # đầu
    d.pieslice([P(124,56),P(176,112)],180,360,fill=255)              # mũ
    d.polygon([P(166,86),P(190,104),P(184,118),P(160,100)],fill=255) # miếng che gáy
    d.polygon([P(130,62),P(172,62),P(176,44),P(126,44)],fill=255)    # mào mũ
    d.line([P(150,176),P(142+4*math.sin(ph),250)],fill=255,width=16*S)   # tay sau
    d.line([P(176,146),P(214,70)],fill=255,width=5*S);d.ellipse([P(200,54),P(232,84)],fill=255)  # gậy mang đồ
    d.line([P(160,172),P(60,28)],fill=255,width=5*S);d.polygon([P(60,28),P(46,14),P(70,20)],fill=255) # giáo pilum
    d.rounded_rectangle([P(96,134),P(150,292)],radius=22*S,fill=255)   # khiên scutum
    im=im.resize((int(w/S*sc),int(h/S*sc)),Image.LANCZOS)
    m=np.asarray(im,np.float32)/255
    edge=np.clip(m-ndshift(m,(3,3),order=1),0,1)               # ánh sáng viền trăng
    rgb=np.stack([m*17+edge*95,m*19+edge*106,m*22+edge*118],-1)
    return rgb,m,edge.max()
SPR={}
def getspr(ph,sc):
    key=(int(ph/(2*math.pi)*16)%16,sc)
    if key not in SPR: SPR[key]=sprite(key[0]/16*2*math.pi,sc)
    return SPR[key]
# ---------- lính
NS=12;V=150.0;T0=2.0
sold=[]
for i in range(NS):
    back=i%2
    sold.append(dict(x0=1160+i*112+back*36,rank=back,sc=(.86 if back else 1.0),feet=1380 if back else 1470,ph0=rng.uniform(0,6.28)))
def sx(s,t): return s['x0']-V*(t-T0)
# ---------- chữ
def smooth(a,b,t): u=np.clip((t-a)/(b-a),0,1);return u*u*(3-2*u)
words=[(w[0],w[1],w[2]) for w in T if w[1]<DUR]
segs=[];cur=[]
for w in words:
    cur.append(w)
    if len(cur)>=6 or w[0].endswith(('.',',')): segs.append(cur);cur=[]
if cur: segs.append(cur)
def sub_at(t):
    for s in segs:
        if s[0][1]-.05<=t<=s[-1][2]+.25: return ' '.join(x[0] for x in s)
    return ''
def wrap2(txt,f,mw):
    ws=txt.split();a='';lines=[]
    for w in ws:
        if f.getlength((a+' '+w).strip())>mw and a: lines.append(a);a=w
        else:a=(a+' '+w).strip()
    lines.append(a);return lines
def tag(img,txt,cx,cy,col,t,t0,sz=34,t1=99):
    a=smooth(t0,t0+.4,t)*(1-smooth(t1,t1+.3,t))
    if a<=0: return
    f=fnt(sz);w=f.getlength(txt)+56;h=sz+34
    L=Image.new('RGBA',(int(w),int(h)),(0,0,0,0));d=ImageDraw.Draw(L)
    d.rectangle([0,0,w-1,h-1],fill=(18,16,12,int(225*a)),outline=col+(int(255*a),),width=3)
    d.text((28,15),txt,font=f,fill=col+(int(255*a),));img.alpha_composite(L,(int(cx-w/2),int(cy-h/2)))
LOGO=Image.open(R+'assets/logo/nguoi-gac-su.png').convert('RGBA').resize((130,130));LOGO.putalpha(LOGO.split()[3].point(lambda v:int(v*.8)))
# ---------- khung hình
foot=[]
def frame(t):
    img=BG.copy()
    # vết chân (đến khi lính đi qua)
    lead=min(sx(s,t) for s in sold)
    pr=np.zeros((H,W),np.float32)
    for rank,(fy,sc) in enumerate(((1470,1.0),(1380,.86))):
        for px in np.arange(60,1300,46*sc):
            if px>lead+40 and px<1180-0 and t>T0:
                yy_=int(fy+4+(8 if (int(px/46)%2) else -4)*sc)
                if 0<=int(px)<W: 
                    r0=slice(max(0,yy_-7),yy_+7);c0=slice(max(0,int(px)-17),min(W,int(px)+17))
                    pr[r0,c0]=np.maximum(pr[r0,c0],.55)
    pr=gaussian_filter(pr,2.2);img*= (1-.7*pr[...,None])
    def fog(img,idx,sp,al,yc,sg,wall):
        n=fogs[idx];off=int((t*sp+idx*400)%1080);tex=np.hstack([n,n])[:,off:off+W]
        tex=np.clip(cv2.resize(tex,(W,H),interpolation=cv2.INTER_LINEAR),0,1)
        a=np.clip(tex**1.2*al*1.7*vprof(yc,sg)+wall*vprof(yc,sg+260)*tex*.9,0,.93)
        return img*(1-a[...,None])+fogcol*a[...,None]
    left=(np.clip((560-np.arange(W))/560,0,1)[None,:]**1.3)*smooth(3,8,t)
    img=fog(img,0,10,.55,1250,230,left)
    hz=vprof(965,70)*.38;img=img*(1-hz[...,None])+fogcol*hz[...,None]
    img=fog(img,1,16,.45,1330,260,left)
    ga=1-smooth(14.3,16.3,t)
    for s in sorted(sold,key=lambda s:s['feet']):
        x=sx(s,t)
        if x<-120 or x>W+160: continue
        rgb,m,_=getspr((t-T0)*2*math.pi*1.85+s['ph0'],s['sc'])
        h_,w_=m.shape;x0=int(x-w_*.5);y0=int(s['feet']-h_*400/430)
        fade=smooth(150,520,x)*ga
        if fade<=0: continue
        xa,xb=max(0,x0),min(W,x0+w_);ya,yb=max(0,y0),min(H,y0+h_)
        if xa>=xb or ya>=yb: continue
        sub=m[ya-y0:yb-y0,xa-x0:xb-x0,None]*fade
        img[ya:yb,xa:xb]=img[ya:yb,xa:xb]*(1-sub)+rgb[ya-y0:yb-y0,xa-x0:xb-x0]*fade
    img=fog(img,2,24,.22,1400,200,left*.5)
    # đồng bộ màu: nhạt dần khi "không có tài liệu"
    g=smooth(14.3,15.6,t)
    if g>0:
        lum=img.mean(-1,keepdims=True);img=img*(1-.65*g)+lum*.65*g;img*= (1-.25*g)
    vg=1-.5*np.clip(((xx-.5)**2*1.2+(yy-.5)**2*.9)*1.8,0,1);img*=vg[...,None]
    img+=rng.normal(0,3.2,(H,W,1)).astype(np.float32)
    im=Image.fromarray(np.clip(img,0,255).astype(np.uint8)).convert('RGBA')
    d=ImageDraw.Draw(im)
    # nhãn minh họa
    f=fnt(26);d.rectangle([48,96,48+f.getlength('MINH HỌA · KHÔNG PHẢI TƯ LIỆU')+36,150],fill=(14,12,10,200),outline=(150,138,110,255),width=2)
    d.text((66,106),'MINH HỌA · KHÔNG PHẢI TƯ LIỆU',font=f,fill=(214,200,168,255))
    im.alpha_composite(LOGO,(W-44-130,34))
    tag(im,'TIỂU THUYẾT 1954',540,1010,(214,176,90),t,9.7,34,14.2)
    tag(im,'PHIM 2010',540,1090,(214,176,90),t,12.6,34,14.2)
    tag(im,'KHÔNG TÀI LIỆU CỔ NÀO KỂ CẢNH ĐÓ',540,1010,(206,60,52),t,14.35,30)
    # phụ đề
    s=sub_at(t)
    if s:
        d=ImageDraw.Draw(im);f=fnt(46);ln=wrap2(s,f,900)
        d.rectangle([0,1480,W,1480+len(ln)*62+60],fill=(0,0,0,110))
        for i,l in enumerate(ln): d.text((W/2-f.getlength(l)/2,1505+i*62),l,font=f,fill=(240,236,226,255))
    return np.asarray(im.convert('RGB'))
# ---------- âm thanh
def audio():
    sr=44100;n=int(DUR*sr);r=np.random.default_rng(3)
    from scipy.signal import butter,lfilter
    wn=lfilter(*butter(2,300/sr*2),r.normal(size=n));wn/=np.abs(wn).max();wind=wn*(.55+.25*np.sin(np.arange(n)/sr*.7))*.3
    st=np.zeros(n);tt=np.arange(int(.35*sr))/sr
    thud=np.sin(2*np.pi*68*tt)*np.exp(-tt*16)+lfilter(*butter(2,[300/sr*2,1400/sr*2],'band'),r.normal(size=tt.size))*np.exp(-tt*30)*.5
    t=2.2
    while t<DUR-.4:
        amp=smooth(2.2,3.6,t)*(1-smooth(14.3,16.3,t))*(.85+.3*r.random());i=int(t*sr);st[i:i+thud.size]+=thud*amp*.7
        if r.random()<.25:                              # tiếng kim loại khẽ
            c=lfilter(*butter(2,[2800/sr*2,5200/sr*2],'band'),r.normal(size=int(.12*sr)))*np.exp(-np.arange(int(.12*sr))/sr*40);st[i+800:i+800+c.size]+=c*amp*.08
        t+=0.545*(1+.02*r.normal())
    a=np.clip(wind+st,-1,1);a*=np.minimum(1,np.arange(n)/sr/1.2)
    import wave;w=wave.open('/tmp/pilot4_amb.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((a*32000).astype(np.int16).tobytes());w.close()
audio()
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-t',str(DUR),'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','/tmp/pilot4_v.mp4'],stdin=subprocess.PIPE)
for i in range(int(DUR*FPS)):
    p.stdin.write(frame(i/FPS).tobytes())
    if i%90==0: print(i,flush=True)
p.stdin.close();p.wait()
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/pilot4_v.mp4','-i',R+'assets/thu_giong_hai/bi4_voice.m4a','-i','/tmp/pilot4_amb.wav','-filter_complex','[1:a]atrim=0:18,asetpts=N/SR/TB[v];[2:a]volume=.9[a];[v][a]amix=inputs=2:normalize=0:duration=longest[m]','-map','0:v','-map','[m]','-t',str(DUR),'-c:v','copy','-c:a','aac','-b:a','160k',OUT])
print('xong',OUT)
