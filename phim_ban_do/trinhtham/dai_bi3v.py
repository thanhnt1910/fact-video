# Bộ dựng tập 3 (Roanoke): bảng điều tra theo mốc thời gian lời đọc (bi1_timeline.json)
# Chạy: python dai_ht.py tong | render out.mp4 f0 f1 | sfx out.wav
import sys,os,re,json,math,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
import ht_demo as H
from ht_demo import W,H as HH,FPS,ease,fo,INK,RED,GOLD,BVN,OSW
R=H.R
MA='bi3'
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
IMG=R+'assets/tu_lieu/bi3/ung_vien/'
def C(i,k,o=0): return cue(319000+i,k,o)
def BS(i): return bs(319000+i)
def BE(i): return bs(319000+i+1)-.12 if (319000+i+1) in B else TEND   # hết đoạn i = trước khi đoạn kế bắt đầu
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
F_PATCH=IM('Drawing__print_study__map__BM_1906_0509.1.3_1_');F_DEBRY=IM('Map_of_Virginia__Theodorus');F_SHEP=IM('William_Ludwell_Sheppard');F_SECO=IM('North_carolina_algonkin');F_RAL=IM('Sir_Walter_Ralegh_by');F_ARM=IM('English_Ships_and_the_Spanish_Armada__August_1588_RMG_BHC0262.jpg');F_ELI=IM('Elizabeth_I__Armada_Portrait_.jpg')
PD=' · tư liệu công cộng'
def rowsn(items,t0s,y0,dy,size=29,w=840,col=INK,x=40,cps=30):
    r=[]
    for k,(txt,t) in enumerate(zip(items,t0s)): r+=rows_w(txt,t,y0+k*dy,size,w,col,False,cps,x)
    return r
