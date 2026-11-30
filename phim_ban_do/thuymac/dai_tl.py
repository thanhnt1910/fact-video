# Video dọc 9:16 dạng tư liệu: cảnh minh họa chuyển động (zoom và lướt), hoa lá bụi sương rơi, thẻ ngày tháng, mốc thời gian, thẻ trích dẫn; phụ đề trong vùng an toàn.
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
    nf=CFG.get('nen_files')
    p=R+CFG['nen_dir']+'/'+(nf[i] if nf else f'c{i+1:02d}.jpg')
    im=Image.open(p).convert('RGB');s=H*1.06/im.height;im=im.resize((int(im.width*s)+1,int(H*1.06)),Image.LANCZOS)
    return np.asarray(im,np.float32)/255
BG={}
def bg(i,t):
    if i not in BG:
        if len(BG)>3: BG.pop(next(iter(BG)))
        BG[i]=nen(i)
    b=BG[i];pr=min(1,max(0,(t-ST[i])/max(1,EN[i]-ST[i])));z=1+.08*pr
    hh,ww=b.shape[:2];ch=int(hh/z);cw=min(ww,int(ch*W/H));pan=(.3+.4*pr) if i%2==0 else (.7-.4*pr)
    x0=int((ww-cw)*pan);y0=int((hh-ch)*.55)
    return cv2.resize(b[y0:y0+ch,x0:x0+cw],(W,H),interpolation=cv2.INTER_LINEAR)[:H,:W]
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
VIG=None
def hieu_ung(im,f):
    global VIG
    if VIG is None:
        yy,xx=np.mgrid[0:H,0:W];r=np.sqrt(((xx-W/2)/(W*.62))**2+((yy-H/2)/(H*.62))**2);VIG=(1-.38*np.clip(r-.45,0,1)**1.4)[...,None].astype(np.float32)
    gr=im.mean(2,keepdims=True);im=gr+(im-gr)*.88;im=im*np.array([1.03,1.0,.95],np.float32)
    im=im*VIG;rng=np.random.default_rng(f);im=im+rng.normal(0,.022,(H,W,1)).astype(np.float32)
    return im
def canh(i,t):
    im=bg(i,t)
    if KIND[i] in('bui','than') and i%2==0: im=suong(im,t)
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

# ---- thẻ tư liệu
GOLD=(232,190,92,255);WHITE=(255,255,255,255);DIM=(190,185,175,255);BLUE=(150,205,255,255)
def kfont(sz,w=700):
    f=ImageFont.truetype(FONT,sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def panel(w,h):
    im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,w-1,h-1),radius=26,fill=(16,14,12,178),outline=(214,172,84,215),width=3);return im,d
def ctext(d,w,y,txt,f,col):
    d.text(((w-f.getlength(txt))/2,y),txt,font=f,fill=col);return y+int(f.size*1.28)
QW=['Các','vua','Hùng','đã','có','công','dựng','nước,','Bác','cháu','ta','phải','cùng','nhau','giữ','lấy','nước.']
HLM={'none':{}, 'hai_ve':{**{i:BLUE for i in range(0,8)},**{i:GOLD for i in range(8,17)}},'xung_ho':{8:GOLD,9:GOLD,10:GOLD,11:GOLD,12:GOLD},'giu':{14:GOLD,15:GOLD,16:GOLD}}
def c_quote(hl='none',n=17):
    w=900;f=kfont(60);col=HLM[hl];lines=[];cur=[];cw=0
    for i,wd in enumerate(QW):
        l=f.getlength(wd+' ')
        if cw+l>w-110 and cur: lines.append(cur);cur=[];cw=0
        cur.append(i);cw+=l
    lines.append(cur);h=len(lines)*84+150
    im,d=panel(w,h);d.text((38,6),'\u201c',font=kfont(150),fill=(214,172,84,200))
    y=96
    for ln in lines:
        tw=sum(f.getlength(QW[i]+' ') for i in ln)-f.getlength(' ');x=(w-tw)/2
        for i in ln:
            if i<n: d.text((x,y),QW[i],font=f,fill=col.get(i,WHITE))
            x+=f.getlength(QW[i]+' ')
        y+=84
    return im
def c_stamp():
    w=900;h=300;im,d=panel(w,h);y=ctext(d,w,34,'NGÀY 19.9.1954',kfont(76),GOLD);y=ctext(d,w,y+14,'ĐỀN GIẾNG · KHU ĐỀN HÙNG',kfont(38),WHITE);ctext(d,w,y+2,'PHÚ THỌ',kfont(38),WHITE);return im
def wrap(txt,f,mw):
    out=[];ln=''
    for wd in txt.split():
        t=(ln+' '+wd).strip()
        if f.getlength(t)<=mw: ln=t
        else: out.append(ln);ln=wd
    return out+[ln] if ln else out
