# Bộ dựng "Hồ sơ bí ẩn thế giới" cả tập: bảng điều tra theo mốc thời gian lời đọc (bi1_timeline.json)
# Chạy: python dai_ht.py tong | render out.mp4 f0 f1 | sfx out.wav
import sys,os,re,json,math,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
import ht_demo as H
from ht_demo import W,H as HH,FPS,ease,fo,INK,RED,GOLD,BVN,OSW
R=H.R
MA=os.environ.get('BI','bi2')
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
def dend(d): return DOAN[d][-1]['t1']+.35 if d in DOAN and d<10 else TEND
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
# ============================================ CẢNH TẬP 2: HOÀNG TỬ TRONG THÁP LONDON ============================
IMG=R+'assets/tu_lieu/bi2/ung_vien/'
def C(i,k,o=0): return cue(218000+i,k,o)
def BS(i): return bs(218000+i)
def BE(i): return bs(218000+i+1)-.12 if (218000+i+1) in B else TEND   # hết đoạn i = trước khi đoạn kế bắt đầu
GOLDT=(236,190,90,255);DK=(24,22,18,235);RDT=(150,30,30,255)
def person(cx,cy,tilt,name,sub,credit,t,t1,img=None,fy=.4,seed=1,w=400,h=440,sil=230):
    ns=36 if len(name)<=16 else 30
    card(mk(cx,cy,w,h,tilt,[row(name,t+.1,sil+44,ns,INK,True,fo(OSW,ns,700),16),row(sub,t+.6,sil+104,25,(90,30,30,255),True,None,20),row(credit,t+1.0,sil+150,17,(110,96,76,255),True,None,40)],sil=sil,seed=seed),t,t1)
    if img: ITEMS[-1][1]['img']=(IMG+img,fy)
def note(cx,cy,w,h,tilt,head,body,t,t1,seed,hs=32,bsz=28,hcol=INK,bcol=INK,bt=None,center=False):
    rr=[row(head,t+.1,22,hs,hcol,True,fo(OSW,hs,700),16)] if head else []
    if body: rr+=rows_w(body,(bt if bt is not None else t+.5),(86 if head else 26),bsz,w-70,bcol,center,30,30)
    card(mk(cx,cy,w,h,tilt,rr,seed=seed),t,t1,-70)
def wide(cx,cy,w,h,tilt,head,imgf,fy,t,t1,seed,cap=None,sil=None):
    sil=sil or h-120
    card(mk(cx,cy,w,h,tilt,[row(head,t+.2,sil+44,34,INK,True,fo(OSW,34,700),16)]+([row(cap,t+.8,sil+86,22,(110,96,76,255),True,None,40)] if cap else []),sil=sil,seed=seed),t,t1);ITEMS[-1][1]['img']=(IMG+imgf,fy)
