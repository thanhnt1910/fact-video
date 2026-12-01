# Bộ dựng "Hồ sơ bí ẩn thế giới" cả tập: bảng điều tra theo mốc thời gian lời đọc (bi1_timeline.json)
# Chạy: python dai_ht.py tong | render out.mp4 f0 f1 | sfx out.wav
import sys,os,re,json,math,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
import ht_demo as H
from ht_demo import W,H as HH,FPS,ease,fo,INK,RED,GOLD,BVN,OSW
R=H.R
MA=os.environ.get('BI','bi1')
TLJ=json.load(open(R+f'phim_ban_do/{MA}_timeline.json'));B={x['n']:x for x in TLJ['doan']};TEND=TLJ['tong']
NF=int(TEND*FPS);DOAN={}
for x in TLJ['doan']: DOAN.setdefault(x['doan'],[]).append(x)
H.EV.clear();EV=H.EV
def kn(s): return re.sub(r'[^\wÀ-ỹ]','',s.lower())
def cue(n,key,occ=0,off=0.):
    b=B[n];tk=[kn(w) for w in b['text'].split()];k=kn(key);ix=[i for i,w in enumerate(tk) if w.startswith(k)]
    if len(ix)<=occ: print('THIẾU CUE',n,key,occ,file=sys.stderr)
    i=ix[occ] if len(ix)>occ else 0;ws=b['words'];j=min(len(ws)-1,int(round(i*len(ws)/max(1,len(tk)))));return ws[j][1]+off
def bs(n): return B[n]['t0']
def be(n): return B[n]['t1']
def dstart(d): return DOAN[d][0]['t0']-.05
def dend(d): return DOAN[d][-1]['t1']+.35 if d in DOAN and d<15 else TEND
def nxt(d): return DOAN[d+1][0]['t0']-.25 if d+1 in DOAN else TEND
GRAY=(120,110,95,255);RD=(150,30,30,255);BL=(40,36,32,255)
def wrap(txt,f,mw):
    out=[];ln=''
    for w in txt.split():
        t=(ln+' '+w).strip()
        if f.getlength(t)<=mw: ln=t
        else: out.append(ln);ln=w
    return out+[ln] if ln else out
def row(text,t0,y,size=32,col=INK,center=True,font=None,cps=30,x=34,bar=None):
    ty=H.Ty(text,t0,cps);ty.events();r=dict(ty=ty,font=font or fo(BVN,size),col=col,y=y,center=center,x=x)
    if bar: r['bar']=bar
    return r
def rows_w(text,t0,y,size,mw,col=INK,center=False,cps=30,x=34,lh=1.35):
    f=fo(BVN,size);out=[];t=t0
    for i,l in enumerate(wrap(text,f,mw)): out.append(row(l,t,y+int(i*size*lh),size,col,center,f,cps,x));t+=len(l)/cps
    return out
_id=[0]
def mk(cx,cy,w,h,tilt,rows,sil=None,seed=None):
    _id[0]+=1;return dict(id=f'k{_id[0]}',cx=cx,cy=cy,w=w,h=h,tilt=tilt,seed=seed or _id[0]+30,rows=rows,**({'sil':sil} if sil else {}))
ITEMS=[]   # (loại, dữ liệu, t0, t1)
def card(spec,t0,t1,dy0=-90): ITEMS.append(('card',spec,t0,t1,dy0));EV.append((t0,'paper'))
def stamp(cx,cy,t0,t1,txt='LOẠI',fs=110,shake=True): ITEMS.append(('stamp',(cx,cy,txt,fs),t0,t1,0));EV.append((t0,'stamp'))
def line(a,b,t0,dur,t1,col=(170,30,30),sag=30,th=5): ITEMS.append(('line',(a,b,dur,col,sag,th),t0,t1,0))
def txt_(text,t0,y,size,col,t1,cps=24,font=None): 
    ty=H.Ty(text,t0,cps);ty.events();ITEMS.append(('text',(ty,font or fo(BVN,size),y,col),t0,t1,0))
def tag(text,cx,cy,t0,t1,col=(236,190,90,255),fill=(20,18,16,230),size=26,tilt=0):
    f=fo(BVN,size);w=int(f.getlength(text))+48;h=size+30
    card(mk(cx,cy,w,h,tilt,[row(text,t0+.1,13,size,col,True,f,40)],seed=7),t0,t1,-40);ITEMS[-1][1]['dark']=fill
# ============================================ CẢNH ============================
D1,D2,D3,D4,D5,D6,D7,D8,D9,D10,D11,D12,D13,D14,D15=[range(1)]*15
s=dstart;e=nxt
# ---- D1 mở đầu và hiện trường
n=217001;tdark_end=cue(n,'Oda')
txt_('HỒ SƠ SỐ 01',bs(n)+.3,800,92,(236,230,214,255),tdark_end+.1,12,fo(OSW,92,700))
txt_('NGÀY 2 THÁNG 6 · THIÊN CHÍNH 10 (1582)',cue(n,'Rạng'),930,34,(214,200,168,255),tdark_end+.1,24)
txt_('KINH ĐÔ · CHÙA HONNŌ-JI',cue(n,'Honnoji')if False else cue(n,'chùa'),1000,30,(170,156,128,255),tdark_end+.1,24)
card(mk(300,610,400,520,-4,[row('ODA NOBUNAGA',cue(n,'Oda'),345,40,INK,True,fo(OSW,40,700),16),row('chết tại Honnō-ji',cue(n,'chết'),415,27,(90,30,30,255),True,None,18),row('Kanō Sōshū · 1583 · tư liệu công cộng',cue(n,'chết')+.5,468,18,(110,96,76,255),True,None,40)],sil=290,seed=1),cue(n,'Oda')-.2,e(2));ITEMS[-1][1]['img']=(R+'assets/tu_lieu/bi1/ung_vien/Odanobunaga.jpg',.38)
tag('THI THỂ: KHÔNG TÌM THẤY',300,930,cue(n,'thể'),e(2),(176,28,28,255),(232,222,200,255),27,-5)
# ---- D2 người ra tay
n=217002
card(mk(770,590,400,520,3.5,[row('AKECHI MITSUHIDE',cue(n,'Akechi'),345,36,INK,True,fo(OSW,36,700),16),row('ra tay',cue(n,'ra',1),415,27,(90,30,30,255),True,None,18),row('Utagawa Yoshiiku · 1867 · tư liệu công cộng',cue(n,'Akechi')+.8,468,18,(110,96,76,255),True,None,40)],sil=290,seed=2),cue(n,'Akechi')-.2,e(2));ITEMS[-1][1]['img']=(R+'assets/tu_lieu/bi1/ung_vien/Akechi_Mitsuhide_5.jpg',.17)
line((300,330),(770,310),cue(n,'Akechi')+.6,1.0,e(2))
card(mk(300,1190,440,330,-1.5,[row('TĂNG VIỆN Ở NARA',cue(n,'tăng'),24,34,INK,True,fo(OSW,34,700),16)]+rows_w('Mitsuhide kéo quân đi, nói là đánh nhà Mōri ở phía tây.',cue(n,'với'),95,26,370,INK,False,28,30),seed=41),cue(n,'tăng')-.2,e(2))
card(mk(780,1190,440,330,1.5,[row('SHINCHŌ KŌKI',cue(n,'Shinchō'),24,34,INK,True,fo(OSW,34,700),16)]+rows_w('Nghe tên quân Akechi, Nobunaga nói: không cần bàn nữa.',cue(n,'chỉ'),95,26,370,INK,False,28,30),seed=42),cue(n,'Shinchō')-.2,e(2))
# ---- D3 chỗ lạ
n=217003
big=mk(540,640,920,640,-1,[row('HỒ SƠ SỐ 01 · ĐỘNG CƠ',bs(n)+.2,28,44,INK,True,fo(OSW,44,700),16),
 row('Người ra tay ............ RÕ',cue(n,'Người'),150,34,INK,False,None,28),row('Người chết .............. RÕ',cue(n,'chết'),240,34,INK,False,None,28),
 dict(row('Vì sao ................. ',cue(n,'Chỉ'),330,34,INK,False,None,28,bar=cue(n,'vì')+.2),barx=300)],seed=61)
