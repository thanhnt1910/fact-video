# Video dọc 9:16 hỏi đáp tm29: nền tranh màu đổi theo đoạn (có hoa rơi, mưa, bụi sáng), người kể cố định và người nghe ngồi bàn trà; phụ đề dưới.
# Chạy: python dai_tm29h.py render out.mp4 <khung_đầu> <khung_cuối>   |   python dai_tm29h.py tong  (in tổng số khung)
import numpy as np,cv2,json,sys,os,re
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,24
MA=os.environ.get('HD','hd1')
R=os.environ.get('RAIZ','.')+'/'
CFG=json.load(open(R+f'ke-hoach/hoi-dap/{MA}.json'))
TL=json.load(open(R+f'phim_ban_do/{MA}_timeline.json'));DOAN=TL['doan'];TONG=TL['tong']+1.5
NF=int(TONG*FPS)
# đoạn kịch bản (số thứ tự đoạn người kể) -> tranh nền
CAN=[tuple(x) for x in CFG['CAN']]
KIND=CFG['KIND']
def idx_canh(n):  # n là mã đoạn người kể
    k=n-CFG['ke_id']
    for i,(a,b) in enumerate(CAN):
        if a<=k<=b: return i
    return len(CAN)-1
# thời điểm bắt đầu từng cảnh = bắt đầu đoạn người kể đầu tiên của cảnh
ST=[0.]*len(CAN);seen=set();cur_scene=0;SC_OF=[]  # cảnh của từng mục timeline
for x in DOAN:
    if x['tu']=='ke': cur_scene=idx_canh(x['n'])
    SC_OF.append(cur_scene)
    if cur_scene not in seen and x['tu']=='ke': ST[cur_scene]=x['bat_dau'] if cur_scene else 0.;seen.add(cur_scene)
EN=ST[1:]+[TONG]
def nen(i):
    p=R+CFG['nen_dir']+f'/c{i+1:02d}.jpg'
    if not os.path.exists(p): p=R+f'assets/anh_2d/NBTM28B_kg/b0{i%4+1}.jpg'
    im=Image.open(p).convert('RGB');s=H*1.06/im.height;im=im.resize((int(im.width*s)+1,int(H*1.06)),Image.LANCZOS)
    x=(im.width-int(W*1.06))//2;return np.asarray(im.crop((x,0,x+int(W*1.06),int(H*1.06))),np.float32)/255
BG={}
def bg(i,t):
    if i not in BG:
        if len(BG)>3: BG.pop(next(iter(BG)))
        BG[i]=nen(i)
    b=BG[i];z=1+.06*min(1,max(0,(t-ST[i])/max(1,EN[i]-ST[i])))*1.0
    hh,ww=b.shape[:2];cw,ch=int(ww/z),int(hh/z);x0=(ww-cw)//2;y0=int((hh-ch)*.55)
    return cv2.resize(b[y0:y0+ch,x0:x0+cw],(W,H),interpolation=cv2.INTER_LINEAR)[:H,:W]
# ---- nhân vật
def cut(p,hh):
    r=np.asarray(Image.open(p).convert('RGB'),np.float32)/255
    cs=np.concatenate([r[:30,:30].reshape(-1,3),r[:30,-30:].reshape(-1,3),r[-30:,:30].reshape(-1,3),r[-30:,-30:].reshape(-1,3)]);bgc=np.median(cs,axis=0)
    d=np.abs(r-bgc).max(-1);m=(d<.10).astype(np.uint8);n,lab=cv2.connectedComponents(m)
    edge=set(lab[0,:])|set(lab[-1,:])|set(lab[:,0])|set(lab[:,-1]);conn=np.isin(lab,[e for e in edge if e!=0])&(m>0)
    sm=np.clip((d-.05)/.12,0,1);sm=sm*sm*(3-2*sm);a=np.where(conn,sm,1.).astype(np.float32);a=cv2.GaussianBlur(a,(0,0),.8)
    f=np.clip(r/np.clip(bgc,.5,1)*.99,0,1)
    ys,xs=np.where(a>.5);y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
    m2=((d<.04)&(~conn)).astype(np.uint8);n2,lab2,st,cen=cv2.connectedComponentsWithStats(m2)
    for q in range(1,n2):
        if st[q,cv2.CC_STAT_AREA]>60 and cen[q][1]>y0+.55*(y1-y0): a[lab2==q]=0
    a=cv2.GaussianBlur(a,(0,0),.8)
    f=f[y0:y1+1,x0:x1+1];a=a[y0:y1+1,x0:x1+1];k=hh/f.shape[0]
    return cv2.resize(f,None,fx=k,fy=k,interpolation=cv2.INTER_AREA),cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