def c_time(hi,foot=None):
    w=940;ev=[('20.7.1954','Ký Hiệp định Giơnevơ'),('19.9.1954','Bác dặn Đại đoàn 308 tại Đền Giếng'),('10.10.1954','Bộ đội tiếp quản Hà Nội')]
    fd=kfont(36);fc=kfont(30,600);h=330+(110 if foot else 0);im,d=panel(w,h);xs=[150,470,790];yl=92
    d.line((xs[0],yl,xs[2],yl),fill=(214,172,84,200),width=5)
    for k,(x,(dt,ct)) in enumerate(zip(xs,ev)):
        on=(k==hi);r=20 if on else 13;d.ellipse((x-r,yl-r,x+r,yl+r),fill=GOLD if on else (120,110,90,255),outline=WHITE if on else None,width=3)
        tw=fd.getlength(dt);d.text((x-tw/2,yl+34),dt,font=fd,fill=GOLD if on else DIM)
        for j,l in enumerate(wrap(ct,fc,270)): d.text((x-fc.getlength(l)/2,yl+90+j*38),l,font=fc,fill=WHITE if on else DIM)
    if foot:
        for j,l in enumerate(wrap(foot,fc,860)): d.text((w/2-fc.getlength(l)/2,300+j*38),l,font=fc,fill=BLUE)
    return im
def c_chips():
    w=900;h=420;im,d=panel(w,h);ctext(d,w,26,'Ý ghi trong sổ của Chính ủy Song Hào',kfont(36),DIM)
    ch=['Giữ kỷ luật','Bảo vệ dân và tài sản','Tránh xa hoa','Gần dân'];f=kfont(40)
    pos=[(40,100),(40+430,100),(40,100+140),(40+430,100+140)]
    for (x,y),t in zip(pos,ch):
        wd=400;d.rounded_rectangle((x,y,x+wd,y+110),radius=22,fill=(46,40,30,235),outline=(214,172,84,200),width=2)
        ls=wrap(t,f,wd-30)
        for j,l in enumerate(ls): d.text((x+(wd-f.getlength(l))/2,y+(110-len(ls)*52)/2+j*52),l,font=f,fill=WHITE)
    return im
def c_note():
    w=900;h=260;im,d=panel(w,h);y=ctext(d,w,30,'Một số bài viết ghi Bác cảnh báo',kfont(36),DIM);ctext(d,w,y+14,'\u201cviên đạn bọc đường\u201d',kfont(70),GOLD);return im
def c_bien():
    w=900;h=470;im,d=panel(w,h);f1=kfont(34);f2=kfont(46)
    y=ctext(d,w,26,'Hai cách chép trong các nguồn',f1,DIM)
    y=ctext(d,w,y+16,'Bản hai vế',f1,BLUE);y=ctext(d,w,y,'Ngày xưa… / Ngày nay…',f2,WHITE)
    y=ctext(d,w,y+34,'Bản chép gọn',f1,GOLD);ctext(d,w,y,'Một câu liền',f2,WHITE);return im
def c_cuoi():
    w=900;h=230;im,d=panel(w,h);y=ctext(d,w,34,'Giữ nước',kfont(84),GOLD);ctext(d,w,y+4,'bắt đầu từ việc cụ thể',kfont(46),WHITE);return im
def c_anh(path,cap='',nguon=''):
    im0=Image.open(R+path).convert('L');w=860;sc=w/im0.width;im0=im0.resize((w,int(im0.height*sc)));g=np.asarray(im0,np.float32)/255
    g=np.clip((g-.5)*1.05+.5,0,1);rgb=np.stack([g*1.0,g*.93,g*.80],-1);ph=Image.fromarray((rgb*255).astype(np.uint8))
    h=ph.height+120;im,d=panel(900,h);im.paste(ph,(20,20));f=kfont(30,600)
    d.text((450-f.getlength(cap)/2,ph.height+30),cap,font=f,fill=WHITE);f2=kfont(24,500);d.text((450-f2.getlength(nguon)/2,ph.height+72),nguon,font=f2,fill=DIM);return im
BUILD={'anh':c_anh,'quote':c_quote,'stamp':c_stamp,'time':c_time,'chips':c_chips,'note':c_note,'bien':c_bien,'cuoi':c_cuoi}
CC={}
KT={}
for x in DOAN:
    if x['tu']=='ke': KT[x['n']-CFG['ke_id']]=(x['bat_dau'],x['ket_thuc'])
CARDS=[]
for c in CFG.get('the',[]):
    t0=KT[c['k0']][0];t1=KT[c['k1']][1];CARDS.append((t0,t1,c))
def the(im,t):
    for t0,t1,c in CARDS:
        if t0-.05<=t<=t1+.3:
            a=dict(c.get('a',{}))
            if c.get('rev') and c['kind']=='quote': a['n']=min(17,int(17*min(1,(t-t0)/max(.5,(t1-t0)*.55)))+1)
            key=json.dumps([c,a],sort_keys=True)
            if key not in CC:
                CC[key]=np.asarray(BUILD[c['kind']](**a),np.float32)/255
            card=CC[key];h,w=card.shape[:2];u=min(1,(t-t0)/.45)*min(1,(t1+.3-t)/.45);u=max(0,u)
            y=c.get('y',340);x=(W-w)//2;al=card[...,3:4]*u
            im[y:y+h,x:x+w]=im[y:y+h,x:x+w]*(1-al)+card[...,:3]*al
    return im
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
    # phụ đề
    r=phu_t(t)
    if r:
        c,tu=r;gr=np.clip(np.minimum((np.arange(1500,1700)-1500)/25,(1700-np.arange(1500,1700))/25),0,1)[:,None,None];im[1500:1700]*=1-.4*gr;rgb,al,h=phu(c,(255,255,255,255) if tu=='ke' else (255,230,120,255));y=1548;im[y:y+h]=im[y:y+h]*(1-al[...,None])+rgb*al[...,None]
    im=hieu_ung(im,f)
    im=the(im,t)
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