card(big,bs(n)-.1,e(3))
ITEMS.append(('qmark',(780,720),cue(n,'vì')+.4,e(3),0));EV.append((cue(n,'vì')+.35,'stinger'))
n2=219031
card(mk(300,1260,440,320,-1.5,[row('NHẬT KÝ YAMASHINA',cue(n2,'Yamashina'),24,32,INK,True,fo(OSW,32,700),16),row('TOKITSUGU',cue(n2,'Yamashina'),68,32,INK,True,fo(OSW,32,700),16)]+rows_w('Ghi diễn biến.',cue(n2,'đều'),135,28,380,INK,True,28),seed=62),cue(n2,'Yamashina')-.2,bs(218032))
card(mk(780,1260,440,320,1.5,[row('NHẬT KÝ YOSHIDA',cue(n2,'Yoshida'),24,32,INK,True,fo(OSW,32,700),16),row('KANEMI',cue(n2,'Yoshida'),68,32,INK,True,fo(OSW,32,700),16)]+rows_w('Từng gặp Mitsuhide sau biến cố. Ghi diễn biến.',cue(n2,'người'),135,26,380,INK,True,26),seed=63),cue(n2,'Yoshida')-.2,bs(218032))
stamp(540,1260,bs(219032)+.25,bs(218032),'KHÔNG GHI ĐỘNG CƠ',64)
n3=218032
card(mk(540,1260,900,320,-1,[row('NGUYÊN GIÁO SƯ HONGŌ KAZUTO',cue(n3,'Hon'),24,34,INK,True,fo(OSW,34,700),16)]+rows_w('Sử liệu ghi hành động của con người, không ghi lòng người.',cue(n3,'sử'),100,32,830,INK,True,28),seed=64),cue(n3,'Hon')-.2,e(3))
# ---- D4 bốn lời giải thích (lưới 2x2)
n=217004
LAB=['OÁN HẬN','THAM VỌNG','HẮC MẠC','SHIKOKU'];SUB=['nguồn viết sau','suy từ chỗ trống','thiếu chứng cứ','thư từ cùng thời']
XY=[(300,600),(780,600),(300,1130),(780,1130)]
for i in range(4):
    t=dstart(4)+.9+.5*i
    card(mk(XY[i][0],XY[i][1],440,470,[-2,2,2.2,-1.6][i],[row(LAB[i],t+.2,232,38 if i<3 else 38,INK,True,fo(OSW,40,700),16),row(SUB[i],t+.7,312,27,(70,48,36,255),True,None,20)],sil=190,seed=70+i),t,e(4),-140)
# ---- bảng nhỏ (D5-D8)
def mini(i,focus_d,verdict_t=None):
    pass
MX=[150,410,670,930]
for i in range(4):
    for d in range(5,9):
        pass
for i in range(4):
    on=[(5,5),(6,6),(7,7),(9,15)][i]
    t0=dstart(5);t1=e(8)
    card(mk(MX[i],1362,236,150,[-2,1.5,-1,2][i],[row(LAB[i],t0+.2+.1*i,52,32,INK,True,fo(OSW,32,700),16)],seed=80+i),t0+.1*i,t1,60)
# ---- D5 oán hận
n=217005;nb=218051;nc=218052
t5=dstart(5)
card(mk(540,720,900,760,-1,[row('LỜI GIẢI THÍCH 1 · OÁN HẬN',bs(n)+.1,26,44,INK,True,fo(OSW,44,700),16)]
 +rows_w('Nói gì  Nobunaga sỉ nhục, hành hạ Mitsuhide, nên Mitsuhide trả thù.',cue(n,'Nobunaga'),110,30,840,INK,False,30)
 +rows_w('Nguồn  Các sách thời Edo, như Sōkenki, viết khoảng năm 1658.',cue(nb,'Câu'),300,30,840,INK,False,30)
 +rows_w('Phản bác  Watanabe Daimon: nhiều chi tiết bị thêm thắt.',cue(nb,'Nhà'),450,30,840,INK,False,30)
 +rows_w('Owada Tetsuo: thư gửi Kobayakawa không đáng tin.',cue(nc,'Còn'),570,30,840,INK,False,30,x=34),seed=90),t5,e(5))
stamp(700,560,cue(nc,'Loại'),e(5))
# ---- D6 tham vọng
n=217006
card(mk(540,720,900,760,1,[row('LỜI GIẢI THÍCH 2 · THAM VỌNG',bs(n)+.1,26,44,INK,True,fo(OSW,44,700),16)]
 +rows_w('Nói gì  Không có oán hận cụ thể thì chỉ còn tham vọng thiên hạ.',cue(n,'Lời'),110,30,840,INK,False,30)
 +rows_w('Ai nêu  Takayanagi Mitsutoshi, năm 1958.',cue(n,'Takayanagi'),300,30,840,INK,False,30)
 +rows_w('Cách lập luận  Suy ra bằng cách loại trừ, không có chứng cứ đi kèm.',cue(n,'Nhưng'),420,30,840,INK,False,30)
 +rows_w('Lời giải thích dựng trên chỗ trống chưa phải lời giải thích.',cue(n,'Một'),600,30,840,(120,40,40,255),False,30),seed=91),dstart(6),e(6))