# ---- D1 mở đầu (beat 1)
tdark=C(1,'Hơn')
txt_('HỒ SƠ SỐ 03',BS(1)+.3,1060,72,(236,230,214,255),tdark+.1,12,fo(OSW,72,700))
txt_('NĂM 1590 · ĐẢO ROANOKE',C(1,'trên'),1160,32,(214,200,168,255),tdark+.1,24)
txt_('NƯỚC MỸ NGÀY NAY',C(1,'ngoài'),1210,28,(170,156,128,255),tdark+.1,24)
wide(540,590,920,470,-1,'BỜ BIỂN BẮC CAROLINA · NƯỚC MỸ NGÀY NAY',F_DEBRY,.5,C(1,'Ngày')+.2,nxt(1),1,'Theodor de Bry · 1591'+PD,sil=350)
tag('HƠN 100 NGƯỜI BIẾN MẤT',540,1230,C(1,'Hơn'),nxt(1),RDT,(232,222,200,255),30,-2)
tag('CHỈ ĐỂ LẠI MỘT CHỮ KHẮC',540,1310,C(1,'chữ',0),nxt(1),(176,28,28,255),(232,222,200,255),27,2)
# ---- D2 ai và vì sao ở đó (beat 2, 3)
person(300,640,-3,'JOHN WHITE','họa sĩ · thống đốc','dẫn hơn 100 người sang lập thị trấn',C(2,'John'),BE(2),None,seed=2,sil=210)
person(780,640,3,'WALTER RALEIGH','nhà quý tộc bảo trợ','chân dung 1588'+PD,C(2,'Walter'),BE(2),F_RAL,.25,3,sil=230)
line((470,640),(610,640),C(2,'dưới'),.8,BE(2),sag=14)
tag('ELEANOR, CON GÁI WHITE, CÙNG CHỒNG',540,1190,C(2,'Trong'),BE(2),GOLDT,DK,26,0)
note(540,640,920,520,-1,'ĐỢT ĐẦU · 1585–1586','',BS(3),BE(3),5,38)
ITEMS[-1][1]['rows']+=rows_w('Toàn đàn ông, lập trại trên đảo Roanoke.',C(3,'Năm'),100,30,840,INK,False,30,40)+rows_w('Thiếu lương thực, quan hệ với người bản địa xấu đi.',C(3,'Họ'),180,30,840,INK,False,30,40)+rows_w('Tháng 6/1586: chiến tranh, thủ lĩnh bản địa bị giết.',C(3,'Đến'),290,30,840,(120,40,40,255),False,30,40)+rows_w('Đoàn rời đảo. Để lại 15 người giữ đất.',C(3,'Đoàn'),400,30,840,INK,False,30,40)
tag('KHÔNG PHẢI LẦN ĐẦU',540,1275,C(3,'Đây'),BE(3),GOLDT,DK,28,0)
# ---- D3 bị bỏ lại (beat 4-7)
wide(540,640,920,500,1,'ĐỊNH ĐẾN CHESAPEAKE · BỊ BỎ LẠI Ở ROANOKE',F_DEBRY,.5,BS(4),BE(4),6,'Theodor de Bry · 1591'+PD,sil=380)
tag('HOA TIÊU FERNANDES KHÔNG CHỞ TIẾP',540,1190,C(4,'Còn'),BE(4),(220,80,70,255),DK,26,0)
tag('MỘT BỘ XƯƠNG, KHÔNG PHẢI 15 NGƯỜI',540,1270,C(4,'Trên'),BE(4),GOLDT,DK,24,0)
note(540,500,920,200,-1,'MẤY NGÀY ĐẦU · MỘT NGƯỜI BỊ NGƯỜI BẢN ĐỊA GIẾT','',C(5,'Mấy'),BE(5),7,30)
note(300,800,440,260,2,'13/8 · MANTEO','Người bản địa thuộc cộng đồng Croatoan, được rửa tội.',C(5,'Giữa'),BE(5),8,32,26)
note(780,800,440,260,-2,'18/8 · VIRGINIA DARE','Em bé người Anh đầu tiên sinh ra ở châu Mỹ.',C(5,'Ngày'),BE(5),9,32,26)
note(540,640,920,430,-1,'27/8/1587 · WHITE RỜI ĐẢO','',BS(6),BE(6),10,38)
ITEMS[-1][1]['rows']+=rows_w('Đoàn thiếu lương thực và đồ dùng.',C(6,'Đoàn'),100,30,840,INK,False,30,40)+rows_w('Họ xin White về Anh cầu cứu.',C(6,'Họ'),170,30,840,INK,False,30,40)+rows_w('Ông để lại con gái, con rể và đứa cháu mới sinh.',C(6,'để'),240,30,840,(120,40,40,255),False,30,40)
tag('TRƯỚC KHI ĐI · HAI BÊN HẸN MỘT MẬT MÃ',540,1190,C(6,'Trước'),BE(6),GOLDT,DK,26,0)
note(540,620,920,560,0,'MẬT MÃ HẸN TRƯỚC','',BS(7),BE(7),11,42)
ITEMS[-1][1]['rows']+=rows_w('Rời Roanoke: khắc TÊN NƠI ĐẾN lên cây hoặc cột.',C(7,'Nếu'),110,32,840,INK,False,30,40)+rows_w('Gặp nguy: khắc thêm một CHỮ THẬP phía trên.',C(7,'Nếu',1),230,32,840,(150,30,30,255),False,30,40)+rows_w('Theo NPS: nếu rời đảo thì vào đất liền khoảng 50 dặm.',C(7,'Theo'),350,28,840,INK,False,30,40)
tag('HÃY NHỚ MẬT MÃ NÀY',540,1190,C(7,'Hãy'),BE(7),GOLDT,DK,32,0)
# ---- D4 ba năm không quay lại (beat 8-10)
wide(540,640,920,500,-1,'HẠM ĐỘI ARMADA · 1588',F_ARM,.5,BS(8),BE(8),12,'Tranh thế kỷ 16'+PD,sil=380)
tag('TÀU BỊ GIỮ Ở NHÀ',540,1100,C(8,'Nữ'),BE(8),RDT,(232,222,200,255),28,-1)
note(540,1290,920,200,1,None,'Hai tàu nhỏ bị tàu Pháp đánh, White bị thương. Raleigh chuyển sang Ireland.',C(8,'Chúng'),BE(8),13,28,28,INK,INK,None,True)
note(540,640,920,520,-1,'THÁNG 3/1590 · ĐI NHỜ TÀU TƯ NHÂN','',BS(9),BE(9),14,34)
ITEMS[-1][1]['rows']+=rows_w('White chỉ là hành khách, không mang theo người hay hàng.',C(9,'chỉ'),100,29,840,INK,False,30,40)+rows_w('15/8: thấy khói trên bờ. Họ hy vọng.',C(9,'Ngày'),210,30,840,INK,False,30,40)+rows_w('17/8: xuồng lật ở cửa luồng, bảy người chết.',C(9,'Hai'),320,30,840,(150,30,30,255),False,30,40)
wide(540,640,920,540,1,'18/8/1590 · SINH NHẬT 3 TUỔI CỦA VIRGINIA DARE',F_SHEP,.5,BS(10),BE(10),15,'Sheppard và Linton · 1876'+PD,sil=420)
tag('CRO · TRÊN MỘT THÂN CÂY',540,1190,C(10,'Trên'),BE(10),GOLDT,DK,28,0)
tag('CROATOAN · TRÊN CỘT RÀO',540,1270,C(10,'Croatoan'),BE(10),(236,190,90,255),DK,30,0)
# ---- D5 đọc bức thư (beat 11-13)
person(300,640,-3,'CROATOAN','đảo Hatteras ngày nay','cộng đồng bản địa, quê Manteo',C(11,'Croatoan'),BE(11),None,seed=16,sil=210)
person(780,640,3,'MANTEO','đi cùng đoàn Anh','người Croatoan',C(11,'Manteo'),BE(11),None,seed=17,sil=210)
stamp(540,1190,C(11,'Không')-.1,min(BE(11),C(11,'Không')+8),'KHÔNG CÓ CHỮ THẬP',52)
note(540,640,920,300,0,'ĐỌC HIỆN TRƯỜNG NHƯ ĐỌC MỘT BỨC THƯ','',BS(12),BE(12),18,36)
ITEMS[-1][1]['rows']+=rows_w('Mỗi dấu vết là một dòng. Dòng nào khớp mật mã, dòng nào không, dòng nào do người khác chen vào?',C(12,'Mỗi'),100,28,840,INK,False,30,40)
note(540,520,920,300,-1,'DÒNG 1 · TÊN NƠI ĐẾN, KHÔNG CHỮ THẬP','Rời đi, không báo nguy.',BS(13),BE(13),19,30,30)
note(540,900,920,430,1,'DÒNG 2 · KHU LÀNG','',C(13,'Dòng',1),BE(13),20,30)
ITEMS[-1][1]['rows']+=rowsn(['Nhà bị tháo, không bị đốt hay phá.','Rào cọc dựng như pháo đài.','Sắt, chì, đồ nặng bỏ lại.','Không xuồng, không pháo nhỏ. Không có mộ.'],[C(13,'Nhà'),C(13,'quanh'),C(13,'Sắt'),C(13,'Xuồng')],80,66,28)
ITEMS.append(('check',(1030,520),C(13,'Họ'),BE(13),0));EV.append((C(13,'Họ'),'tick'))
ITEMS.append(('check',(1030,900),C(13,'Không',1),BE(13),0));EV.append((C(13,'Không',1),'tick'))
# ---- D6 dòng làm bức thư rối (beat 14-16)
note(540,620,920,360,-1,'PHÂN TÍCH CỦA KÊNH','',BS(14),BE(14),21,38)
ITEMS[-1][1]['rows']+=rows_w('Không phải dấu của một cuộc tấn công bất ngờ. Đây là dấu của một cuộc dọn đi.',C(14,'Theo',0)+1.2,100,32,840,(120,40,40,255),False,30,40)
note(540,1000,920,420,1,'DÒNG 3 · CHỖ LÀM BỨC THƯ RỐI','',BS(15),BE(15),22,34)
ITEMS[-1][1]['rows']+=rowsn(['Rương chôn bị đào lên và phá.','3 trong 5 rương là của White.','Sách rách, tranh mục, áo giáp gỉ.'],[C(15,'Họ'),C(15,'trong'),C(15,'Sách')],90,70,30)
tag('AI ĐÃ ĐÀO SAU KHI HỌ ĐI?',540,1290,C(15,'Nghĩa'),BE(15),(220,80,70,255),DK,28,0)
note(540,500,920,360,-1,'WHITE KHÔNG TỚI ĐƯỢC CROATOAN','',BS(16),BE(16),23,34)
ITEMS[-1][1]['rows']+=rowsn(['Bão nổi, đứt dây neo, mất neo.','Thiếu nước ngọt, đổi hướng.','Cuối tháng 10: về nước Anh.'],[C(16,'Nhưng'),C(16,'Thiếu'),C(16,'cuối')],90,70,30)
stamp(540,1000,C(16,'Bão')-.2,min(BE(16),C(16,'Bão')+8),'KHÔNG KIỂM CHỨNG',52)
# ---- D7 hỏi cung, hạn, loại trừ (beat 17-19)
person(300,600,-3,'JOHN WHITE','nhân chứng duy nhất','viết lại vài năm sau · in năm 1600',BS(17),BE(17),None,seed=24,sil=210)
note(780,600,440,440,2,'ÔNG THẤY','Nhà tháo dỡ. Hai chữ khắc. Không chữ thập.',C(17,'Theo'),BE(17),25,32,27)
note(540,1150,920,260,0,'ÔNG KẾT LUẬN','Họ ở Croatoan. Chưa từng kiểm chứng. Đó là niềm tin, không phải điều ông thấy.',C(17,'điều'),BE(17),26,32,26)
note(540,560,920,420,-1,'HẠN 1587–1589','',BS(18),BE(18),27,40)
ITEMS[-1][1]['rows']+=rowsn(['Nặng nhất trong 800 năm, đọc từ vòng gỗ cây bách.','Người bản địa cũng thiếu thức ăn để trao đổi.'],[C(18,'Các'),C(18,'Người')],110,100,30)
tag('ĐỦ LÝ DO ĐỂ RỜI ĐẢO',540,1190,C(18,'Theo'),BE(18),GOLDT,DK,30,0)
note(540,470,920,330,-1,'4 CÂU HỎI LOẠI TRỪ','',BS(19),BE(19),28,34)
ITEMS[-1][1]['rows']+=rowsn(['1  Rời đi có chủ ý? 2  Khớp mật mã?','3  Có mộ hay thi thể? 4  Có nơi đến được?'],[C(19,'Kênh'),C(19,'Có',2)],90,70,27)
for k,(lab,key) in enumerate([('BÃO','Bão'),('BỆNH, ĐÓI','bệnh'),('TÂY BAN NHA','Tây')]):
    card(mk(220+k*320,1000,290,200,[-2,1,-2][k],[row(lab,C(19,key),66,32,INK,True,fo(OSW,32,700),16)],seed=29+k),C(19,key)-.1,nxt(7),-60)
    stamp(220+k*320,1000,C(19,key)+.5,min(nxt(7),C(19,key)+9),'LOẠI',54)
