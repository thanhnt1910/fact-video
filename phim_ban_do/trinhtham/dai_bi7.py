# Bộ dựng tập 7 (Kiến Văn đế mất tích 1402): bảng điều tra theo mốc thời gian lời đọc (bi7_timeline.json)
# Chạy: python dai_ht.py tong | render out.mp4 f0 f1 | sfx out.wav
import sys,os,re,json,math,subprocess,unicodedata
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
import ht_demo as H
from ht_demo import W,H as HH,FPS,ease,fo,INK,RED,GOLD,BVN,OSW
R=H.R
MA=os.environ.get('BI','bi7')
TLJ=json.load(open(R+f'phim_ban_do/{MA}_timeline.json'));B={x['n']:x for x in TLJ['doan']};TEND=TLJ['tong']
NF=int(TEND*FPS);DOAN={}
for x in TLJ['doan']: DOAN.setdefault(x['doan'],[]).append(x)
H.EV.clear();EV=H.EV
def kn(s): return re.sub(r'[^\wÀ-ỹ]','',unicodedata.normalize('NFC',s).lower())
def cue(n,key,occ=0,off=0.):
    b=B[n];tk=[kn(w) for w in b['text'].split()];k=kn(key);ix=[i for i,w in enumerate(tk) if w.startswith(k)]
    if len(ix)<=occ: print('THIẾU CUE',n,key,occ,file=sys.stderr)
    i=ix[occ] if len(ix)>occ else 0;ws=b['words'];j=min(len(ws)-1,int(round(i*len(ws)/max(1,len(tk)))));return ws[j][1]+off
def bs(n): return B[n]['t0']
def be(n): return B[n]['t1']
def dstart(d): return DOAN[d][0]['t0']-.05
def dend(d): return DOAN[d][-1]['t1']+.35 if d in DOAN and d<11 else TEND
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
def _dend(t):
    for d_ in sorted(DOAN):
        if DOAN[d_][0]['t0']-.05<=t<=(DOAN[d_][-1]['t1']+.9 if d_ in DOAN else 0): return nxt(d_)
    return TEND
def card(spec,t0,t1,dy0=-90):
    # thẻ hiện tối thiểu 4 giây (và đến khi chữ gõ xong + 1,2 giây), không vượt quá hết cảnh
    e=0
    for r in spec['rows']:
        ty=r.get('ty')
        if ty is not None: e=max(e,getattr(ty,'t0',t0)+len(getattr(ty,'text',''))/max(1,getattr(ty,'cps',24)))
    t1=max(t1,min(max(t0+4.0,e+1.2),max(t1,_dend(t0))))
    ITEMS.append(('card',spec,t0,t1,dy0));EV.append((t0,'paper'))
def stamp(cx,cy,t0,t1,txt='LOẠI',fs=110,shake=True): ITEMS.append(('stamp',(cx,cy,txt,fs),t0,t1,0));EV.append((t0,'stamp'))
def line(a,b,t0,dur,t1,col=(170,30,30),sag=30,th=5): ITEMS.append(('line',(a,b,dur,col,sag,th),t0,t1,0))
def txt_(text,t0,y,size,col,t1,cps=24,font=None): 
    ty=H.Ty(text,t0,cps);ty.events();ITEMS.append(('text',(ty,font or fo(BVN,size),y,col),t0,t1,0))
def tag(text,cx,cy,t0,t1,col=(236,190,90,255),fill=(20,18,16,230),size=26,tilt=0):
    f=fo(BVN,size);w=int(f.getlength(text))+48;h=size+30
    card(mk(cx,cy,w,h,tilt,[row(text,t0+.1,13,size,col,True,f,40)],seed=7),t0,t1,-40);ITEMS[-1][1]['dark']=fill
D1,D2,D3,D4,D5,D6,D7,D8,D9,D10=[range(1)]*10
s=dstart;e=nxt
# ============================================ CẢNH TẬP 7: KIẾN VĂN ĐẾ ĐÃ ĐI ĐÂU ============================
IMG=R+'assets/tu_lieu/bi7/ung_vien/'
def C(i,k,o=0): return cue(350000+i,k,o)
def BS(i): return bs(350000+i)
def BE(i): return bs(350000+i+1)-.12 if (350000+i+1) in B else TEND
GOLDT=(236,190,90,255);DK=(24,22,18,235);RDT=(150,30,30,255);REDL=(220,80,70,255)
def person(cx,cy,tilt,name,sub,credit,t,t1,img=None,fy=.4,seed=1,w=400,h=440,sil=230):
    ns=36 if len(name)<=16 else 30
    card(mk(cx,cy,w,h,tilt,[row(name,t+.1,sil+44,ns,INK,True,fo(OSW,ns,700),16),row(sub,t+.6,sil+104,25,(90,30,30,255),True,None,20),row(credit,t+1.0,sil+150,17,(110,96,76,255),True,None,40)],sil=sil,seed=seed),t,t1)
    if img: ITEMS[-1][1]['img']=(IMG+img,fy)
