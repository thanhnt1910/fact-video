import json
def P(bg,o=None,hl=None,cam=None,post=None):
    d={"pt":1,"bg":bg}
    if o:d["o"]=o
    if hl:d["hl"]=hl
    if cam:d["cam"]=cam
    if post:d["post"]=post
    return d
TX=lambda t,x,y,sz,c="#ffd25a":["txt",t,x,y,sz,c]
AN=lambda k,x,y,s,f=1:["animal",k,x,y,s,f]
A2=lambda k,x,y,s,f=1:["animal2",k,x,y,s,f]
H=lambda k,x,y,s=1.0,lab=None:["head",k,x,y,s,lab] if lab else ["head",k,x,y,s]
W="#ffffff";DK="#7a1a10"
ALL=['chuot','trau','ho','meo','rong','ran','ngua','de','khi','ga','cho','lon']
def grid(x0,y0,dx,dy,s,ks=ALL,cols=4):
    return [H(k,x0+(i%cols)*dx,y0+(i//cols)*dy,s) for i,k in enumerate(ks)]
sp=[]
# 0 Mười hai con giáp có chuột, trâu, rồng
sp.append([P('red',grid(150,100,140,125,1.3),hl="MƯỜI HAI CON GIÁP"),
 P('paper',[H('chuot',130,200,1.9,"CHUỘT"),H('trau',360,200,1.9,"TRÂU"),H('rong',590,200,1.9,"RỒNG")])])
# 1 không có voi, không có cá
sp.append([P('day',[A2('voi',300,388,1.6),["cross",360,200,2.6]],hl="KHÔNG CÓ CON VOI"),
 P('lake',[A2('ca',360,360,2.0),["cross",360,220,2.6]],hl="KHÔNG CÓ CON CÁ")])
# 2 Vì sao là mười hai con này
sp.append([P('teal',[["wheel",360,215,170,-1,{}],["q",360,215,150]],hl="VÌ SAO LÀ MƯỜI HAI CON NÀY?"),
 P('paper',grid(90,90,130,120,1.1)+[H('voi',640,120,1.3),H('ca',640,300,1.3),["q",640,215,100]])])
# 3 mười hai con vật ứng với mười hai chi
sp.append([P('paper',[["wheel",360,215,175,-1,{"n":-1}]],hl="MƯỜI HAI CON VẬT = MƯỜI HAI CHI"),
 P('red',[H('chuot',130,130,1.3,"TÝ"),H('trau',290,130,1.3,"SỬU"),H('ho',450,130,1.3,"DẦN"),H('meo',610,130,1.3,"MÃO"),TX("TÝ, SỬU, DẦN, MÃO",360,320,56)]),
 P('teal',[TX("... CỨ THẾ ĐẾN HỢI",360,130,64,W),H('lon',360,255,1.7,"HỢI")]),
 P('paper',[["wheel",360,215,150,11,{"arc":1}]],hl="HẾT MỘT VÒNG")])
# 4 gọi năm, tháng, ngày, giờ
sp.append([P('paper',[TX("NĂM",190,150,70),TX("THÁNG",530,150,70),TX("NGÀY",190,290,70,W),TX("GIỜ",530,290,70,W)],hl="NĂM, THÁNG, NGÀY, GIỜ"),
 P('khach',[["lich",190,270,.9,"NĂM TÝ","LỊCH"],["clock",520,210,100,-1,None]])])
# 5 ba câu gộp lại
sp.append([P('red',[TX("BA CÂU",360,150,100),TX("GỘP LẠI",360,290,100,W)],hl="BA CÂU HỎI"),
 P('teal',[TX("1",160,215,150),TX("2",360,215,150,W),TX("3",560,215,150)])])
# 6 Vì sao có con vật
sp.append([P('paper',[TX("1",160,200,160,DK),H('chuot',520,200,2.0),TX("VÌ SAO CÓ CON VẬT?",360,340,48,DK)],hl="CÂU 1")])
# 7 vì sao chỉ mười hai
sp.append([P('teal',[TX("2",160,200,160),["wheel",520,215,120,-1,{}],TX("VÌ SAO CHỈ MƯỜI HAI?",360,360,44,W)],hl="CÂU 2")])
# 8 vì sao đúng những con này
sp.append([P('red',[TX("3",160,200,160),H('ho',470,160,1.6),H('khi',600,160,1.6),H('ca',470,280,1.6),H('lon',600,280,1.6),TX("VÌ SAO ĐÚNG NHỮNG CON NÀY?",360,360,30,W)],hl="CÂU 3")])
# 9 hai câu đầu trả lời được
sp.append([P('paper',[["tick",200,210,2.0],["tick",360,210,2.0],TX("CÂU 1, CÂU 2",360,330,60,DK)],hl="TRẢ LỜI ĐƯỢC")])
# 10 câu ba một phần
sp.append([P('teal',[TX("CÂU 3",360,150,100),["q",360,300,120]],hl="CHỈ TRẢ LỜI ĐƯỢC MỘT PHẦN"),
 P('paper',[TX("MỘT PHẦN",360,215,110,DK)])])
# 11 tên chi là ký hiệu khó nhớ
sp.append([P('paper',[TX("TÝ SỬU DẦN MÃO",360,100,52),TX("THÌN TỴ NGỌ MÙI",360,190,52),TX("THÂN DẬU TUẤT HỢI",360,280,52),["q",660,380,100]],hl="KÝ HIỆU KHÓ NHỚ"),
 P('red',[["sheet",360,215,1.7,"chi","CHI"]])])
# 12 gắn mỗi chi một con vật ai cũng nhớ
sp.append([P('teal',[H('chuot',140,200,1.5,"TÝ"),H('trau',360,200,1.5,"SỬU"),H('ho',580,200,1.5,"DẦN")],hl="GẮN CON VẬT VÀO CHI"),
 P('paper',[H('meo',360,130,2.0),["tick",360,290,1.4],TX("AI CŨNG NHỚ",360,355,40,DK)]),
 P('nhaviet',[["zwall",360,320,2.2]],hl="KỂ CẢ NGƯỜI KHÔNG BIẾT CHỮ")])
# 13 cách đếm có trước, con vật gắn sau
sp.append([P('red',[["timeline",360,215,560,[[.15,"CÁCH ĐẾM"],[.8,"CON VẬT"]]]],hl="CÁCH ĐẾM CÓ TRƯỚC"),
 P('teal',[TX("CÁCH ĐẾM",200,150,64,W),["arrow",260,190,430,250],TX("CON VẬT",520,310,64)],hl="CON VẬT GẮN VÀO SAU")])
# 14 cái móc để nhớ
sp.append([P('paper',[TX("CÁI MÓC",360,170,100),TX("ĐỂ NHỚ",360,300,100,DK)])])
# 15 mười hai con vì mười hai chi, tháng, canh giờ
sp.append([P('teal',[["wheel",360,215,170,-1,{}]],hl="MƯỜI HAI CHI"),
 P('day',[["lich",360,200,1.5,"12 THÁNG","NĂM"]],hl="MƯỜI HAI THÁNG"),
 P('red',[["clock",360,215,160,-1,None],TX("12 CANH GIỜ",360,40,44)],hl="MƯỜI HAI CANH GIỜ")])
# 16 thêm một con thì lệch vòng đếm
sp.append([P('paper',[["wheel",230,215,150,-1,{}],H('voi',580,215,1.8),["arrow",450,215,520,215]],hl="THÊM MỘT CON THÌ LỆCH")])
# 17 voi không có mặt, không phải vì voi kém
sp.append([P('sanvuon',[A2('voi',330,388,1.5),["sparkle",360,150,12]],hl="VOI KHÔNG KÉM"),
 P('red',[TX("KHÔNG PHẢI VÌ",360,150,64),TX("VOI KÉM",360,280,100,W)])])
# 18 mười hai chỗ đã đủ
sp.append([P('teal',[["wheel",360,215,170,-1,{}],["tick",360,215,2.4]],hl="MƯỜI HAI CHỖ ĐÃ ĐỦ")])
# 19 chưa có lời đáp
sp.append([P('paper',[["q",360,170,200],TX("VÌ SAO ĐÚNG NHỮNG CON NÀY?",360,350,34,DK)]),
 P('teal',grid(110,110,150,120,1.1,ALL,4)),
 P('red',[TX("CHƯA CÓ",360,150,100),TX("LỜI ĐÁP",360,290,100,W)],hl="CHƯA CÓ LỜI ĐÁP ĐƯỢC GHI LẠI")])
# 20 ba cách giải thích
sp.append([P('paper',[TX("3 CÁCH",360,150,110,DK),TX("GIẢI THÍCH",360,290,100)])])
# 21 một, gần đời sống
sp.append([P('sanvuon',[AN('trau',380,388,1.5),["lua",0,720,330,2]],hl="1. GẦN ĐỜI SỐNG")])
# 22 hai, vật tổ
sp.append([P('night',[H('ho',360,300,1.4),H('rong',360,190,1.4),H('ran',360,80,1.4),["sparkle",200,300,12],["sparkle",520,300,12]],hl="2. THỜ LÀM VẬT TỔ"),
 P('red',[TX("VẬT TỔ",360,215,110)])])
# 23 ba, giờ trong ngày, mẹo nhớ
sp.append([P('paper',[["clock",360,215,150,0,0],H('chuot',590,120,1.3)],hl="CHUỘT: NỬA ĐÊM"),
 P('day',[["clock",250,215,130,9,18],H('ga',560,215,1.8)],hl="GÀ: CHIỀU TÀ"),
 P('teal',[TX("MẸO NHỚ",360,150,100),TX("KHÔNG PHẢI LÝ DO",360,290,56,W)],hl="3. GIỜ TRONG NGÀY")])
# 24 chỉ cách một thử được bằng mắt
sp.append([P('red',[["tick",360,150,2.0],TX("CÁCH 1: THỬ ĐƯỢC",360,320,60)],hl="THỬ BẰNG MẮT"),
 P('paper',[TX("THỬ BẰNG MẮT",360,215,90,DK)])])
# 25 sáu con vật nuôi, chuột trong kho lúa
sp.append([P('sanvuon',[H('trau',110,240,1.1,"TRÂU"),H('ngua',220,240,1.1,"NGỰA"),H('de',330,240,1.1,"DÊ"),H('ga',440,240,1.1,"GÀ"),H('cho',550,240,1.1,"CHÓ"),H('lon',650,240,1.1,"LỢN")],hl="SÁU CON VẬT NUÔI"),
 P('nhaviet',[["bolua",300,388,1.6],AN('chuot',480,388,2.2,-1),["excl",400,120,1.0]],hl="CHUỘT SỐNG TRONG KHO LÚA")])
# 26 chỉ rồng không có thật
sp.append([P('heaven',[A2('rong',360,300,1.5)],hl="CHỈ RỒNG KHÔNG CÓ THẬT")])
# 27 phần lớn là con sống cạnh người
sp.append([P('teal',[TX("PHẦN LỚN",360,150,100),TX("SỐNG CẠNH NGƯỜI",360,290,64,W)])])
# 28 chuyện kể cuộc thi
sp.append([P('day',[AN('chuot',120,388,1.9),AN('trau',300,388,1.2),A2('ho',470,388,1.1),AN('tho',640,388,1.8)],hl="CUỘC THI CÁC LOÀI VẬT"),
 P('paper',[TX("CHUYỆN KỂ",360,230,100,DK)],hl="CHUYỆN KỂ")])
# 29 cửa trời
sp.append([P('heaven',[["gate",360,390,1.4]],hl="CỬA TRỜI"),
 P('day',[AN('chuot',100,388,1.9),AN('meo',300,388,1.9),AN('trau',540,388,1.2),["arrow",100,100,620,100]],hl="ĐẾN TRƯỚC ĐỨNG TRƯỚC"),
 P('red',[TX("ĐẠI DIỆN",360,150,100),TX("CHO MỘT NĂM",360,290,70,W)])])
# 30 chuột trốn trên lưng trâu
sp.append([P('lake',[AN('trau',330,388,1.5),AN('chuot',350,300,1.0)],hl="CHUỘT TRỐN TRÊN LƯNG TRÂU"),
 P('day',[["gate",520,390,1.0],AN('chuot',250,330,2.2),["arrow",230,200,330,140]],hl="NHẢY XUỐNG SÁT ĐÍCH"),
 P('teal',[H('chuot',360,170,2.6),TX("VỀ NHẤT",360,340,80)])])
# 31 trâu về nhì không hay biết
sp.append([P('sanvuon',[AN('trau',360,388,1.6),["q",460,140,100]],hl="TRÂU VỀ NHÌ, KHÔNG HAY BIẾT")])
# 32 rồng dừng lại cứu dân
sp.append([P('heaven',[A2('rong',360,300,1.4)],hl="RỒNG BIẾT BAY"),
 P('red',[TX("DỪNG LẠI CỨU DÂN",360,215,64)]),
 P('teal',[H('rong',250,215,2.0),TX("THỨ NĂM",520,215,70)])])
# 33 chó mải chơi, lợn ngủ
sp.append([P('lake',[A2('cho',360,388,1.5),["sparkle",230,330,12],["sparkle",500,320,12]],hl="CHÓ MẢI CHƠI DƯỚI NƯỚC"),
 P('night',[A2('lon',360,388,1.6),TX("z z z",500,250,60,W)],hl="LỢN NGỦ, VỀ CUỐI")])
# 34 mèo và chuột
sp.append([P('day',[AN('meo',200,388,2.4),AN('chuot',520,388,2.4,-1)],hl="MÈO CÙNG CHUỘT ĐI THI"),
 P('lake',[AN('meo',160,388,1.6),AN('chuot',500,388,2.4)],hl="CHUỘT BỎ MÈO LẠI"),
 P('night',[AN('meo',250,388,2.4,-1),AN('chuot',520,388,2.4),["excl",360,160,1.0]],hl="THÀNH KẺ THÙ"),
 P('paper',[AN('meo',180,330,2.6),AN('chuot',540,330,2.8,-1),["cross",360,200,2.0]])])
# 35 các bản kể không giống nhau
sp.append([P('paper',[["bubble",130,210,200,80,"BẢN 1",34],["bubble",360,210,200,80,"BẢN 2",34],["bubble",590,210,200,80,"BẢN 3",34]],hl="CÁC BẢN KỂ KHÔNG GIỐNG NHAU"),
 P('teal',[TX("CHỈ GIẢI THÍCH",360,150,70),TX("THỨ TỰ",360,290,100,W)]),
 P('red',[TX("KHÔNG NÓI VÌ SAO",360,150,60),TX("CHỌN CON NÀO",360,290,80,W)])])
# 36 gán tính nết để dễ nhớ
sp.append([P('paper',[H('chuot',130,200,1.5),["bubble",130,90,170,50,"mưu mẹo",24],H('rong',360,200,1.5),["bubble",360,90,170,50,"cứu dân",24],H('lon',590,200,1.5),["bubble",590,90,170,50,"ham ngủ",24]],hl="MỖI CON MỘT TÍNH NẾT"),
 P('teal',[TX("TÍNH NẾT",360,150,100),TX("= DỄ NHỚ VỊ TRÍ",360,290,56,W)]),
 P('red',[["zwall",360,330,2.4]])])
# 37 người Việt không giữ nguyên
sp.append([P('red',[TX("NGƯỜI VIỆT",360,150,90),TX("KHÔNG GIỮ NGUYÊN",360,290,54,W)],hl="NGƯỜI VIỆT KHÔNG GIỮ NGUYÊN")])
# 38 Mão ở nhiều nơi là thỏ, ở ta là mèo
sp.append([P('paper',[AN('tho',180,330,2.6),["arrow",280,250,440,250],AN('meo',560,330,2.6,-1)],hl="MÃO: THỎ → MÈO"),
 P('teal',[["wheel",360,215,170,3,{}]])])
# 39 Mão đọc là Mẹo gần mèo
sp.append([P('red',[TX("MÃO",110,215,72),TX("MẸO",360,215,72,W),TX("MÈO",610,215,72),["arrow",190,150,270,150],["arrow",450,150,530,150]],hl="NGHE GẦN TIẾNG MÈO"),
 P('khach2',[AN('meo',360,388,2.6),["bubble",470,130,120,50,"meo",30]])])
# 40 xứ lúa nhà nào cũng nuôi mèo
sp.append([P('nhaviet',[["bolua",200,388,1.6],AN('meo',450,388,2.4,-1)],hl="XỨ LÚA NHÀ NÀO CŨNG NUÔI MÈO"),
 P('day',[["lua",0,720,330,3],AN('meo',360,330,1.8)])])
# 41 Sửu là trâu kéo cày
sp.append([P('sanvuon',[["plow",380,388,1.4]],hl="SỬU Ở TA LÀ TRÂU"),
 P('paper',[AN('bo',180,330,1.5),["arrow",300,250,440,250],AN('trau',560,330,1.5,-1)],hl="BÒ → TRÂU")])
# 42 truyền miệng, đổi cho gần đời mình
sp.append([P('teal',[TX("TRUYỀN MIỆNG",360,215,90)],hl="CHỈ LÀ TRUYỀN MIỆNG"),
 P('red',[TX("ĐỔI CHO GẦN",360,150,80),TX("ĐỜI MÌNH",360,290,100,W)]),
 P('nhaviet',[AN('meo',250,388,2.6),AN('trau',520,388,1.5,-1)])])
# 43 từ xa đến, ở lâu thành của nhà mình
sp.append([P('day',[["wheel",450,230,130,-1,{}],["arrow",40,230,290,230]],hl="TỪ XA ĐẾN"),
 P('nhaviet',[["wheel",480,300,90,-1,{}],["tick",250,250,1.6]],hl="Ở LÂU THÀNH CỦA NHÀ MÌNH")])
# 44 tóm lại
sp.append([P('paper',[TX("TÓM LẠI",360,215,120,DK)])])
# 45 có con vật để dễ nhớ
sp.append([P('teal',[H('chuot',200,215,2.0),TX("DỄ NHỚ",500,215,80)])])
# 46 mười hai con vì mười hai chi
sp.append([P('red',[["wheel",230,215,140,-1,{}],TX("12 CHI",590,170,60,W),TX("12 CON",590,260,60)],hl="12 CHI = 12 CON"),
 P('paper',[["tick",360,215,3.0]])])
# 47 những con người xưa gặp mỗi ngày
sp.append([P('sanvuon',[AN('trau',300,388,1.5),["lua",0,720,330,2]],hl="NHỮNG CON GẶP MỖI NGÀY"),
 P('nhaviet',[AN('meo',360,388,2.6)]),
 P('day',[A2('cho',200,388,1.2),AN('trau',470,388,1.2)])])
# 48 ảnh chụp đời sống
sp.append([P('paper',[["zwall",360,360,2.6]],hl="ẢNH CHỤP ĐỜI SỐNG NGƯỜI XƯA"),
 P('khach',[["zwall",360,300,1.8],["mai",620,388,1.0]])])
# 49 nhà bạn ai tuổi gì
sp.append([P('red',[TX("NHÀ BẠN",360,150,100),TX("AI TUỔI GÌ?",360,290,100,W)],hl="NHÀ BẠN AI TUỔI GÌ?")])
# 50 con nào đáng đứng đầu hơn chuột
sp.append([P('teal',[H('chuot',200,215,2.0),["q",360,215,120],H('rong',520,215,2.0)],hl="AI ĐÁNG ĐỨNG ĐẦU HƠN CHUỘT?"),
 P('paper',grid(110,110,150,120,1.1))])
# 51 bình luận
sp.append([P('khach2',[["zwall",200,300,1.2]],post=[["bubble",430,120,300,70,"Bình luận nhé!",30]],hl="BÌNH LUẬN CHO MÌNH BIẾT")])
import sys
T0=[int(x) for x in open('t105_counts.txt').read().split()]
assert len(T0)==len(sp),(len(T0),len(sp))
out=[]
for i,(pool,n) in enumerate(zip(sp,T0)):
    if len(pool)<n:
        print('thiếu cảnh câu',i,len(pool),'cần',n)
    out.append(pool[:n])
bad=[i for i,(p,n) in enumerate(zip(sp,T0)) if len(p)<n]
assert not bad,bad
# tránh liền kề cùng nền: đổi nền chữ xoay vòng
TXT=['paper','red','teal']
fl=[s for g in out for s in g]
for a,b in zip(fl,fl[1:]):
    if a['bg']==b['bg'] and b['bg'] in TXT:
        b['bg']=[x for x in TXT if x!=a['bg']][0]
json.dump(out,open('specs/e105.json','w'),ensure_ascii=False)
print('cảnh',len(fl),'liền kề cùng nền:',sum(1 for a,b in zip(fl,fl[1:]) if a['bg']==b['bg']))
