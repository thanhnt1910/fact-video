# Bộ dựng tập 5 (cái chết của Alexander Đại đế): bảng điều tra theo mốc thời gian lời đọc (bi5_timeline.json)
# Chạy: python dai_ht.py tong | render out.mp4 f0 f1 | sfx out.wav
import sys,os,re,json,math,subprocess,unicodedata
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
import ht_demo as H
from ht_demo import W,H as HH,FPS,ease,fo,INK,RED,GOLD,BVN,OSW
R=H.R
MA=os.environ.get('BI','bi5')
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
# ============================================ CẢNH TẬP 5: CÁI CHẾT CỦA ALEXANDER ============================
IMG=R+'assets/tu_lieu/bi5/ung_vien/'
def C(i,k,o=0): return cue(330000+i,k,o)
def BS(i): return bs(330000+i)
def BE(i): return bs(330000+i+1)-.12 if (330000+i+1) in B else TEND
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
F_TAB='tablet_crop.jpg';F_PIL=IM('Carl_Theodor_von_Piloty_-_Alexander_der');F_PIL2=IM('The_Death_of_Alexander_the_Great_after')
F_BUST=IM('Alexander-lysippus1-1');F_MAP=IM('Map-alexander-empire');F_PLU=IM('Plutarch__Parallel_Lives');F_ARI=IM('Aristotle_Altemps')
F_OLY=IM('Olympias_presenting');F_HEL=IM('Nouvelle_flore');F_SER=IM('Bust_Serapis_Chiaramonti');F_PROC=IM('Processional_Way')
F_ANO=IM('Anopheles_stephensi');F_HEP=IM('_Venice__Portrait_of_Hephaistion')
PD=' · tư liệu công cộng'
def rowsn(items,t0s,y0,dy,size=29,w=840,col=INK,x=40,cps=30):
    r=[]
    for k,(txt,t) in enumerate(zip(items,t0s)): r+=rows_w(txt,t,y0+k*dy,size,w,col,False,cps,x)
    return r
