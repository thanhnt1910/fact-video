# Bộ dựng tập 6 (ai đốt Rome năm 64): bảng điều tra theo mốc thời gian lời đọc (bi6_timeline.json)
# Chạy: python dai_ht.py tong | render out.mp4 f0 f1 | sfx out.wav
import sys,os,re,json,math,subprocess,unicodedata
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
import ht_demo as H
from ht_demo import W,H as HH,FPS,ease,fo,INK,RED,GOLD,BVN,OSW
R=H.R
MA=os.environ.get('BI','bi6')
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
def dend(d): return DOAN[d][-1]['t1']+.35 if d in DOAN and d<9 else TEND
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
# ============================================ CẢNH TẬP 6: AI ĐỐT ROME NĂM 64 ============================
IMG=R+'assets/tu_lieu/bi6/ung_vien/'
def C(i,k,o=0): return cue(340000+i,k,o)
def BS(i): return bs(340000+i)
def BE(i): return bs(340000+i+1)-.12 if (340000+i+1) in B else TEND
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
F_RB=IM('Hubert_Robert_-_The_Fire_of_Rome');F_RB0=IM('Robert__Hubert_-_Incendie___Rome_-.jpg');F_RB3=IM('Fire_in_Rome.jpg')
F_NERO=IM('Portrait_Bust_of_the_Emperor_Nero');F_COIN=IM('Nero_54-68_A.D._Sestertius');F_CIRC=IM('Palatijn_en_het_Circus_Maximus')
F_MAP=IM('Rudolfo_Lancani_-_Forma_Urbis_Romae_XV');F_FORO=IM('Lanciani_1893_1901');F_FORUM=IM('View_of_the_Roman_Forum');F_DIO=IM('Vatican__Apostolic_Library_MS_Vatican_Greek_1288')
F_CAES=IM('Bust_of_Julius_Caesar.jpg')
PD=' · tư liệu công cộng'
def rowsn(items,t0s,y0,dy,size=29,w=840,col=INK,x=40,cps=30):
    r=[]
    for k,(txt,t) in enumerate(zip(items,t0s)): r+=rows_w(txt,t,y0+k*dy,size,w,col,False,cps,x)
    return r
