import json,sys
def S(bg,o=None,f=None,post=None,hl=None,cam=None):
    d={"pt":1,"bg":bg}
    if o:d["o"]=o
    if f:d["f"]=f
    if post:d["post"]=post
    if hl:d["hl"]=hl
    if cam:d["cam"]=cam
    return d
def F(c,x,y,s,e,**k):return [c,x,y,s,e,k]
T,BA,BN='vn_kid','vn_grandma','vn_grandpa'
MAI=lambda x,s=1.0:["mai",x,388,s]
LAN=lambda x:["lantern",x,80,1.0]
TX=lambda t,x,y,sz,c="#ffd25a":["txt",t,x,y,sz,c]
AN=lambda k,x,y,s,f=1:["animal",k,x,y,s,f]
W="#ffffff";DK="#7a1a10"
def P(bg,o=None,f=None,hl=None,post=None,cam=None):return S(bg,o,f,post,hl,cam)
sp=[]
# 0
sp.append([P('khach2',[MAI(80),LAN(360),["phone",330,285,.45,"tho"]],[F(T,260,388,2.1,"smile"),F(BA,500,388,2.4,"smile",face=-1)],hl="CHIỀU BA MƯƠI TẾT"),
 P('khach',[["phone",370,275,.5,"tho"]],[F(T,300,388,2.2,"smile"),F(BA,480,388,2.5,"neutral",face=-1)],hl="TÈO KHOE ĐIỆN THOẠI")])
# 1
sp.append([P('khach2',[["phone",360,200,1.3,"tho","NĂM MÃO"]],[],hl="NĂM MÃO: CON THỎ",cam=[1.4,360,200,0]),
 P('khach',[["q",520,150,100]],[F(T,300,388,2.4,"smile"),F(BA,460,388,2.5,"doubt",face=-1)])])
# 2
sp.append([P('khach2',[["excl",330,140,1.0]],[F(BA,420,388,2.6,"anger"),F(T,250,388,2.2,"shock")],hl="BÀ GIẬT ĐIỆN THOẠI"),
 P('khach',[["phone",290,250,.5,"tho"]],[F(BA,380,388,2.7,"shout",talk=1),F(T,540,388,2.1,"shock",face=-1)],post=[["bubble",360,60,300,56,"Mèo chứ!",30]],hl="MÈO CHỨ!")])
# 3
sp.append([P('red',[TX("MÃO",360,150,100),AN('meo',360,388,2.6)],[],hl="MÃO LÀ CON MÈO"),
 P('teal',[TX("MÃO = MÈO",360,150,80),["tick",360,300,1.4]],[])])
# 4
sp.append([P('khach2',[["q",450,130,100]],[F(T,360,388,2.7,"doubt")],hl="TÈO NGƠ NGÁC"),
 P('khach',[["q",360,110,100]],[F(T,300,388,2.5,"doubt"),F(BA,470,388,2.4,"neutral",face=-1)])])
# 5
sp.append([P('khach',[["phone",130,250,.8,"tho","NĂM MÃO"],["q",360,110,100]],[F(T,300,388,2.2,"doubt"),F(BA,520,388,2.5,"anger",face=-1)],hl="SAO LÀ THỎ, SAO LÀ MÈO"),
 P('paper',[AN('tho',200,330,2.6),AN('meo',520,330,2.6,-1),["q",360,200,160]],[])])
# 6
sp.append([P('khach',[["teatable",600,388,1.0]],[F(BA,300,388,2.6,"smile"),F(T,450,388,2.2,"smile",face=-1)],hl="BÀ KỂ CHO TÈO NGHE"),
 P('khach2',[MAI(600),LAN(300)],[F(BA,260,388,2.5,"smile"),F(T,400,388,2.1,"neutral",face=-1)])])
# 7
sp.append([P('red',[["wheel",360,215,175,-1,{}]],[],hl="MƯỜI HAI CON GIÁP = MƯỜI HAI CHI"),
 P('paper',[["wheel",360,215,175,3,{"n":4}]],[],hl="TÝ, SỬU, DẦN, MÃO"),
 P('teal',[["wheel",360,215,175,-1,{"n":-1}]],[],hl="CỨ THẾ ĐẾN HỢI"),
 P('paper',[["wheel",360,215,150,11,{"arc":1}]],[],hl="HẾT MỘT VÒNG"),
 P('day',[["wheel",200,230,120,-1,{}],AN('chuot',520,388,2.4,-1)],[])])
