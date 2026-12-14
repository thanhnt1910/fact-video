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
# ===== TÌNH HUỐNG (0-6): cả hook trong phòng khách, cửa bên phải =====
sp.append([S('khach2',[DOOR(650),MAI(80),LAN(360)],[F(T,260,388,2.1,"smile"),F(ME,400,388,2.5,"smile",face=-1),F(BA,520,388,2.4,"smile",face=-1)],hl="GIAO THỪA VỪA QUA"),
 S('khach2',[DOOR(650),MAI(80),LAN(360),["sparkle",360,260,10]],[F(BA,420,388,2.6,"smile"),F(ME,300,388,2.5,"smile",face=-1)],cam=[1.25,360,230,0])])
sp.append([S('khach2',[DOOR(650,0),["excl",560,150,1.0]],[F(T,300,388,2.3,"think"),F(ME,430,388,2.5,"think",face=-1)],hl="TIẾNG BƯỚC CHÂN NGOÀI NGÕ"),
 S('khach2',[DOOR(650,0),["excl",560,150,1.0]],[F(T,300,388,2.3,"think")],cam=[1.5,520,240,0])])
sp.append([S('khach2',[DOOR(650,0)],[F(T,200,388,2.3,"smile",mx=520,walk=1),F(ME,400,388,2.5,"neutral",face=-1)],hl="TÈO CHẠY RA MỞ CỔNG")])
sp.append([S('khach2',[DOOR(650,0),["flash","#fff0c0"]],[F(ME,420,388,2.7,"shout",talk=1),F(T,500,388,2.2,"fear",face=-1)],[["shout",300,70,70,"KHOAN!"]],hl="MẸ GIẬT TAY TÈO LẠI")])
sp.append([S('khach2',[DOOR(650,0)],[F(ME,380,388,2.7,"anger",talk=1),F(T,500,388,2.2,"shock",face=-1)],[["bubble",290,60,300,56,"Chưa ai được vào nhà!",24]],hl="CHƯA AI ĐƯỢC RA, CHƯA AI ĐƯỢC VÀO"),
 S('khach2',[DOOR(650,0),["cross",600,250,1.0]],[F(ME,330,388,2.6,"anger",talk=1)],cam=[1.3,420,230,0])])
sp.append([S('khach2',[DOOR(650,0),MAI(80)],[F(BA,330,388,2.7,"think",talk=1),F(T,480,388,2.1,"doubt",face=-1)],[["bubble",330,60,300,56,"Chờ người đến trước đã",24]],hl="PHẢI CHỜ NGƯỜI ĐẾN TRƯỚC"),
 S('khach2',[DOOR(650,0)],[F(BA,360,388,3.0,"think",talk=1)],cam=[1.35,360,230,0])])
sp.append([S('khach2',[DOOR(650,0),["q",420,150,110]],[F(T,300,388,2.8,"doubt")],hl="SAO PHẢI CHỜ ĐÚNG MỘT NGƯỜI?",cam=[1.15,360,230,0])])
# ===== XÔNG ĐẤT LÀ GÌ (7-10) =====
sp.append([S('paper',[TX("XÔNG ĐẤT",360,230,84),["sparkle",360,330,10]],[],hl="NGƯỜI XÔNG ĐẤT")])
sp.append([S('sang',[MAI(560),["sparkle",360,260,12]],[F(NB,220,388,2.5,"smile",mx=330,walk=1)],hl="NGƯỜI ĐẦU TIÊN BƯỚC VÀO NHÀ"),
 S('khach2',[DOOR(500,1)],[F(NB,320,388,2.6,"smile",talk=1),F(ME,160,388,2.4,"smile")],hl="MANG THEO MAY RỦI CHO CẢ NĂM"),
 S('khach2',[["calendar",360,200,1.2],["sparkle",360,330,10]],[F(BA,200,388,2.5,"smile")])])
sp.append([S('paper',[TX("MIỀN BẮC",360,150,44,W),TX("XÔNG ĐẤT",360,260,84)],[],hl="MIỀN BẮC GỌI LÀ XÔNG ĐẤT"),
 S('paper',[TX("MIỀN TRUNG",360,150,44,W),TX("ĐẠP ĐẤT",360,260,84)],[],hl="MIỀN TRUNG GỌI LÀ ĐẠP ĐẤT"),
 S('paper',[TX("GỌI CHUNG",360,150,44,W),TX("XÔNG NHÀ",360,260,84)],[],hl="GỌI CHUNG LÀ XÔNG NHÀ")])