# ---- D1 mở đầu (beat 1, 2)
tdark=C(1,'lửa')
txt_('HỒ SƠ SỐ 06',BS(1)+.3,930,92,(236,230,214,255),tdark+.1,12,fo(OSW,92,700))
txt_('AI ĐỐT ROME NĂM 64?',C(1,'Đêm'),1090,36,(214,200,168,255),tdark+.1,24)
wide(540,590,920,470,-1,'ROME BỐC CHÁY · TRANH VẼ NĂM 1785',F_RB,.5,C(1,'lửa'),BE(1),1,'Tranh Hubert Robert'+PD,sil=350)
tag('ĐÊM 18 RẠNG 19 THÁNG 7 · NĂM 64',540,1230,C(1,'giữa'),C(1,'lửa'),GOLDT,DK,28,0)
tag('LỬA KHỞI Ở DÃY CỬA HÀNG SÁT CIRCUS MAXIMUS',540,1230,max(C(1,'lửa'),C(1,'giữa')+4.1),C(1,'Các'),RDT,(232,222,200,255),26,-2)
tag('HÀNG DỄ CHÁY · GIÓ NỔI LÊN',540,1310,C(1,'Các'),BE(1),REDL,(232,222,200,255),28,2)
wide(540,600,920,480,1,'KHU CIRCUS MAXIMUS · BẢN ĐỒ LANCIANI',F_MAP,.4,BS(2),C(2,'Theo')-.1,2,'Rodolfo Lanciani, 1893'+PD,sil=360)
tag('ROME KHI ẤY LÀ THÀNH PHỐ NHÀ GỖ, PHỐ HẸP',540,1190,C(2,'Rome'),C(2,'Theo')-.1,GOLDT,DK,26,0)
note(540,600,920,520,-1,'THEO TACITUS · 14 QUẬN','',C(2,'Theo'),BE(2),3,36)
ITEMS[-1][1]['rows']+=rowsn(['4 quận còn nguyên.','3 quận bị san phẳng.','7 quận chỉ còn những mảnh nhà cháy dở.'],[C(2,'bốn',1),C(2,'ba'),C(2,'bảy')],95,95,29)
tag('KHẢO CỔ XÁC NHẬN PHẦN LỚN MÔ TẢ NÀY',540,1190,C(2,'Khảo'),C(2,'Hiện'),GOLDT,DK,26,0)
tag('CHƯA RÕ: AI CHÂM LỬA, HAY CÓ AI CHÂM KHÔNG',540,1270,C(2,'Hiện'),BE(2),REDL,DK,26,0)
# ---- D2 ba câu hỏi, nhân chứng cùng thời (beat 3, 4, 5)
note(540,600,920,500,-1,'BA CÂU HỎI','',BS(3),C(3,'mở')-.1,4,40)
ITEMS[-1][1]['rows']+=rowsn(['1  Nero có ra lệnh đốt Rome không?','2  Ai nói vậy, viết lúc nào, vì sao?','3  Nếu không phải ông, vì sao lửa lớn đến thế?'],[C(3,'Ông'),C(3,'Những'),C(3,'Và')],100,105,28)
note(540,600,920,500,1,'MỘT PHIÊN TÒA','',C(3,'mở'),BE(3),5,40)
ITEMS[-1][1]['rows']+=rowsn(['CÁO TRẠNG','NHÂN CHỨNG','HIỆN TRƯỜNG'],[C(3,'có',1),C(3,'có',2),C(3,'có',3)],100,105,32)
note(540,605,920,520,-1,'NHÂN CHỨNG CÙNG THỜI','',BS(4),BE(4),6,36)
ITEMS[-1][1]['rows']+=rowsn(['Josephus: không nhắc.','Seneca: viết nhiều trong năm 64, kể cả cháy ở Lyon, động đất ở Campania, nhưng không một dòng về lửa Rome.','Pliny Già: một câu về "những đám cháy của Nero", khi nói đến một cây sen cổ.'],[C(4,'Josephus'),C(4,'Seneca'),C(4,'Pliny')],95,100,27)
stamp(540,1130,BE(4)-9.5,BE(4),'GẦN NHƯ KHÔNG AI',60)
note(540,600,920,480,1,'IM LẶNG KHÔNG CHỨNG MINH VÔ TỘI','',BS(5),BE(5),7,30)
ITEMS[-1][1]['rows']+=rowsn(['Romm: Seneca có thể im vì đề tài không an toàn.','Pliny: có thể chỉ muốn nói vùng đất thuộc về Nero.'],[C(5,'Sử'),C(5,'Pliny')],100,115,28)
note(540,1070,920,310,-1,'PHÂN TÍCH CỦA KÊNH','Những lời buộc tội chi tiết không nằm trong bất kỳ bản ghi cùng thời nào còn lại.',C(5,'Nhưng'),BE(5),8,34,28)
# ---- D3 Tacitus (beat 6, 7)
note(540,625,920,560,-1,'NHÂN CHỨNG 1 · TACITUS','',BS(6),BE(6),9,36)
ITEMS[-1][1]['rows']+=rowsn(['Viết hơn 50 năm sau. Lúc cháy còn là đứa trẻ.','Nero ở Antium, chỉ về khi lửa gần cung của mình.','Cứu trợ: mở Campus Martius, công trình của Agrippa, vườn riêng; chở lương từ Ostia; hạ giá lúa.'],[C(6,'Ông'),C(6,'Theo'),C(6,'Ông',1)],95,100,27)
note(540,1090,920,300,1,'TACITUS NÓI: CÓ HAI Ý','Tai nạn, hoặc do mưu của hoàng đế. Ông không khẳng định ý nào.',C(6,'Quan'),BE(6),10,36,28)
note(540,600,920,520,-1,'ĐIỀU KHIẾN NGƯỜI TA NGHI','',BS(7),BE(7),11,34)
ITEMS[-1][1]['rows']+=rowsn(['Có người cản dập lửa, ném đuốc, hét rằng được ai đó cho phép.','Lời đồn: Nero hát về thành Troy trên một sân khấu riêng.'],[C(7,'Có'),C(7,'Rồi')],95,115,28)
tag('TACITUS GHI ĐÓ LÀ LỜI ĐỒN',540,925,C(7,'Ông'),BE(7),REDL,DK,28,0)
note(540,1130,920,300,1,'POLLINI NHẬN XÉT','Tacitus dẫn người đọc về phía Nero có tội bằng ám chỉ và cách chọn chi tiết, dù không nói thẳng.',C(7,'Học'),BE(7),12,34,27)
# ---- D4 Suetonius, Dio (beat 8, 9)
note(540,645,920,660,1,'NHÂN CHỨNG 2 · SUETONIUS','',BS(8),BE(8),13,36)
ITEMS[-1][1]['rows']+=rowsn(['Sinh khoảng 4 năm sau vụ cháy.','Nero muốn xây lại một thành phố xấu xí.','Người hầu bị bắt gặp với đuốc trong tay.','Kho thóc gần Domus Aurea bị phá bằng máy bắn đá rồi đốt.','Cháy sáu ngày bảy đêm. Nero xem từ tháp nhà Maecenas, hát về Troy.'],[C(8,'sinh'),C(8,'Nero'),C(8,'Người'),C(8,'Mấy'),C(8,'Lửa')],95,100,27)
wide(540,590,920,500,-1,'NHÂN CHỨNG 3 · DIO · HƠN 150 NĂM SAU',F_DIO,.3,BS(9),C(9,'Nero')+.2,14,'Trang bản chép tay Dio, Vatican'+PD,sil=380)
note(540,625,920,560,1,'DIO KỂ','',C(9,'Nero')+.3,BE(9),15,40)
ITEMS[-1][1]['rows']+=rowsn(['Nero muốn hủy cả thành phố, sai người giả say đi nhóm lửa ở nhiều nơi.','Nero đứng trên mái cung, mặc áo nghệ sĩ đàn, hát về Troy.','Lính và đội canh đêm thừa dịp cướp bóc.'],[C(9,'Nero')+.3,C(9,'Nero',1),C(9,'Còn')],95,110,27)
# ---- D5 đặt ba bản cạnh nhau (beat 10)
note(540,500,920,250,-1,'NERO ĐỨNG Ở ĐÂU?','',BS(10),C(10,'Hai',1)-.1,16,44)
for k,(lab,bod,key) in enumerate([('TACITUS','Ở Antium, rồi trở về.','Tacitus'),('SUETONIUS','Trên một tòa tháp.','Suetonius'),('DIO','Trên mái cung.','Dio')]):
    note(200+k*340,850,310,300,[-2,1,-2][k],lab,bod,C(10,key),C(10,'Hai',1)-.1,17+k,28,26)