def note(cx,cy,w,h,tilt,head,body,t,t1,seed,hs=32,bsz=28,hcol=INK,bcol=INK,bt=None,center=False):
    if cy-h/2<345: cy=345+h/2
    mw=w-70;f=fo(OSW,hs,700);lines=[head] if head else []
    if head and f.getlength(head)>mw:
        h2=max(24,hs-8);f2=fo(OSW,h2,700);lines=wrap(head,f2,mw);hs=h2
        if len(lines)>2: lines=wrap(head,fo(OSW,22,700),mw);hs=22
    rr=[row(l,t+.1+.2*i,22+int(i*hs*1.25),hs,hcol,True,fo(OSW,hs,700),16) for i,l in enumerate(lines)]
    by=(86 if head else 62)+int(max(0,len(lines)-1)*hs*1.25)
    if body: rr+=rows_w(body,(bt if bt is not None else t+.5),by,bsz,w-70,bcol,center,30,30)
    card(mk(cx,cy,w,h,tilt,rr,seed=seed),t,t1,-70)
def wide(cx,cy,w,h,tilt,head,imgf,fy,t,t1,seed,cap=None,sil=None):
    sil=sil or h-120
    if cap and h<sil+140: cy+=(sil+140-h)/2; h=sil+140
    card(mk(cx,cy,w,h,tilt,[row(head,t+.2,sil+38,34,INK,True,fo(OSW,34,700),16)]+([row(cap,t+.8,sil+94,22,(110,96,76,255),True,None,40)] if cap else []),sil=sil,seed=seed),t,t1);ITEMS[-1][1]['img']=(IMG+imgf,fy)
def IM(p):
    import glob
    r=sorted(glob.glob(IMG+p+'*'));return os.path.basename(r[0])
F_MAP9=IM('Guang_yu_tu_-_er_juan');F_NAN=IM('Bustling_Nanjing');F_WALL=IM('Nanjing_City_Wall__10150693304');F_PAL=IM('Ming_Palace__Nanjing_20250503-3')
F_YL=IM('_____.jpg');F_WL=IM('Portrait_of_Emperor_Wanli');F_QL=IM('Portrait_of_Emperor_Qianlong.jpg');F_DD=IM('Page_from_the__Great_encyclopaedia');F_ZH=IM('Zheng_He_map.jpg')
PD=' · tư liệu công cộng'
def rowsn(items,t0s,y0,dy,size=29,w=840,col=INK,x=40,cps=30):
    r=[]
    for k,(txt,t) in enumerate(zip(items,t0s)): r+=rows_w(txt,t,y0+k*dy,size,w,col,False,cps,x)
    return r