# ---- D1 mở đầu
n=218001;tdark=C(1,'Tháp')
txt_('HỒ SƠ SỐ 02',BS(1)+.3,800,92,(236,230,214,255),tdark+.1,12,fo(OSW,92,700))
txt_('NĂM 1483 · NƯỚC ANH',C(1,'Năm'),930,34,(214,200,168,255),tdark+.1,24)
txt_('THÁP LUÂN ĐÔN',C(1,'Tháp'),1000,30,(170,156,128,255),tdark+.1,24)
wide(540,640,920,520,-1,'THÁP LUÂN ĐÔN · cung điện và nhà giam','Wenceslaus_Hollar_-_Castrum_Royale_Londinense_vulgo_the_Tower_-_B1977..jpg',.5,C(1,'Tháp')-.1,nxt(1),1,'Wenceslaus Hollar · thế kỷ 17 · tư liệu công cộng',sil=400)
tag('HAI CẬU BÉ CON VUA',540,1230,C(1,'hai',1),nxt(1),RDT,(232,222,200,255),30,-2)
tag('KHÔNG AI BIẾT HỌ CHẾT THẾ NÀO',540,1310,C(1,'không',1),nxt(1),(176,28,28,255),(232,222,200,255),27,2)
# ---- D2 hai cậu và người chú
person(300,640,-3,'VUA EDWARD IV','mất đầu tháng 4/1483','tranh khoảng 1540 · tư liệu công cộng',C(2,'Edward'),BE(2),'King_Edward_IV.jpg',.35,2)
person(780,640,3,'CẬU ANH · EDWARD','12 tuổi · trở thành vua','chân dung NPG · tư liệu công cộng',C(2,'Edward',1),BE(2),'King_Edward_V_from_NPG.jpg',.3,3)
tag('CẬU EM · 9 TUỔI',780,935,C(2,'em'),BE(2),GOLDT,DK,26,-1)
person(540,1190,-1,'NGƯỜI CHÚ · RICHARD','được giao cai quản nước Anh','chân dung NPG · tư liệu công cộng',C(2,'chú'),BE(2),'King_Richard_III_from_NPG.jpg',.3,4,h=420,sil=210)
line((420,640),(660,640),C(2,'Cậu'),.8,BE(2),sag=15)
line((780,880),(580,990),C(2,'chú'),.8,BE(2),sag=0)
# 3 vào Tháp, không đăng quang, ngoài giá thú
wide(540,640,920,480,-1,'THÁP LUÂN ĐÔN · nơi ở của vua trước lễ đăng quang','Wenceslaus_Hollar_-_Castrum_Royale_Londinense_vulgo_the_Tower_-_B1977..jpg',.5,BS(3),BE(3),5,sil=360)
note(300,1190,440,300,-1.5,'LỄ ĐĂNG QUANG','Giữa tháng 6 · cậu em vào Tháp theo anh.',C(3,'Nhưng'),BE(3),6,32,27)
stamp(300,1190,C(3,'diễn'),BE(3),'KHÔNG DIỄN RA',46)
note(780,1190,440,300,1.5,'CON NGOÀI GIÁ THÚ','Lý do nêu ra: vua cha từng hứa hôn với một phụ nữ khác.',C(3,'ngoài'),BE(3),7,30,26)
tag('RICHARD BA LÊN NGÔI',540,935,C(3,'thành'),BE(3),(220,80,70,255),DK,28,0)
# 4 hôn ước không bằng chứng, mối đe dọa
person(300,640,-2,'CẬU ANH · EDWARD','vẫn có người coi là vua thật','chân dung NPG · tư liệu công cộng',BS(4)+1.0,BE(4),'King_Edward_V_from_NPG.jpg',.3,8)
note(780,640,440,440,2,'HỨA HÔN','Chưa bao giờ có bằng chứng độc lập. Người phụ nữ được nhắc đến đã mất từ trước.',C(4,'chưa'),BE(4),9,32,27)
stamp(780,700,C(4,'chưa')+1.5,BE(4),'KHÔNG BẰNG CHỨNG',42)
note(540,1190,920,230,0,None,'Với Richard Ba, hai đứa cháu vừa là máu mủ, vừa là mối đe dọa lớn nhất đối với ngôi vua.',C(4,'Với'),BE(4),10,28,30,INK,INK,None,True)
# ---- D3 lần cuối thấy hai cậu
person(300,640,-3,'DOMINIC MANCINI','người Ý, có mặt ở London','nhân chứng đương thời',C(5,'Mancini'),BE(5),None,seed=11)
note(780,640,440,440,2,'ÔNG CHÉP LẠI','Hai cậu bị đưa vào các phòng sâu hơn trong Tháp. Mỗi ngày thấy các cậu ít đi sau song cửa.',C(5,'mỗi'),BE(5),12,32,27)
tag('KHÔNG CÒN THẤY NỮA',540,1190,C(5,'không'),BE(5),(176,28,28,255),(232,222,200,255),30,-1)
note(540,640,920,520,-1,'MANCINI · TƯỜNG TRÌNH','',BS(6),BE(6),13,36)
ITEMS[-1][1]['rows']+=[row('Rời nước Anh  ·  cuối tháng 7/1483',C(6,'rời'),130,34,INK,False,None,30,40),row('Viết tường trình  ·  tháng 12/1483',C(6,'Đến'),230,34,INK,False,None,30,40)]+rows_w('Chưa tìm ra: hai cậu có bị giết hay không, và bằng cách nào.',C(6,'chưa'),330,32,840,(120,40,40,255),False,30,40)
tag('GẦN NHẤT, NHƯNG BIẾT ÍT NHẤT',540,1190,C(6,'Người'),BE(6),GOLDT,DK,28,0)
for k,(t_,lab) in enumerate([(C(7,'thi'),'KHÔNG CÓ THI THỂ'),(C(7,'xét'),'KHÔNG CÓ XÉT XỬ'),(C(7,'lời'),'KHÔNG CÓ LỜI KHAI TẠI CHỖ')]):
    card(mk(400,500+k*150,700,120,[-1,1,-1][k],[row(lab,t_+.15,38,34,INK,True,fo(OSW,34,700),16)],seed=14+k),t_-.1,nxt(3),-60)