# ---- D1 mở đầu (beat 1, 2)
tdark=C(1,'Trong')
txt_('HỒ SƠ SỐ 05',BS(1)+.3,930,92,(236,230,214,255),tdark+.1,12,fo(OSW,92,700))
txt_('CÁI CHẾT CỦA ALEXANDER ĐẠI ĐẾ',C(1,'Ở'),1090,34,(214,200,168,255),tdark+.1,24)
txt_('BABYLON · NĂM 323 TRƯỚC CÔNG NGUYÊN',C(1,'Bảo'),1145,30,(170,156,128,255),tdark+.1,24)
wide(540,590,920,470,-1,'PHIẾN ĐẤT SÉT · NHẬT KÝ THIÊN VĂN BABYLON',F_TAB,.5,C(1,'phiến'),BE(1),1,'Bảo tàng Anh'+PD,sil=350)
tag('PHIẾN ĐẤT SÉT · BẢO TÀNG ANH',540,1230,C(1,'phiến'),C(1,'Trong'),RDT,(232,222,200,255),30,-2)
tag('THÁNG AYARU · NGÀY 29 · NĂM 323 TCN',540,1230,C(1,'Trong'),C(1,'Nhà'),GOLDT,DK,28,0)
tag('NHÀ VUA CHẾT. TRỜI NHIỀU MÂY.',540,1310,C(1,'Nhà'),BE(1),REDL,(232,222,200,255),30,2)
note(540,560,920,420,-1,'CHỈ CÓ VẬY','',BS(2),C(2,'nhưng')-.1,2,40)
ITEMS[-1][1]['rows']+=rowsn(['Không tên.','Không bệnh.','Không nguyên nhân.'],[C(2,'Không'),C(2,'bệnh'),C(2,'nguyên')],100,90,32)
wide(540,620,920,500,1,'ALEXANDER ĐẠI ĐẾ · CHƯA TRÒN 33 TUỔI',F_BUST,.5,C(2,'nhưng'),max(C(2,'người',1),BS(2)+8.4)-.1,3,'Tượng bán thân'+PD,sil=380)
wide(540,620,920,500,-1,'ĐẾ QUỐC TỪ HY LẠP ĐẾN VÙNG ẤN ĐỘ',F_MAP,.5,max(C(2,'người',1),BS(2)+8.4),BE(2),4,'Bản đồ đế quốc của Alexander'+PD,sil=380)
tag('NGUỒN DUY NHẤT CÙNG THỜI',540,1190,C(2,'Đây'),BE(2),GOLDT,DK,30,0)
tag('CÒN LẠI LÀ TÀI LIỆU VIẾT SAU NÀY',540,1270,C(2,'Muốn'),BE(2),REDL,DK,26,0)
# ---- D2 ba câu hỏi, ba lớp, Babylon (beat 3, 4)
note(540,610,920,520,-1,'BA CÂU HỎI','',BS(3),C(3,'Tài')-.1,5,40)
ITEMS[-1][1]['rows']+=rowsn(['1  Ông chết vì bệnh, vì rượu hay vì bị đầu độc?','2  Người kể chuyện đầu độc kể để làm gì?','3  Trong tất cả, điều gì ta thật sự biết?'],[C(3,'Ông'),C(3,'Nếu'),C(3,'Và')],100,105,28)
note(540,610,920,520,1,'BA LỚP TÀI LIỆU','',C(3,'Tài'),BE(3),6,40)
ITEMS[-1][1]['rows']+=rowsn(['LỚP 1 · phiến đất sét','LỚP 2 · một bệnh án','LỚP 3 · một lời tố cáo'],[C(3,'Lớp'),C(3,'Lớp',1),C(3,'Lớp',2)],100,105,30)
tag('TA SẼ HỎI CUNG TỪNG LỚP',540,1190,C(3,'cung'),BE(3),GOLDT,DK,28,0)
wide(540,610,920,500,-1,'BABYLON · MÙA XUÂN NĂM 323',F_PROC,.5,BS(4),C(4,'Ông')-.1,7,'Đường rước lễ Babylon, bản tái dựng'+PD,sil=380)
person(300,620,-3,'HEPHAESTION','bạn thân nhất của ông','tượng đầu'+PD,max(C(4,'Ông'),BS(4)+4.1),C(4,'Theo')-.1,F_HEP,.35,8,sil=240)
note(780,620,440,440,2,'ĐANG CHUẨN BỊ','Một cuộc viễn chinh mới về phía Ả Rập.',C(4,'từ'),C(4,'Theo')+.4,9,32,27)
note(540,610,920,440,-1,'THEO ARRIAN','Thầy tế Chaldea khuyên đừng vào thành: thần Bel báo sẽ gặp điều gở.',C(4,'Theo')+.5,BE(4),10,38,29)
stamp(540,1130,C(4,'vẫn'),BE(4),'VẪN VÀO',90)
# ---- D3 bệnh án (beat 5, 6, 7)
wide(540,600,920,480,1,'PLUTARCH · ARRIAN · VIẾT HƠN 400 NĂM SAU',F_PLU,.3,BS(5),C(5,'Theo',1)-.1,11,'Bản chép Plutarch, Oxford'+PD,sil=360)
tag('CẢ HAI NÓI: CHÉP THEO NHẬT KÝ HOÀNG GIA',540,1190,C(5,'Cả'),C(5,'Theo',1)-.1,GOLDT,DK,26,0)
note(540,610,920,520,-1,'NHẬT KÝ HOÀNG GIA · ĐÊM ĐẦU','',C(5,'Theo',1),BE(5),12,34)
ITEMS[-1][1]['rows']+=rowsn(['Uống rượu suốt đêm với người bạn tên Medius.','Rồi tắm và đi ngủ.','Người đã bắt đầu sốt.'],[C(5,'uống'),C(5,'rồi'),C(5,'khi')],100,105,28)
note(540,620,920,470,1,'NHỮNG NGÀY SAU · SỐT KHÔNG LUI','',BS(6),BE(6),13,32)
ITEMS[-1][1]['rows']+=rowsn(['Vẫn tắm, vẫn hiến tế.','Vẫn nghe chỉ huy hạm đội Nearchus kể chuyện đi biển.','Vẫn ra lệnh chuẩn bị lên đường.'],[C(6,'tắm'),C(6,'Nearchus'),C(6,'ra')],95,95,27)
note(540,1090,920,330,-1,'SỐT TRỞ NẶNG','Phải khiêng đi hiến tế, rồi khiêng qua sông sang một cung điện khác.',C(6,'Rồi'),BE(6),14,36,28)
note(540,610,920,500,1,'VÀI NGÀY CUỐI','',BS(7),C(7,'Trong')-.1,15,38)
ITEMS[-1][1]['rows']+=rowsn(['Không nói được nữa.','Binh lính ùa vào, lần lượt đi qua giường.','Theo Arrian: ông ngẩng đầu nhìn theo từng người.'],[C(7,'không'),C(7,'Binh'),C(7,'Theo')],100,105,28)
wide(540,600,920,500,-1,'ĐỀN THẦN SERAPIS',F_SER,.55,C(7,'Trong'),BE(7),16,'Tượng bán thân Serapis, Vatican'+PD,sil=380)
tag('THẦN TRẢ LỜI: NÊN ĐỂ ÔNG Ở YÊN',540,1190,C(7,'Thần'),BE(7),GOLDT,DK,28,0)
tag('ÔNG CHẾT KHI TRỜI VỀ CHIỀU',540,1270,C(7,'chiều')-.8,BE(7),REDL,DK,28,0)
# ---- D4 hỏi cung bệnh án (beat 8, 9, 10)
note(540,610,920,540,-1,'PHÂN TÍCH CỦA KÊNH · ĐỌC BỆNH ÁN','',BS(8),BE(8),17,32)
ITEMS[-1][1]['rows']+=rowsn(['1  Cơn sốt kéo dài hơn mười ngày.','2  Yếu dần nhưng vẫn tỉnh, vẫn điều hành đến những ngày cuối.','3  Không có chi tiết nào của một cái chết đột ngột.'],[C(8,'Một'),C(8,'Một',1),C(8,'Và')],100,110,28)
tag('TRƯỚC KHI TIN BỆNH ÁN, HÃY HỎI CUNG NÓ',540,1190,C(8,'Nhưng',1),BE(8),REDL,DK,26,0)
note(540,590,920,400,-1,'HỎI CUNG · NHẬT KÝ HOÀNG GIA','',BS(9),BE(9),18,36)
ITEMS[-1][1]['rows']+=rowsn(['Theo Athenaeus: thư ký Eumenes và Diodotus giữ.','Bản gốc đã mất. Chỉ còn phần trích của Plutarch và Arrian.'],[C(9,'Theo'),C(9,'Bản')],95,95,27)
note(300,1040,440,390,-2,'NGHI NGỜ','Pearson, Samuel, Bosworth: có thể không phải nhật ký thật.',C(9,'Nhiều'),BE(9),19,34,26)
note(780,1040,440,390,2,'BẢO VỆ','Hammond bảo vệ nó.',C(9,'còn'),BE(9),20,34,26)
tag('LIVIUS: ĐỀN SERAPIS CÓ THỂ LÀ CHI TIẾT VIẾT MUỘN',540,1310,C(9,'Trang'),BE(9),REDL,DK,24,0)
note(540,605,920,520,1,'HAI NGƯỜI CHÉP CŨNG KHÔNG ĐỒNG Ý','',BS(10),BE(10),21,30)
ITEMS[-1][1]['rows']+=rowsn(['Arrian dựa vào Ptolemy và Aristobulus, hai người cùng thời.','Plutarch, Aristobulus và phiến Babylon: ba ngày chết hơi khác nhau.','Lịch cổ khó quy đổi chính xác.'],[C(10,'Arrian'),C(10,'Nhưng'),C(10,'lịch')],95,105,27)
note(540,1090,920,300,-1,'CHẮC CHẮN CHỈ MỘT ĐIỀU','Chết quanh ngày 11 tháng 6, theo cách tính của phiến Babylon.',C(10,'Cho'),BE(10),22,36,28)
# ---- D5 lời tố cáo (beat 11-14)
note(540,600,920,380,-1,'LÚC ÔNG CHẾT','Theo Plutarch: không ai nghi có độc.',BS(11),C(11,'Khoảng')-.1,23,40,30)
wide(540,610,920,500,1,'KHOẢNG 5 NĂM SAU · OLYMPIAS, MẸ ÔNG',F_OLY,.4,C(11,'Khoảng'),BE(11),24,'Tranh: Olympias đưa Alexander đến gặp Aristotle'+PD,sil=380)
tag('IOLAUS · NGƯỜI RÓT RƯỢU · BỊ NÓI LÀ ĐƯA THUỐC ĐỘC',540,1190,C(11,'rải'),BE(11),REDL,DK,24,0)
tag('LÚC ĐÓ CÁC TƯỚNG ĐÃ ĐÁNH NHAU CHIA ĐẾ QUỐC',540,1270,C(11,'Đến',1),BE(11),GOLDT,DK,26,0)
note(540,660,920,640,1,'CÁC BẢN CHUYỆN ĐẦU ĐỘC · ARRIAN CHÉP','',BS(12),BE(12),25,30)
ITEMS[-1][1]['rows']+=rowsn(['Antipater, người cai quản Macedonia, gửi thuốc đến.','Aristotle bào chế, vì sợ bị trả thù sau cái chết của Callisthenes.','Con trai Antipater là Cassander mang thuốc đi, có bản nói giấu trong móng lừa.','Có bản nói Iolaus bỏ độc vào cốc ở tiệc của Medius.'],[C(12,'Antipater'),C(12,'Aristotle'),C(12,'Con'),C(12,'Có',1)],95,120,27)
tag('ARRIAN NÊU RA VÀ KHÔNG TÁN THÀNH',540,1190,C(12,'Arrian',1),BE(12),REDL,DK,28,0)
note(540,590,920,440,-1,'NGUỒN CỦA CHUYỆN','',BS(13),BE(13),26,36)
ITEMS[-1][1]['rows']+=rowsn(['Plutarch: nguồn là một người tên Hagnothemis.','Hagnothemis nói nghe lại từ vua Antigonus.','Antigonus: một tướng sau này tranh quyền.'],[C(13,'Plutarch'),C(13,'Hagnothemis'),C(13,'Antigonus',1)],95,100,28)
note(540,1070,920,300,1,'PHÂN TÍCH CỦA KÊNH','Chuyện đi qua hai người, và người đầu là người có lợi khi nó được kể.',C(13,'Chuyện'),BE(13),27,34,28)
note(540,610,920,520,-1,'BOSWORTH · 1971','',BS(14),BE(14),28,38)
ITEMS[-1][1]['rows']+=rowsn(['Các bản đầu độc giống truyền đơn chính trị của những phe tranh quyền.','Chi tiết móng lừa: một nghiên cứu coi đó là lời chối tội của phe Antipater.'],[C(14,'các'),C(14,'Một')],100,125,28)
tag('TRANH CÃI: TRUYỀN ĐƠN RA ĐỜI KHOẢNG 320 HAY 317 TCN',540,1190,C(14,'Các',1),BE(14),GOLDT,DK,24,0)
# ---- D6 bốn câu hỏi (beat 15, 16)
note(540,620,920,540,-1,'4 CÂU HỎI VỀ THUYẾT ĐẦU ĐỘC','',BS(15),BE(15),29,34)
ITEMS[-1][1]['rows']+=rowsn(['1  Có động cơ không?','2  Có cơ hội không?','3  Có bằng chứng trực tiếp không?','4  Lời buộc tội xuất hiện lúc nào?'],[C(15,'Có'),C(15,'Có',1),C(15,'Có',2),C(15,'Và')],95,85,29)
note(540,620,920,560,1,'KẾT QUẢ','',BS(16),BE(16),30,36)
ITEMS[-1][1]['rows']+=rowsn(['Động cơ: có, nhưng mỏng.','Cơ hội: có. Người rót rượu ở ngay bên ông.','Bằng chứng trực tiếp: không có.','Lời buộc tội: nhiều năm sau, từ các phe đối địch.'],[C(16,'Động'),C(16,'hội'),C(16,'Bằng'),C(16,'Và')],95,90,28)
stamp(540,1090,C(16,'Bằng')+.7,BE(16),'KHÔNG TRỰC TIẾP',56)
tag('ARRIAN VÀ PLUTARCH ĐỀU HOÀI NGHI',540,1230,C(16,'Arrian'),BE(16),GOLDT,DK,28,0)
# ---- D7 các thuyết y học (beat 17, 18)
note(540,610,920,520,-1,'NHÓM 1 · ÔNG CHẾT VÌ BỆNH','',BS(17),BE(17),31,34)
ITEMS[-1][1]['rows']+=rowsn(['Thương hàn · Damiani, Reames (Live Science).','Sốt rét · nhóm của Atkinson.','Cả hai đều phổ biến ở Babylon thời ấy.'],[C(17,'Thương'),C(17,'Sốt',1),C(17,'Cả')],100,105,28)
note(540,1090,920,270,1,'ĐIỂM YẾU','Triệu chứng chép mơ hồ, từ nguồn muộn. Không thể phân biệt bệnh nào.',C(17,'Điểm'),BE(17),32,34,28)
note(540,610,920,540,-1,'NHÓM 2 · GIẢ THUYẾT MỚI HƠN','',BS(18),BE(18),33,34)
ITEMS[-1][1]['rows']+=rowsn(['2014 · Schep, Wheatley: rượu pha cây lê lô trắng, một loại độc chậm.','2018 · Katherine Hall: hội chứng Guillain-Barré, bệnh liệt dần cơ thể.'],[C(18,'Năm'),C(18,'Năm',1)],100,130,28)
stamp(540,1100,C(18,'Cả'),BE(18),'CHỈ LÀ GIẢ THUYẾT',46)
tag('SMITHSONIAN: DỮ KIỆN HIỆN CÓ KHÔNG THỂ CHỨNG MINH',540,1250,C(18,'Tạp'),BE(18),GOLDT,DK,24,0)
# ---- D8 một chi tiết, ba kết luận (beat 19, 20)
note(540,520,920,280,-1,'MỘT CHI TIẾT · THI HÀI KHÔNG HƯ','Plutarch: nhiều ngày nơi nóng bức, thi hài không có dấu hiệu hư hỏng.',BS(19),BE(19),34,34,28)
for k,(lab,bod,key,occ) in enumerate([('PLUTARCH','Bác thuyết đầu độc.','Ông',1),('HALL','Có thể ông chưa chết hẳn.','Hall',0),('BÀI ĐẠI CHÚNG','Độc tố đã giữ xác.','Còn',0)]):
    note(200+k*340,940,310,300,[-2,1,-2][k],lab,bod,C(19,key,occ),BE(19),35+k,28,26)
