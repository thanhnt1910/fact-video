# Bộ dựng tập 4 (Legio IX Hispana): bảng điều tra theo mốc thời gian lời đọc (bi1_timeline.json)
# Chạy: python dai_ht.py tong | render out.mp4 f0 f1 | sfx out.wav
import sys,os,re,json,math,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
import ht_demo as H
from ht_demo import W,H as HH,FPS,ease,fo,INK,RED,GOLD,BVN,OSW
R=H.R
MA=os.environ.get('BI','bi4')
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
IMG=R+'assets/tu_lieu/bi4/ung_vien/'
def C(i,k,o=0): return cue(320000+i,k,o)
def BS(i): return bs(320000+i)
def BE(i): return bs(320000+i+1)-.12 if (320000+i+1) in B else TEND   # hết đoạn i = trước khi đoạn kế bắt đầu
GOLDT=(236,190,90,255);DK=(24,22,18,235);RDT=(150,30,30,255)
def person(cx,cy,tilt,name,sub,credit,t,t1,img=None,fy=.4,seed=1,w=400,h=440,sil=230):
    ns=36 if len(name)<=16 else 30
    card(mk(cx,cy,w,h,tilt,[row(name,t+.1,sil+44,ns,INK,True,fo(OSW,ns,700),16),row(sub,t+.6,sil+104,25,(90,30,30,255),True,None,20),row(credit,t+1.0,sil+150,17,(110,96,76,255),True,None,40)],sil=sil,seed=seed),t,t1)
    if img: ITEMS[-1][1]['img']=(IMG+img,fy)
def note(cx,cy,w,h,tilt,head,body,t,t1,seed,hs=32,bsz=28,hcol=INK,bcol=INK,bt=None,center=False):
    # tiêu đề tự co/xuống dòng cho vừa thẻ; thẻ không bao giờ cao hơn y=345 (tránh thẻ mục và logo)
    if cy-h/2<345: cy=345+h/2
    mw=w-70;f=fo(OSW,hs,700);lines=[head] if head else []
    if head and f.getlength(head)>mw:
        h2=max(24,hs-8);f2=fo(OSW,h2,700);lines=wrap(head,f2,mw);hs=h2
        if len(lines)>2: lines=wrap(head,fo(OSW,22,700),mw);hs=22
    rr=[row(l,t+.1+.2*i,22+int(i*hs*1.25),hs,hcol,True,fo(OSW,hs,700),16) for i,l in enumerate(lines)]
    by=(86 if head else 62)+int(max(0,len(lines)-1)*hs*1.25)
    if body: rr+=rows_w(body,(bt if bt is not None else t+.5),by,bsz,w-70,bcol,center,30,30)
    card(mk(cx,cy,w,h,tilt,rr,seed=seed),t,t1,-70)
    if len(lines)>1 and body is None: pass
def wide(cx,cy,w,h,tilt,head,imgf,fy,t,t1,seed,cap=None,sil=None):
    sil=sil or h-120
    if cap and h<sil+140: cy+=(sil+140-h)/2; h=sil+140
    card(mk(cx,cy,w,h,tilt,[row(head,t+.2,sil+38,34,INK,True,fo(OSW,34,700),16)]+([row(cap,t+.8,sil+94,22,(110,96,76,255),True,None,40)] if cap else []),sil=sil,seed=seed),t,t1);ITEMS[-1][1]['img']=(IMG+imgf,fy)

def IM(p):
    import glob
    r=sorted(glob.glob(IMG+p+'*'));return os.path.basename(r[0])