ITEMS.append(('qmark',(900,650),C(7,'Ai'),nxt(3),0));EV.append((C(7,'Ai')+.05,'stinger'))
tag('AI NÓI · LÚC NÀO · ĐỂ LÀM GÌ',540,1190,C(7,'Ai'),nxt(3),GOLDT,DK,30,0)
# ---- D4 dấu vết tháng 10
person(300,640,-3,'CÔNG TƯỚC BUCKINGHAM','từng là đồng minh của Richard','cầm đầu nổi dậy',BS(8)+.3,BE(9),None,seed=17,sil=210)
note(780,640,440,440,2,'MAURICE KEEN','Sử gia: lúc đầu những người nổi dậy có thể muốn cứu hai cậu khỏi Tháp.',C(8,'Keen'),BE(8),18,32,27)
note(540,1190,920,200,0,'THÁNG 10/1483 · NỔI DẬY CHỐNG RICHARD BA','',BS(8),BE(8),19,32)
person(780,640,2.5,'HENRY TUDOR','sống lưu vong','chân dung 1505 · tư liệu công cộng',C(9,'Henry'),BE(9),'King_Henry_VII.jpg',.3,20,sil=240)
line((500,640),(580,640),C(9,'Henry'),.7,BE(9),sag=10)
note(540,1190,920,200,0,None,'Đổi người: gợi ý rằng đến tháng 10, những người chống Richard đã tin hai cậu không còn nữa.',C(9,'gợi'),BE(9),21,28,30,INK,INK,None,True)
person(300,640,-3,'RICHARD BA','im lặng','chân dung NPG · tư liệu công cộng',BS(10),nxt(4),'King_Richard_III_from_NPG.jpg',.3,22,sil=230)
note(780,560,440,160,2,None,'Không bao giờ phủ nhận tin hai cậu đã chết.',C(10,'không'),nxt(4),23,28,28,INK,INK,None,True)
note(780,760,440,160,-2,None,'Không đưa hai cậu ra trước dân chúng.',C(10,'đưa'),nxt(4),24,28,28,INK,INK,None,True)
tag('PHÂN TÍCH CỦA KÊNH',540,1010,C(10,'Theo'),nxt(4),GOLDT,DK,30,0)
note(540,1160,920,170,0,None,'Bị đồn giết cháu, chỉ cần cho cháu xuất hiện là dập được tin đồn. Ông không làm.',C(10,'Bị'),nxt(4),25,28,30,(120,40,40,255),(120,40,40,255),None,True)
# ---- D5 sau Bosworth
wide(540,640,920,480,1,'BOSWORTH · 1485 · Richard Ba chết','Abraham_Cooper_-_Bosworth_Field.jpg',.45,BS(11),BE(11),26,'Abraham Cooper · 1825 · tư liệu công cộng',sil=360)
tag('HENRY TUDOR LÊN NGÔI · TRIỀU TUDOR',540,935,C(11,'lập')-.5,BE(11),GOLDT,DK,28,0)
note(540,1190,920,240,-1,'BIÊN NIÊN SỬ NĂM 1486','Tác giả không ưa Richard. Vẫn chỉ ghi: có tin đồn hai cậu bị giết, không rõ bằng cách nào.',C(11,'cuốn'),BE(11),27,32,28,INK,INK)
person(300,640,-3,'SIR JAMES TYRRELL','thuộc hạ của Richard Ba','bị xử tử năm 1502',BS(12)+.3,BE(12),None,seed=28,sil=210)
person(780,640,3,'POLYDORE VERGIL','sử gia vua Henry thuê','nêu tên Tyrrell',C(12,'Polydore'),BE(12),None,seed=29,sil=210)
tag('TẤT CẢ VIẾT SAU KHI TYRRELL BỊ XỬ TỬ',540,1170,C(12,'Họ'),BE(12),(220,80,70,255),DK,26,0)
person(300,640,-3,'THOMAS MORE','học giả, quan chức nổi tiếng','Holbein · 1527 · tư liệu công cộng',C(13,'Thomas'),nxt(5),'Portrait_of_Thomas_More_by_Hans_Holbein_d._J._in_the_Frick_Collection..jpg',.35,30,sil=250)
note(780,640,440,440,2,'MORE KỂ','',C(13,'More',1),nxt(5),31,32)
ITEMS[-1][1]['rows']+=[row('· Tyrrell đã thú tội',C(13,'thú'),100,28,INK,False,None,30,30),row('· chỉ ra hai người ra tay',C(13,'chỉ'),160,28,INK,False,None,30,30),row('· nói rõ nơi hai cậu bị chôn',C(13,'nơi'),220,28,INK,False,None,30,30)]
stamp(540,1180,C(13,'Nhưng'),nxt(5),'CHƯA AI TỪNG THẤY',64)
# ---- D6 câu chuyện lớn dần
LAD=[('IM LẶNG','1483','im',400,420),('TIN ĐỒN','1486','tin',560,580),('MỘT CÁI TÊN','sau 1502','cái',720,740),('MỘT BẢN THÚ TỘI','khoảng 1513','bản',880,900)]
for k,(a_,y_,key,yy,w_) in enumerate(LAD):
    t_=C(14,key) if k else BS(14)+.4
    card(mk(540,yy,w_+k*90,130,[-1,1,-1,1][k],[row(a_,t_+.1,18,32,INK,True,fo(OSW,32,700),16),row(y_,t_+.5,70,24,(100,60,40,255),True,None,28)],seed=32+k),t_-.1,BE(14),-70)