# 8
sp.append([P('day',[["lich",360,200,1.5,"NĂM TÝ","GỌI NĂM"]],[],hl="GỌI NĂM"),
 P('paper',[TX("NĂM",360,230,120)],[])])
# 9
sp.append([P('paper',[TX("NĂM",190,150,70),TX("THÁNG",530,150,70),TX("NGÀY",190,290,70,W),TX("GIỜ",530,290,70,W)],[],hl="NĂM, THÁNG, NGÀY, GIỜ"),
 P('khach',[["lich",190,270,.9,"NĂM TÝ","LỊCH"],["clock",520,210,100,-1,None]],[])])
# 10
sp.append([P('paper',[["clock",360,210,150,-1,None]],[],hl="MỖI CHI = HAI TIẾNG"),
 P('red',[["clock",360,210,150,3,5]],[],hl="GIỜ MÃO"),
 P('sang',[["rooster",360,388,2.6],["sparkle",360,250,12]],[],hl="NĂM ĐẾN BẢY GIỜ SÁNG"),
 P('teal',[TX("5 → 7 GIỜ",360,230,100)],[])])
# 11
sp.append([P('paper',[["wheel",360,215,170,-1,{"spin":1}]],[],hl="MƯỜI HAI NĂM = MỘT VÒNG"),
 P('teal',[["wheel",200,215,150,0,{}],AN('chuot',540,330,2.6,-1)],[]),
 P('khach',[["lich",250,230,1.0,"NĂM TÝ","LỊCH MỚI"],MAI(600),AN('chuot',470,388,2.4,-1)],[],hl="LẠI TỪ NĂM CON CHUỘT")])
# 12
sp.append([P('red',[["scroll",360,215,1.4],TX("RẤT XƯA",360,225,60,DK)],[],hl="RẤT XƯA"),
 P('day',[["scroll",360,230,1.6]],[])])
# 13
sp.append([P('paper',[TX("CAN CHI",360,200,100),TX("NHÀ THƯƠNG",360,300,60,DK)],[],hl="CAN CHI TỪ THỜI NHÀ THƯƠNG"),
 P('day',[["relic",360,260,1.6]],[],cam=[1.4,360,220,0]),
 P('paper',[["timeline",360,215,560,[[.15,"CAN CHI"],[.8,"CON VẬT"]]]],[],hl="CON VẬT GẮN VỀ SAU"),
 P('teal',[TX("CAN CHI",200,150,64,W),["arrow",260,190,430,250],TX("CON VẬT",520,310,64)],[]),
 P('red',[TX("THỜI NHÀ THƯƠNG",360,230,64)],[])])
# 14
sp.append([P('khach',[["q",330,120,90]],[F(BA,330,388,2.6,"think"),F(T,480,388,2.1,"neutral",face=-1)],hl="LÝ DO GIẢN DỊ"),
 P('khach2',[MAI(80)],[F(BA,300,388,2.6,"smile"),F(T,450,388,2.1,"smile",face=-1)])])
# 15
sp.append([P('paper',[TX("TÝ SỬU DẦN MÃO",360,110,56),TX("THÌN TỴ NGỌ MÙI",360,200,56),TX("THÂN DẬU TUẤT HỢI",360,290,56),["q",660,380,100]],[],hl="KHÓ NHỚ, KHÓ GỌI"),
 P('khach',[["sheet",470,280,1.2,"chi","CHI"]],[F(T,300,388,2.7,"doubt")])])
# 16
sp.append([P('teal',[AN('chuot',120,320,2.4),TX("TÝ",120,120,64),AN('trau',350,330,1.3),TX("SỬU",350,120,64),AN('meo',560,320,2.0),TX("MÃO",560,120,64)],[],hl="GẮN CON VẬT, DỄ NHỚ"),
 P('nhaviet',[AN('meo',500,388,2.2,-1)],[F(T,280,388,2.6,"smile")]),
 P('sanvuon',[["zwall",520,330,1.3]],[F(BA,300,388,2.6,"smile")],hl="KỂ CẢ NGƯỜI KHÔNG BIẾT CHỮ"),
 P('khach2',[["zwall",150,300,1.2]],[F(BA,360,388,2.5,"smile"),F(T,500,388,2.1,"smile",face=-1)])])