NK=os.environ.get('NGUOI_KE','ke-hoach/nhan-vat/refs/nguoi_ke.jpg');NG=os.environ.get('NGUOI_NGHE',CFG['nguoi_nghe'])
PEO=[]
for p,hh,cx,base in [(NK,760,285,1500),(NG,760,800,1500),('assets/anh_2d/NBTM28N_kg/t01.jpg',430,545,1510)]:
    f,a=cut(R+p,hh);fh,fw=a.shape;PEO.append((f,a,int(cx-fw/2),int(base-fh)))
Y0=min(p[3] for p in PEO)-30
SH=np.zeros((H,W),np.float32)
for f,a,x,y in PEO[:2]: cv2.ellipse(SH,(x+a.shape[1]//2,y+a.shape[0]-6),(a.shape[1]//2,26),0,0,360,.4,-1)
SH=cv2.GaussianBlur(SH,(0,0),18)[Y0:]
# ---- hạt
rg=np.random.default_rng(11)
class P:
    def __init__(s,n): s.x=rg.random(n)*W;s.y=rg.random(n)*H;s.v=.6+rg.random(n)*.8;s.ph=rg.random(n)*6.28;s.s=.5+rg.random(n)
NPC={'mua':170,'hoa':60,'la':45,'bui':90,'than':60};PS={k:P(n) for k,n in NPC.items()}
COL={'mua':(.78,.86,.95),'hoa':(1.,.72,.80),'la':(.85,.62,.22),'bui':(1.,.95,.7),'than':(1.,.55,.15)}
def hat(im,kind,t):
    ps=PS[kind];al=np.zeros((H,W),np.float32)
    for i in range(len(ps.x)):
        if kind=='mua':
            x=(ps.x[i]-t*160*ps.v[i])%W;y=(ps.y[i]+t*1500*ps.v[i])%H;L=34+30*ps.s[i];cv2.line(al,(int(x),int(y)),(int(x-L*.22),int(y-L)),.5,1,cv2.LINE_AA)
        elif kind=='hoa':
            x=(ps.x[i]+np.sin(t*1.3+ps.ph[i])*60-t*40)%W;y=(ps.y[i]+t*110*ps.v[i])%H;cv2.ellipse(al,(int(x),int(y)),(int(7*ps.s[i]),int(4*ps.s[i])),np.degrees(t*2+ps.ph[i]),0,360,.9,-1,cv2.LINE_AA)
        elif kind=='la':
            x=(ps.x[i]+np.sin(t*1.1+ps.ph[i])*70+t*30)%W;y=(ps.y[i]+t*95*ps.v[i])%H;cv2.ellipse(al,(int(x),int(y)),(int(9*ps.s[i]),int(4*ps.s[i])),np.degrees(t*1.5+ps.ph[i]),0,360,.85,-1,cv2.LINE_AA)
        elif kind=='than':
            x=(ps.x[i]+np.sin(t*.9+ps.ph[i])*50)%W;y=(ps.y[i]-t*140*ps.v[i])%H;cv2.circle(al,(int(x),int(y)),int(2+2*ps.s[i]),.8*(.5+.5*np.sin(t*5+ps.ph[i])),-1,cv2.LINE_AA)
        else:
            x=(ps.x[i]+np.sin(t*.6+ps.ph[i])*40)%W;y=(ps.y[i]-t*18*ps.v[i])%H;cv2.circle(al,(int(x),int(y)),int(2+2*ps.s[i]),.55*(.6+.4*np.sin(t*2+ps.ph[i])),-1,cv2.LINE_AA)
    return im*(1-al[...,None])+np.array(COL[kind],np.float32)*al[...,None]
def suong(im,t):
    yy,xx=np.mgrid[0:H//8,0:W//8].astype(np.float32);f=(np.sin(xx/9+t*.35)+np.sin(yy/6-t*.2+xx/17)+2)/4;f=cv2.resize(f,(W,H))
    band=np.exp(-((np.arange(H)-H*.5)/(H*.16))**2)[:,None];a=(.22*f*band)[...,None]
    return im*(1-a)+a*np.array([.95,.95,.97],np.float32)
# ---- mặt đất và chiếu: để người ngồi trên nền phẳng thay vì bậc thang hay mặt nước
DAT=[tuple(c) for c in CFG.get('dat',[])]
_yy=np.arange(H,dtype=np.float32)[:,None]
_u=np.clip((_yy-1290)/150,0,1);GM=(_u*_u*(3-2*_u))[...,None]*np.ones((1,W,1),np.float32)
_rg=np.random.default_rng(5);GN=cv2.GaussianBlur(_rg.random((H,W)).astype(np.float32),(0,0),2.2)[...,None];GN=(GN-GN.mean())/GN.std()
GN2=cv2.GaussianBlur(_rg.random((H,W)).astype(np.float32),(0,0),14)[...,None];GN2=(GN2-GN2.mean())/GN2.std()
SHD=np.zeros((H,W),np.float32);cv2.ellipse(SHD,(545,1512),(520,92),0,0,360,.55,-1);SHD=cv2.GaussianBlur(SHD,(0,0),22)[...,None]
MA_=np.zeros((H,W),np.float32);cv2.ellipse(MA_,(545,1492),(500,84),0,0,360,1.,-1,cv2.LINE_AA)
_xx=np.arange(W,dtype=np.float32)[None,:]
_wv=(.5+.5*np.sin((_yy*1.15)))*(.6+.4*np.sin(_xx*.55+_yy*.05))
MAT_COL=(np.array([.80,.67,.46],np.float32)*(0.88+.12*_wv[...,None])).astype(np.float32)
_ed=cv2.GaussianBlur(MA_,(0,0),3);_ring=np.clip((MA_-cv2.erode(MA_,np.ones((13,13),np.uint8)))*1.0,0,1)
MAT_COL=MAT_COL*(1-.35*_ring[...,None])+np.array([.52,.36,.20],np.float32)*.35*_ring[...,None]
MA_=cv2.GaussianBlur(MA_,(0,0),.9)[...,None]
def dat(im,i):
    c=np.array((DAT[i] if i<len(DAT) else (150,135,95)),np.float32)/255
    g=c*(1+.07*GN+.05*GN2)*(1-.22*np.clip((_yy-1430)/490,0,1)[...,None])
    im=im*(1-GM)+np.clip(g,0,1)*GM
    im=im*(1-SHD)
    return im*(1-MA_)+MAT_COL*MA_
def canh(i,t):
    im=dat(bg(i,t),i)
    if KIND[i] in('bui','than') and i in(0,7,8,10,13,15,20,21,23): im=suong(im,t)
    return hat(im,KIND[i],t)
# ---- chữ
FONT=R+'assets/fonts/Lora-Variable.ttf'
def F(sz):
    f=ImageFont.truetype(FONT,sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f
def cuon(text,font,maxw):
    out=[];line=''
    for w in text.split():
        t=(line+' '+w).strip()
        if font.getlength(t)<=maxw: line=t
        else: out.append(line);line=w
    return out+[line] if line else out
def chia(text,n=2,maxw=860):
    f=F(44);L=cuon(text,f,maxw);return [' '.join(L[i:i+n]) for i in range(0,len(L),n)]
PH={}
def phu(chunk,mau):
    k=(chunk,mau)
    if k in PH: return PH[k]
    f=F(44);L=cuon(chunk,f,860);h=len(L)*58+10
    im=Image.new('RGBA',(W,h),(0,0,0,0));d=ImageDraw.Draw(im)
    for j,l in enumerate(L):
        w=f.getlength(l);d.text(((W-w)/2,j*58+4),l,font=f,fill=mau,stroke_width=4,stroke_fill=(10,10,10,255))
    a=np.asarray(im,np.float32)/255;PH[k]=(a[...,:3],a[...,3],h);return PH[k]
# phụ đề theo thời gian: mỗi đoạn chia thành các khúc 2 dòng, thời gian theo số chữ
SUB=[]
for x in DOAN:
    ch=chia(x['text']);tot=sum(len(c) for c in ch);t=x['bat_dau'];dur=x['ket_thuc']-x['bat_dau']
    for c in ch:
        d=dur*len(c)/tot;SUB.append((t,t+d,c,x['tu']));t+=d
def phu_t(t):
    for a,b,c,tu in SUB:
        if a<=t<b+0.15: return c,tu
    return None
TIT=CFG['tieu_de']
LOGO=np.asarray(Image.open(R+'assets/logo/nguoi-gac-su.png').convert('RGBA').resize((130,130),Image.LANCZOS),np.float32)/255
def khung(f):
    t=f/FPS;i=0
    for j in range(len(CAN)):
        if t>=ST[j]-.5: i=j
    im=canh(i,t)
    if i+1<len(CAN) and t>ST[i+1]-.5:
        u=min(1,(t-(ST[i+1]-.5))/1.0);im=im*(1-u)+canh(i+1,t)*u
    sp=None
    for x in DOAN:
        if x['bat_dau']-.1<=t<=x['ket_thuc']+.1: sp=x['tu']
    # người ngồi (chỉ vùng đáy)
    roi=im[Y0:];roi=roi*(1-SH[...,None])
    for k,(fg,a,x,y) in enumerate(PEO):
        dy=0
        if (k==0 and sp=='ke') or (k==1 and sp=='nghe'): dy=int(round(3*np.sin(t*7.5)))
        yy=y+dy-Y0;fh,fw=a.shape;sl=roi[yy:yy+fh,x:x+fw];al=a[...,None];sl[:]=sl*(1-al)+fg*al
    im=np.vstack([im[:Y0],roi]) if False else im;im[Y0:]=roi
    # phụ đề
    r=phu_t(t)
    if r:
        c,tu=r;gr=np.clip(np.minimum((np.arange(1500,1700)-1500)/25,(1700-np.arange(1500,1700))/25),0,1)[:,None,None];im[1500:1700]*=1-.4*gr;rgb,al,h=phu(c,(255,255,255,255) if tu=='ke' else (255,230,120,255));y=1548;im[y:y+h]=im[y:y+h]*(1-al[...,None])+rgb*al[...,None]
    # chữ mở đầu 0–6 giây
    if t<6.5:
        u=min(1,t/.4)*min(1,(6.5-t)/.5);rgb,al,h=phu(TIT,(255,255,255,255));ff=F(62)
        L=cuon(TIT,ff,760);hh=len(L)*80+30;lay=Image.new('RGBA',(W,hh),(0,0,0,0));dd=ImageDraw.Draw(lay)
        for j,l in enumerate(L): dd.text(((W-ff.getlength(l))/2,j*80+10),l,font=ff,fill=(255,255,255,255),stroke_width=6,stroke_fill=(10,10,10,255))
        a2=np.asarray(lay,np.float32)/255;y=320;im[y:y+hh]=im[y:y+hh]*(1-a2[...,3:4]*u)+a2[...,:3]*a2[...,3:4]*u
    # logo
    lg=LOGO;y,x=150,W-44-130;im[y:y+130,x:x+130]=im[y:y+130,x:x+130]*(1-lg[...,3:4]*.8)+lg[...,:3]*lg[...,3:4]*.8
    return (np.clip(im,0,1)*255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='tong': print(NF)
    else:
        import subprocess
        out,f0,f1=sys.argv[2],int(sys.argv[3]),min(int(sys.argv[4]),NF)
        wr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-crf','21',out],stdin=subprocess.PIPE)
        for f in range(f0,f1): wr.stdin.write(khung(f).tobytes())
        wr.stdin.close();wr.wait()