# ---- D1 mở đầu (beat 1, 2)
tdark=C(1,'Hoàng')
txt_('HỒ SƠ SỐ 07',BS(1)+.3,930,92,(236,230,214,255),C(1,'Hoàng')+.1,12,fo(OSW,92,700))
txt_('KIẾN VĂN ĐẾ ĐÃ ĐI ĐÂU?',C(1,'Đêm'),1090,36,(214,200,168,255),C(1,'Hoàng')+.1,24)
wide(540,600,920,470,-1,'THỜI MINH · CỬU BIÊN, CÁC TRẤN PHÍA BẮC',F_MAP9,.45,C(1,'Đêm'),C(1,'Hoàng')+.1,1,'Quảng dư đồ, 1558'+PD,sil=350)
tag('ĐÊM NĂM 1423 · TUYÊN PHỦ',540,1230,C(1,'Đêm')+.5,C(1,'Hoàng')+.1,GOLDT,DK,28,0)
p0=max(C(1,'Hoàng'),C(1,'Đêm')+4.4)
person(300,650,-3,'CHU ĐỆ','hoàng đế Vĩnh Lạc','chân dung thời Minh'+PD,p0,p0+4.0,F_YL,.38,2,sil=260)
note(770,690,400,340,2,'ĐÃ ĐI NGỦ','Nghe tin Hồ Oanh vừa về tới, ông vội dậy, gọi vào.',p0,p0+4.0,3,34,28)
note(540,610,920,520,-1,'HAI NGƯỜI NÓI ĐẾN CANH TƯ','',p0+4.1,BE(1),4,36)
ITEMS[-1][1]['rows']+=rowsn(['Minh sử chỉ ghi như thế, không ghi họ nói gì.','Nhưng sách thêm một câu: đến lúc ấy, mối nghi của nhà vua mới được giải.'],[C(1,'Minh'),C(1,'Nhưng')],95,130,28)
txt_('MỐI NGHI GÌ, KÉO DÀI BAO LÂU?',C(2,'Mối'),1090,34,(214,200,168,255),C(2,'Hai')-.1,24)
wide(540,600,920,480,1,'NAM KINH · KINH ĐÔ THỜI MINH',F_NAN,.5,BS(2),C(2,'Hồ')-.1,5,'Nam đô phồn hội đồ, thế kỷ 16'+PD,sil=360)
tag('NĂM 1402 · KIẾN VĂN ĐẾ (CHU DOÃN VĂN) · CHÁU CỦA CHU ĐỆ',540,1210,C(2,'Hai'),C(2,'Hồ')-.1,GOLDT,DK,24,0)
tag('ĐƯỢC CHO LÀ ĐÃ CHẾT TRONG ĐÁM CHÁY CUNG NAM KINH',540,1290,C(2,'được'),C(2,'Hồ')-.1,REDL,DK,24,0)
note(540,610,920,520,-1,'BA CÂU HỎI','',C(2,'Hồ'),BE(2),6,40)
ITEMS[-1][1]['rows']+=rowsn(['1  Ông có chết trong lửa không?','2  Nếu không, ông đi đâu?','3  Vì sao người thắng, kể rằng cháu tự thiêu, lại cho người đi tìm cháu suốt nhiều năm?'],[C(2,'Ông',1),C(2,'Nếu'),C(2,'Và')],100,105,28)
# ---- D2 bối cảnh, thất thủ (beat 3, 4)
note(540,620,920,420,-1,'CHU DOÃN VĂN · KIẾN VĂN ĐẾ','',BS(3),C(3,'Ông',1)-.1,7,36)
ITEMS[-1][1]['rows']+=rowsn(['Sinh năm 1377.','Lên ngôi năm 1398, khi ông nội là Hồng Vũ đế qua đời.'],[C(3,'sinh'),C(3,'lên')],95,100,29)
note(540,620,920,450,1,'THU BỚT QUYỀN CÁC VƯƠNG','Tức các chú của ông, những người trấn giữ từng vùng.',C(3,'Ông',1),C(3,'Mạnh')-.1,8,36,29)
person(300,660,-3,'CHU ĐỆ','vương Yên, mạnh nhất','chân dung thời Minh'+PD,C(3,'Mạnh'),C(3,'Năm',2)-.1,F_YL,.38,9,sil=260)
note(740,650,420,440,2,'MẠNH NHẤT','Chu Đệ, vương Yên ở phía bắc.',C(3,'Mạnh')+.3,C(3,'Năm',2)-.1,10,34,28)
note(540,640,920,420,1,'NĂM 1399 · KHỞI BINH','',max(C(3,'Năm',2),C(3,'Mạnh')+4.2),BE(3),59,38)
ITEMS[-1][1]['rows']+=rowsn(['Chu Đệ khởi binh, gọi là cuộc Tĩnh Nan.','Hai chú cháu đánh nhau ba năm.'],[max(C(3,'Năm',2),C(3,'Mạnh')+4.2),C(3,'Hai')],95,115,30)
wide(540,600,920,470,-1,'NAM KINH · TƯỜNG THÀNH THỜI MINH',F_WALL,.5,BS(4),C(4,'Nam'),11,'ảnh hiện nay · CC0',sil=350)
tag('NGÀY 13 THÁNG 7 NĂM 1402 · MỞ CỔNG KIM XUYÊN',540,1190,C(4,'Ngày'),C(4,'Nam'),GOLDT,DK,24,0)
tag('HAI NGƯỜI GIỮ THÀNH: CỐC VƯƠNG CHU HUỆ, LÝ CẢNH LONG',540,1270,C(4,'hai',1),C(4,'Nam'),REDL,DK,22,0)
stamp(540,850,C(4,'Nam'),C(4,'Bốn',1)-.2,'THẤT THỦ',64)
note(540,640,920,430,1,'TRONG CUNG, LỬA NỔI LÊN','',C(4,'Bốn',1)-.1,BE(4),12,36)
ITEMS[-1][1]['rows']+=rowsn(['Bốn ngày sau, Chu Đệ lên ngôi.','Kiến Văn: từ lúc ấy không ai chắc ông ở đâu.'],[C(4,'Bốn',1),C(4,'Còn')],95,125,29)
# ---- D3 lớp 1: thực lục (beat 5, 6)
note(540,620,920,380,-1,'BỐN LỚP HỒ SƠ · BỐN LỢI ÍCH','Mỗi nhóm người viết có lý do riêng để viết như họ đã viết.',BS(5),C(5,'Lớp')-.1,13,34,28)
note(540,630,920,600,1,'LỚP 1 · MINH THỰC LỤC','',max(C(5,'Lớp'),BS(5)+4.2),BE(5),14,38)
ITEMS[-1][1]['rows']+=rowsn(['Sổ ghi chép chính thức của triều Minh.','Đoạn về cái kết của Kiến Văn nằm trong phần Thái Tông thực lục.','Soạn sau khi vua qua đời: viết sau năm 1424, dưới các hoàng đế là con cháu của Chu Đệ.'],[C(5,'tức'),C(5,'Đoạn'),C(5,'Thực',2)],95,120,27)
note(540,640,920,680,-1,'THỰC LỤC KỂ','',BS(6),max(C(6,'Tám'),BS(6)+4.2),15,38)
ITEMS[-1][1]['rows']+=rowsn(['Kiến Văn định ra đón, nhưng chỉ còn vài nội thị.','Ông đóng cửa cung tự thiêu.','Chu Đệ thấy khói, vội sai hoạn quan cứu, không kịp. Họ đưa thi thể ra khỏi lửa.'],[C(6,'Kiến'),C(6,'rồi'),C(6,'Chu',1)],95,115,27)
tag('CHU ĐỆ KHÓC',540,1200,C(6,'Chu',2),max(C(6,'Tám'),BS(6)+4.2),REDL,DK,28,0)
note(540,640,920,360,1,'TÁM NGÀY SAU','Có lễ chôn cất. Vua nghỉ chầu ba ngày.',max(C(6,'Tám'),BS(6)+4.2),C(6,'Cũng')-.1,16,38,30)
note(540,640,920,480,-1,'CÙNG ĐOẠN ẤY','',max(C(6,'Cũng'),max(C(6,'Tám'),BS(6)+4.2)+4.1),BE(6),17,38)
ITEMS[-1][1]['rows']+=rowsn(['Phương Hiếu Nhụ, quan học giả của Kiến Văn, bị giải đến.','Chu Đệ chỉ về phía khói lửa, bảo đó là việc của họ.'],[C(6,'Phương'),C(6,'Chu',3)],95,125,28)
# ---- D4 hỏi cung thực lục, chỉnh sửa (beat 7, 8)
note(540,620,920,560,-1,'HỎI CUNG · THỰC LỤC','',BS(7),C(7,'Chu',1)-.1,18,38)
ITEMS[-1][1]['rows']+=rowsn(['Ai viết? Sử quan của chính triều Chu Đệ.','Được lợi gì? Người thắng không giết cháu; cháu tự chọn cái chết; người thắng thì khóc.'],[C(7,'Ai'),C(7,'Họ')],95,125,28)
stamp(540,1130,C(7,'Hồ'),min(C(7,'Hồ')+3.6,C(7,'Chu',1)-.1),'BÊN THẮNG VIẾT',60)
note(540,640,920,640,1,'CHỈNH SỬA HỒ SƠ','',C(7,'Chu',1),BE(7),19,40)
ITEMS[-1][1]['rows']+=rowsn(['Bỏ niên hiệu Kiến Văn: bốn năm ấy thành các năm Hồng Vũ 32 đến 35.','Thái Tổ thực lục: soạn lần đầu 1402, viết lại 1403, lại từ 1411 đến 1418 (Chan Hok-lam).'],[C(7,'gọi'),C(7,'Theo')],95,130,27)
note(540,600,920,460,-1,'NGHIÊN CỨU NĂM 2021','Thực lục bỏ cả việc vô hại, như các kỳ khoa thi của Kiến Văn, nếu chúng làm hình ảnh ông đẹp lên.',BS(8),C(8,'Niên')-.1,20,38,28)
person(300,650,-3,'VẠN LỊCH','khôi phục năm 1595','chân dung thời Minh'+PD,C(8,'Niên'),C(8,'Vậy')-.1,F_WL,.35,21,sil=260)
note(740,660,420,400,2,'NIÊN HIỆU KIẾN VĂN','Đến 1595 mới được khôi phục.',C(8,'Niên')+.3,C(8,'Vậy')-.1,22,32,28)
stamp(540,1110,C(8,'Vậy'),BE(8),'DO BÊN THẮNG VIẾT',58)
# ---- D5 Minh sử (beat 9, 10)
note(300,620,430,440,-2,'THỰC LỤC','Đưa thi thể của ông ra khỏi lửa.',C(9,'Thực'),C(9,'Chỉ'),23,34,28)
note(760,640,460,520,2,'MINH SỬ','Do triều Thanh soạn, hơn ba thế kỷ sau. Cung lửa nổi lên, đế không biết đi đâu; đưa thi thể hoàng hậu ra khỏi lửa.',C(9,'Minh'),C(9,'Chỉ'),24,34,26)
stamp(540,1090,max(C(9,'Chỉ'),BE(9)-9.5),BE(9)-3.4,'CHỈ CỦA HOÀNG HẬU',58)
note(540,1000,920,380,-1,'LÝ KHIẾT PHI NHẬN XÉT','Ngay cả thi thể ấy cũng chỉ là điều Chu Đệ nói như vậy, không có người làm chứng nào khác.',C(9,'Nhà'),BE(9),25,34,27)
note(540,610,920,640,1,'MINH SỬ BỊ SỬA','',BS(10),BE(10),26,40)
ITEMS[-1][1]['rows']+=rowsn(['Bản thảo đầu thời Thanh (Vương Hồng Tự): đế và hoàng hậu đã chết.','Mạnh Sâm: triều Thanh muốn dập hy vọng của người còn nhớ nhà Minh.','Dưới thời Càn Long, sửa thành "không biết đi đâu".','Một bộ sử đời Càn Long: "việc khó kiểm, tạm để nghi vấn".'],[C(10,'Bản'),C(10,'Theo'),C(10,'Về'),C(10,'Một')],90,115,26)
tag('LỚP NÀY RÚT BỚT CHUYỆN, KHÔNG THÊM',540,1230,C(10,'Lớp',1),BE(10),REDL,DK,28,0)
# ---- D6 hành động của người thắng (beat 11, 12)
note(540,620,920,380,1,'MỘT LOẠI HỒ SƠ KHÁC','Không kể về cái chết, mà kể về hành động của người thắng.',BS(11),C(11,'Truyện'),54,38,29)
note(540,620,920,520,-1,'MINH SỬ · TRUYỆN HỒ OANH','Sau vụ cháy có lời đồn Kiến Văn trốn thoát, nhiều cựu thần đi theo. Nhà vua nghi.',C(11,'Truyện'),C(11,'Năm')-.1,27,34,28)
note(540,630,920,560,1,'NĂM 1407','',C(11,'Năm'),BE(11),28,40)
ITEMS[-1][1]['rows']+=rowsn(['Chu Đệ sai Hồ Oanh đi khắp châu huyện.','Phát sách do vua soạn, đi tìm tiên nhân Trương Lạp Thác.'],[C(11,'Năm'),C(11,'vừa')],95,120,28)
stamp(540,1130,max(C(11,'Sách',1),BE(11)-9.5),BE(11),'DÒ XÉT KIẾN VĂN',56)
note(540,620,920,560,-1,'HỒ OANH Ở NGOÀI','',BS(12),C(12,'Nói')-.1,29,38)
ITEMS[-1][1]['rows']+=rowsn(['1407  đi','1416  về triều','1419  lại đi','1423  về, đêm ở Tuyên Phủ'],[BS(12)+.3,C(12,'đến'),C(12,'Năm',1),C(12,'ba')],90,100,30)
note(540,620,920,420,1,'NHIỆM VỤ KHÔNG CHỈ MỘT VIỆC','Minh sử: ông còn báo tình hình dân gian, và sau này được sai tra việc thái tử.',C(12,'Nói'),C(12,'Nhưng')-.1,30,34,28)
note(540,610,920,330,-1,'NHƯNG','Nếu tin chắc cháu đã chết, vì sao một vị vua phải dò xét lâu đến thế?',C(12,'Nhưng'),BE(12),55,40,29)
# ---- D7 giả thuyết hải ngoại (beat 13; mốc chia đều)
wide(540,600,920,480,-1,'MỘT GIẢ THUYẾT KHÁC · HẢI NGOẠI',F_ZH,.5,BS(13),C(13,'Chuyến')-.1,31,'bản đồ thế giới cổ bằng chữ Hán'+PD,sil=360)
tag('MINH SỬ, TRUYỆN TRỊNH HÒA: VUA NGHI KIẾN VĂN TRỐN RA HẢI NGOẠI',540,1190,C(13,'Minh'),C(13,'Chuyến')-.1,GOLDT,DK,22,0)
note(540,620,920,340,1,'CHUYẾN ĐI ĐẦU CỦA TRỊNH HÒA','Năm 1405, sớm hơn chuyến đi của Hồ Oanh.',C(13,'Chuyến'),C(13,'Nhưng')-.1,32,36,30)
note(540,630,920,560,-1,'CÁT KIẾM HÙNG BÁC Ý NÀY','',C(13,'Nhưng'),C(13,'Kênh')-.1,33,38)
ITEMS[-1][1]['rows']+=rowsn(['Kiến Văn mới hơn hai mươi tuổi, chưa từng rời cung, không có liên hệ nào ở nước ngoài.','Nếu thật nghi, một hạm đội đồ sộ chỉ báo cho ông chạy xa thêm.'],[C(13,'Kiến'),C(13,'Và')],95,130,27)
stamp(540,1130,max(C(13,'Kênh'),BE(13)-9.5),BE(13),'GIẢ THUYẾT YẾU',60)
# ---- D8 dã sử (beat 14, 15)
note(540,620,920,640,1,'LỚP 4 · DÃ SỬ','Những ghi chép riêng của sĩ phu.',BS(14),BE(14),34,40,28)
ITEMS[-1][1]['rows']+=rowsn(['Từ thời Gia Tĩnh (khoảng 1522): chuyện ông trốn đi tu. Hơn 120 năm sau biến cố (Chan Hok-lam).','Cuối thời Vạn Lịch: Trí thân lục kể rành rọt cuộc trốn cùng các bầy tôi.'],[C(14,'Chuyện'),C(14,'Đến')],160,150,26)
stamp(540,1130,max(C(14,'nhiều'),BE(14)-9.5),BE(14),'NGỤY SỬ',64)
note(540,600,920,520,-1,'QUY LUẬT · CÀNG XA CÀNG CHI TIẾT','',BS(15),C(15,'Theo')-.1,35,34)
ITEMS[-1][1]['rows']+=rowsn(['Gần biến cố nhất: chỉ có một câu mơ hồ.','Xa nhất: có cả đường đi, tên người đi cùng.'],[C(15,'Gần'),C(15,'Xa',1)],95,115,29)
note(540,610,920,360,1,'PHÂN TÍCH CỦA KÊNH','Dấu hiệu quen thuộc của ký ức được kể lại và thêm thắt, không phải của nhân chứng.',C(15,'Theo'),C(15,'Một',3)-.1,36,34,28)
note(540,610,920,340,-1,'NGHIÊN CỨU NĂM 2025','Giá trị của các sách ấy là cho thấy người đời sau nhớ chuyện này ra sao, không phải xác nhận sự thật.',C(15,'Một',3),BE(15),56,36,28)
# ---- D9 người xưng Kiến Văn, địa điểm (beat 16, 17)
note(540,620,920,660,-1,'NĂM 1440 · CHÍNH THỐNG THỨ 5','',BS(16),C(16,'Kiến',1)-.1,37,36)
ITEMS[-1][1]['rows']+=rowsn(['Một vị tăng từ Vân Nam sang Quảng Tây tự xưng là Kiến Văn.','Điều tra ra: Dương Hành Tường, tuổi đã hơn chín mươi.','Chết trong ngục sau bốn tháng. Mười hai nhà sư đồng mưu bị đày đi Liêu Đông.'],[C(16,'Minh'),C(16,'Điều'),C(16,'chết')],95,120,27)
note(300,610,430,420,-2,'MINH SỬ','Hơn 90 tuổi.',C(16,'Kiến',1),BE(16),38,36,34)
note(760,620,460,440,2,'KIẾN VĂN SINH 1377','Năm 1440 mới 63 tuổi.',C(16,'nên'),BE(16),39,34,32)
stamp(540,1110,max(C(16,'Phép'),BE(16)-9.5),BE(16),'LỆCH TUỔI',72)
note(540,620,920,540,1,'NHIỀU NƠI NHẬN LÀ CHỖ ẨN THÂN','',BS(17),C(17,'Theo')-.1,40,32)
ITEMS[-1][1]['rows']+=rowsn(['Vân Nam · Tứ Xuyên · Hồ Nam · Giang Tô: mỗi nơi có chùa hay mộ gắn với ông.','Các thuyết ghi những đường đi khác nhau, không thuyết nào khớp thuyết nào.'],[C(17,'Vân'),C(17,'các')],95,140,27)
note(540,610,920,320,1,'GIÁM ĐỊNH KHOA HỌC','Theo những gì kênh tra được, chưa có giám định nào được công bố cho các địa điểm này.',C(17,'Theo'),BE(17),57,36,28)
# ---- D10 loại trừ, phản biện (beat 18, 19)
note(540,520,920,300,-1,'BA CÂU HỎI LOẠI TRỪ','',BS(18),C(18,'Chết')-.1,41,38)
ITEMS[-1][1]['rows']+=rowsn(['Nguồn có cùng thời không? Người viết được lợi gì? Có kiểm chứng độc lập không?'],[C(18,'Nguồn')],95,0,26)
for k,(lab,bod,key,occ) in enumerate([('CHẾT TRONG LỬA','Nguồn của bên thắng, không ai kiểm chứng.','Chết',0),('TRỐN TRONG NƯỚC','Nguồn cách hơn một thế kỷ, nhiều cái là sách giả.','Trốn',0),('TRỐN HẢI NGOẠI','Một câu của Minh sử, và bị bác.','Trốn',1)]):
    note(200+k*340,860,310,380,[-2,1,-2][k],lab,bod,C(18,key,occ),BE(18),42+k,26,24)
