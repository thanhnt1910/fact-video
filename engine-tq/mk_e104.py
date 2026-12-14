import json,copy,os
def S(bg,o=None,f=None,post=None,hl=None,cam=None):
    d={"pt":1,"bg":bg}
    if o:d["o"]=o
    if f:d["f"]=f
    if post:d["post"]=post
    if hl:d["hl"]=hl
    if cam:d["cam"]=cam
    return d
def F(c,x,y,s,e,**k):return [c,x,y,s,e,k]
T,ME,BA,BN,OG,NB,FA='vn_kid','vn_mom','vn_grandma','vn_grandpa','vn_dad','vn_nam','vn_farmer'
MAI=lambda x,s=1.0:["mai",x,388,s]
DOOR=lambda x,op=0,s=1.0:["door",x,390,s,op]
LAN=lambda x:["lantern",x,80,1.0]
TX=lambda t,x,y,sz,c="#ffd25a":["txt",t,x,y,sz,c]
W="#ffffff"
sp=[]
def D(x,op=0):return ["door",x,390,1.0,op]
def P(bg,o=None,f=None,hl=None,post=None,cam=None):return S(bg,o,f,post,hl,cam)
# 0
sp.append([P('khach2',[D(650),MAI(80),LAN(360)],[F(T,260,388,2.1,"smile"),F(ME,400,388,2.5,"smile",face=-1),F(BA,520,388,2.4,"smile",face=-1)],hl="GIAO THỪA VỪA QUA"),
 P('khach',[LAN(200),MAI(600)],[F(BN,250,388,2.6,"neutral"),F(OG,450,388,2.5,"neutral",face=-1)],cam=[1.15,360,230,0])])
sp.append([P('khach2',[D(650),["excl",560,150,1.0]],[F(T,300,388,2.3,"think"),F(ME,430,388,2.5,"think",face=-1)],hl="TIẾNG BƯỚC CHÂN NGOÀI NGÕ")])
sp.append([P('khach2',[D(650)],[F(T,200,388,2.3,"smile",mx=520,walk=1),F(ME,420,388,2.5,"neutral",face=-1)],hl="TÈO CHẠY RA MỞ CỔNG",cam=[1.1,400,230,0])])
sp.append([P('khach2',[D(650)],[F(ME,420,388,2.7,"shout",talk=1),F(T,500,388,2.2,"fear",face=-1)],post=[["shout",300,70,70,"KHOAN!"]],hl="MẸ GIẬT TAY TÈO LẠI")])
sp.append([P('khach2',[D(650),["cross",600,250,1.0]],[F(ME,380,388,2.7,"anger",talk=1),F(T,500,388,2.2,"shock",face=-1)],post=[["bubble",290,60,300,56,"Chưa ai được vào nhà!",24]],hl="CHƯA AI ĐƯỢC RA, CHƯA AI ĐƯỢC VÀO",cam=[1.25,420,230,0])])
sp.append([P('khach',[MAI(80)],[F(BA,330,388,2.7,"think",talk=1),F(T,480,388,2.1,"doubt",face=-1)],post=[["bubble",330,60,300,56,"Chờ người đến trước đã",24]],hl="PHẢI CHỜ NGƯỜI ĐẾN TRƯỚC"),
 P('cong',[["sparkle",360,260,10]],[],cam=[1.1,360,230,0])])
sp.append([P('khach2',[D(650),["q",420,150,110]],[F(T,300,388,2.8,"doubt")],hl="SAO PHẢI CHỜ ĐÚNG MỘT NGƯỜI?",cam=[1.15,360,230,0]),
 P('khach',[["q",360,120,100]],[F(ME,230,388,2.4,"think"),F(BA,360,388,2.4,"think"),F(T,490,388,2.0,"doubt",face=-1)],cam=[1.0,360,202,0])])
# 7
sp.append([P('paper',[TX("XÔNG ĐẤT",360,230,84),["sparkle",360,330,10]],[],hl="NGƯỜI XÔNG ĐẤT")])
# 8 (3)
sp.append([P('sang',[MAI(560),["sparkle",360,260,12]],[F(NB,220,388,2.5,"smile",mx=330,walk=1)],hl="NGƯỜI ĐẦU TIÊN BƯỚC VÀO NHÀ"),
 P('khach2',[D(520,1)],[F(NB,380,388,2.6,"smile"),F(ME,170,388,2.4,"smile")],hl="MANG THEO MAY RỦI CHO CẢ NĂM"),
 P('khach',[["calendar",360,200,1.2],["sparkle",360,330,10]],[],cam=[1.1,360,220,0])])