# ---- D8 ba nơi họ có thể đến (beat 20-22)
note(540,560,920,380,-1,'1 · VỊNH CHESAPEAKE','',BS(20),BE(20),32,38)
ITEMS[-1][1]['rows']+=rowsn(['Điểm đến ban đầu của White. Xa, qua biển hở.','Trong đoàn không có thủy thủ. Không có dấu vết khảo cổ.'],[C(20,'Thứ'),C(20,'Nhưng')],100,100,28)
stamp(540,1000,C(20,'Thuyết')-.1,min(BE(20),C(20,'Thuyết')+8),'YẾU',90)
note(540,640,920,300,1,'2 · ĐẤT LIỀN · SITE X','',BS(21),BE(21),33,36)
ITEMS[-1][1]['rows']+=rowsn(['Gốm Anh, một cái móc, một đầu dây giày.','Phê bình: người bản địa cũng thu nhặt đồ châu Âu.'],[C(21,'Gần'),C(21,'Nhưng')],90,80,27)
wide(540,1080,920,420,-1,'MẢNH VÁ TRÊN BẢN ĐỒ WHITE · 1585',F_PATCH,.5,C(21,'Năm'),BE(21),34,'British Museum'+PD,sil=300)
note(540,640,920,520,0,'3 · CROATOAN · CAPE CREEK','',BS(22),BE(22),35,38)
ITEMS[-1][1]['rows']+=rowsn(['Mark Horton: đồ sắt, súng thế kỷ 16, hạt cườm Venice.','Chuôi kiếm, nhẫn vàng, đá phiến có chữ M.','Lẫn đồ thế kỷ 17. Chưa buộc được vào đoàn 1587.'],[C(22,'Ở'),C(22,'một',1),C(22,'Nhưng')],100,110,28)
tag('CHUYÊN GIA KHÁC: CHƯA ĐƯỢC THUYẾT PHỤC',540,1250,C(22,'Một',1),BE(22),(220,80,70,255),DK,26,0)
# ---- D9 lời kể về sau (beat 23)
note(540,500,920,260,-1,'JAMESTOWN · 1607','Nhiều người Powhatan nói thủ lĩnh đã ra lệnh giết. Sử gia chưa chắc đó là sự thật hay lời dọa.',BS(23)+.3,BE(23),36,34,26,bt=C(23,'Nhiều'))
note(540,790,920,260,1,'STRACHEY · BẢY NGƯỜI THOÁT','Bốn đàn ông, hai cậu bé và một thiếu nữ.',C(23,'William'),BE(23),37,34,28)
note(540,1080,920,300,-1,'LAWSON · 1709','Người Hatteras kể tổ tiên có người da trắng biết đọc sách. Có người mắt xám.',C(23,'John'),BE(23),38,34,28)
# ---- D10 kết luận (beat 24, 25)
note(540,560,920,500,-1,'CHẮC CHẮN','',BS(24),BE(24),39,40)
ITEMS[-1][1]['rows']+=rowsn(['White để lại đoàn 27/8/1587, trở lại 18/8/1590.','Chỉ có tên nơi đến, không chữ thập. Nhà tháo có tổ chức. Không mộ.','Không ai kiểm chứng được tại Croatoan.'],[C(24,'Điều'),C(24,'Chỉ'),C(24,'không')],100,110,28)
note(540,1130,920,520,1,'NHIỀU KHẢ NĂNG NHẤT · phân tích của kênh','',BS(25),BE(25),40,30)
ITEMS[-1][1]['rows']+=rowsn(['Họ rời đảo có kế hoạch, chia nhóm, sống cùng cộng đồng bản địa quen biết, vì thiếu lương thực.','Khớp cùng lúc: mật mã, nhà bị tháo, không mộ, đồ ở Hatteras.'],[C(25,'Điều'),C(25,'Thuyết')],90,160,27)
ITEMS.append(('glow',(540,1130,940,540),C(25,'Thuyết')+.5,nxt(10),0))
# ---- D11 chưa biết, đổi ý, phép thử, kết (beat 26, 27)
note(540,560,920,300,-1,'CHƯA THỂ BIẾT','Họ đi đâu cụ thể, đi cùng nhau hay tách nhóm, ai sống sót và bao lâu. Số phận Virginia Dare.',BS(26),BE(26),41,38,27)
note(540,930,920,330,1,'KÊNH SẼ ĐỔI Ý NẾU','Tìm thấy khu mộ hay nền nhà kiểu Anh, niên đại trước năm 1600, ở nơi không phải Roanoke.',C(26,'Kênh'),BE(26),42,36,27)
note(540,1280,920,270,-1,'PHÉP THỬ CHƯA LÀM','Xác định niên đại chính xác cho đồ vật ở Cape Creek và Site X.',C(26,'Một'),BE(26),43,32,27)
txt_('CROATOAN · MỘT TỪ KHẮC TRÊN CỌC GỖ',BS(27)+.3,1100,30,(190,176,148,255),C(27,'Bức')+.1,24,fo(BVN,30))
txt_('BỨC THƯ CHỈ CÓ MỘT DÒNG. AI ĐÃ MANG HỌ ĐI?',C(27,'Bức')+.2,1100,34,GOLD,None,24,fo(BVN,34))
txt_('HỒ SƠ BÍ ẨN THẾ GIỚI · TẬP 3',C(27,'Cảm')+.2,1220,30,(190,176,148,255),None,28,fo(BVN,30))
EV.append((C(27,'Bức'),'thud'))
for d_,txt_h in ((2,'AI VÀ VÌ SAO Ở ĐÂY'),(3,'BỊ BỎ LẠI TRÊN ROANOKE'),(4,'BA NĂM KHÔNG QUAY LẠI'),(5,'ĐỌC BỨC THƯ'),(6,'DÒNG LÀM BỨC THƯ RỐI'),(7,'HỎI CUNG NHÂN CHỨNG'),(8,'BA NƠI HỌ CÓ THỂ ĐẾN'),(9,'LỜI KỂ VỀ SAU'),(10,'KẾT LUẬN HỒ SƠ SỐ 03'),(11,'ĐIỀU CHƯA BIẾT')):
    tag(txt_h,540,285 if d_ not in (6,7) else 215,dstart(d_)+.2,nxt(d_),GOLDT,DK,28,0)