# 17
sp.append([P('red',[TX("TÝ → CHUỘT",360,150,70),TX("SỬU → TRÂU",360,250,70,W)],[],hl="MƯỜI HAI KÝ HIỆU = MƯỜI HAI CON VẬT"),
 P('teal',[["tick",360,150,2.0],TX("ĐỂ NHỚ",360,320,80)],[],hl="CON VẬT = CÁCH ĐỂ NHỚ"),
 P('paper',[["wheel",360,215,160,-1,{}]],[])])
# 18
sp.append([P('day',[AN('chuot',100,388,2.0),AN('trau',270,388,1.2),AN('meo',440,388,1.9),AN('tho',610,388,1.8)],[],hl="CUỘC THI CÁC LOÀI VẬT"),
 P('paper',[TX("CHUYỆN KỂ",360,230,100,DK)],[],hl="CHUYỆN KỂ")])
# 19
sp.append([P('heaven',[["gate",360,390,1.4]],[],hl="CỬA TRỜI"),
 P('day',[AN('chuot',100,388,2.0),AN('meo',300,388,2.0),AN('trau',540,388,1.3),["arrow",100,100,620,100]],[],hl="AI ĐẾN TRƯỚC ĐỨNG TRƯỚC"),
 P('paper',[TX("ĐẾN TRƯỚC",360,150,84),TX("ĐỨNG TRƯỚC",360,260,84,W)],[])])
# 20
sp.append([P('sanvuon',[AN('meo',190,388,2.6),AN('chuot',520,388,2.8,-1)],[],hl="MÈO CÙNG CHUỘT ĐI THI"),
 P('lake',[AN('meo',200,388,2.6),AN('chuot',330,388,2.6)],[]),
 P('night',[AN('meo',220,388,2.6,-1),AN('chuot',500,388,2.8),["excl",360,160,1.0]],[],hl="THÀNH KẺ THÙ"),
 P('paper',[AN('meo',180,330,2.8),AN('chuot',540,330,3.0,-1),["cross",360,200,2.0]],[]),
 P('red',[TX("KẺ THÙ",360,230,100)],[])])
# 21
sp.append([P('paper',[["book",360,205,1.2,"CỔ|TÍCH"]],[],hl="ĐÂY CHỈ LÀ CHUYỆN KỂ")])
# 22
sp.append([P('nhaviet',[AN('meo',380,388,2.8)],[]),
 P('khach',[AN('meo',600,388,1.8,-1)],[F(BA,250,388,2.6,"smile"),F(T,430,388,2.1,"smile",face=-1)],hl="MÈO CÓ CHỖ TRONG CHUYỆN NGƯỜI VIỆT")])
# 23
sp.append([P('paper',[TX("MÃO",360,190,120),["q",570,150,130]],[],hl="VÌ SAO MÃO LÀ MÈO"),
 P('khach2',[["sheet",480,280,1.3,None,"MÃO"],["pen",420,300,1.4,-.5]],[F(T,300,388,2.6,"think")])])
# 24
sp.append([P('red',[TX("MÃO",360,130,90,W),AN('tho',360,388,2.4)],[],hl="Ở NHIỀU NƠI: MÃO LÀ THỎ"),
 P('paper',[["wheel",360,215,170,3,{}]],[])])
# 25
sp.append([P('red',[TX("MÃO",360,130,90),AN('meo',360,388,2.6)],[],hl="Ở TA: MÈO"),
 P('red',[TX("Ở TA: MÈO",360,230,100)],[])])
# 26
sp.append([P('teal',[["bubble",130,210,200,80,"CÁCH 1",34],["bubble",360,210,200,80,"CÁCH 2",34],["bubble",590,210,200,80,"CÁCH 3",34]],[],hl="MỖI NƠI MỘT KIỂU"),
 P('teal',[TX("MỖI NƠI",360,150,84),TX("MỘT KIỂU",360,270,84,W)],[])])
# 27
sp.append([P('paper',[TX("MÃO",110,215,72),TX("MẸO",360,215,72,W),TX("MÈO",610,215,72),["arrow",190,150,270,150],["arrow",450,150,530,150]],[],hl="NGHE GẦN TIẾNG MÈO"),
 P('khach',[],[F(T,300,388,2.6,"smile"),F(BA,460,388,2.5,"smile",face=-1)]),
 P('khach2',[AN('meo',360,388,2.6),["bubble",470,130,120,50,"meo",30]],[]),
 P('red',[TX("MẸO ≈ MÈO",360,230,84)],[])])