sp.append([S('sang',[MAI(560),["sparkle",360,270,12]],[F(BN,260,388,2.7,"smile",talk=1)],hl="ĐẦU NĂM SUÔN SẺ, CẢ NĂM THUẬN"),
 S('paper',[TX("ĐẦU XUÔI",360,170,76),TX("ĐUÔI LỌT",360,290,76)],[],hl="ĐẦU XUÔI ĐUÔI LỌT")])
# ===== VÌ SAO TIN (11-14) =====
sp.append([S('paper',[["house",160,330,1.0],["house",360,330,1.0],["house",560,330,1.0],["tick",360,90,1.2]],[],hl="MỖI NƠI MỘT KIỂU, Ý GỐC GIỐNG NHAU")])
sp.append([S('khach2',[DOOR(630,0),["q",630,60,110]],[F(ME,300,388,2.6,"think")],hl="AI BƯỚC QUA CỬA NHÀ TRƯỚC TIÊN?")])
sp.append([S('sanvuon',[["plantpot",600,388,1.2]],[F(BN,300,388,2.6,"smile")],hl="NGƯỜI XƯA SỐNG NHỜ MÙA VỤ"),
 S('sang',[["sparkle",360,270,12]],[F(BN,400,388,2.7,"smile",talk=1)],hl="MỞ ĐẦU TỐT, HY VỌNG CẢ VỤ TỐT"),
 S('sanvuon',[["sparkle",300,250,10]],[F(BN,300,388,2.8,"smile")],cam=[1.4,300,240,0])])
sp.append([S('khach2',[DOOR(500,1),["sparkle",360,260,12]],[F(NB,330,388,2.6,"smile"),F(BA,180,388,2.4,"smile")],hl="NGƯỜI ĐẾN ĐẦU TIÊN LÀ ĐIỀM BÁO"),
 S('khach2',[DOOR(500,1),["calendar",360,200,1.1]],[F(BA,180,388,2.8,"smile",talk=1)],cam=[1.3,250,230,0])])
# ===== CHỌN NGƯỜI (15-21) =====
sp.append([S('khach',[["q",360,150,100]],[F(BN,250,388,2.6,"think"),F(BA,450,388,2.5,"think",face=-1)],hl="ĐÃ LÀ ĐIỀM THÌ MUỐN CHỌN TRƯỚC")])
sp.append([S('paper',[TX("CHỦ ĐỘNG",360,230,80),["tick",360,100,1.0]],[],hl="TỪ TÌNH CỜ THÀNH CHỦ ĐỘNG")])
sp.append([S('cong',[],[F(OG,200,388,2.6,"smile",mx=480,walk=1)],hl="NGƯỜI TRONG NHÀ TỰ ĐI XÔNG"),
 S('khach2',[DOOR(520,1)],[F(OG,330,388,2.7,"smile",talk=1),F(ME,180,388,2.4,"smile")])])
sp.append([S('khach2',[DOOR(560,1)],[F(BA,160,388,2.5,"think",talk=1)],hl="NHỜ NGƯỜI VÍA TỐT, DỄ TÍNH"),
 S('khach2',[DOOR(560,1)],[F(NB,380,388,2.7,"smile")]),
 S('khach2',[DOOR(560,1),["sparkle",380,250,10]],[F(NB,380,388,2.9,"smile",talk=1)],cam=[1.3,380,230,0])])
sp.append([S('khach',[["quyt",560,388,1.3]],[F(NB,380,388,2.7,"smile",talk=1),F(OG,200,388,2.5,"smile")],hl="NGƯỜI VUI VẺ, LÀM ĂN ỔN ĐỊNH"),
 S('khach',[["lixi",560,230,1.2],["sparkle",360,280,10]],[F(NB,380,388,2.8,"smile")],cam=[1.25,420,230,0])])