# ============ CẢNH MINH HỌA (khung giữa) + dải chữ riêng bên dưới ============
import canh_minh_hoa as CM
WIN=(540,675,810,690)   # cx,cy,w,h  (y 330..1020)
def banner(text,t0,t1,col=GOLDT,size=26): tag(text,540,1200,t0,t1,col,DK,size,0)
def rc(n,k,o=0,fb=None):
    try: return C(n,k,o)
    except Exception: return fb
VW_=[]  # (a,b,tên,cu,slots)
def win(a,b,name,cu=None,slots=(1110,1192,1274,1356)): VW_.append((a,b,name,cu or {},slots))
def _r(a,x): return x-a
# 1: bờ đảo
win(BS(1)-.1,BE(1),'coast',slots=(1290,1360,1360,1360))
# 3: trại 1585
win(BS(3)-.1,BE(3),'camp',dict(war=_r(BS(3)-.1,C(3,'Đến'))))
banner('1585–1586 · TOÀN ĐÀN ÔNG LẬP TRẠI',BS(3)+.2,BE(3))
banner('THIẾU LƯƠNG · QUAN HỆ BẢN ĐỊA XẤU ĐI',C(3,'Họ'),BE(3),(220,80,70,255))
# 4: White đến
win(BS(4)-.1,BE(4),'land')
banner('MÙA HÈ 1587 · WHITE ĐẾN ROANOKE',BS(4)+.2,BE(4))
# 6: rời đảo
win(BS(6)-.1,BE(6),'part')
banner('27/8/1587 · WHITE RỜI ĐẢO',BS(6)+.2,BE(6))
banner('Ở LẠI: CON GÁI, CON RỂ, CHÁU NGOẠI',C(6,'để'),BE(6),(220,80,70,255))
# 7: mật mã
win(BS(7)-.1,BE(7),'carve',dict(place=_r(BS(7)-.1,C(7,'khắc')),danger=_r(BS(7)-.1,C(7,'Nếu',1))))
banner('RỜI ĐI: KHẮC TÊN NƠI ĐẾN',C(7,'Nếu'),BE(7))
banner('GẶP NGUY: KHẮC THÊM CHỮ THẬP',C(7,'Nếu',1),BE(7),(220,80,70,255))
banner('NPS: NẾU RỜI ĐẢO, VÀO ĐẤT LIỀN ~50 DẶM',C(7,'Theo'),BE(7),(200,190,160,255),24)
# 8: Armada
win(BS(8)-.1,BE(8),'armada',dict(flash=[1.5,4.0,6.5,9.0,12.0]))
banner('NĂM 1588 · HẠM ĐỘI ARMADA',BS(8)+.2,BE(8))
banner('HAI TÀU NHỎ BỊ PHÁP ĐÁNH, WHITE BỊ THƯƠNG',C(8,'Chúng'),BE(8),(220,80,70,255),24)
# 9-10: trở lại 1590
win(BS(9)-.1,BE(10),'ret',dict(smoke=_r(BS(9)-.1,C(9,'khói')),night=_r(BS(9)-.1,BS(10))+.2,dawn=_r(BS(9)-.1,C(10,'Sáng'))))
banner('THÁNG 3/1590 · ĐI NHỜ TÀU TƯ NHÂN',BS(9)+.2,BE(9))
banner('15/8 · THẤY KHÓI TRÊN BỜ',C(9,'Ngày'),BE(9))
banner('17/8 · XUỒNG LẬT Ở CỬA LUỒNG, 7 NGƯỜI CHẾT',C(9,'Hai'),BE(9),(220,80,70,255),24)
banner('18/8 · SINH NHẬT 3 TUỔI CỦA VIRGINIA DARE',BS(10)+.2,BE(10))
# 11: cột có CROATOAN
win(BS(11)-.1,BE(11),'post',dict(nocross=_r(BS(11)-.1,C(11,'Không'))))
banner('CROATOAN = ĐẢO HATTERAS NGÀY NAY',BS(11)+.2,BE(11))
banner('KHÔNG CÓ CHỮ THẬP',C(11,'Không'),BE(11),(220,80,70,255),32)
banner('MANTEO THUỘC CỘNG ĐỒNG NÀY',C(11,'Manteo'),BE(11))
# 15: rương bị đào
win(BS(15)-.1,BE(15),'ruins',dict(chest=_r(BS(15)-.1,C(15,'Họ')),rain=_r(BS(15)-.1,C(15,'Sách'))))
banner('RƯƠNG CHÔN BỊ ĐÀO LÊN VÀ PHÁ',BS(15)+.2,BE(15))
banner('3 TRONG 5 RƯƠNG LÀ CỦA WHITE',C(15,'trong'),BE(15))
banner('SÁCH RÁCH · TRANH MỤC · ÁO GIÁP GỈ',C(15,'Sách'),BE(15),(200,190,160,255))
# 16: bão
win(BS(16)-.1,BE(16),'storm',dict(snap=_r(BS(16)-.1,C(16,'dây')),flash=[1.0,3.5,6.0,8.0,11.0]))
banner('BÃO NỔI · ĐỨT DÂY NEO',C(16,'Nhưng'),BE(16),(220,80,70,255))
banner('THIẾU NƯỚC NGỌT · ĐỔI HƯỚNG',C(16,'Thiếu'),BE(16))
banner('CUỐI THÁNG 10 · VỀ NƯỚC ANH',C(16,'cuối'),BE(16))
banner('KHÔNG KIỂM CHỨNG ĐƯỢC',C(16,'Bão'),BE(16),(200,190,160,255),24)
# 27: kết
win(BS(27)-.1,TEND,'end',slots=(1100,1100,1100,1100))
def adapt():
    global ITEMS
    out=[];used={}
    for it in ITEMS:
        k,d,t0,t1=it[0],it[1],it[2],it[3]
        w=[x for x in VW_ if x[0]<=t0<x[1]]
        if not w and k in('card','stamp') and t1:
            for x in VW_:
                if t0<x[0]<t1: it=(k,d,t0,x[0]-.05,it[4]);break
        if not w or k in('vid',): out.append(it);continue
        a,b,nm,cu,slots=w[0]
        if k=='card':
            if d['h']>=120 or 'img' in d or 'sil' in d: continue
            if 'dark' not in d: continue
            tt1=min(t1,b)
            cand=[sl for sl in slots if all(not(u0<tt1 and t0<u1) for (u0,u1) in used.get((a,sl),[]))]
            if not cand: continue
            d['cy']=cand[0];used.setdefault((a,cand[0]),[]).append((t0,tt1));d['tilt']=0
            out.append((k,d,t0,tt1,dy0:=it[4]))
        elif k=='stamp':
            continue
        elif k in('line','glow','check','qmark','tline','tnode'): continue
        else: out.append(it)
    ITEMS=[('vid',(nm,cu,a),a,b,0) for a,b,nm,cu,slots in VW_]+out