stamp(540,1230,max(C(18,'Không',2),BE(18)-9.5),BE(18),'KHÔNG QUA ĐỦ BA CÂU',48)
note(540,600,920,560,-1,'PHẢN BIỆN MẠNH NHẤT','',BS(19),C(19,'Nhưng')-.1,45,38)
ITEMS[-1][1]['rows']+=rowsn(['Chính hành động của Chu Đệ: cuộc tìm kiếm kéo dài.','Phan Quần (theo một bài tổng thuật): chưa có sử liệu cứng nào chứng minh ông chết trong cung.'],[C(19,'Phản'),C(19,'Có')],95,125,27)
note(540,610,920,360,1,'NHƯNG','Cuộc tìm kiếm cho thấy Chu Đệ lo ngại, chưa cho thấy Kiến Văn còn sống.',C(19,'Nhưng'),C(19,'Và')-.1,46,40,28)
note(540,610,920,330,-1,'SAU CHUYẾN VỀ NĂM 1423','Minh sử nói mối nghi mới tan, mà không ghi Hồ Oanh đã báo điều gì.',C(19,'Và'),BE(19),58,36,29)
# ---- D11 kết luận (beat 20, 21, 22)
note(540,650,920,660,-1,'CHẮC CHẮN','',BS(20),BE(20),47,40)
ITEMS[-1][1]['rows']+=rowsn(['Nam Kinh thất thủ giữa tháng 7/1402, trong cung có cháy, Chu Đệ lên ngôi vài ngày sau.','Thực lục (bên thắng): tự thiêu. Minh sử: không biết đi đâu.','Dò xét ngầm từ 1407 đến 1423. Không có ngôi mộ nào của Kiến Văn được xác định.'],[C(20,'Nam'),C(20,'Thực'),C(20,'dò')],95,125,27)
note(540,640,920,720,1,'NHIỀU KHẢ NĂNG NHẤT · phân tích của kênh','',BS(21),C(21,'Điểm')-.1,48,30)
ITEMS[-1][1]['rows']+=rowsn(['Ông không sống sót lâu sau cuộc thất thủ: chết trong cung hoặc ngay sau đó.','Vì mọi chuyện trốn thoát đều đến muộn hơn ít nhất một thế kỷ.','Vì những sách kể chi tiết nhất bị nghi là sách giả.','Vì người xưng là Kiến Văn năm 1440 lộ ngay vì tuổi.'],[C(21,'Điều'),C(21,'Kênh',1),C(21,'những'),C(21,'và')],95,105,26)
ITEMS.append(('glow',(540,640,940,740),C(21,'Điều')+.5,C(21,'Điểm')-.1,0))
note(540,610,920,520,-1,'ĐIỂM YẾU','',C(21,'Điểm'),C(21,'Điều',1)-.1,49,40)
ITEMS[-1][1]['rows']+=rowsn(['Phần tự thiêu chỉ có nguồn của bên thắng.','Cuộc tìm kiếm kéo dài cho thấy Chu Đệ không tin chắc.','Vì vậy kênh chỉ đặt đây ở bậc nhiều khả năng.'],[C(21,'Điểm'),C(21,'cuộc',1),C(21,'vậy')],95,115,28)
note(540,620,920,520,1,'CHƯA THỂ BIẾT','',C(21,'Điều',1),BE(21),50,40)
ITEMS[-1][1]['rows']+=rowsn(['Ông chết thế nào.','Thi thể nào là của ông.','Có ai trốn thoát cùng ông hay không.'],[C(21,'Điều',1),C(21,'thi'),C(21,'và',2)],95,105,29)
note(540,600,920,520,-1,'KÊNH SẼ ĐỔI Ý NẾU','',BS(22),C(22,'phép')-.1,51,38)
ITEMS[-1][1]['rows']+=rowsn(['Có văn bản thật, trước 1424, nhắc thấy ông còn sống sau 1402.','Có ngôi mộ với hài cốt so được với dòng họ Chu.'],[C(22,'Kênh'),C(22,'Hoặc')],95,135,28)
note(540,600,920,420,1,'PHÉP THỬ CHƯA LÀM','Khai quật các nơi được cho là chỗ ẩn thân hay chôn thân, rồi giám định hài cốt nếu có.',C(22,'phép'),C(22,'Đến')-.1,52,38,28)
wide(540,590,920,470,-1,'PHẦN CHẮC CHẮN NHẤT CỦA HỒ SƠ',F_PAL,.5,C(22,'Đến'),BE(22),53,'di chỉ cung Minh ở Nam Kinh · ảnh hiện nay · CC0',sil=350)
txt_('LÀ PHẦN NÓI VỀ NHỮNG NGƯỜI VIẾT NÓ.',C(22,'Đến')+.3,900,30,(190,176,148,255),C(22,'Cảm')-.1,24,fo(BVN,30))
txt_('HỒ SƠ BÍ ẨN THẾ GIỚI · TẬP 7',C(22,'Cảm')+.2,1010,30,(190,176,148,255),None,28,fo(BVN,30))
EV.append((C(22,'Cảm'),'thud'))
for d_,txt_h in ((2,'KIẾN VĂN VÀ CHU ĐỆ'),(3,'LỚP 1 · THỰC LỤC'),(4,'HỎI CUNG THỰC LỤC'),(5,'MINH SỬ'),(6,'HÀNH ĐỘNG CỦA NGƯỜI THẮNG'),(7,'GIẢ THUYẾT HẢI NGOẠI'),(8,'LỚP 4 · DÃ SỬ'),(9,'NGƯỜI XƯNG LÀ KIẾN VĂN'),(10,'BA CÂU HỎI LOẠI TRỪ'),(11,'KẾT LUẬN HỒ SƠ SỐ 07')):
    tag(txt_h,540,285,dstart(d_)+.2,nxt(d_),GOLDT,DK,28,0)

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
# ---- nền ảnh tư liệu
def _cover(path,w,h,fy=.5):
    im=Image.open(path).convert('RGB');sc=max(w/im.width,h/im.height);im=im.resize((int(im.width*sc)+1,int(im.height*sc)+1),Image.LANCZOS)
    x0=(im.width-w)//2;y0=int(max(0,min(im.height-h,fy*im.height-h/2)));return np.asarray(im.crop((x0,y0,x0+w,y0+h))).astype(np.float32)