stamp(700,560,cue(n,'Loại'),e(6))
# ---- D7 hắc mạc
n=217007
cb=mk(540,720,900,820,-1,[row('LỜI GIẢI THÍCH 3 · HẮC MẠC',bs(n)+.1,26,44,INK,True,fo(OSW,44,700),16)]
 +rows_w('Nói gì  Có kẻ đứng sau giật dây.',cue(n,'Lời'),100,30,840,INK,False,30)
 +rows_w('Triều đình: sống nhờ tiền của Nobunaga.',cue(n,'sống'),330,29,840,INK,False,30)
 +rows_w('Yoshiaki: đã mất quyền lực.',cue(n,'mất'),400,29,840,INK,False,30)
 +rows_w('Dòng Tên: không để lại ghi chép nào, tài chính eo hẹp.',cue(n,'Dòng',1),470,29,840,INK,False,30)
 +rows_w('Ieyasu: chỉ là một bước nhảy của niềm tin.',cue(n,'Ieyasu',1),590,29,840,INK,False,30)
 +rows_w('Nhật ký đương thời không ghi bóng dáng hắc mạc nào.',cue(n,'Nhưng'),700,29,840,(120,40,40,255),False,30),seed=92)
card(cb,dstart(7),e(7))
chips=[('Triều đình','triều',200,1235),('Yoshiaki','Yoshiaki',480,1235),('Dòng Tên','Dòng',770,1235),('Ieyasu','Ieyasu',300,1295),('Hideyoshi','Hideyoshi',640,1295)]
for k,(w_,kk,cx_,cy_) in enumerate(chips):
    tag(w_,cx_,cy_,cue(n,kk),e(7),(236,190,90,255),(24,22,18,235),26,[-2,1,-1,2,-1][k])
stamp(720,540,cue(n,'Loại'),e(7))
# ---- D8 vài giả thuyết nhỏ
n=217008
card(mk(300,640,430,480,-2,[row('NGĂN ĐIỀU BẤT NHÂN',cue(n,'Owada'),30,30,INK,True,fo(OSW,30,700),16)]+rows_w('Mitsuhide muốn ngăn Nobunaga làm điều bất nhân. Người nêu: Owada Tetsuo.',cue(n,'Owada')+.8,110,26,370,INK,False,28,30),seed=95),cue(n,'Owada')-.2,e(8))
card(mk(780,640,430,480,2,[row('LỆNH ĐÁNH IEYASU',cue(n,'tọa'),30,30,INK,True,fo(OSW,30,700),16)]+rows_w('Nobunaga bảo Mitsuhide đánh Ieyasu và bị từ chối. Người nêu: một tác giả trong buổi tọa đàm.',cue(n,'tọa')+.8,110,26,370,INK,False,28,30),seed=96),cue(n,'tọa')-.2,e(8))
tag('PHÂN TÍCH CỦA KÊNH',540,1010,cue(n,'Theo'),e(8),(236,190,90,255),(24,22,18,235),30,0)
card(mk(540,1150,900,150,0,[row('Giải thích được tâm trạng, chưa giải thích',cue(n,'giải',0),28,30,INK,True,None,30),row('vì sao đúng vào rạng sáng hôm ấy.',cue(n,'giải',1),72,30,(150,30,30,255),True,None,30)],seed=97),cue(n,'giải',0)-.3,e(8),-60)
# ---- D9 thuyết Shikoku
n=217009;n1=218091;n2=219091
card(mk(540,410,920,130,0,[row('LỜI GIẢI THÍCH 4 · SHIKOKU',bs(n)+.1,30,48,(120,40,20,255),True,fo(OSW,48,700),18)],seed=100),dstart(9),e(9),-70)
tag('Năm 1578 · Nobunaga cho phép Chōsokabe chiếm cả đảo Shikoku',540,545,cue(n,'Năm'),e(9),(236,190,90,255),(24,22,18,235),27,0)
NODE={'M':(270,760),'S':(810,760),'I':(810,1030),'C':(270,1030)}
for k,(key,lab,sub,t) in enumerate([('M','MITSUHIDE','đứng giữa hai bên',cue(n1,'Mitsuhide')),('C','CHŌSOKABE\nMOTOCHIKA','chủ Tosa',cue(n,'Chōsokabe')),('S','SAITŌ TOSHIMITSU','trợ thủ của Mitsuhide',cue(n2,'Saitō')),('I','HỌ ISHIYA','anh Toshimitsu làm con nuôi',cue(n2,'làm'))]):
    cx,cy=NODE[key];ls=lab.split('\n')
    card(mk(cx,cy,360,170,[-2,1,2,-1][k],[row(l,t+.1+.25*j,28+(j*50),32,INK,True,fo(OSW,34,700),16) for j,l in enumerate(ls)]+[row(sub,t+.9,100 if len(ls)==1 else 128,22,(100,60,40,255),True,None,28)],seed=105+k),t,e(9),-50)
line((270,880),(270,930),cue(n1,'giữa'),.6,e(11),sag=0) if False else None
line((350,760),(730,760),cue(n1,'đứng',0)+.4,1.0,e(9),sag=20)       # Mitsuhide - Toshimitsu (trợ thủ)
line((810,845),(810,945),cue(n2,'nuôi'),.7,e(9),sag=0)            # Toshimitsu - Ishiya
line((730,1030),(350,1030),cue(n2,'vợ'),1.0,e(9),sag=20)         # Ishiya - Chōsokabe
line((270,845),(270,945),cue(n1,'giữa')+.1,.7,e(9),sag=0)        # Mitsuhide - Chōsokabe (đứng giữa)
tag('thông gia',540,1030,cue(n2,'thông'),e(11),(236,190,90,255),(24,22,18,235),24,0) if False else None
# ---- D10 đổi ý (bản đồ)
n=217010
MAPBOX=(100,290,880,640);MAPLL=(132.4,136.9,32.8,35.5)
def pj(lon,lat):
    x0,y0,w,h=MAPBOX;a,b,c,d=MAPLL;return (x0+(lon-a)/(b-a)*w,y0+(d-lat)/(d-c)*h)