adapt()
def draw_vid(S,d,t,t0,t1):
    if t<t0 or t>t1: return
    nm,cu,a=d;u=min(1,(t-t0)/.5)*min(1,(t1-t)/.5) if t1<TEND else min(1,(t-t0)/.5)
    cx,cy,w,h=WIN;x0,y0=cx-w//2,cy-h//2
    im=CM.render(nm,t-a,cu);im=cv2.resize(im,(w,h),interpolation=cv2.INTER_CUBIC)
    pad=14;y1=y0+h;x1=x0+w
    sub=S[y0-pad:y1+pad,x0-pad:x1+pad];fr=np.array([226,214,188],np.float32);sub[:]=sub*(1-u)+fr*u
    sub2=S[y0:y1,x0:x1];sub2[:]=sub2*(1-u)+im*u
    tx(S,'MINH HỌA · DỰNG BẰNG MÃ, KHÔNG PHẢI TƯ LIỆU',fo(BVN,20),y1+22,(200,190,160,255),u*.9)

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
    SEG=[(0,dstart(3)-.3,'db',IMG+F_DEBRY,.5,.8),(dstart(3)-.3,dstart(4)-.3,'se',IMG+F_SECO,.4,.55),(dstart(4)-.3,dstart(5)-.3,'ar',IMG+F_ARM,.5,.6),
         (dstart(5)-.3,dstart(8)-.3,'se',IMG+F_SECO,.4,.5),(dstart(8)-.3,dstart(10)-.3,'db',IMG+F_DEBRY,.5,.5),(dstart(10)-.3,dstart(11)-.3,'el',IMG+F_ELI,.4,.45),(dstart(11)-.3,TEND+1,'hn',IMG+F_SHEP,.5,1.0)]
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
    if k=='vid': draw_vid(S,d,t,t0,t1)
    elif k=='card': put(S,d,t,t0,t1,dy0)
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
    t0=cue(319001,'Hơn')-.3;return .32+.68*ease((t-t0)/1.0)
def tagdark(spec):
    pass

# ---- camera
PUNCH=[it[2] for it in ITEMS if it[0]=='stamp']+[cue(319010,'Croatoan'),cue(319025,'Thuyết')]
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
    H.DUR=TEND;H.EV=EV;H.TICKS=[];q=cue(319010,'Croatoan');H.DUCK=(q+.35-.9,q+.35)
    for a_,b_ in [(bs(319012),bs(319013)),(bs(319019),bs(319020))]:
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