tag('CÀNG XA 1483, CÀNG RÕ RÀNG',540,1070,C(14,'Càng'),BE(14),(236,190,90,255),DK,32,0)
tag('NGƯỜI KỂ SỐNG DƯỚI TRIỀU TUDOR, TRIỀU ĐẠI ĐƯỢC LỢI',540,1160,C(14,'Mà'),BE(14),(220,80,70,255),DK,24,0)
tag('PHÂN TÍCH CỦA KÊNH: KỂ NHIỀU CHƯA CÓ NGHĨA LÀ ĐÚNG',540,1250,C(14,'Theo'),BE(14),GOLDT,DK,24,0)
person(300,640,-3,'GS TIM THORNTON','Đại học Huddersfield','sử học',BS(15)+.3,nxt(6),None,seed=36,sil=210)
note(780,640,440,440,2,'NĂM 2020','Tìm thấy hai người có thể là con trai của một kẻ ra tay theo More, từng làm việc trong cung vua Henry Tám.',C(15,'Năm'),nxt(6),37,32,26)
note(540,1190,920,200,0,None,'Nếu đúng, More có thể đã nghe chuyện từ người trong cuộc.',C(15,'Nếu'),nxt(6),38,28,30,INK,INK,None,True)
tag('CHÍNH THORNTON: KHÔNG THỂ CHẮC',540,1320,C(15,'thừa'),nxt(6),GOLDT,DK,26,0)
# ---- D7 bằng chứng vật chất
note(300,640,440,420,-2,'NĂM 1674','Thợ phá một cầu thang ở Tháp Trắng, đào được một chiếc hòm gỗ chứa xương hai đứa trẻ.',C(16,'Năm'),BE(16),39,34,27)
wide(780,640,440,420,2,'BÌNH ĐÁ · WESTMINSTER','Thomas_Sutherland_-_Fragments___Parts_of_the_Exterior_of_Henry_the_Sev.jpg',.5,C(16,'bình'),BE(16),40,'Thomas Sutherland · 1811 · tư liệu công cộng',sil=290)
note(540,1190,920,250,0,'VÌ SAO TIN ĐÓ LÀ HAI HOÀNG TỬ?','More từng viết: chôn dưới chân một cầu thang. Vua Charles Hai tin, và cho đặt vào bình đá.',C(16,'More'),BE(16),41,32,28)
note(270,600,400,260,-2,'LỜI MORE','',BS(17),BE(17),42,38)
note(810,600,400,260,2,'BỘ XƯƠNG','',BS(17),BE(17),43,38)
line((470,570),(610,570),C(17,'Bộ'),.8,BE(17),sag=-40)
line((610,640),(470,640),C(17,'Và'),.8,BE(17),sag=-40)
tag('PHÂN TÍCH CỦA KÊNH: BẰNG CHỨNG TỰ XÁC NHẬN',540,820,C(17,'Theo'),BE(17),GOLDT,DK,26,0)
note(540,1040,920,250,-1,'NĂM 1933 · BÌNH ĐƯỢC MỞ','',C(17,'Năm'),BE(17),44,34)
ITEMS[-1][1]['rows']+=[row('· Xương hai trẻ em, thiếu một số xương',C(17,'chỉ'),90,28,INK,False,None,30,40),row('· Không rõ giới tính, không rõ thời đại',C(17,'không'),150,28,INK,False,None,30,40)]
stamp(540,1230,C(17,'DNA'),BE(17),'DNA: BỊ TỪ CHỐI',60)
# 18 dây chuyền
note(540,600,920,260,-1,'DI CHÚC NHẮC MỘT SỢI DÂY CHUYỀN','Từng thuộc về vua trẻ, nằm trong gia đình họ hàng với Tyrrell. Người tìm ra: Thornton.',BS(18),nxt(7),45,32,28)
note(300,960,440,300,-2,'CÓ NGƯỜI NÓI','Điều ấy khớp với lời More.',C(18,'Có',1),nxt(7),46,32,28)
note(780,960,440,300,2,'PHILIPPA LANGLEY','Người tìm ra hài cốt Richard Ba năm 2012: chẳng giải quyết được gì.',C(18,'Philippa'),nxt(7),47,30,26)
tag('CỤC LƯU TRỮ QUỐC GIA: NHIỀU CÂU HỎI HƠN TRẢ LỜI',540,1200,C(18,'Cục'),nxt(7),GOLDT,DK,24,0)
# ---- D8 còn lại gì
CH3=[('1','Hai cậu nằm trong Tháp, trong tay Richard Ba. Thấy lần cuối mùa hè 1483.','nằm',480),('2','Tháng 10: người chống ông đã coi hai cậu như đã chết.','tháng',720),('3','Ông không bao giờ đưa hai cậu ra.','bao',960)]
for k,(a_,txt_c,key,yy) in enumerate(CH3):
    t_=C(19,key)
    card(mk(540,yy,920,190,[-1,1,-1][k],[row('ĐIỀU '+a_,t_+.1,16,28,(150,30,30,255),True,fo(OSW,28,700),16)]+rows_w(txt_c,t_+.4,64,29,860,INK,True,30),seed=50+k),t_-.1,BE(19),-60)
    ITEMS.append(('check',(1030,yy),t_+1.2,BE(19),0));EV.append((t_+1.2,'tick'))