HONSHU=[(135.8,33.43),(135.15,34.2),(135.4,34.6),(135.2,34.68),(134.7,34.75),(133.95,34.55),(133.4,34.4),(132.4,34.3),(132.2,34.0),(131.0,33.95),(130.9,34.0),(131.4,34.4),(131.8,34.7),(132.7,35.5),(133.2,35.58),(134.2,35.55),(135.2,35.75),(135.8,35.6),(136.05,35.65),(136.1,35.4),(136.7,35.0),(136.8,34.8),(136.9,34.3),(136.2,33.7)]
SHIKOKU=[(134.6,34.2),(134.6,33.9),(134.2,33.25),(133.55,33.5),(133.0,32.72),(132.5,33.2),(132.0,33.35),(132.7,33.85),(133.0,34.1),(134.0,34.35)]
AWAJI=[(134.9,34.6),(135.0,34.45),(134.8,34.2),(134.65,34.35),(134.75,34.55)]
BIWA=[(135.9,35.0),(136.15,35.2),(136.1,35.5),(135.95,35.45),(135.85,35.2)]
PTS={'Kyoto':(135.77,35.01),'Osaka':(135.5,34.69),'Awa':(134.55,34.07),'Tosa':(133.53,33.56),'Kameyama':(135.58,35.03)}
_MAPBG=[None]
def map_bg():
    if _MAPBG[0] is not None: return _MAPBG[0]
    x0,y0,w,h=MAPBOX;r=np.random.default_rng(11)
    base=np.zeros((h,w,3),np.float32);base[:]=(176,186,176)
    base+=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),2)[...,None]*4
    im=np.clip(base,0,255).astype(np.uint8);P=lambda pts:np.array([[int(pj(*p)[0]-x0),int(pj(*p)[1]-y0)] for p in pts],np.int32)
    for poly in (HONSHU,SHIKOKU,AWAJI):
        cv2.fillPoly(im,[P(poly)],(214,198,160));cv2.polylines(im,[P(poly)],True,(110,90,60),3,cv2.LINE_AA)
    cv2.fillPoly(im,[P(BIWA)],(176,186,176));cv2.polylines(im,[P(BIWA)],True,(110,90,60),2,cv2.LINE_AA)
    for k in range(1,6):cv2.line(im,(0,int(h*k/6)),(w,int(h*k/6)),(160,170,160),1,cv2.LINE_AA);cv2.line(im,(int(w*k/6),0),(int(w*k/6),h),(160,170,160),1,cv2.LINE_AA)
    cv2.rectangle(im,(0,0),(w-1,h-1),(90,76,56),6);_MAPBG[0]=im;return im
def bez(p0,p1,bend,u):
    mx,my=(p0[0]+p1[0])/2,(p0[1]+p1[1])/2;dx,dy=p1[0]-p0[0],p1[1]-p0[1];L=math.hypot(dx,dy)+1e-6;c=(mx-dy/L*bend,my+dx/L*bend)
    return [((1-v)**2*p0[0]+2*(1-v)*v*c[0]+v*v*p1[0],(1-v)**2*p0[1]+2*(1-v)*v*c[1]+v*v*p1[1]) for v in np.linspace(0,u,max(2,int(40*u)+2))]