# 28
sp.append([P('sanvuon',[["lua",0,720,330,3]],[],hl="XỨ TA TRỒNG LÚA"),
 P('nhaviet',[["bolua",300,388,1.6],AN('chuot',480,388,2.2,-1),["excl",400,120,1.0]],[]),
 P('cong',[["bolua",130,388,1.6],AN('meo',380,388,2.4,-1),AN('chuot',600,388,1.9,-1)],[],hl="MÈO BẮT CHUỘT GIỮ LÚA"),
 P('sanvuon',[["lua",0,720,330,2],AN('tho',600,300,1.2),["q",360,100,100]],[],hl="ÍT AI THẤY THỎ"),
 P('paper',[["bolua",360,360,2.4]],[])])
# 29
sp.append([P('paper',[AN('chuot',200,330,3.0),AN('tho',520,330,3.0,-1)],[],hl="CÙNG LOÀI GẶM NHẤM"),
 P('red',[["lich",190,215,.9,"NĂM TÝ","LỊCH"],["lich",530,215,.9,"NĂM MÃO","LỊCH"]],[]),
 P('teal',[AN('tho',240,330,2.6),["cross",240,220,1.6],AN('meo',520,330,2.6,-1)],[],hl="KHÔNG MUỐN HAI NĂM GIỐNG NHAU")])
# 30
sp.append([P('sanvuon',[["plow",380,388,1.4]],[],hl="SỬU Ở TA LÀ TRÂU"),
 P('sanvuon',[AN('trau',480,388,1.5)],[F(BN,220,388,2.6,"smile")]),
 P('paper',[AN('trau',260,330,1.9),TX("KÉO CÀY",520,230,70)],[],hl="TRÂU: CON VẬT KÉO CÀY")])
# 31
sp.append([P('khach',[["q",470,130,100]],[F(T,330,388,2.7,"smile")],hl="TUỔI CON GÌ?"),
 P('paper',[TX("NĂM SINH",360,150,80),TX("= CON GIÁP",360,260,80,W)],[])])
# 32
sp.append([P('day',[["lich",360,200,1.5,"ÂM LỊCH","LỊCH"]],[],hl="TÍNH THEO ÂM LỊCH"),
 P('teal',[["timeline",360,215,560,[[.5,"TẾT"],[.12,"NĂM TRƯỚC"],[.88,"NĂM SAU"]]]],[]),
 P('paper',[["baby",260,330,2.2],["arrow",330,250,430,250],TX("NĂM TRƯỚC",560,230,56)],[],hl="SINH TRƯỚC TẾT: CON GIÁP NĂM TRƯỚC")])
# 33
sp.append([P('paper',[["zwall",360,360,2.4],["bubble",130,70,100,50,"...",30],["bubble",590,70,100,50,"...",30]],[],hl="GÁN TÍNH CÁCH"),
 P('khach',[["zwall",600,300,1.0]],[F(BA,300,388,2.6,"smile"),F(T,450,388,2.1,"smile",face=-1)])])
# 34
sp.append([P('khach',[],[F(BA,300,388,2.6,"smile"),F(T,450,388,2.1,"smile",face=-1)],hl="NGHE CHO VUI"),
 P('paper',[TX("TÍNH CÁCH",360,200,90),["q",600,120,110]],[]),
 P('teal',[["tick",190,150,1.6],TX("CHO VUI",190,300,50),["cross",530,150,1.6],TX("CHỨNG MINH",530,300,40,W)],[],hl="CHO VUI, KHÔNG PHẢI ĐÃ CHỨNG MINH"),
 P('paper',[["bubble",200,150,260,70,"Tuổi gì?",30],["bubble",520,260,260,70,"Tuổi Mão!",30]],[])])
# 35
sp.append([P('paper',[["q",360,250,200]],[],hl="GÓC NHÌN NẾP XƯA")])
# 36
sp.append([P('day',[["wheel",450,230,130,-1,{}],["arrow",40,230,290,230]],[],hl="ĐẾN TỪ RẤT XA"),
 P('nhaviet',[["wheel",480,300,90,-1,{}]],[]),
 P('red',[TX("KHÔNG GIỮ NGUYÊN",360,230,64)],[],hl="KHÔNG GIỮ NGUYÊN")])