sp.append([S('paper',[TX("TUỔI HỢP",360,230,80),["q",360,90,70]],[],hl="THÊM CHUYỆN TUỔI HỢP")])
sp.append([S('khach',[["q",440,150,110]],[F(ME,300,388,2.8,"doubt")],hl="CHỌN NGƯỜI ƯNG Ý ĐÂU DỄ")])
# ===== THỰC TẾ (22-26) =====
sp.append([S('khach2',[DOOR(580,0),["q",580,60,90]],[F(NB,280,388,2.6,"doubt")],hl="NGƯỜI HỢP TUỔI CHƯA CHẮC RẢNH"),
 S('bep',[],[F('vn_cook',300,388,2.6,"neutral")],hl="NHÀ NÀO CŨNG BẬN ĐÓN TẾT"),
 S('khach',[["banhchung",440,388,1.2],MAI(80)],[F(ME,280,388,2.6,"anger"),F(OG,380,388,2.3,"neutral",face=-1)])])
sp.append([S('khach2',[DOOR(580,0)],[F(OG,300,388,2.7,"smile",talk=1)],hl="QUAY VỀ CÁCH XƯA: TỰ XÔNG ĐẤT"),
 S('khach2',[DOOR(580,0),["tick",580,90,1.0]],[F(OG,300,388,2.7,"smile")],cam=[1.3,420,230,0])])
sp.append([S('sang',[MAI(520),["sparkle",360,280,10]],[F(BA,260,388,2.6,"smile",mx=330,walk=1)],hl="ĐI LỄ CHÙA, HÁI LỘC RỒI VỀ")])
sp.append([S('cong',[],[F(OG,280,388,2.6,"smile",mx=520,walk=1)],hl="BƯỚC RA KHỎI CỬA RỒI BƯỚC VÀO"),
 S('khach2',[DOOR(560,1)],[F(OG,300,388,2.7,"smile",talk=1)])])
sp.append([S('khach2',[DOOR(560,1),["tick",330,100,1.0]],[F(OG,300,388,2.6,"smile")],hl="ĐÃ CÓ NGƯỜI XÔNG ĐẤT"),
 S('khach2',[DOOR(560,1)],[F(NB,420,388,2.6,"smile",face=-1),F(ME,230,388,2.5,"smile")],hl="KHÁCH ĐẾN SAU KHÔNG ẢNH HƯỞNG"),
 S('khach2',[DOOR(560,1),["sparkle",360,250,10]],[F(BN,420,388,2.6,"smile",face=-1),F(ME,230,388,2.5,"smile")])])
# ===== GÓC NHÌN (27-34) =====
sp.append([S('paper',[["q",360,230,160]],[],hl="MỘT ĐIỀU ĐÁNG NGHĨ")])
sp.append([S('khach',[["sparkle",360,260,10]],[F(ME,300,388,2.8,"smile",talk=1)],hl="TUỔI HỢP GIÚP GIA CHỦ YÊN TÂM")])
sp.append([S('khach2',[DOOR(580,1)],[F(NB,300,388,2.8,"smile",talk=1)],hl="QUAN TRỌNG HƠN: TÂM THẾ VUI VẺ")])
sp.append([S('khach',[["excl",420,140,1.0]],[F(ME,300,388,2.7,"think")],hl="ĐỪNG ĐỔ HẾT CHO NGƯỜI XÔNG ĐẤT"),
 S('sanvuon',[["plantpot",600,388,1.2]],[F(BN,300,388,2.7,"smile",talk=1)],hl="NĂM THUẬN NHỜ CÔNG SỨC CỦA MÌNH"),
 S('sang',[["sparkle",360,270,12]],[F(BN,360,388,2.8,"smile")],cam=[1.35,360,240,0])])
sp.append([S('paper',[["tick",360,150,1.8],TX("RẤT KHÉO",360,340,60)],[],hl="MỘT VIỆC RẤT KHÉO")])
sp.append([S('khach2',[DOOR(580,0),["q",580,60,90]],[F(BA,300,388,2.6,"think")],hl="AI ĐẾN TRƯỚC: KHÔNG ĐIỀU KHIỂN ĐƯỢC"),
 S('paper',[TX("CÓ THỂ CHỌN",360,170,64),TX("HOẶC TỰ LÀM",360,290,64,W)],[],hl="BIẾN THÀNH VIỆC CÓ THỂ CHỌN, TỰ LÀM"),
 S('khach2',[DOOR(580,1),["tick",360,100,1.0]],[F(OG,300,388,2.6,"smile")])])