def draw_map(S,t,t0,t1,spec):
    if t<t0 or t>=t1: return
    x0,y0,w,h=MAPBOX;al=ease((t-t0)/.6)*(1-ease((t-t1+.3)/.3));im=map_bg().copy()
    L=lambda p:(int(pj(*p)[0]-x0),int(pj(*p)[1]-y0))
    pil=Image.fromarray(im);d=ImageDraw.Draw(pil)
    lf=fo(BVN,24);sf=fo(OSW,28,700)
    for tx,lon,lat in (('SHIKOKU',133.3,33.95),('HONSHŪ',133.2,35.2),('Biển Seto',133.6,34.28)):
        q=L((lon,lat));d.text((q[0]-40,q[1]),tx,font=fo(OSW,26,700) if tx!='Biển Seto' else fo(BVN,20),fill=(120,100,70) if tx!='Biển Seto' else (90,110,120))
    d.text((24,16),'Sơ đồ minh họa, không đúng tỷ lệ · Kinki và Shikoku 1582',font=fo(BVN,22),fill=(70,56,40))
    im=np.asarray(pil).copy()
    for (ta,tb,a_,b_,bend,col) in spec['routes']:
        if t<ta: continue
        u=min(1,(t-ta)/max(.1,tb-ta));pts=bez(L(PTS[a_]),L(PTS[b_]),bend,ease(u));pts_i=np.array(pts,np.int32)
        for q in range(len(pts_i)-1):
            if (q//2)%2==0 or u>=1: cv2.line(im,tuple(pts_i[q]),tuple(pts_i[q+1]),col,6,cv2.LINE_AA)
        if len(pts_i)>2:
            p2,p1=pts_i[-2],pts_i[-1];ang=math.atan2(p1[1]-p2[1],p1[0]-p2[0])
            tri=np.array([p1,(p1[0]-22*math.cos(ang-.45),p1[1]-22*math.sin(ang-.45)),(p1[0]-22*math.cos(ang+.45),p1[1]-22*math.sin(ang+.45))],np.int32);cv2.fillPoly(im,[tri],col,cv2.LINE_AA)
    pil=Image.fromarray(im);d=ImageDraw.Draw(pil)
    for (ta,nm,lab,dx,dy,col) in spec['pins']:
        if t<ta: continue
        u=ease((t-ta)/.4);p=L(PTS[nm]);r_=int(13*u+(5*math.sin((t-ta)*6) if u>=1 and nm in spec['pulse'] and t>spec['pulse_t'] else 0))
        d.ellipse((p[0]-r_,p[1]-r_,p[0]+r_,p[1]+r_),fill=col,outline=(30,20,16),width=3)
        if u>0.6:
            tw=d.textlength(lab,font=lf);bx,by=p[0]+dx,p[1]+dy
            d.rectangle((bx-8,by-4,bx+tw+8,by+32),fill=(236,226,200),outline=(90,76,56),width=2);d.text((bx,by),lab,font=lf,fill=(30,24,18))
    for (ta,nm,dx,dy) in spec['xs']:
        if t<ta: continue
        p=L(PTS[nm]);u=ease((t-ta)/.3);rr=int(26*u);
        d.line((p[0]-rr,p[1]-rr,p[0]+rr,p[1]+rr),fill=(190,30,30),width=9);d.line((p[0]-rr,p[1]+rr,p[0]+rr,p[1]-rr),fill=(190,30,30),width=9)
    arr=np.asarray(pil).astype(np.float32)
    sub=S[y0:y0+h,x0:x0+w];yy_=int((1-al)*-60)
    sub[:]=sub*(1-al)+arr*al;return
MAPSPEC=dict(routes=[(cue(n,'nghiêng')-.2,cue(n,'nghiêng')+1.6,'Kyoto','Awa',-90,(214,170,60)),(cue(n,'Nobutaka'),cue(n,'Nobutaka')+1.5,'Osaka','Awa',70,(190,40,40))],
 pins=[(dstart(10)+.2,'Kyoto','KYOTO · Honnō-ji',-60,-52,(190,40,40)),(dstart(10)+.8,'Osaka','OSAKA',-110,6,(60,60,60)),(cue(n,'Awa'),'Awa','AWA · Miyoshi',-170,-10,(214,170,60)),(cue(n,'Motochika')-.3,'Tosa','TOSA · Chōsokabe',-30,28,(60,60,60)),(cue(n,'gạt')-.5,'Kameyama','Mitsuhide',-120,-48,(190,40,40))],
 xs=[(cue(n,'từ')+.1,'Tosa',0,0)],pulse=['Kameyama'],pulse_t=cue(n,'gạt'))
ITEMS.append(('map',MAPSPEC,dstart(10),e(10),0))
def cap(y,txt,t,k): card(mk(540,y,900,84,[-.6,.5,-.4][k],rows_w(txt,t+.15,26,26,840,INK,False,34,30),seed=160+k),t,e(10),-60)
cap(1010,'1581 · Nobunaga nghiêng về Miyoshi ở Awa (Hideyoshi ủng hộ).',cue(n,'Từ'),0)
cap(1110,'Đầu 1582 · Chōsokabe Motochika từ chối nhượng bộ.',cue(n,'Đầu'),1)
cap(1210,'Tháng 5 · Nobutaka được giao chỉ huy đạo quân đánh Shikoku.',cue(n,'Đến'),2)
tag('MITSUHIDE BỊ GẠT KHỎI CHÍNH SÁCH ÔNG GÂY DỰNG',540,1310,cue(n,'gạt'),e(10),(220,80,70,255),(24,22,18,235),27,0)
def tl_node(y,label,t0,t1,col=INK,size=30,bold=False):
    ITEMS.append(('tnode',(y,),t0,t1,0))
    card(mk(620,y,740,150,0,rows_w(label,t0+.15,24,size,680,col,False,28,28),seed=int(y)),t0,t1,0)
# ---- D11 bằng chứng 2014
n=217011;na=218111;nb_=219111;nc_=218112
ITEMS.append(('tline',(300,1300),dstart(11),e(11),0))
tl_node(400,'2014 · Bộ thư họ Ishiya được công bố, tại một bảo tàng nghệ thuật ở Okayama.',dstart(11)+.9,e(11))
card(mk(620,780,740,360,-1,[row('THƯ ĐỀ NGÀY 21 THÁNG 5',cue(na,'Trong'),26,34,INK,True,fo(OSW,34,700),16),row('Motochika → Toshimitsu',cue(nb_,'Motochika'),90,28,(100,60,40,255),True,None,28)]
 +rows_w('Sẽ tuân theo lệnh của Nobunaga.',cue(nb_,'tuân'),150,28,680,INK,False,28,30)+rows_w('Rút khỏi các thành ở Awa.',cue(nb_,'rút'),215,28,680,INK,False,28,30),seed=120),cue(na,'Trong')-.2,e(11))
tl_node(1130,'Hơn mười ngày sau, Mitsuhide ra tay. Quân Nobutaka đang tập kết ở vùng Osaka để vượt biển.',cue(nc_,'Và'),e(11))
tag('Đồng minh của Mitsuhide đã xuống nước',540,1290,cue(nc_,'Nghĩa'),e(11),(236,190,90,255),(24,22,18,235),26,0)
# ---- D12 ba tiêu chí
n=217012;n2=218121
card(mk(540,680,920,720,-1,[row('SO VỚI BA LỜI KIA, SHIKOKU CÓ BA ĐIỂM',bs(n)+.1,26,34,INK,True,fo(OSW,34,700),16)]
 +rows_w('1  Động cơ cụ thể: mất vai trò, mất thể diện.',cue(n,'Nó'),120,31,830,INK,False,30,36)
 +rows_w('2  Khớp thời điểm.',cue(n,'Nó',1),290,31,830,INK,False,30,36)
 +rows_w('3  Dựa vào thư từ viết ngay trong thời ấy, không phải sách viết về sau.',cue(n2,'Và'),400,31,830,INK,False,30,36),seed=130),dstart(12),e(12))
for k,t in enumerate([cue(n,'Nó',0)+2.5,cue(n,'Nó',1)+1.8,cue(n2,'Và')+4.3]): ITEMS.append(('check',(925,[456,626,770][k]),t,e(12),0));EV.append((t,'tick'))
tag('NHẬN ĐỊNH CỦA KÊNH',540,1130,cue(n2,'Vì'),e(12),(236,190,90,255),(24,22,18,235),28,0)
card(mk(540,1285,920,190,0,rows_w('Nhiều bài viết gần đây gọi đây là lời giải thích thuyết phục nhất. Đó là nhận định của người viết các bài ấy, không phải kết luận của cả giới sử học.',cue(n2,'Nhưng'),22,26,860,(120,40,40,255),True,32),seed=131),cue(n2,'Nhưng')-.2,e(12),-40)
# ---- D13 chỗ yếu
n=217013
for k,(txt,key) in enumerate([('Lá thư cho biết Motochika nhượng bộ, không cho biết Mitsuhide nghĩ gì.','Lá'),('Không cho biết Nobunaga có chấp nhận nhượng bộ ấy hay không.','chấp'),('Kế hoạch điều Mitsuhide sang Izumo và Iwami chỉ có trong một bộ quân ký viết sau, Akechi gunki.','Izumo')]):
    t=cue(n,key,0) if k else dstart(13)+.9
    card(mk(540,[480,790,1100][k],920,250,[-1,1,-1][k],[row('CHỖ YẾU %d'%(k+1),t+.1,18,30,(150,30,30,255),True,fo(OSW,30,700),16)]+rows_w(txt,t+.3,70,32,860,INK,True,30),seed=140+k),t,e(13),-70)
# ---- D14 kết luận ba bậc
n=217014
TI=[('CHẮC CHẮN','Mitsuhide ra lệnh tấn công. Nobunaga chết ở Honnō-ji. Không nguồn đương thời nào ghi lý do.','chắc',490),
 ('NHIỀU KHẢ NĂNG NHẤT · phân tích của kênh','Mitsuhide ra tay vì mất vai trò và thể diện trong chính sách Shikoku.','nhiều',840),
 ('CHƯA THỂ BIẾT','Mitsuhide thật sự nghĩ gì. Có ai biết trước hay không.','chưa',1190)]
for k,(h_,txt,key,y) in enumerate(TI):
    t=cue(n,key) if k else dstart(14)+1.2
    card(mk(540,y,920,300,[-1,1,-1][k],[row(h_,t+.1,22,34 if k!=1 else 30,[INK,(120,60,10,255),(110,20,20,255)][k],True,fo(OSW,34 if k!=1 else 30,700),16)]+rows_w(txt,t+.4,92,32,860,INK,True,30),seed=150+k),t,e(14),-90)
ITEMS.append(('glow',(540,840,940,320),cue(n,'nhiều')+3.0,e(14),0))
# ---- tiêu đề cảnh để không có chỗ trống đầu cảnh
for d_,txt_h in ((4,'NGƯỜI ĐỜI TỰ VIẾT LỜI GIẢI THÍCH'),(11,'BẰNG CHỨNG LỚN NHẤT · NĂM 2014'),(13,'CHỖ YẾU CỦA THUYẾT SHIKOKU'),(14,'KẾT LUẬN HỒ SƠ SỐ 01')):
    tag(txt_h,540,285,dstart(d_)+.2,e(d_),(236,190,90,255),(24,22,18,235),28,0)
# ---- D15 kết
n=217015
txt_('VÌ SAO MITSUHIDE PHẢN NOBUNAGA?',cue(n,'Câu')+.2,1010,40,GOLD,None,26,fo(BVN,40))
txt_('HỒ SƠ BÍ ẨN THẾ GIỚI · TẬP 1',cue(n,'Cảm')+.2,1090,30,(190,176,148,255),None,28,fo(BVN,30))
EV.append((cue(n,'Câu'),'thud'))


# ---- nền bảng điều tra bằng nút chai (thay nền đen phẳng)
def _cork():
    r=np.random.default_rng(21);h,w=HH,W
    big=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),40)*55
    mid=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),6)*14
    fine=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),1.2)*9
    sp=(r.random((h,w))>.9965).astype(np.float32);sp=cv2.GaussianBlur(sp,(0,0),2.2)*160   # đốm nút chai sáng
    dk=(r.random((h,w))>.997).astype(np.float32);dk=cv2.GaussianBlur(dk,(0,0),2.5)*-170
    v=big+mid+fine+sp+dk
    base=np.array([60,46,34],np.float32)
    return np.clip(base+v[...,None]*np.array([1.0,.85,.65],np.float32),12,150)