# 9 (2)
sp.append([P('red',[TX("MIỀN BẮC",360,150,44,W),TX("XÔNG ĐẤT",360,260,84)],[],hl="MIỀN BẮC GỌI LÀ XÔNG ĐẤT"),
 P('teal',[TX("MIỀN TRUNG",360,110,44,W),TX("ĐẠP ĐẤT",360,200,84)],[],hl="MIỀN TRUNG GỌI LÀ ĐẠP ĐẤT")])
# 10 (3)
sp.append([P('sang',[MAI(300),["sparkle",360,270,12],["tick",520,150,1.2]],[],hl="NGÀY ĐẦU NĂM SUÔN SẺ, CẢ NĂM THUẬN"),
 P('paper',[TX("ĐẦU XUÔI",360,230,84)],[],hl="ĐẦU XUÔI ĐUÔI LỌT"),
 P('teal',[TX("ĐUÔI LỌT",360,230,84),["sparkle",360,330,10]],[])])
# 11 (2)
sp.append([P('nhaviet',[["tick",360,90,1.2]],[],hl="MỖI NƠI MỘT KIỂU, Ý GỐC GIỐNG NHAU"),
 P('pho',[["sparkle",360,250,10]],[],cam=[1.0,360,202,0])])
# 12 (2)
sp.append([P('khach2',[D(630,0),["q",630,60,110]],[F(ME,300,388,2.6,"think")],hl="AI BƯỚC QUA CỬA NHÀ TRƯỚC TIÊN?"),
 P('cong',[["q",360,120,140]],[],cam=[1.1,360,230,0])])
# 13 (3)
sp.append([P('sanvuon',[["plantpot",200,388,1.2],["plantpot",360,388,1.2],["plantpot",520,388,1.2]],[],hl="NGƯỜI XƯA SỐNG NHỜ MÙA VỤ"),
 P('sang',[["rooster",360,388,1.0],["sparkle",360,250,10]],[],hl="MỞ ĐẦU TỐT, HY VỌNG CẢ VỤ TỐT",cam=[1.1,360,230,0]),
 P('sanvuon',[["plantpot",600,388,1.2],["sparkle",300,250,10]],[F(BN,300,388,2.8,"smile")],cam=[1.3,300,230,0])])
# 14 (2)
sp.append([P('khach2',[D(500,1),["sparkle",360,260,12]],[F(NB,330,388,2.6,"smile"),F(BA,180,388,2.4,"smile")],hl="NGƯỜI ĐẾN ĐẦU TIÊN LÀ ĐIỀM BÁO"),
 P('red',[TX("ĐIỀM BÁO",360,230,84),["sparkle",360,330,10]],[])])
# 15 (2)
sp.append([P('khach',[["q",360,150,100]],[F(BN,250,388,2.6,"think"),F(BA,450,388,2.5,"think",face=-1)],hl="ĐÃ LÀ ĐIỀM THÌ MUỐN CHỌN TRƯỚC"),
 P('teal',[TX("CHỌN TRƯỚC",360,230,84)],[])])
# 16 (2)
sp.append([P('red',[TX("CHỦ ĐỘNG",360,230,84),["tick",360,100,1.0]],[],hl="TỪ TÌNH CỜ THÀNH CHỦ ĐỘNG"),
 P('khach2',[D(560,0)],[F(OG,200,388,2.6,"smile",mx=440,walk=1)],cam=[1.1,400,230,0])])
# 17 (2)
sp.append([P('cong',[],[F(OG,200,388,2.6,"smile",mx=480,walk=1)],hl="NGƯỜI TRONG NHÀ TỰ ĐI XÔNG"),
 P('khach2',[D(520,1)],[F(OG,330,388,2.7,"smile"),F(ME,180,388,2.4,"smile")])])
# 18 (2)
sp.append([P('khach2',[D(580,0),["q",580,60,90]],[F(BA,200,388,2.6,"think")],hl="NHỜ NGƯỜI VÍA TỐT, DỄ TÍNH"),
 P('cong',[["sparkle",300,250,10]],[F(NB,200,388,2.6,"smile",mx=440,walk=1)])])
# 19 (2)
sp.append([P('khach',[["quyt",560,388,1.3]],[F(NB,380,388,2.7,"smile"),F(OG,200,388,2.5,"smile")],hl="NGƯỜI VUI VẺ, LÀM ĂN ỔN ĐỊNH"),
 P('paper',[TX("VUI VẺ",360,110,64),TX("ĐẠO ĐỨC TỐT",360,200,64,W),TX("LÀM ĂN ỔN ĐỊNH",360,290,64)],[])])