person(300,640,-3,'BUCKINGHAM','không giữ hai cậu','khó ra tay khi Richard không hay',BS(20)+.3,nxt(8),None,seed=54,sil=210)
stamp(300,560,C(20,'khó'),nxt(8),'LOẠI',80)
person(780,640,3,'HENRY TUDOR','lúc ấy đang lưu vong','phải giữ hai cậu sống thêm hai năm',C(20,'Henry'),nxt(8),'King_Henry_VII.jpg',.3,55,sil=210)
stamp(780,560,C(20,'nguồn'),nxt(8),'LOẠI',80)
note(540,1190,920,300,-1,'PERKIN WARBECK','1491 xưng là cậu em còn sống. 1497 bị bắt, thú nhận là con một người ở Tournai. Đa số sử gia coi ông là kẻ mạo danh.',C(20,'Perkin'),nxt(8),56,34,28)
# ---- D9 kết luận ba bậc
TI=[('CHẮC CHẮN','Hai cậu được thấy lần cuối trong Tháp mùa hè 1483. Đến tháng 10 người ta coi họ đã chết. Không nguồn đương thời nào nói họ chết thế nào.',21,'Điều',490),
 ('NHIỀU KHẢ NĂNG NHẤT · phân tích của kênh','Hai cậu chết ngay trong năm ấy khi còn trong tay Richard Ba. Kết luận chỉ dựa vào ba điều từ thời đó, không dựa vào More.',22,'Điều',840),
 ('CHƯA THỂ BIẾT','Ai ra lệnh. Giờ giấc và cách chết. Xương ở Westminster có phải của hai cậu hay không.',23,'Điều',1190)]