H.BASE=_cork()
# ---- nền ảnh tư liệu và lửa
def _cover(path,w,h,fy=.5):
    im=Image.open(path).convert('RGB');sc=max(w/im.width,h/im.height);im=im.resize((int(im.width*sc)+1,int(im.height*sc)+1),Image.LANCZOS)
    x0=(im.width-w)//2;y0=int(max(0,min(im.height-h,fy*im.height-h/2)));return np.asarray(im.crop((x0,y0,x0+w,y0+h))).astype(np.float32)
_BG={}
def bgimg(key,path,fy):
    if key not in _BG: _BG[key]=_cover(path,1240,2100,fy)
    return _BG[key]
FIRE_W=(cue(217001,'cháy'),dstart(2)+1.2)   # lửa D1
END_W=(dstart(15)-.3,TEND)
def fire_env(t):
    a=ease((t-FIRE_W[0])/1.2)*(1-ease((t-FIRE_W[1]+1.0)/1.0)) if FIRE_W[0]<=t<=FIRE_W[1] else 0.
    b=ease((t-END_W[0])/1.5) if t>=END_W[0] else 0.
    return a,b
def draw_bg(S,t):
    a,b=fire_env(t)
    ti=cue(217001,'Oda')-.3;c0=1-ease((t-ti)/1.6) if t>ti else 1.
    for key,al,path,fy in (('in',c0*.9,R+'assets/tu_lieu/bi1/ung_vien/Honnoj.jpg',.5),('fl',a,R+'assets/tu_lieu/bi1/ung_vien/Oda_Udaijin_Taira_no_Nobunaga_in_Flames_at_the_Temple_Honnoji_LACMA_M..jpg',.45),('hn',b,R+'assets/tu_lieu/bi1/ung_vien/Honnoj.jpg',.5)):
        if al<=0.01: continue
        im=bgimg(key,path,fy);z=1+.03*(t%60)/60;ox=int(80*math.sin(t*.12)+80);oy=int(60*math.cos(t*.1)+80)
        crop=im[oy:oy+HH,ox:ox+W] if oy+HH<=im.shape[0] and ox+W<=im.shape[1] else im[:HH,:W]
        crop=cv2.GaussianBlur(crop,(0,0),1.2)*(np.array([.5,.38,.30],np.float32) if key!='in' else np.array([.36,.34,.34],np.float32))*(.85+.15*math.sin(t*17))
        S[:]=S*(1-.62*al)+crop*(.62 if key=='fl' else .42)*al
EMB=[(np.random.default_rng(5).uniform(0,W),0,0,0,0)]
_r5=np.random.default_rng(5);EMB=[(_r5.uniform(0,W),_r5.uniform(0,HH),_r5.uniform(40,140),_r5.uniform(0,6.28),_r5.uniform(1.5,4)) for _ in range(140)]
def draw_embers(S,t):
    a,b=fire_env(t);k=max(a,b*.8)
    if k<=0.01: return
    dl=np.zeros((HH,W,1),np.float32)
    for x,y,sp,ph,sz in EMB:
        py=int((y-t*sp)%HH);px=int((x+40*math.sin(t*.7+ph))%W);v=(.5+.5*math.sin(t*9+ph))*(py/HH)
        cv2.circle(dl,(px,py),int(sz),v,-1,cv2.LINE_AA)
    dl=cv2.GaussianBlur(dl,(0,0),1.5)[...,None] if dl.ndim==2 else cv2.GaussianBlur(dl,(0,0),1.5).reshape(HH,W,1)
    glow=np.clip((np.arange(HH)-HH*.55)/(HH*.45),0,1)[:,None,None]**2*(.7+.3*math.sin(t*13))*k*60
    S[:]=S+dl*np.array([255,150,50],np.float32)*1.6*k+glow*np.array([1.0,.45,.12],np.float32)
