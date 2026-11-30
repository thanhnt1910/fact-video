# Khung dọc 9:16: nền là tranh màu đầy khung (đổi theo đoạn, mờ chồng) có chuyển động nhẹ (mưa, hoa rơi, lá, sương); hai người ngồi yên ở tiền cảnh (cắt khỏi nền trắng)
import numpy as np,cv2,subprocess,sys
from PIL import Image
W,H,FPS=1080,1920,24
def nen(p):
    im=Image.open(p).convert('RGB');s=H/im.height;im=im.resize((int(im.width*s)+1,H),Image.LANCZOS)
    x=(im.width-W)//2;return np.asarray(im.crop((x,0,x+W,H)),np.float32)/255
def cut(p,hh,cx,base):
    r=np.asarray(Image.open(p).convert('RGB'),np.float32)/255
    cs=np.concatenate([r[:30,:30].reshape(-1,3),r[:30,-30:].reshape(-1,3),r[-30:,:30].reshape(-1,3),r[-30:,-30:].reshape(-1,3)]);bgc=np.median(cs,axis=0)
    d=np.abs(r-bgc).max(-1);m=(d<.10).astype(np.uint8);n,lab=cv2.connectedComponents(m)
    edge=set(lab[0,:])|set(lab[-1,:])|set(lab[:,0])|set(lab[:,-1]);conn=np.isin(lab,[e for e in edge if e!=0])&(m>0)
    sm=np.clip((d-.05)/.12,0,1);sm=sm*sm*(3-2*sm);a=np.where(conn,sm,1.).astype(np.float32);a=cv2.GaussianBlur(a,(0,0),.8)
    f=np.clip(r/np.clip(bgc,.5,1)*.99,0,1)
    ys,xs=np.where(a>.5);y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
    # vùng trắng kín giữa chân ghế/bàn (nằm ở nửa dưới) cũng là nền
    m2=((d<.04)&(~conn)).astype(np.uint8);n2,lab2,st,cen=cv2.connectedComponentsWithStats(m2)
    for q in range(1,n2):
        if st[q,cv2.CC_STAT_AREA]>60 and cen[q][1]>y0+.55*(y1-y0): a[lab2==q]=0
    a=cv2.GaussianBlur(a,(0,0),.8)
    f=f[y0:y1+1,x0:x1+1];a=a[y0:y1+1,x0:x1+1];k=hh/f.shape[0]
    f=cv2.resize(f,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
    out=np.zeros((H,W,3),np.float32);al=np.zeros((H,W),np.float32)
    fh,fw=a.shape;xx=int(cx-fw/2);yy=int(base-fh)
    out[yy:yy+fh,xx:xx+fw]=f;al[yy:yy+fh,xx:xx+fw]=a
    return out,al
# argv: người kể, người nghe, bàn, 4 nền, ra
LAY=[(sys.argv[1],760,285,1735),(sys.argv[2],760,800,1735),(sys.argv[3],430,545,1745)]
BG=[nen(p) for p in sys.argv[4:8]];PEO=[cut(*l) for l in LAY];OUT=sys.argv[8]
sh=np.zeros((H,W),np.float32)
for _,al in PEO[:2]:
    ys=np.where(al.max(1)>.5)[0];xs=np.where(al.max(0)>.5)[0]
    cv2.ellipse(sh,((xs.min()+xs.max())//2,ys.max()-6),((xs.max()-xs.min())//2,26),0,0,360,.4,-1)
sh=cv2.GaussianBlur(sh,(0,0),18)
rg=np.random.default_rng(11)
class P:
    def __init__(s,n,kind):
        s.k=kind;s.x=rg.random(n)*W;s.y=rg.random(n)*H;s.v=(.6+rg.random(n)*.8);s.ph=rg.random(n)*6.28;s.s=.5+rg.random(n)
def draw(im,kind,t,ps):
    ov=np.zeros((H,W,3),np.float32);al=np.zeros((H,W),np.float32)
    for i in range(len(ps.x)):
        if kind=='mua':
            x=(ps.x[i]-t*160*ps.v[i])%W;y=(ps.y[i]+t*1500*ps.v[i])%H;L=34+30*ps.s[i]
            cv2.line(al,(int(x),int(y)),(int(x-L*.22),int(y-L)),.5,1,cv2.LINE_AA)
        elif kind=='hoa':
            x=(ps.x[i]+np.sin(t*1.3+ps.ph[i])*60-t*40)%W;y=(ps.y[i]+t*110*ps.v[i])%H
            cv2.ellipse(al,(int(x),int(y)),(int(7*ps.s[i]),int(4*ps.s[i])),np.degrees(t*2+ps.ph[i]),0,360,.9,-1,cv2.LINE_AA)
        elif kind=='la':
            x=(ps.x[i]+np.sin(t*1.1+ps.ph[i])*70+t*30)%W;y=(ps.y[i]+t*95*ps.v[i])%H
            cv2.ellipse(al,(int(x),int(y)),(int(9*ps.s[i]),int(4*ps.s[i])),np.degrees(t*1.5+ps.ph[i]),0,360,.85,-1,cv2.LINE_AA)
        elif kind=='bui':
            x=(ps.x[i]+np.sin(t*.6+ps.ph[i])*40)%W;y=(ps.y[i]-t*18*ps.v[i])%H
            cv2.circle(al,(int(x),int(y)),int(2+2*ps.s[i]),.55*(.6+.4*np.sin(t*2+ps.ph[i])),-1,cv2.LINE_AA)
    col={'mua':(.78,.86,.95),'hoa':(1.,.72,.80),'la':(.85,.62,.22),'bui':(1.,.95,.7)}[kind]
    return im*(1-al[...,None])+np.array(col,np.float32)*al[...,None]
KIND=['bui','la','hoa','mua'];NP=[90,45,60,170];PS=[P(n,k) for n,k in zip(NP,KIND)]
def mist(im,t,a):
    yy,xx=np.mgrid[0:H//8,0:W//8].astype(np.float32)
    f=(np.sin(xx/9+t*.35)+np.sin(yy/6-t*.2+xx/17)+2)/4;f=cv2.resize(f,(W,H))
    band=np.exp(-((np.arange(H)-H*.5)/(H*.16))**2)[:,None]
    return im*(1-a*.28*f[...,None]*band[...,None])+a*.28*f[...,None]*band[...,None]*np.array([.95,.95,.97],np.float32)
SEG=6.0;XF=1.0;SECS=int(SEG*4)
wr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20',OUT],stdin=subprocess.PIPE)
def lop(i,t):
    z=1+.05*((t-i*SEG)/SEG);M=cv2.getRotationMatrix2D((W/2,H*.45),0,z);im=cv2.warpAffine(BG[i],M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    im=mist(im,t,1.) if i in(0,3) else im
    return draw(im,KIND[i],t,PS[i])
for f in range(SECS*FPS):
    t=f/FPS;i=min(3,int(t//SEG));im=lop(i,t)
    if i<3 and t>(i+1)*SEG-XF: u=(t-((i+1)*SEG-XF))/XF;im=im*(1-u)+lop(i+1,t)*u
    im=im*(1-sh[...,None])
    for fg,al in PEO:
        im=im*(1-al[...,None])+fg*al[...,None]
    wr.stdin.write((np.clip(im,0,1)*255).astype(np.uint8).tobytes())
wr.stdin.close();wr.wait()