# 20 (2)
sp.append([P('red',[TX("TUỔI HỢP",360,230,84),["q",560,120,80]],[],hl="THÊM CHUYỆN TUỔI HỢP"),
 P('khach',[["q",440,150,110]],[F(ME,300,388,2.8,"think"),F(OG,450,388,2.4,"think",face=-1)])])
# 21 (2)
sp.append([P('khach2',[D(560,0),["q",420,150,110]],[F(ME,300,388,2.8,"doubt")],hl="CHỌN NGƯỜI ƯNG Ý ĐÂU DỄ"),
 P('khach',[["q",300,150,110]],[F(BN,400,388,2.8,"doubt")],cam=[1.2,400,230,0])])
# 22 (2)
sp.append([P('bep',[],[F('vn_cook',300,388,2.6,"neutral")],hl="NHÀ NÀO CŨNG BẬN ĐÓN TẾT"),
 P('khach',[["banhchung",440,388,1.2],MAI(80)],[F(ME,280,388,2.6,"anger"),F(OG,380,388,2.3,"neutral",face=-1)])])
# 23 (2)
sp.append([P('cong',[],[F(OG,200,388,2.6,"smile",mx=330,walk=1)],hl="QUAY VỀ CÁCH XƯA: TỰ XÔNG ĐẤT"),
 P('khach2',[D(580,1),["tick",330,100,1.0]],[F(OG,300,388,2.6,"smile")])])
# 24 (2)
sp.append([P('tho',[["incense",360,388,1.0]],[F(BA,250,388,2.6,"smile")],hl="ĐI LỄ CHÙA, HÁI LỘC RỒI VỀ"),
 P('sang',[MAI(520),["sparkle",360,280,10]],[F(BA,200,388,2.6,"smile",mx=360,walk=1)])])
# 25 (2)
sp.append([P('cong',[],[F(ME,200,388,2.6,"smile",mx=500,walk=1)],hl="BƯỚC RA CỬA RỒI BƯỚC VÀO"),
 P('khach2',[D(560,1)],[F(ME,480,388,2.7,"smile",face=-1,mx=300,walk=1)])])
# 26 (3)
sp.append([P('sang',[MAI(560),["tick",330,100,1.0]],[F(OG,300,388,2.6,"smile")],hl="ĐÃ CÓ NGƯỜI XÔNG ĐẤT"),
 P('khach',[["quyt",560,388,1.2]],[F(NB,420,388,2.6,"smile",face=-1),F(ME,230,388,2.5,"smile")],hl="KHÁCH ĐẾN SAU KHÔNG ẢNH HƯỞNG"),
 P('cong',[["sparkle",360,250,10]],[F(BN,200,388,2.5,"smile",mx=380,walk=1),F(NB,120,388,2.5,"smile",mx=300,walk=1)])])
# 27
sp.append([P('paper',[["q",360,230,160]],[],hl="MỘT ĐIỀU ĐÁNG NGHĨ")])
# 28 (2)
sp.append([P('khach',[["sparkle",360,260,10]],[F(ME,300,388,2.8,"smile"),F(OG,470,388,2.4,"smile",face=-1)],hl="TUỔI HỢP GIÚP GIA CHỦ YÊN TÂM"),
 P('red',[TX("YÊN TÂM",360,230,84),["tick",360,100,1.0]],[])])
# 29 (2)
sp.append([P('khach2',[D(580,1)],[F(NB,300,388,2.8,"smile")],hl="QUAN TRỌNG HƠN: TÂM THẾ VUI VẺ"),
 P('sang',[MAI(560),["sparkle",360,260,10]],[F(NB,300,388,2.8,"smile"),F(BA,450,388,2.4,"smile",face=-1)],cam=[1.2,380,230,0])])
# 30 (3)
sp.append([P('khach',[["excl",420,140,1.0]],[F(ME,300,388,2.7,"think")],hl="ĐỪNG ĐỔ HẾT CHO NGƯỜI XÔNG ĐẤT"),
 P('sanvuon',[["plantpot",600,388,1.2],["plantpot",100,388,1.0]],[F(BN,330,388,2.7,"smile")],hl="NĂM THUẬN NHỜ CÔNG SỨC CỦA MÌNH"),
 P('teal',[TX("CÔNG SỨC",360,170,76),TX("CỦA MÌNH",360,290,76,W)],[])])
# 31 (2)
sp.append([P('red',[["tick",360,150,1.8],TX("RẤT KHÉO",360,340,60)],[],hl="MỘT VIỆC RẤT KHÉO"),
 P('khach',[["sparkle",300,250,10]],[F(BA,360,388,2.7,"smile")])])