F_COL16=IM('Trajan_s_Column_-_NMR_-_panel_016');F_COL20=IM('Trajan_s_Column_-_NMR_-_panel_020');F_COL57=IM('Trajan_s_Column_-_NMR_-_panel_057');F_TAC=IM('Tacitus__Annals__Florence');F_MOM=IM('Theodor_Mommsen_by_Ludwig');F_MAP=IM('A-3-37-51-British');F_ATL=IM('1852_Jansson');F_TRA=IM('_Venice__Trajan_portrait_of_the__Decennalia');F_HAD=IM('Busto_de_Adriano');F_WALL=IM('Wall_near_Heddon')
PD=' · tư liệu công cộng'
def rowsn(items,t0s,y0,dy,size=29,w=840,col=INK,x=40,cps=30):
    r=[]
    for k,(txt,t) in enumerate(zip(items,t0s)): r+=rows_w(txt,t,y0+k*dy,size,w,col,False,cps,x)
    return r
# ---- D1 mở đầu (beat 1, 2)
tdark=C(1,'Nhưng')
txt_('HỒ SƠ SỐ 04',BS(1)+.3,930,92,(236,230,214,255),tdark+.1,12,fo(OSW,92,700))
txt_('QUÂN ĐOÀN IX HISPANA',C(1,'Một'),1090,34,(214,200,168,255),tdark+.1,24)
txt_('ĐẦU THẾ KỶ HAI · XỨ BRITANNIA',C(1,'vùng'),1145,30,(170,156,128,255),tdark+.1,24)
wide(540,590,920,470,-1,'QUÂN ĐOÀN LA MÃ HÀNH QUÂN · CỘT TRAJAN',F_COL16,.5,C(1,'Một'),nxt(1),1,'Bản đúc thạch cao cột Trajan'+PD,sil=350)
tag('TIỂU THUYẾT 1954 · PHIM 2010',540,1230,C(1,'tiểu'),C(2,'Điều'),RDT,(232,222,200,255),30,-2)
tag('KHÔNG TÀI LIỆU CỔ NÀO KỂ CẢNH ĐÓ',540,1310,C(1,'Nhưng'),BE(1),(176,28,28,255),(232,222,200,255),27,2)
tag('ĐIỀU CÓ THẬT MỎNG HƠN NHIỀU',540,1230,C(2,'Điều'),nxt(1),GOLDT,DK,30,0)
tag('HỒ SƠ NÀY LẦN THEO DẤU CHÂN',540,1310,C(2,'Hồ'),nxt(1),GOLDT,DK,28,0)
# ---- D2 quân đoàn là gì, Boudica, York (beat 3-5)
note(540,620,920,520,-1,'QUÂN ĐOÀN LÀ GÌ','',BS(3),BE(3),5,40)
ITEMS[-1][1]['rows']+=rowsn(['Khoảng 5.000 lính bộ binh.','Có số hiệu, cờ hiệu hình đại bàng.','Quân đoàn IX: có từ trước năm 58 TCN, thời Caesar.'],[C(3,'khoảng'),C(3,'cờ'),C(3,'Quân',1)],100,100,29)
tag('HISPANA = THUỘC XỨ HISPANIA',540,1190,C(3,'Hispana'),BE(3),GOLDT,DK,28,0)
note(540,640,920,560,1,'DẤU CHÂN 1 · KHOẢNG NĂM 61','',BS(4),BE(4),6,36)
ITEMS[-1][1]['rows']+=rowsn(['Nữ hoàng Boudica của người Iceni nổi dậy.','Quân đoàn IX, dưới Petilius Cerialis, đến cứu thị trấn Camulodunum.','Bị phục kích. Phần lớn bộ binh bị giết.'],[C(4,'nữ'),C(4,'dưới'),C(4,'phần')],100,110,28)
tag('NGUỒN · SỬ GIA TACITUS',540,1210,C(4,'Theo'),BE(4),(220,80,70,255),DK,28,0)
note(540,640,920,500,-1,'NHƯNG KHÔNG BỊ XÓA SỔ','',BS(5),BE(5),7,38)
ITEMS[-1][1]['rows']+=rowsn(['Được bổ sung quân từ Germania.','Khoảng năm 71: dựng pháo đài ở Eboracum, nay là York.'],[C(5,'bổ'),C(5,'Khoảng')],100,100,29)
tag('TỪNG SUÝT BIẾN MẤT MỘT LẦN, VÀ ĐÃ ĐƯỢC DỰNG LẠI',540,1190,C(5,'Hãy'),BE(5),GOLDT,DK,24,0)
# ---- D3 đêm Caledonia, hỏi cung Tacitus (beat 6, 7)
note(540,640,920,560,1,'DẤU CHÂN 2 · KHOẢNG NĂM 82','',BS(6),BE(6),8,36)
ITEMS[-1][1]['rows']+=rowsn(['Tacitus kể về cha vợ, tướng Agricola, đánh người Caledonia.','Đêm: người Caledonia đánh vào trại Quân đoàn IX.','Agricola cho kỵ binh đến giải vây.'],[C(6,'Tacitus'),C(6,'ban'),C(6,'Agricola',1)],100,110,28)
tag('TACITUS GỌI ĐÂY LÀ QUÂN ĐOÀN YẾU NHẤT',540,1210,C(6,'vì'),BE(6),(220,80,70,255),DK,26,0)
person(300,600,-3,'TACITUS','người kể lại','bản chép Florence'+PD,BS(7),BE(7),F_TAC,.3,9,sil=240)
note(780,600,440,440,2,'HỎI CUNG','Viết khoảng 15 năm sau. Viết để ca ngợi cha vợ.',C(7,'Ông'),BE(7),10,34,27)
note(540,1090,920,300,-1,'PHÂN TÍCH CỦA KÊNH','Gọi là yếu nhất vừa là nhận xét, vừa làm chiến công giải vây nổi hơn.',C(7,'Theo'),BE(7),11,34,27)
tag('LẦN CUỐI VĂN BẢN CỔ NHẮC QUÂN ĐOÀN IX',540,1310,C(7,'lần'),BE(7),GOLDT,DK,26,0)
# ---- D4 tấm bia York (beat 8, 9)
wide(540,620,920,500,1,'BIA Ở YORK · KHOẢNG NĂM 108',F_TRA,.35,BS(8),BE(8),12,'Chân dung Trajan, bản Decennalia'+PD,sil=380)
tag('TÌM THẤY NĂM 1864',540,1190,C(8,'Năm'),BE(8),GOLDT,DK,28,0)
tag('CỔNG ĐÁ DỰNG CHO TRAJAN, DO QUÂN ĐOÀN IX',540,1270,C(8,'cổng'),BE(8),GOLDT,DK,24,0)
note(540,640,920,460,-1,'MỐC CHẮC CHẮN CUỐI CÙNG Ở BRITANNIA','',BS(9),BE(9),13,32)
ITEMS[-1][1]['rows']+=rowsn(['Từ năm 108 trở đi: không còn chữ khắc có niên đại đặt quân đoàn ở đảo này.'],[C(9,'Từ')],110,100,29)
stamp(540,1100,C(9,'không'),nxt(4),'HẾT DẤU CHÂN',60)
# ---- D5 danh sách Rome, Mommsen (beat 10, 11)
note(540,640,920,500,1,'DANH SÁCH QUÂN ĐOÀN · ROME · NỬA SAU THẾ KỶ HAI','',BS(10),BE(10),14,30)
ITEMS[-1][1]['rows']+=rowsn(['Quân đoàn IX không có tên trong đó.','Mất giữa năm 108 và danh sách. Mất lúc nào, ở đâu?'],[C(10,'Quân',1),C(10,'Vậy')],100,100,29)
stamp(540,1130,C(10,'Quân',1)+.3,BE(10),'KHÔNG CÓ TÊN',70)
person(300,640,-3,'THEODOR MOMMSEN','sử gia Đức','tranh 1881'+PD,C(11,'Theodor'),BE(11),F_MOM,.3,15,sil=240)
note(780,640,440,520,2,'THUYẾT ĐẦU TIÊN · 1885','Bị tiêu diệt ở miền bắc Britannia ngay sau năm 108. Dựa vào lời của Fronto.',BS(11)+.2,BE(11),16,32,26,bt=C(11,'Ông'))
tag('GIẢ THUYẾT LÀM NÊN TRUYỀN THUYẾT',540,1190,C(11,'Giả'),BE(11),GOLDT,DK,28,0)
# ---- D6 Hadrian, Nijmegen (beat 12, 13)
wide(540,620,920,500,-1,'HADRIAN ĐẾN BRITANNIA · KHOẢNG NĂM 122',F_HAD,.3,BS(12),BE(12),17,'Tượng bán thân Hadrian, Sevilla'+PD,sil=380)
tag('DỰNG MỘT BỨC TƯỜNG DÀI NGANG ĐẢO',540,1190,C(12,'bức'),BE(12),GOLDT,DK,28,0)
tag('CÓ NGƯỜI NGHĨ: ĐỂ ĐỐI PHÓ MỘT THẢM HỌA',540,1270,C(12,'Có'),BE(12),(220,80,70,255),DK,26,0)
note(540,660,920,640,1,'NIJMEGEN · SÔNG RHINE','',BS(13),BE(13),18,40)
ITEMS[-1][1]['rows']+=rowsn(['Năm 1959, Bogaers: gạch đóng dấu Quân đoàn IX Hispana.','Hơn 100 gạch ghi một đội quân từ Britannia, khoảng năm 104 đến 120.','Aachen: bàn thờ của sĩ quan cấp cao Lucius Latinius Macer.'],[C(13,'Jules'),C(13,'Sau'),C(13,'Aachen')],100,120,28)
# ---- D7 hai cách đọc (beat 14, 15)
note(540,1310,920,210,0,'ĐÃ Ở BÊN SÔNG RHINE · THUYẾT MOMMSEN LUNG LAY','',BS(14)+.3,C(14,'Cách')+5,37,28)
note(540,540,920,380,-1,'CÁCH ĐỌC 1 · CẢ QUÂN ĐOÀN','Cả quân đoàn đã chuyển đến sông Rhine. Chỉ một quân đoàn mới cần sĩ quan như Macer.',C(14,'Cách'),BE(15),19,34,28)
note(540,980,920,400,1,'CÁCH ĐỌC 2 · MỘT ĐỘI NHỎ','Haalebos, Hodgson: chỉ một đội trích từ quân đoàn đi, và Macer chỉ huy đội ấy.',C(15,'Cách'),BE(15),20,34,28)
tag('NIÊN ĐẠI GẠCH CŨNG TRANH CÃI · SAU 104 HAY NHỮNG NĂM 80',540,1290,C(15,'Chỗ'),BE(15),(220,80,70,255),DK,24,0)
# ---- D8 Carus, phương Đông (beat 16, 17)
note(540,600,920,500,-1,'LUCIUS AEMILIUS CARUS','',BS(16),BE(16),21,38)
ITEMS[-1][1]['rows']+=rowsn(['Tribune (sĩ quan cấp cao trẻ) của Quân đoàn IX, rồi consul năm 144.','Theo một số học giả: phục vụ sau năm 122.'],[C(16,'Lucius'),C(16,'Theo')],100,110,28)
stamp(540,1130,C(17,'Nhưng')+.8,C(17,'Còn')-.1,'CHƯA CHỐT',70)
note(300,620,440,420,-2,'BAR KOKHBA · JUDAEA · ~132','Do học giả Birley nêu.',C(17,'Một'),BE(17),22,28,26)
note(780,620,440,420,2,'ELEGEIA · ARMENIA · ĐẦU THẬP NIÊN 160','Dio chép: một quân đoàn bị tiêu diệt, không nêu tên.',C(17,'Hai'),BE(17),23,28,26)
tag('HAI GIẢ THUYẾT ĐẶT CÁI CHẾT Ở PHƯƠNG ĐÔNG',540,1190,C(17,'Còn'),BE(17),GOLDT,DK,26,0)
# ---- D9 loại trừ (beat 18-20)
note(540,620,920,520,-1,'TRẬN ELEGEIA · CASSIUS DIO','',BS(18),BE(18),24,36)
ITEMS[-1][1]['rows']+=rowsn(['Một quân đoàn dưới Severianus bị vua Vologaesus tiêu diệt.','Dio không nêu tên quân đoàn.','Năm 1972, Eck đề xuất: đó là Quân đoàn IX.'],[C(18,'Cassius'),C(18,'nhưng'),C(18,'Học')],100,110,28)
note(540,540,920,420,1,'4 CÂU HỎI LOẠI TRỪ','',BS(19),BE(20),25,36)
ITEMS[-1][1]['rows']+=rowsn(['1  Có dấu vết một cuộc tiêu diệt gắn với tên quân đoàn?','2  Có dấu chân nào của quân đoàn xuất hiện sau đó?','3  Có khớp với danh sách quân đoàn?','4  Có nguồn cổ nào nêu tên quân đoàn?'],[C(19,'Có'),C(19,'Có',1),C(19,'Có',2),C(19,'Và')],90,75,25)
for k,(lab,key,occ) in enumerate([('ELEGEIA','Dio',0),('BAR KOKHBA','Dio',0),('HÀNH QUÂN',  'Chuyện',0)]):
    card(mk(220+k*320,1060,290,200,[-2,1,-2][k],[row(lab,C(20,key,occ) if k<2 else C(20,'Chuyện'),66,30,INK,True,fo(OSW,30,700),16)],seed=26+k),(C(20,'Các') if k<2 else C(20,'Chuyện'))-.1,nxt(9),-60)
    stamp(220+k*320,1060,(C(20,'Dio')+.2 if k<2 else C(20,'không',1)),nxt(9),'LOẠI' if k==2 else 'YẾU',54)