# ============================================ VẼ ============================
STc={}
def stamp_cached(txt,fs):
    k=(txt,fs)
    if k not in STc: STc[k]=H.stamp_img(txt,fs)
    return STc[k]
def draw_stamp(S,cx,cy,t,t0,t1,txt,fs):
    if t<t0 or t>t1: return
    u=(t-t0)/.16;sc=1+1.2*max(0,1-u) if u<1 else 1;a0=min(1,u*2)*.9*(1-ease((t-(t1-.3))/.3))
    s=cv2.resize(stamp_cached(txt,fs),None,fx=sc,fy=sc,interpolation=cv2.INTER_LINEAR);h,w=s.shape[:2];x,y=int(cx-w/2),int(cy-h/2)
    y0,y1,x0,x1=max(0,y),min(HH,y+h),max(0,x),min(W,x+w)
    if y1<=y0 or x1<=x0: return
    ss=s[y0-y:y1-y,x0-x:x1-x];al=(ss[...,3:4].astype(np.float32)/255)*a0;sub=S[y0:y1,x0:x1];sub[:]=sub*(1-al)+ss[...,:3].astype(np.float32)*al
def put(S,spec,t,t0,t1,dy0):
    if t<t0 or t>t1: return
    u=ease((t-t0)/.4)*(1-ease((t-(t1-.35))/.35))
    if u<=0: return
    rgb,a,sh=H.card(spec,t);ch,cw=a.shape;x=int(spec['cx']-cw/2);y=int(spec['cy']-ch/2+dy0*(1-ease((t-t0)/.4)))
    y0,y1,x0,x1=max(0,y),min(HH,y+ch),max(0,x),min(W,x+cw)
    if y1<=y0 or x1<=x0: return
    sy,sx=y0-y,x0-x;sub=S[y0:y1,x0:x1];sub*=1-(sh[sy:sy+y1-y0,sx:sx+x1-x0][...,None]*u*.9)
    al=a[sy:sy+y1-y0,sx:sx+x1-x0][...,None]*u;sub[:]=sub*(1-al)+rgb[sy:sy+y1-y0,sx:sx+x1-x0]*al
def tx(S,txt,f,y,col,al=1.0):
    im=Image.new('RGBA',(W,int(f.size*1.7)),(0,0,0,0));d=ImageDraw.Draw(im);w=d.textlength(txt,font=f);d.text(((W-w)/2,4),txt,font=f,fill=col,stroke_width=3,stroke_fill=(8,8,8,255))
    a=np.asarray(im,np.float32)/255;h=a.shape[0];y0=int(y)
    if y0+h>HH: return
    sub=S[y0:y0+h];al_=a[...,3:4]*al;sub[:]=sub*(1-al_)+a[...,:3]*255*al_
# phụ đề
SUBF=fo(BVN,38);SUBC={}
def chunks_of(b):
    L=wrap(b['text'],SUBF,860);out=[];i=0
    while i<len(L): out.append(' '.join(L[i:i+2]));i+=2
    return out
CH=[]
for b in TLJ['doan']:
    ck=chunks_of(b);tot=sum(len(c) for c in ck);t0,t1=b['t0'],b['t1'];acc=0
    for c in ck:
        a=t0+(t1-t0)*acc/tot;acc+=len(c);z=t0+(t1-t0)*acc/tot;CH.append((a,z,c))
def sub_img(c):
    if c in SUBC: return SUBC[c]
    L=wrap(c,SUBF,860);hh=len(L)*52+14;im=Image.new('RGBA',(W,hh),(0,0,0,0));d=ImageDraw.Draw(im)
    for j,l in enumerate(L): d.text(((W-d.textlength(l,font=SUBF))/2,j*52+4),l,font=SUBF,fill=(240,236,224,255),stroke_width=4,stroke_fill=(8,8,8,255))
    a=np.asarray(im,np.float32)/255;SUBC[c]=(a[...,:3]*255,a[...,3:4],hh);return SUBC[c]
def subtitle(S,t):
    for a,z,c in CH:
        if a-.02<=t<=z+.12 or (z<t<a and False):
            rgb,al,hh=sub_img(c);y=1455;gr=np.clip(np.minimum((np.arange(1415,1615)-1415)/25,(1615-np.arange(1415,1615))/25),0,1)[:,None,None];S[1415:1615]*=1-.42*gr
            sub=S[y:y+hh];sub[:]=sub*(1-al)+rgb*al;return