# 32 (3)
sp.append([P('khach2',[D(580,0),["q",580,60,90]],[],hl="AI ĐẾN TRƯỚC: KHÔNG ĐIỀU KHIỂN ĐƯỢC"),
 P('paper',[TX("CÓ THỂ CHỌN",360,230,84)],[],hl="BIẾN THÀNH VIỆC CÓ THỂ CHỌN, TỰ LÀM"),
 P('teal',[TX("HOẶC TỰ LÀM",360,230,84),["tick",360,100,1.0]],[])])
# 33 (2)
sp.append([P('khach',[["sparkle",580,200,10]],[F(BA,260,388,2.7,"smile")],hl="NGƯỜI CHỜ CÓ HY VỌNG"),
 P('khach2',[D(580,1),["quyt",330,388,1.2]],[F(NB,200,388,2.4,"smile"),F(ME,450,388,2.4,"smile",face=-1)],hl="NGƯỜI ĐẾN MANG LỜI CHÚC, CẢ NHÀ CÙNG VUI")])
# 34 (2)
sp.append([P('sang',[["sparkle",360,260,14],MAI(600)],[F(ME,260,388,2.5,"smile"),F(BA,380,388,2.5,"smile"),F(T,490,388,2.0,"smile",face=-1)],hl="MỘT KHỞI ĐẦU AN TÂM"),
 P('paper',[TX("KHỞI ĐẦU AN TÂM",360,230,56),["tick",360,100,1.0]],[])])
# 35 (3)
sp.append([P('cong',[["quyt",430,388,1.3]],[F(NB,200,388,2.7,"smile",mx=320,walk=1)],hl="BÁC HÀNG XÓM VUI TÍNH ĐẾN XÔNG ĐẤT"),
 P('khach2',[D(580,1),["quyt",450,388,1.2]],[F(NB,300,388,2.6,"smile"),F(ME,170,388,2.4,"smile")]),
 P('khach',[["quyt",300,388,1.2]],[F(NB,420,388,2.7,"smile"),F(BA,200,388,2.5,"smile"),F(T,320,388,2.0,"smile")],cam=[1.2,330,230,0])])
# 36 (2)
sp.append([P('khach2',[D(580,1),["sparkle",360,260,10]],[F(ME,200,388,2.5,"smile"),F(BA,320,388,2.5,"smile"),F(NB,440,388,2.5,"smile",face=-1)],hl="CẢ NHÀ CƯỜI, TÈO ĐƯỢC MỞ CỔNG"),
 P('cong',[],[F(T,300,388,2.6,"smile"),F(NB,460,388,2.5,"smile",face=-1)],cam=[1.2,380,240,0])])
# 37 (2)
sp.append([P('khach2',[D(580,0),["q",440,150,100]],[F(T,300,388,2.8,"doubt")],hl="NHÀ BẠN: TỰ XÔNG HAY MỜI NGƯỜI?"),
 P('khach',[["q",440,150,100]],[F(ME,230,388,2.7,"think"),F(OG,420,388,2.5,"think",face=-1)])])
# 38
sp.append([P('khach2',[D(580,0),["sparkle",360,300,8]],[F(ME,230,388,2.7,"smile")],post=[["bubble",430,100,260,60,"Bình luận nhé!",24]],hl="BÌNH LUẬN CHO MÌNH BIẾT")])


EX={5:[P('cong',[["sparkle",360,260,10]],[],cam=[1.1,360,230,0])],
 8:[P('khach',[["calendar",360,200,1.2],["sparkle",360,330,10]],[],cam=[1.1,360,220,0])],
 9:[P('paper',[TX("GỌI CHUNG",360,150,44,W),TX("XÔNG NHÀ",360,260,84)],[])],
 22:[P('cong',[["lixi",360,230,1.2],["sparkle",300,300,10]],[])]}
T0=[int(x) for x in open('t104_counts.txt').read().split()]
for i,t in enumerate(T0):
    pool=sp[i]+EX.get(i,[])
    sp[i]=pool[:t]
TARGET=[int(x) for x in open('t104_counts.txt').read().split()]
bad=[(i,len(sp[i]),n) for i,n in enumerate(TARGET) if len(sp[i])!=n]
assert not bad,('lệch số cảnh (câu,có,cần)',bad)
json.dump(sp,open('specs/e104.json','w'),ensure_ascii=False)
fl=[s for g in sp for s in g]
k=lambda s:(s['bg'],len(s.get('f',[])))
print('cảnh',len(fl),'liền kề cùng nền+số người:',sum(1 for a,b in zip(fl,fl[1:]) if k(a)==k(b)),'talk:',sum(1 for s in fl for f in s.get('f',[]) if f[5].get('talk')))