for k,(h_,txt_c,bi,key,y) in enumerate(TI):
    t_=BS(bi)+(1.2 if bi==21 else .1)
    card(mk(540,y,920,310,[-1,1,-1][k],[row(h_,t_+.1,22,34 if k!=1 else 30,[INK,(120,60,10,255),(110,20,20,255)][k],True,fo(OSW,34 if k!=1 else 30,700),16)]+rows_w(txt_c,t_+.4,92,30,860,INK,True,30),seed=60+k),t_,nxt(9),-90)
ITEMS.append(('glow',(540,840,940,320),C(22,'nhiều')+3.0,nxt(9),0))
# ---- D10 đổi ý nếu, kết
note(540,600,920,380,-1,'KÊNH SẼ ĐỔI Ý NẾU','',BS(24),BE(24),64,38)
ITEMS[-1][1]['rows']+=rows_w('1  Có tài liệu cùng thời cho thấy hai cậu còn sống sau mùa hè 1483.',C(24,'tài'),100,30,840,INK,False,30,40)+rows_w('2  Có chứng cứ cho thấy người khác nắm quyền kiểm soát Tháp.',C(24,'hoặc'),230,30,840,INK,False,30,40)
note(540,1090,920,300,1,'CHIẾC BÌNH Ở WESTMINSTER','Thử DNA sẽ cho biết ít nhất đó có phải xương hai anh em hay không. Đến nay chưa ai cho phép.',C(24,'Còn',1),BE(24),65,34,28)
txt_('HAI CẬU BÉ TRONG THÁP LONDON ĐÃ CHẾT THẾ NÀO?',C(25,'Việc')+.2,900,36,GOLD,None,24,fo(BVN,36))
txt_('HỒ SƠ BÍ ẨN THẾ GIỚI · TẬP 2',C(25,'Cảm')+.2,1010,30,(190,176,148,255),None,28,fo(BVN,30))
EV.append((C(25,'Việc'),'thud'))
# tiêu đề cảnh
for d_,txt_h in ((2,'HAI CẬU BÉ VÀ NGƯỜI CHÚ'),(3,'LẦN CUỐI THẤY HAI CẬU'),(4,'DẤU VẾT THÁNG 10 · 1483'),(5,'SAU BOSWORTH · CÂU CHUYỆN LỚN DẦN'),(6,'CÀNG XA, CÀNG RÕ'),(7,'BẰNG CHỨNG VẬT CHẤT'),(8,'CÒN LẠI GÌ SAU KHI LOẠI LỜI KỂ MUỘN?'),(9,'KẾT LUẬN HỒ SƠ SỐ 02')):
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
END_W=(dstart(10)-.3,TEND)
def draw_bg(S,t):
    HO=IMG+'Wenceslaus_Hollar_-_Castrum_Royale_Londinense_vulgo_the_Tower_-_B1977..jpg'
    SEG=[(0,dstart(2)-.4,'in',HO,.5,.9),(dstart(2)-.4,dstart(5)-.3,'in',HO,.5,.55),(dstart(5)-.3,dstart(7)-.3,'bo',IMG+'Abraham_Cooper_-_Bosworth_Field.jpg',.45,.6),
         (dstart(7)-.3,dstart(8)-.3,'su',IMG+'Thomas_Sutherland_-_Fragments___Parts_of_the_Exterior_of_Henry_the_Sev.jpg',.5,.6),
         (dstart(8)-.3,dstart(10)-.3,'in',HO,.5,.5),(dstart(10)-.3,TEND+1,'hn',IMG+'Princes.jpg',.5,1.0)]
    for a0,a1,key,path,fy,mx in SEG:
        al=min(1,max(0,(t-a0)/.9),max(0,(a1-t)/.9) if a1<TEND else 1)*mx
        if key=='hn' and t>=a0: al=ease((t-a0)/1.5)*mx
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
    t0=cue(218001,'Tháp')-.3;return .32+.68*ease((t-t0)/1.0)
def tagdark(spec):
    pass

# ---- camera
PUNCH=[it[2] for it in ITEMS if it[0]=='stamp']+[cue(218007,'Ai'),cue(218022,'nhiều')]
SCN=[(dstart(d),nxt(d)) for d in range(1,11)]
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
    H.DUR=TEND;H.EV=EV;H.TICKS=[];q=cue(218007,'Ai');H.DUCK=(q+.35-.9,q+.35)
    for a_,b_ in [(bs(218007),bs(218008)),(bs(218019),bs(218020))]:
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