# 37
sp.append([P('paper',[AN('tho',180,330,2.6),["arrow",270,250,440,250],AN('meo',560,330,2.6,-1)],[],hl="THỎ → MÈO"),
 P('teal',[AN('bo',180,330,1.5),["arrow",300,250,440,250],AN('trau',560,330,1.5,-1)],[],hl="BÒ → TRÂU"),
 P('teal',[["wheel",360,215,170,3,{}]],[]),
 P('nhaviet',[AN('meo',250,388,2.6),AN('trau',520,388,1.5,-1)],[],hl="CON VẬT GẶP MỖI NGÀY"),
 P('red',[TX("ĐỔI CON VẬT",360,230,84)],[])])
# 38
sp.append([P('khach',[],[F(T,360,388,2.7,"smile")],hl="AI CŨNG NHỚ TUỔI MÌNH"),
 P('khach2',[["zwall",360,330,2.2]],[]),
 P('nhaviet',[AN('meo',360,388,2.8),["sparkle",360,250,10]],[]),
 P('sanvuon',[AN('trau',360,388,1.8),["lua",0,720,330,2]],[]),
 P('teal',[["tick",360,150,1.8],TX("DỄ NHỚ",360,320,80)],[])])
# 39
sp.append([P('paper',[TX("TỪ XA ĐẾN",360,230,90)],[]),
 P('nhaviet',[["tick",360,250,1.6],TX("CỦA NHÀ MÌNH",360,110,56)],[],hl="Ở LÂU THÀNH CỦA NHÀ MÌNH"),
 P('red',[TX("Ở LÂU THÀNH NHÀ",360,230,64)],[])])
# 40
sp.append([P('khach',[],[F(BA,300,388,2.6,"smile"),F(T,450,388,2.1,"think",face=-1)]),
 P('khach2',[["pen",430,300,1.4,-.5]],[F(T,360,388,2.7,"smile")])])
# 41
sp.append([P('khach',[["sheet",360,250,1.7,"meo","MÃO"]],[F(T,170,388,2.6,"smile")],cam=[1.4,360,230,0]),
 P('khach2',[["sheet",580,250,1.2,"meo","MÃO"]],[F(T,300,388,2.6,"smile",mx=430,walk=1)]),
 P('khach2',[["sheet",360,230,2.0,"meo","MÃO"],MAI(600)],[]),
 P('khach',[MAI(80)],[F(T,360,388,2.7,"smile")])])
# 42
sp.append([P('khach',[["sheet",580,250,1.0,"meo","MÃO"]],[F(BA,300,388,2.6,"smile"),F(T,450,388,2.2,"smile",face=-1)],hl="BÀ CƯỜI: MÈO THẾ MỚI ĐÚNG"),
 P('khach2',[["sheet",360,200,1.2,"meo","MÃO"],MAI(620)],[F(BA,200,388,2.6,"smile"),F(T,520,388,2.1,"smile",face=-1)])])
# 43
sp.append([P('red',[TX("TUỔI MÃO?",360,130,90),AN('meo',360,388,2.5)],[],hl="NHÀ BẠN AI TUỔI MÃO?"),
 P('teal',[TX("TUỔI SỬU?",360,130,90),AN('trau',360,388,1.6)],[])])
# 44
sp.append([P('khach2',[MAI(600)],[F(T,300,388,2.8,"smile")],post=[["bubble",430,100,260,60,"Bình luận nhé!",24]],hl="BÌNH LUẬN CHO MÌNH BIẾT")])
T0=[int(x) for x in open('t105_counts.txt').read().split()]
assert len(T0)==len(sp),(len(T0),len(sp))
for i,t in enumerate(T0):
    sp[i]=sp[i][:t]
bad=[(i,len(sp[i]),n) for i,n in enumerate(T0) if len(sp[i])!=n]
assert not bad,('lệch số cảnh (câu,có,cần)',bad)
json.dump(sp,open('specs/e105.json','w'),ensure_ascii=False)
fl=[s for g in sp for s in g]
k=lambda s:(s['bg'],len(s.get('f',[])))
print('cảnh',len(fl),'liền kề cùng nền+số người:',sum(1 for a,b in zip(fl,fl[1:]) if k(a)==k(b)),'talk:',sum(1 for s in fl for f in s.get('f',[]) if f[5].get('talk')))