note(540,590,920,440,1,'HAI · CÀNG XA VỤ CHÁY, CÀNG CHẮC CHẮN','',C(10,'Hai',1),BE(10),20,28)
ITEMS[-1][1]['rows']+=rowsn(['Tacitus: có hai thuyết.','Dio: không còn thuyết nào khác.'],[C(10,'Tacitus',1),C(10,'Đến')],95,115,29)
note(540,1030,920,300,-1,'PHÂN TÍCH CỦA KÊNH','Dấu hiệu của một câu chuyện lớn dần theo thời gian, hơn là một ký ức được giữ nguyên.',C(10,'Theo'),BE(10),21,34,27)
tag('ĐÀN VĨ CẦM: KHÔNG CÓ TRONG NGUỒN CỔ NÀO',540,1260,C(10,'Còn',1),BE(10),REDL,DK,26,0)
# ---- D6 bốn tiêu chí (beat 11-14)
person(300,640,-3,'NERO','bị cáo của phiên tòa','tượng thế kỷ 16'+PD,BS(11),max(C(11,'Thứ')+.2,BS(11)+4.0),F_NERO,.28,22,sil=260)
note(780,640,440,500,2,'BỐN TIÊU CHÍ','',BS(11)+.4,max(C(11,'Thứ')+.2,BS(11)+4.0),23,34)
ITEMS[-1][1]['rows']+=rowsn(['1  Động cơ','2  Cơ hội','3  Bằng chứng','4  Thời điểm'],[C(11,'Thứ'),C(11,'Thứ')+.3,C(11,'Thứ')+.6,C(11,'Thứ')+.9],95,85,28,370,INK,30)
note(540,625,920,580,-1,'TIÊU CHÍ 1 · ĐỘNG CƠ','',max(C(11,'Thứ')+.3,BS(11)+4.1),BE(11),24,36)
ITEMS[-1][1]['rows']+=rowsn(['Muốn xây lại thành, hoặc lập thành mới mang tên mình (Tacitus).','Sau cháy, ông xây Domus Aurea trên vùng đất cháy.','Chỉ cho thấy ông xây sau cháy, chưa cho thấy ông đốt để xây.','Pollini: không có bằng chứng cứng. Lãnh đạo khác cũng xây lại sau cháy.'],[C(11,'Nero'),C(11,'sau'),C(11,'Nhưng'),C(11,'Pollini')],95,100,26)
tag('DOMUS TRANSITORIA CỦA CHÍNH NERO BỊ THIÊU',540,1230,C(11,'Cung'),BE(11),REDL,DK,26,0)
note(540,625,920,620,1,'TIÊU CHÍ 2 · CƠ HỘI','',BS(12),BE(12),25,36)
ITEMS[-1][1]['rows']+=rowsn(['Nero ở Antium, nhưng hoàng đế có thể sai người.','Lửa khởi gần Palatine, nơi ông có nhiều tài sản và công trình.','Đêm gần trăng tròn, thời điểm tệ nhất để giấu một vụ phóng hỏa (Barrett).','Không đốt khu ổ chuột Subura, nơi hợp lý nhất để giải tỏa đất (Pollini).'],[C(12,'Nero'),C(12,'Ngược'),C(12,'Đêm'),C(12,'Và')],95,105,26)
note(540,625,920,580,-1,'TIÊU CHÍ 3 · BẰNG CHỨNG TRỰC TIẾP','',BS(13),BE(13),26,32)
ITEMS[-1][1]['rows']+=rowsn(['Người ném đuốc, kho thóc bị phá: nhiều sử gia đọc là vigiles và binh lính phá nhà tạo vành đai chống cháy.','Romm: vành đai có thể đã chặn lửa vào ngày thứ chín.','Dio: chính lính cướp bóc. Một lời giải thích không cần Nero.'],[C(13,'Đó'),C(13,'Romm'),C(13,'Và')],100,110,26)
stamp(540,1130,BE(13)-9.5,BE(13),'KHÔNG TRỰC TIẾP',56)
note(540,590,920,500,1,'TIÊU CHÍ 4 · THỜI ĐIỂM CỦA LỜI BUỘC TỘI','',BS(14),C(14,'Dù')-.1,27,30)
ITEMS[-1][1]['rows']+=rowsn(['Năm 65, theo Tacitus: sĩ quan Subrius Flavus, trong âm mưu Piso, gọi Nero là kẻ phóng hỏa.','Champlin tin lời ấy. Barrett: đó là lời một người sắp bị xử tử.'],[C(14,'Năm'),C(14,'Champlin')],100,125,27)
note(540,600,920,330,-1,'ĐẾN NĂM 65 LỜI BUỘC TỘI ĐÃ LAN','Điều đó cho biết người ta tin, chưa cho biết sự thật.',C(14,'Dù'),BE(14),28,34,29)
note(540,1030,920,360,1,'TACITUS KỂ THÊM','Nero đổ tội cho một nhóm bị gọi là Chrestiani. Đoạn này đang bị tranh luận, nên kênh không dựa vào nó.',C(14,'Tacitus'),BE(14),29,36,27)
# ---- D7 phản biện (beat 15)
note(540,590,920,460,-1,'PHẢN BIỆN · CHAMPLIN, NĂM 2003','',BS(15),C(15,'Romm')-.1,30,34)
ITEMS[-1][1]['rows']+=rowsn(['Nero hủy các chuyến đi, đổi kế hoạch: dấu hiệu ông biết trước?','Lửa thứ hai bùng ở khu đất của Tigellinus, người thân cận. Tacitus: làm tiếng xấu nặng thêm.'],[C(15,'Champlin'),C(15,'Lửa')],95,115,27)
wide(540,610,920,500,1,'KHU FORO ROMANO · COLOSSEO · BẢN ĐỒ LANCIANI',F_FORO,.5,C(15,'Romm'),BE(15),31,'Domus Aurea mọc lên trên vùng đất cháy'+PD,sil=380)
tag('ROMM: KẾ HOẠCH THÀNH MỚI NGHE KHÔNG VÔ LÝ',540,1190,C(15,'Romm'),C(15,'Những')-.1,GOLDT,DK,26,0)
tag('NHỮNG PHẢN BIỆN NÀY CÓ THẬT, CHƯA AI BÁC DỨT ĐIỂM',540,1270,C(15,'Những'),BE(15),REDL,DK,26,0)
# ---- D8 kết luận (beat 16, 17, 18)
note(540,640,920,560,-1,'CHẮC CHẮN','',BS(16),BE(16),32,40)
ITEMS[-1][1]['rows']+=rowsn(['Lửa bùng đêm 18 rạng 19 tháng 7 năm 64, gần Circus Maximus, cháy khoảng chín ngày, phá phần lớn thành phố.','Cung Domus Transitoria của Nero bị cháy. Sau đó ông xây Domus Aurea.','Đến năm 65, lời buộc tội Nero đã lan rộng.'],[C(16,'Lửa'),C(16,'Cung'),C(16,'Và')],100,115,27)
note(540,650,920,660,1,'NHIỀU KHẢ NĂNG NHẤT · phân tích của kênh','',BS(17),BE(17),33,30)
ITEMS[-1][1]['rows']+=rowsn(['Cháy bắt đầu như hỏa hoạn thường của khu cửa hàng và nhà gỗ, rồi lớn nhờ gió. Nero không ra lệnh đốt.','Vì các nguồn buộc tội đến muộn và không có bằng chứng trực tiếp.','Vì cung của chính ông bị cháy. Vì những chi tiết nghe như phóng hỏa có lời giải thích bằng việc chữa cháy.','Phần lớn sử gia hiện đại cũng nghiêng về hướng này. Champlin cho thấy nó chưa chắc chắn.'],[C(17,'Điều'),C(17,'Kênh'),C(17,'Vì'),C(17,'Phần')],95,105,26)
ITEMS.append(('glow',(540,650,940,680),C(17,'Kênh')+.5,BE(17),0))
note(540,625,920,560,-1,'CHƯA THỂ BIẾT','',BS(18),BE(18),34,40)
ITEMS[-1][1]['rows']+=rowsn(['Lửa khởi từ cửa hàng nào, vì sao.','Có ai cố ý châm lửa hay không, dù là lính hay kẻ cướp.','Nero có thật sự hát về thành Troy hay không.','Vai trò thật của nhóm người bị đổ tội, nếu có.'],[C(18,'Lửa'),C(18,'Có'),C(18,'Nero'),C(18,'Và')],100,105,28)
# ---- D9 đổi ý, phép thử, kết (beat 19, 20, 21)
note(540,600,920,520,1,'KÊNH SẼ ĐỔI Ý NẾU','',BS(19),BE(19),35,38)
ITEMS[-1][1]['rows']+=rowsn(['Có văn bản thật, cùng thời, buộc tội trực tiếp việc Nero ra lệnh.','Khảo cổ cho thấy lửa bùng cùng lúc ở nhiều chỗ, thay vì lan dần từ một điểm.','Có ghi chép về việc ai được trả tiền để châm lửa.'],[C(19,'văn'),C(19,'hoặc'),C(19,'hoặc',1)],95,110,27)
note(540,600,920,500,-1,'PHÉP THỬ CHƯA LÀM','',BS(20),BE(20),36,38)
ITEMS[-1][1]['rows']+=rowsn(['Khảo sát có hệ thống lớp tro cháy của năm 64 khắp thành phố, để xem lửa lan dần từ một điểm hay bùng ở nhiều nơi.','Khảo cổ đã xác nhận quy mô vụ cháy, nhưng điểm khởi đầu chưa được chỉ ra.'],[C(20,'khảo'),C(20,'Khảo')],95,150,27)
wide(540,590,920,470,1,'HAI NGHÌN NĂM NERO BỊ GỌI LÀ KẺ PHÓNG HỎA',F_RB3,.45,BS(21),BE(21),37,'Tranh Hubert Robert, 1787'+PD,sil=350)
txt_('NIỀM TIN RẰNG ÔNG ĐÃ ĐỐT MỚI LÀ THỨ Ở LẠI.',BS(21)+.3,900,30,(190,176,148,255),C(21,'Cảm')-.1,24,fo(BVN,30))
txt_('HỒ SƠ BÍ ẨN THẾ GIỚI · TẬP 6',C(21,'Cảm')+.2,1010,30,(190,176,148,255),None,28,fo(BVN,30))
EV.append((C(21,'Nhưng'),'thud'))
for d_,txt_h in ((2,'BA CÂU HỎI · NHÂN CHỨNG IM LẶNG'),(3,'TACITUS'),(4,'SUETONIUS · DIO'),(5,'BA BẢN CẠNH NHAU'),(6,'BỐN TIÊU CHÍ'),(7,'LỜI PHẢN BIỆN'),(8,'KẾT LUẬN HỒ SƠ SỐ 06'),(9,'ĐIỀU CHƯA BIẾT')):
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
    SEG=[(0,dstart(2)-.3,'rb',IMG+F_RB0,.5,.6),(dstart(2)-.3,dstart(3)-.3,'circ',IMG+F_CIRC,.5,.5),(dstart(3)-.3,dstart(4)-.3,'forum',IMG+F_FORUM,.5,.5),
         (dstart(4)-.3,dstart(5)-.3,'dio',IMG+F_DIO,.3,.5),(dstart(5)-.3,dstart(6)-.3,'rb3',IMG+F_RB3,.5,.55),(dstart(6)-.3,dstart(7)-.3,'map',IMG+F_MAP,.5,.45),
         (dstart(7)-.3,dstart(8)-.3,'rb',IMG+F_RB0,.5,.6),(dstart(8)-.3,dstart(9)-.3,'circ',IMG+F_CIRC,.5,.5),(dstart(9)-.3,TEND+1,'rb1',IMG+F_RB,.5,.7)]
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
    t0=cue(340001,'lửa')-.3;return .32+.68*ease((t-t0)/1.0)
def tagdark(spec):
    pass

# ---- camera
PUNCH=[it[2] for it in ITEMS if it[0]=='stamp']+[cue(340001,'Các'),cue(340017,'Kênh')]
SCN=[(dstart(d),nxt(d)) for d in range(1,10)]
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
    H.DUR=TEND;H.EV=EV;H.TICKS=[];q=cue(340021,'Nhưng');H.DUCK=(q+.35-.9,q+.35)
    for a_,b_ in [(bs(340011),bs(340015))]:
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