# ---- D10 kết luận (beat 21-23)
note(300,600,440,500,-2,'A · BỊ TIÊU DIỆT Ở BRITANNIA · ~122','Chưa có dấu vết khảo cổ của cuộc tiêu diệt.',C(21,'Quân'),BE(21),30,28,26)
note(780,600,440,500,2,'B · CHUYỂN SANG SÔNG RHINE RỒI TAN DẦN','Khó nói quân đoàn kết thúc ra sao.',C(21,'Hoặc'),BE(21),31,28,26)
tag('MỖI THUYẾT KHỚP MỘT LOẠI DẤU VẾT, YẾU Ở MỘT CHỖ',540,1190,C(21,'Mỗi'),BE(21),GOLDT,DK,24,0)
note(540,640,920,560,-1,'CHẮC CHẮN','',BS(22),BE(22),32,40)
ITEMS[-1][1]['rows']+=rowsn(['Còn ở York năm 108.','Một đội hoặc cả quân đoàn từng ở sông Rhine.','Nửa sau thế kỷ hai không còn trong danh sách.','Không tài liệu cổ nào kể chuyện hành quân mất tích.'],[C(22,'còn'),C(22,'một',1),C(22,'nửa'),C(22,'tài')],100,110,28)
note(540,1130,920,520,1,'NHIỀU KHẢ NĂNG NHẤT · phân tích của kênh','',BS(23),BE(23),33,30)
ITEMS[-1][1]['rows']+=rowsn(['Chấm dứt khoảng năm 120 đến 130, ở Britannia hoặc sông Rhine, không phải phương Đông.','Kênh nghiêng về thuyết sông Rhine: giải thích cả gạch lẫn bàn thờ.','Nhưng Hodgson đọc ngược lại.'],[C(23,'chấm'),C(23,'Kênh'),C(23,'Nhưng')],90,110,27)
ITEMS.append(('glow',(540,1130,940,540),C(23,'Kênh')+.5,nxt(10),0))
# ---- D11 chưa biết, đổi ý, phép thử, kết (beat 24-26)
note(540,560,920,300,-1,'CHƯA THỂ BIẾT','Thua trận hay quyết định hành chính. Ở đâu, năm nào. Đại bàng của nó ở đâu.',BS(24),BE(24),34,38,27)
note(540,930,920,330,1,'KÊNH SẼ ĐỔI Ý NẾU','Tìm thấy chữ khắc có niên đại chắc chắn của Quân đoàn IX sau năm 130, hoặc lớp tro cùng hài cốt khoảng năm 120 ở Britannia gắn với quân đoàn.',C(24,'Kênh'),BE(24),35,36,26)
note(540,600,920,360,-1,'PHÉP THỬ CHƯA LÀM','Xác định niên đại độc lập cho gạch ở Nijmegen: thuộc những năm 80 hay những năm 110?',BS(25),BE(25),36,36,28)
txt_('CÂU CHUYỆN HÀNH QUÂN VÀO SƯƠNG MÙ VẪN SỐNG',BS(26)+.3,900,30,(190,176,148,255),C(26,'Nhưng')+.1,24,fo(BVN,30))
txt_('DẤU CHÂN ĐI TỪ YORK RA SÔNG RHINE, RỒI DỪNG LẠI.',C(26,'Nhưng')+.2,900,34,GOLD,None,24,fo(BVN,34))
txt_('HỒ SƠ BÍ ẨN THẾ GIỚI · TẬP 4',C(26,'Cảm')+.2,1010,30,(190,176,148,255),None,28,fo(BVN,30))
EV.append((C(26,'Nhưng'),'thud'))
for d_,txt_h in ((2,'QUÂN ĐOÀN LÀ GÌ'),(3,'ĐÊM Ở CALEDONIA'),(4,'TẤM BIA YORK'),(5,'DANH SÁCH VÀ THUYẾT ĐẦU'),(6,'DẤU CHÂN Ở SÔNG RHINE'),(7,'HAI CÁCH ĐỌC'),(8,'NGƯỜI LÀM CHỨNG'),(9,'LOẠI TRỪ'),(10,'KẾT LUẬN HỒ SƠ SỐ 04'),(11,'ĐIỀU CHƯA BIẾT')):
    tag(txt_h,540,285 if d_ not in (3,7) else 215,dstart(d_)+.2,nxt(d_),GOLDT,DK,28,0)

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
    SEG=[(0,dstart(3)-.3,'c16',IMG+F_COL16,.5,.7),(dstart(3)-.3,dstart(4)-.3,'tac',IMG+F_TAC,.3,.5),(dstart(4)-.3,dstart(5)-.3,'tra',IMG+F_TRA,.3,.5),
         (dstart(5)-.3,dstart(6)-.3,'map',IMG+F_MAP,.5,.55),(dstart(6)-.3,dstart(9)-.3,'atl',IMG+F_ATL,.5,.5),(dstart(9)-.3,dstart(11)-.3,'c20',IMG+F_COL20,.5,.5),(dstart(11)-.3,TEND+1,'c57',IMG+F_COL57,.5,.9)]
    for a0,a1,key,path,fy,mx in SEG:
        al=min(1,max(0,(t-a0)/.9),max(0,(a1-t)/.9) if a1<TEND else 1)*mx
        if key=='c57' and t>=a0: al=ease((t-a0)/1.5)*mx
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
    t0=cue(320001,'Nhưng')-.3;return .32+.68*ease((t-t0)/1.0)
def tagdark(spec):
    pass

# ---- camera
PUNCH=[it[2] for it in ITEMS if it[0]=='stamp']+[cue(320013,'Jules'),cue(320023,'Kênh')]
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
    H.DUR=TEND;H.EV=EV;H.TICKS=[];q=cue(320026,'Nhưng');H.DUCK=(q+.35-.9,q+.35)
    for a_,b_ in [(bs(320019),bs(320020))]:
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