_BG={}
def bgimg(key,path,fy):
    if key not in _BG: _BG[key]=_cover(path,1240,2100,fy)
    return _BG[key]
def draw_bg(S,t):
    GR=[('mp',F_MAP9,.45,.6),('nan',F_NAN,.5,.5),('wall',F_WALL,.5,.5),('dd',F_DD,.3,.5),('ql',F_QL,.3,.55),('mp',F_MAP9,.45,.6),('zh',F_ZH,.5,.5),('dd',F_DD,.3,.5),('nan',F_NAN,.5,.5),('pal',F_PAL,.5,.5),('pal',F_PAL,.5,.6)]
    SEG=[]
    for k,(key,f_,fy_,mx_) in enumerate(GR):
        g=k+1;a0=0 if g==1 else dstart(g)-.3;a1=(TEND+1) if g==11 else dstart(g+1)-.3
        SEG.append((a0,a1,key,IMG+f_,fy_,mx_))
    for a0,a1,key,path,fy,mx in SEG:
        al=min(1,max(0,(t-a0)/.9),max(0,(a1-t)/.9) if a1<TEND else 1)*mx
        if key=='tab' and t>=a0: al=ease((t-a0)/1.5)*mx
        if al<=0.01: continue
        im=bgimg(key,path,fy);ox=int(80*math.sin(t*.12)+80);oy=int(60*math.cos(t*.1)+80)
        crop=im[oy:oy+HH,ox:ox+W] if oy+HH<=im.shape[0] and ox+W<=im.shape[1] else im[:HH,:W]
        crop=cv2.GaussianBlur(crop,(0,0),1.2)*np.array([.36,.34,.34],np.float32)
        S[:]=S*(1-.62*al)+crop*.42*al
def draw_embers(S,t): return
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
def darkness(t):
    t0=cue(350001,'Đêm')-.3;return .32+.68*ease((t-t0)/1.0)
def tagdark(spec):
    pass

# ---- camera
PUNCH=[it[2] for it in ITEMS if it[0]=='stamp']+[cue(350001,'Nhưng'),cue(350021,'Kênh',1)]
SCN=[(dstart(d),nxt(d)) for d in range(1,12)]
def cam(t):
    z=1.0+.012*math.sin(t*.4);fx,fy=W/2,HH*.42
    for k,(a,b) in enumerate(SCN):
        if a<=t<b:
            p=ease((t-a)/max(.5,b-a));z+=.04*p;fx=W/2+(50 if k%2 else -50)*p;fy=HH*(.40+.03*p);break
    for ts in PUNCH:
        if t>=ts-.02:
            dt=t-ts;z+=.05*min(1,dt/.07)*math.exp(-dt/.32)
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
    H.DUR=TEND;H.EV=EV;H.TICKS=[];q=cue(350022,'Cảm');H.DUCK=(q+.35-.9,q+.35)
    for a_,b_ in [(bs(350011),bs(350013))]:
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