def draw_item(S,it,t):
    k,d,t0,t1,dy0=it
    if k=='card': put(S,d,t,t0,t1,dy0)
    elif k=='map': draw_map(S,t,t0,t1,d)
    elif k=='stamp': draw_stamp(S,d[0],d[1],t,t0,t1,d[2],d[3])
    elif k=='line':
        if t<t0 or t>t1: return
        a,b,dur,col,sag,th=d;p=min(1,(t-t0)/dur);u=1-ease((t-(t1-.35))/.35)
        pts=[(int(a[0]+(b[0]-a[0])*i/20*p),int(a[1]+(b[1]-a[1])*i/20*p+sag*math.sin(math.pi*i/20*p))) for i in range(21)]
        ov=S.copy() if u<1 else S;cv2.polylines(ov,[np.array(pts,np.int32)],False,col,th,cv2.LINE_AA)
        if u<1: S[:]=S*(1-u)+ov*u if False else ov*u+S*(1-u)
    elif k=='text':
        ty,f,y,col=d
        if t<t0: return
        n=ty.n(t);al=1.0
        if t1 and t>t1: al=max(0,1-(t-t1)/.5)
        if n<=0 or al<=0: return
        tx(S,ty.text[:n]+('_' if (int(t*3)%2==0 and n<len(ty.text)) else ''),f,y,col,al)
    elif k=='qmark':
        if t<t0 or t>t1: return
        q=fo(OSW,300,700);im=Image.new('RGBA',(300,420),(0,0,0,0));ImageDraw.Draw(im).text((60,0),'?',font=q,fill=(176,28,28,255));a=np.asarray(im,np.float32)/255
        s=(1+.07*math.sin((t-t0)*10))*min(1,(t-t0)/.2)*(1-ease((t-(t1-.3))/.3));
        if s<=.02: return
        qq=cv2.resize(a,None,fx=s,fy=s);hh,ww=qq.shape[:2];x0,y0=d[0]-ww//2,d[1]-hh//2
        sub=S[y0:y0+hh,x0:x0+ww];sub[:]=sub*(1-qq[...,3:4]*.92)+qq[...,:3]*255*qq[...,3:4]*.92
    elif k=='tline':
        if t<t0 or t>t1: return
        u=ease((t-t0)/.6)*(1-ease((t-(t1-.35))/.35));x=170;a,b=d;y1=int(a+(b-a)*ease((t-t0)/1.2))
        ov=S.copy();cv2.line(ov,(x,a),(x,y1),(214,172,84),5,cv2.LINE_AA);S[:]=S*(1-u)+ov*u
    elif k=='tnode':
        if t<t0 or t>t1: return
        u=ease((t-t0)/.4)*(1-ease((t-(t1-.35))/.35));ov=S.copy();cv2.circle(ov,(170,d[0]),16,(236,190,90),-1,cv2.LINE_AA);cv2.circle(ov,(170,d[0]),16,(255,255,255),3,cv2.LINE_AA);S[:]=S*(1-u)+ov*u
    elif k=='check':
        if t<t0 or t>t1: return
        u=min(1,(t-t0)/.3)*(1-ease((t-(t1-.35))/.35));x,y=d;ov=S.copy();p=np.array([(x-22,y),(x-6,y+20),(x+28,y-26)],np.int32);cv2.polylines(ov,[p],False,(50,140,70),9,cv2.LINE_AA);S[:]=S*(1-u)+ov*u
    elif k=='glow':
        if t<t0 or t>t1: return
        cx,cy,w,h=d;g=.45+.3*math.sin((t-t0)*5);u=min(1,(t-t0)/.5)*(1-ease((t-(t1-.35))/.35));ov=np.zeros((HH,W),np.float32);cv2.rectangle(ov,(cx-w//2,cy-h//2),(cx+w//2,cy+h//2),1,10);ov=cv2.GaussianBlur(ov,(0,0),12)[...,None]*g*u
        S[:]=S+ov*np.array([255,205,110],np.float32)*.9
def darkness(t): # đầu: nền tối cho đến khi hiện Nobunaga
    t0=cue(217001,'Oda')-.3;return .32+.68*ease((t-t0)/1.0)
def tagdark(spec):
    pass

# ---- camera: đẩy chậm theo cảnh, giật nhẹ khi đóng dấu, dí vào dấu hỏi
PUNCH=[it[2] for it in ITEMS if it[0]=='stamp']+[cue(217003,'vì'),cue(219032,'Không'),cue(217014,'nhiều')]
SCN=[(dstart(d),nxt(d)) for d in range(1,16)]
def cam(t):
    z=1.0+.012*math.sin(t*.4);fx,fy=W/2,HH*.42
    for k,(a,b) in enumerate(SCN):
        if a<=t<b:
            p=ease((t-a)/max(.5,b-a));z+=.05*p;fx=W/2+(60 if k%2 else -60)*p;fy=HH*(.40+.04*p);break
    for ts in PUNCH:
        if t>=ts-.02:
            dt=t-ts;z+=.05*min(1,dt/.07)*math.exp(-dt/.32)
    # dí vào chữ ? cuối câu "là vì sao"
    tq=cue(217003,'vì')
    if tq<=t<tq+3.0: z+=.06*ease((t-tq)/.8)*(1-ease((t-tq-2.2)/.8));fx=fx*.6+800*.4;fy=fy*.6+800*.4
    return z,fx,fy
def khung(f):
    t=f/FPS;L=H.lamp(t);S=H.BASE*L
    S=S*(1.0 if True else 1)
    k=darkness(t);S=S*k
    draw_bg(S,t)
    for it in ITEMS: draw_item(S,it,t)
    draw_embers(S,t)
    S=S*(.62+.55*np.clip((L-.30)/1.0,0,1)) if False else S
    # bụi
    dl=np.zeros((HH,W,1),np.float32)
    for x,y,b,sp,ph in H.DUST:
        px=int((x+30*math.sin(t*.3+ph))%W);py=int((y+t*sp)%HH);v=float(L[py,px,0])*b;cv2.circle(dl,(px,py),2,v*.6,-1,cv2.LINE_AA)
    S=S+dl*np.array([220,210,180],np.float32)
    # rung khi đóng dấu
    sx=sy=0.
    for it in ITEMS:
        if it[0]=='stamp' and it[2]<=t<it[2]+.22: sx+=7*math.sin((t-it[2])*90);sy+=5*math.cos((t-it[2])*70)
    z,fx,fy=cam(t)
    m=np.float32([[z,0,fx-z*fx+sx],[0,z,fy-z*fy+sy]]);S=cv2.warpAffine(S,m,(W,HH),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    S=np.concatenate([S[40:],S[-40:]],0)
    subtitle(S,t)
    y,x=150,W-44-130;S[y:y+130,x:x+130]=S[y:y+130,x:x+130]*(1-H.LOGO[...,3:4]*.8)+H.LOGO[...,:3]*255*H.LOGO[...,3:4]*.8
    r=np.random.default_rng(f);S=S+r.normal(0,5,(HH,W,1)).astype(np.float32)
    return np.clip(S,0,255).astype(np.uint8)
# ============================================ ÂM THANH ============================
def sfx(path):
    H.DUR=TEND;H.EV=EV;H.TICKS=[];H.DUCK=(cue(217003,'vì')+.35-.9,cue(217003,'vì')+.35)
    # thêm nhịp tích tắc đồng hồ ở đoạn D3 'Vì sao' đến D4 (căng thẳng) và ở D11
    for a_,b_ in [(bs(217003),bs(217004)),(bs(218111),bs(218112)+4)]:
        EV.extend((s_,'tick') for s_ in np.arange(a_,b_,1.0))
    H.sfx(path)
if __name__=='__main__':
    c=sys.argv[1]
    if c=='tong': print(NF)
    elif c=='sfx': sfx(sys.argv[2])
    elif c=='cues':
        for it in ITEMS: print(it[0],round(it[2],2),round(it[3],2) if it[3] else None)
    else:
        out,f0,f1=sys.argv[2],int(sys.argv[3]),min(int(sys.argv[4]),NF)
        wr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{HH}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-crf','27','-maxrate','5M','-bufsize','10M',out],stdin=subprocess.PIPE)
        for f in range(f0,f1): wr.stdin.write(khung(f).tobytes())
        wr.stdin.close();wr.wait()