tag('MỘT CHI TIẾT · BA KẾT LUẬN KHÁC NHAU',540,1250,C(19,'Một',1),BE(19),REDL,DK,26,0)
note(540,610,920,520,1,'PHÂN TÍCH CỦA KÊNH','',BS(20),BE(20),38,34)
ITEMS[-1][1]['rows']+=rowsn(['Chính Hall thừa nhận: chi tiết này chỉ do một nguồn chép.','Một nguồn mà gánh ba kết luận trái nhau thì không nên gánh kết luận nào.'],[C(20,'chính'),C(20,'Một')],100,125,28)
stamp(540,1130,C(20,'Vì'),BE(20),'KHÔNG DỰA VÀO',64)
# ---- D9 kết luận (beat 21-23)
note(540,640,920,600,-1,'CHẮC CHẮN','',BS(21),BE(21),39,40)
ITEMS[-1][1]['rows']+=rowsn(['Alexander chết ở Babylon, khoảng ngày 11 tháng 6 năm 323 TCN.','Chưa tròn 33 tuổi.','Sau hơn mười ngày bệnh có sốt.','Phiến Babylon cho ngày chết. Ba nguồn kể một cơn sốt kéo dài.'],[C(21,'Alexander'),C(21,'chưa'),C(21,'sau'),C(21,'Phiến')],100,105,28)
note(540,640,920,640,1,'NHIỀU KHẢ NĂNG NHẤT · phân tích của kênh','',BS(22),BE(22),40,30)
ITEMS[-1][1]['rows']+=rowsn(['Chết vì bệnh tự nhiên.','Sốt nặng, có thể thương hàn hoặc sốt rét, cộng rượu và kiệt sức. Không phải đầu độc.','Vì lời buộc tội đến từ nguồn muộn, đối địch; không có bằng chứng trực tiếp; hai người chép cẩn thận nhất đều nghi ngờ.'],[C(22,'ông'),C(22,'Một'),C(22,'Kênh',1)],95,120,27)
ITEMS.append(('glow',(540,640,940,660),C(22,'Kênh',1)+.5,BE(22),0))
note(540,640,920,600,-1,'CHƯA THỂ BIẾT','',BS(23),BE(23),41,40)
ITEMS[-1][1]['rows']+=rowsn(['Bệnh cụ thể là gì.','Không loại hẳn được đầu độc: độc chậm có thể giống một cơn sốt dài.','Schep: không có thi hài thì không thể chốt dứt điểm.','Nhật ký hoàng gia có thật hay không.'],[C(23,'bệnh'),C(23,'Và'),C(23,'Như'),C(23,'Nhật')],100,105,28)
# ---- D10 đổi ý, phép thử, kết (beat 24, 25)
note(540,560,920,440,-1,'KÊNH SẼ ĐỔI Ý NẾU','',BS(24),BE(24),42,38)
ITEMS[-1][1]['rows']+=rowsn(['Tìm được thi hài hay di vật để phân tích.','Có văn bản thật, cùng thời, tả trực tiếp những ngày cuối.','Chứng minh truyền đơn đầu độc có trước khi các tướng bất hòa.'],[C(24,'tìm'),C(24,'hoặc'),C(24,'hoặc',1)],95,95,27)
note(540,1040,920,400,1,'PHÉP THỬ CHƯA LÀM','',C(24,'phép'),BE(24),43,36)
ITEMS[-1][1]['rows']+=rowsn(['Phân tích mô hay xương: chưa làm được vì không có thi hài.','Làm được: rà các từ y khoa trong bản chép, nhờ chuyên gia ngôn ngữ cổ cùng bác sĩ.'],[C(24,'phép'),C(24,'Việc')],95,120,27)
wide(540,590,920,470,-1,'PHIẾN ĐẤT SÉT · BẢO TÀNG ANH',F_TAB,.5,BS(25),BE(25),44,None,sil=350)
txt_('PHIẾN CHỈ GHI: NHÀ VUA CHẾT. TRỜI NHIỀU MÂY.',BS(25)+.3,900,30,(190,176,148,255),C(25,'Phần')+.1,24,fo(BVN,30))
txt_('PHẦN CÒN LẠI LÀ CHUYỆN CỦA NHỮNG NGƯỜI SỐNG.',C(25,'Phần')+.2,900,34,GOLD,None,24,fo(BVN,34))
txt_('HỒ SƠ BÍ ẨN THẾ GIỚI · TẬP 5',C(25,'Cảm')+.2,1010,30,(190,176,148,255),None,28,fo(BVN,30))
EV.append((C(25,'Phần'),'thud'))
for d_,txt_h in ((2,'BA CÂU HỎI, BA LỚP'),(3,'BỆNH ÁN'),(4,'HỎI CUNG BỆNH ÁN'),(5,'LỜI TỐ CÁO'),(6,'BỐN CÂU HỎI'),(7,'CÁC THUYẾT Y HỌC'),(8,'MỘT CHI TIẾT, BA KẾT LUẬN'),(9,'KẾT LUẬN HỒ SƠ SỐ 05'),(10,'ĐIỀU CHƯA BIẾT')):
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
    SEG=[(0,dstart(3)-.3,'proc',IMG+F_PROC,.5,.6),(dstart(3)-.3,dstart(4)-.3,'pil',IMG+F_PIL,.5,.6),(dstart(4)-.3,dstart(5)-.3,'plu',IMG+F_PLU,.3,.5),
         (dstart(5)-.3,dstart(6)-.3,'oly',IMG+F_OLY,.4,.55),(dstart(6)-.3,dstart(7)-.3,'ari',IMG+F_ARI,.35,.5),(dstart(7)-.3,BS(18)-.3,'ano',IMG+F_ANO,.5,.5),
         (BS(18)-.3,dstart(8)-.3,'hel',IMG+F_HEL,.5,.55),(dstart(8)-.3,dstart(9)-.3,'pil2',IMG+F_PIL2,.5,.5),(dstart(9)-.3,dstart(10)-.3,'pil',IMG+F_PIL,.5,.6),(dstart(10)-.3,TEND+1,'tab',IMG+F_TAB,.5,.9)]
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
    t0=cue(330001,'Trong')-.3;return .32+.68*ease((t-t0)/1.0)
def tagdark(spec):
    pass

# ---- camera
PUNCH=[it[2] for it in ITEMS if it[0]=='stamp']+[cue(330001,'Nhà'),cue(330022,'Kênh',1)]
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
    H.DUR=TEND;H.EV=EV;H.TICKS=[];q=cue(330025,'Phần');H.DUCK=(q+.35-.9,q+.35)
    for a_,b_ in [(bs(330015),bs(330016))]:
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