sp.append([S('khach2',[DOOR(580,0),["sparkle",580,200,10]],[F(BA,260,388,2.7,"smile")],hl="NGƯỜI CHỜ CÓ HY VỌNG"),
 S('khach2',[DOOR(580,1),["quyt",330,388,1.2]],[F(NB,200,388,2.6,"smile",talk=1)],hl="NGƯỜI ĐẾN MANG LỜI CHÚC"),
 S('khach2',[DOOR(580,1),["sparkle",360,250,12]],[F(NB,200,388,2.4,"smile"),F(ME,330,388,2.4,"smile",face=-1),F(BA,450,388,2.4,"smile",face=-1),F(T,520,388,1.9,"smile",face=-1)],hl="CẢ NHÀ CÙNG VUI")])
sp.append([S('sang',[["sparkle",360,260,14],MAI(600)],[F(ME,260,388,2.5,"smile"),F(BA,380,388,2.5,"smile"),F(T,490,388,2.0,"smile",face=-1)],hl="MỘT KHỞI ĐẦU AN TÂM"),
 S('paper',[TX("KHỞI ĐẦU AN TÂM",360,230,56),["tick",360,100,1.0]],[])])
# ===== KẾT (35-36) =====
sp.append([S('cong',[["quyt",430,388,1.3]],[F(NB,300,388,2.7,"smile",talk=1)],hl="BÁC HÀNG XÓM VUI TÍNH ĐẾN XÔNG ĐẤT"),
 S('cong',[["quyt",430,388,1.4],["sparkle",360,250,10]],[F(NB,300,388,2.9,"smile",talk=1)],cam=[1.35,360,240,0]),
 S('khach2',[DOOR(580,1),["quyt",450,388,1.2]],[F(NB,300,388,2.6,"smile"),F(ME,170,388,2.4,"smile")])])
sp.append([S('khach2',[DOOR(580,1),["sparkle",360,260,10]],[F(ME,200,388,2.5,"smile"),F(BA,320,388,2.5,"smile"),F(NB,440,388,2.5,"smile",face=-1)],hl="CẢ NHÀ CƯỜI, TÈO ĐƯỢC MỞ CỔNG"),
 S('cong',[],[F(T,300,388,2.6,"smile",talk=1),F(NB,460,388,2.5,"smile",face=-1)],cam=[1.2,380,240,0])])
# ===== CÂU HỎI (37-38) =====
sp.append([S('khach2',[DOOR(580,0),["q",440,150,100]],[F(T,300,388,2.8,"doubt")],hl="NHÀ BẠN: TỰ XÔNG HAY MỜI NGƯỜI?")])
sp.append([S('khach2',[DOOR(580,0),["bubble",430,100,260,60,"Bình luận nhé!",24],["sparkle",360,300,8]],[F(ME,230,388,2.7,"smile",talk=1)],hl="BÌNH LUẬN CHO MÌNH BIẾT")])
def focus(sc):
    if sc.get("f"):return sc["f"][0][1]
    return 360
def extra(sc):
    c=copy.deepcopy(sc);fx=focus(sc);c.pop("hl",None);c["cam"]=[1.5,fx,230,0];return c
TARGET=[int(x) for x in open('t104_counts.txt').read().split()] if os.path.exists('t104_counts.txt') else None
if TARGET:
    for i,n in enumerate(TARGET):
        while len(sp[i])>n:sp[i].pop()
        while len(sp[i])<n:sp[i].append(extra(sp[i][-1]))
flat=[(i,j) for i,g in enumerate(sp) for j in range(len(g))]
def key(sc):
    d=dict(sc);d.pop("cam",None);d.pop("hl",None);d.pop("post",None);return json.dumps(d,sort_keys=True)
cams=[[1.0,360,202,0],[1.45,None,230,0],[1.25,None,230,0]]
prev=None;n=0
for (i,j) in flat:
    sc=sp[i][j];k=key(sc)
    if prev==k:
        n+=1;c=cams[n%3];fx=focus(sc);sc["cam"]=[c[0],c[1] if c[1] is not None else fx,c[2],c[3]]
    else:n=0
    prev=k
json.dump(sp,open('specs/e104.json','w'),ensure_ascii=False)
print(len(sp),sum(len(x) for x in sp))
