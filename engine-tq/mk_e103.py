import json,copy
def S(bg,o=None,f=None,post=None,hl=None,cam=None):
    d={"pt":1,"bg":bg}
    if o:d["o"]=o
    if f:d["f"]=f
    if post:d["post"]=post
    if hl:d["hl"]=hl
    if cam:d["cam"]=cam
    return d
def F(c,x,y,s,e,**k):return [c,x,y,s,e,k]
M=lambda x,k,d=0,w=110,h=170,**o:["mirror",x,300,w,h,k,dict(dark=d,**o)]
T,ME,BA,BN,OG='vn_kid','vn_mom','vn_grandma','vn_grandpa','vn_dad'
sp=[]
# ===== HOOK (câu 0-8) =====
sp.append([S('ngudem',[["bed",230,330,1.3,{"dark":1}],["zzz",250,230],M(560,'me',1)],[],hl="HAI GIỜ SÁNG"),
 S('ngudem',[["bed",230,330,1.3,{"dark":1}],M(560,'me',1)],[F(T,215,372,2.0,"shock")])])
sp.append([S('ngudem',[["bed",150,330,1.2,{"dark":1}],M(560,'me',1,130,190)],[F(T,160,372,1.8,"fear")],hl="CÓ NGƯỜI ĐỨNG NHÌN",cam=[1.15,500,230,0]),
 S('ngudem',[M(380,'me',1,160,230)],[],cam=[1.5,380,170,0])])
sp.append([S('ngudem',[["flash","#c8e0ff"],["rays",250,250,200],["bed",150,330,1.2,{"dark":1}],M(580,'me',1)],[F(T,170,372,2.6,"shout",jump=1)],[["shout",360,80,70,"AAAA!"]])])
sp.append([S('ngudem',[["bed",470,330,1.1,{"dark":1}],["door",70,390,1.0,1]],[F(BA,150,388,2.6,"fear",mx=300,walk=1)],hl="BÀ TỪ QUÊ MỚI LÊN"),
 S('ngu',[["bed",470,330,1.1],["lightsw",0,0,1]],[F(BA,260,388,2.6,"fear"),F(T,470,370,1.9,"shock")],hl="BẬT ĐÈN")])
sp.append([S('ngu',[["bed",190,330,1.2],M(560,'me',0)],[F(T,200,372,2.0,"shock")],hl="BÓNG CỦA CHÍNH TÈO",cam=[1.1,400,240,0]),
 S('ngu',[M(430,'me',0,150,220),["arrow",300,200,370,230,"#d8302a"]],[],cam=[1.35,430,200,0])])
sp.append([S('ngu',[M(580,'me',0)],[F(BA,260,388,3.0,"fear",talk=1)],hl="BÀ TÁI MẶT, HỎI DỒN",cam=[1.2,260,230,0]),
 S('ngu',[M(520,'me',0),["excl",360,150,1.0]],[F(BA,200,388,2.6,"anger",talk=1),F(ME,330,388,2.2,"doubt",face=-1)],[["bubble",360,60,300,60,"Ai treo cái gương này?",24]])])
sp.append([S('ngu',[M(580,'me',0)],[F(ME,300,388,3.0,"doubt")],hl="MẸ KHÔNG BIẾT ĐIỀU KIÊNG",cam=[1.2,300,230,0]),
 S('ngu',[["wardrobe",120,388,.9,0],M(580,'me',0)],[F(ME,300,388,2.6,"smile",talk=1),F(BA,440,388,2.4,"fear",face=-1)],[["bubble",330,60,330,60,"Treo ở đó cho tiện mà",24]])])
sp.append([S('ngu',[["bed",190,330,1.2]],[F(BA,330,388,2.8,"fear"),F(T,410,388,2.0,"fear",face=-1)],hl="ÔM CHẶT TÈO"),
 S('ngu',[["rays",360,150,120]],[F(BA,360,388,3.1,"fear",talk=1)],cam=[1.2,360,230,0]),
 S('ngudem',[["bed",250,330,1.2,{"dark":1}],["zzz",300,240],["lantern",600,90,1]],[F(T,240,372,1.9,"sad")],hl="NHẸ VÍA DỄ GIẬT MÌNH")])
sp.append([S('ngudem',[M(360,'me',1,170,250),["q",360,80,110]],[],hl="VÌ SAO NGƯỜI XƯA SỢ GƯƠNG?",cam=[1.1,360,230,0]),
 S('ngu',[M(360,'empty',0,200,260),["q",360,100,110]],[],cam=[1.25,360,220,0])])
# ===== NGUYÊN NHÂN (9-18) =====
sp.append([S('paper',[["mirror",360,330,200,230,'mirror',{"leg":False}],["rays",360,215,230]],[],hl="GƯƠNG LÀ VẬT PHẢN CHIẾU"),
 S('khach',[M(560,'empty',0,150,200),["sofa",250,388,1.0]],[F(ME,430,388,2.4,"smile",face=-1)])])
sp.append([S('khach',[["plantpot",220,388,1.5],M(520,'plant',0,150,200),["sparkle",360,260,12]],[],hl="GƯƠNG CHIẾU GÌ, NHÂN ĐÔI ĐÓ")])
sp.append([S('nhaviet',[M(590,'door',0,130,190)],[F(BN,280,388,2.7,"think",talk=1),],[["bubble",360,60,340,60,"Gương chiếu vào đâu?",24]],hl="NGƯỜI XƯA XEM GƯƠNG CHIẾU ĐÂU")])
sp.append([S('ngu',[["bed",250,330,1.3],M(570,'me',0)],[],hl="MỚI CHỈ LÀ MỘT CHỖ",cam=[1.1,400,240,0],)])
sp.append([S('paper',[["house",360,330,1.3],["cross",250,200,.8],["cross",470,200,.8],["cross",360,150,.8],["cross",200,300,.8],["cross",520,300,.8],["cross",360,260,.8]],[],hl="SÁU CHỖ HAY BỊ NHẮC")])
sp.append([S('cauthang',[["door",630,390,1.0,0],M(330,'door',0,120,170)],[],hl="PHÒNG KHÁCH: BA CHỖ"),
 S('khach',[["mside",90,300,170,1],["mside",630,300,170,-1],["bounce",106,614,150,290],["arrow",180,230,540,230,"#d8302a"]],[],cam=[1.0,360,230,0])])
sp.append([S('ngu',[["bed",230,330,1.3],M(580,'me',0)],[],hl="PHÒNG NGỦ")])
sp.append([S('tho',[["altar",200,388,1.1],M(580,'altar',0,150,200),["incense",330,388,1]],[],hl="PHÒNG THỜ")])
sp.append([S('bep',[M(560,'flame',0,140,190)],[F('vn_cook',360,388,2.4,"smile")],hl="NHÀ BẾP")])
sp.append([S('khach',[["q",500,180,130]],[F(T,260,388,2.8,"doubt"),F(ME,400,388,2.4,"smile",face=-1)],hl="NHÀ BẠN TRÚNG MẤY CHỖ?")])
# ===== GIẢI THÍCH (19-33) =====
sp.append([S('khach',[["door",620,390,1.1,0],M(120,'door',0,130,190)],[F(ME,380,388,2.4,"smile",mx=330)],hl="CHỖ 1: GƯƠNG ĐỐI DIỆN CỬA CHÍNH")])
sp.append([S('khach',[["door",620,390,1.1,0],M(110,'door',0,130,190),["coins",650,250,420,300,6,15]],[],hl="THẾ PHẢN TÀI"),
 S('khach',[["door",620,390,1.1,0],M(110,'door',0,130,190),["coins",250,300,640,240,6,15],["arrow",250,150,560,150,"#d8302a"],["cross",540,260,.8]],[],hl="TÀI LỘC BỊ PHẢN RA NGOÀI")])
sp.append([S('cauthang',[["door",630,390,1.0,0],M(330,'stairs',0,120,170)],[],hl="CHỖ 2: GƯƠNG ĐỐI CẦU THANG"),
 S('cauthang',[M(330,'stairs',0,120,170),["glow",330,200,160,"255,230,150",.3]],[],cam=[1.3,330,230,0])])
sp.append([S('khach',[["door",420,390,1.3,0.3],["bubble",420,60,300,56,"Cửa là cái miệng",24]],[F(BN,200,388,2.5,"think")],hl="CỬA NHƯ CÁI MIỆNG"),
 S('cauthang',[["bubble",250,60,300,56,"Cầu thang là cái lưỡi",24]],[F(BA,500,388,2.5,"think",face=-1)],hl="CẦU THANG NHƯ CÁI LƯỠI"),
 S('khach',[["sofa",360,388,1.0]],[F(OG,200,388,2.6,"anger",talk=1),F(ME,540,388,2.6,"anger",face=-1,talk=1)],[["bubble",200,50,220,50,"Anh nói gì!",22],["bubble",540,50,220,50,"Em nói gì!",22]],hl="LỜI QUA TIẾNG LẠI")])
sp.append([S('khach',[["mside",110,300,170,1],["mside",610,300,170,-1],["bounce",126,594,150,290],["arrow",200,230,520,230,"#d8302a"],["arrow",520,260,200,260,"#d8302a"]],[],hl="CHỖ 3: HAI GƯƠNG ĐỐI NHAU")])
sp.append([S('khach',[["mside",110,300,170,1],["mside",610,300,170,-1],["bounce",126,594,150,290],["glow",360,220,200,"255,240,200",.4]],[],hl="ÁNH SÁNG PHẢN CHIẾU MÃI"),
 S('khach',[["sofa",360,388,1.0]],[F(BN,360,388,2.7,"doubt",talk=1)],hl="KHÓ GIỮ KHÍ YÊN ỔN")])
sp.append([S('ngudem',[["bed",230,330,1.3,{"dark":1}],M(560,'me',1)],[F(T,215,372,2.0,"fear")],hl="CHỖ 4: GƯƠNG ĐỐI GIƯỜNG"),
 S('ngu',[["bed",190,330,1.2],["painting",600,200,1.0]],[F(ME,420,388,2.6,"smile"),],[["bubble",420,60,260,50,"Treo cho tiện thôi mà",22]],hl="MẸ TREO VÌ KHÔNG BIẾT KIÊNG",cam=[1.1,420,230,0]),
 S('ngu',[["q",470,180,130]],[F(ME,260,388,2.8,"doubt")],hl="KHÔNG BIẾT ĐIỀU KIÊNG NÀY")])
sp.append([S('ngu',[["dressing",160,388,1.3],["plantpot",600,388,1.2]],[F(ME,380,388,2.6,"smile",talk=1)],hl="LÝ DO ĐỜI THƯỜNG")])
sp.append([S('ngudem',[["bed",230,330,1.3,{"dark":1}],["zzz",250,240],["lantern",600,100,1]],[F(T,215,372,1.9,"sad")],hl="BAN ĐÊM ÁNH SÁNG YẾU"),
 S('ngudem',[["bed",150,330,1.2,{"dark":1}],M(560,'me',1,130,190)],[F(T,170,372,1.9,"shock")],hl="NỬA TỈNH NỬA MÊ THẤY BÓNG MÌNH")])
sp.append([S('ngudem',[M(540,'me',1,140,200),["excl",360,120,1.0]],[F(T,200,388,2.4,"fear",jump=1)],hl="NGƯỜI NHẸ VÍA DỄ GIẬT MÌNH")])
sp.append([S('tho',[["altar",200,388,1.1],M(570,'altar',0,150,200),["incense",330,388,1]],[],hl="CHỖ 5: GƯƠNG ĐỐI BÀN THỜ")])
sp.append([S('tho',[["altar",250,388,1.1],["incense",440,388,1],["sparkle",360,260,8]],[F(BN,540,388,2.5,"smile",face=-1)],hl="BÀN THỜ LÀ NƠI TRANG NGHIÊM"),
 S('tho',[M(450,'altar',0,150,200),["cross",450,200,1.3]],[F(BN,200,388,2.7,"shock")],hl="THIẾU TÔN TRỌNG, TỐI KỴ")])
sp.append([S('bep',[M(540,'flame',0,150,200)],[F('vn_cook',300,388,2.5,"smile")],hl="CHỖ 6: GƯƠNG TRONG BẾP"),
 S('bep',[M(540,'flame',0,150,200),["glow",540,150,120,"255,150,60",.35]],[],cam=[1.4,540,230,0])])
sp.append([S('paper',[["glow",200,230,110,"255,120,40",.55],["txt","HỎA",200,250,64,"#ff8a3a"],["glow",520,230,110,"80,170,240",.5],["txt","THỦY",520,250,64,"#8ad0ff"]],[],hl="BẾP LÀ HỎA, GƯƠNG LÀ THỦY")])
sp.append([S('bep',[M(540,'flame',0,150,200)],[],hl="NHÂN ĐÔI NGỌN LỬA",cam=[1.3,540,220,0]),
 S('bep',[["glow",160,200,110,"255,150,60",.4]],[F('vn_cook',360,388,2.6,"sad")],hl="NGƯỜI XƯA SỢ HỎA VƯỢNG"),
 S('bep',[["pot",120,388,1.0]],[F(OG,260,388,2.5,"anger",talk=1),F(ME,500,388,2.5,"anger",face=-1,talk=1)],hl="DỄ NÓNG NẢY, CÃI VÃ")])
# ===== GÓC NHÌN (34-37) =====
sp.append([S('paper',[["mirror",150,200,70,90,'me',{"leg":False}],["mirror",360,200,70,90,'door',{"leg":False}],["mirror",570,200,70,90,'flame',{"leg":False}],["mirror",150,350,70,90,'altar',{"leg":False}],["mirror",360,350,70,90,'stairs',{"leg":False}],["mirror",570,350,70,90,'mirror',{"leg":False}]],[],hl="GÓC NHÌN NẾP XƯA"),
 S('paper',[["mirror",360,340,170,210,'mirror',{"leg":False}],["txt","NHÂN ĐÔI",360,80,44,"#ffd25a"]],[],hl="GƯƠNG NHÂN ĐÔI CÁI NÓ CHIẾU")])
sp.append([S('khach',[["door",250,390,1.0,0],M(520,'door',0,130,190)],[],hl="CHIẾU CỬA: NHÂN ĐÔI LỐI RA"),
 S('ngudem',[["bed",200,330,1.2,{"dark":1}],M(540,'me',1,130,190)],[],hl="CHIẾU GIƯỜNG: NHÂN ĐÔI BÓNG NGƯỜI"),
 S('bep',[M(540,'flame',0,150,200)],[],hl="CHIẾU BẾP: NHÂN ĐÔI LỬA"),
 S('tho',[["altar",230,388,1.1],M(540,'altar',0,150,200)],[],hl="CHIẾU BÀN THỜ: NHÂN ĐÔI NƠI TRANG NGHIÊM")])
sp.append([S('paper',[["txt","QUAN NIỆM",360,230,70,"#ffd25a"]],[],hl="ĐÂY LÀ QUAN NIỆM PHONG THỦY"),
 S('paper',[["cross",360,200,2.0],["txt","KẾT LUẬN KHOA HỌC",360,350,36,"#ffffff"]],[],hl="KHÔNG PHẢI KẾT LUẬN KHOA HỌC")])
sp.append([S('khach',[M(520,'plant',0,150,200),["plantpot",320,388,1.3],["tick",360,100,1.0]],[],hl="GƯƠNG ĐẶT ĐÚNG CHỖ LẠI TỐT"),
 S('khach',[["sofa",360,388,1.0]],[F(BA,260,388,2.5,"think",talk=1),F(ME,460,388,2.5,"think",face=-1)],hl="MỖI NHÀ TỰ CÂN NHẮC")])
# ===== GIẢI PHÁP (38-52): chỗ đặt gương vừa tiện vừa hợp phong thủy =====
sp.append([S('khach',[M(540,'empty',0,150,200),["q",360,130,100]],[F(ME,250,388,2.7,"think")],hl="GƯƠNG ĐẶT Ở ĐÂU CHO ĐÚNG?")])
sp.append([S('paper',[["mirror",360,330,200,230,'mirror',{"leg":False}],["q",360,80,70]],[],hl="QUAN TRỌNG LÀ GƯƠNG CHIẾU GÌ")])
sp.append([S('paper',[["mirror",190,340,130,170,'mirror',{"leg":False}],["sparkle",480,230,14],["txt","ĐÁNG NHÂN ĐÔI",480,290,38,"#ffd25a"]],[],hl="NHÂN ĐÔI THỨ ĐÁNG NHÂN ĐÔI"),
 S('paper',[["tick",360,200,2.0],["txt","CHIẾU ĐIỀU TỐT",360,370,40,"#ffffff"]],[])])
sp.append([S('khach2',[["dtable",300,388,2.0],M(560,'mirror',0,140,190)],[],hl="CHỖ 1: CẠNH BÀN ĂN")])
sp.append([S('khach2',[["dtable",260,388,2.4],M(540,'mirror',0,150,200),["sparkle",260,290,10]],[F(ME,440,388,2.4,"smile",face=-1)],hl="GƯƠNG CHIẾU MÂM CƠM: NHÂN ĐÔI ĐỒ ĂN"),
 S('khach2',[["dtable",260,388,2.4],["sparkle",260,290,14],["sparkle",330,270,10]],[],hl="NGHĨA LÀ NO ĐỦ",cam=[1.4,270,280,0])])
sp.append([S('khach2',[["dtable",260,388,1.8],M(560,'mirror',0,150,200),["glow",400,180,170,"255,240,190",.35]],[F(T,430,388,2.3,"smile",face=-1)],hl="PHÒNG ĂN SÁNG HƠN, TRÔNG RỘNG HƠN")])
sp.append([S('paper',[["txt","LỜI CHÚC",360,200,70,"#ffd25a"],["txt","KHÔNG PHẢI LỜI HỨA",360,330,40,"#ffffff"]],[],hl="NHÂN ĐÔI TÀI LỘC: KHÔNG CÓ CƠ SỞ"),
 S('khach2',[["dtable",420,388,1.8]],[F(BN,220,388,2.7,"think",talk=1)],hl="XEM NHƯ LỜI CHÚC")])
sp.append([S('sanvuon',[["plantpot",200,388,1.6],M(560,'plant',0,150,200)],[],hl="CHỖ 2: CÂY XANH, VƯỜN, BẦU TRỜI")])
sp.append([S('sanvuon',[M(540,'plant',0,170,220),["sparkle",360,260,12]],[F(BA,260,388,2.5,"smile")],hl="ĐÓN CẢNH ĐẸP VÀO NHÀ",cam=[1.15,450,230,0]),
 S('khach2',[M(560,'plant',0,150,200),["plantpot",620,388,1.4],["glow",360,170,180,"255,245,200",.35]],[F(T,200,388,2.3,"smile")],hl="PHÒNG SÁNG THÊM, MẮT DỄ CHỊU")])
# giải pháp 2
sp.append([S('khach2',[["door",250,390,1.0,0],M(560,'mirror',0,120,180),["tick",560,90,1.0]],[],hl="CHỖ 3: TƯỜNG BÊN CẠNH LỐI VÀO")])
sp.append([S('khach2',[["door",620,390,1.1,0],M(150,'mirror',0,120,180),["tick",150,90,1.0]],[F(T,380,388,2.6,"smile",mx=300,walk=1)],hl="HỢP VỚI NHÀ TÈO: SOI QUẦN ÁO RA CỬA"),
 S('khach',[["door",620,390,1.1,0],M(150,'mirror',0,120,180)],[F(ME,300,388,2.6,"smile"),],hl="KHÔNG ĐỐI THẲNG CỬA, KHÔNG PHẠM PHẢN TÀI")])
sp.append([S('ngu',[["bed",190,330,1.2],["dressing",560,388,1.3],["tick",560,110,.9]],[F(ME,380,388,2.5,"smile")],hl="CHỖ 4: PHÒNG NGỦ, BÀN PHẤN"),
 S('ngu',[["wardrobe",470,388,1.1,0],["bed",190,330,1.2]],[F(ME,330,388,2.4,"smile",talk=1)],hl="HOẶC GƯƠNG GẮN CÁNH TỦ")])
sp.append([S('ngu',[["wardrobe",470,388,1.1,1],["bed",190,330,1.2]],[F(ME,330,388,2.4,"smile",talk=1)],hl="BAN NGÀY SOI MẶC ĐỒ TIỆN"),
 S('ngudem',[["bed",230,330,1.3,{"dark":1}],["zzz",250,240],["tick",560,150,1.0]],[F(T,215,372,1.9,"smile")],hl="BAN ĐÊM ĐÓNG CÁNH TỦ, KHÔNG CÒN BÓNG LẠ")])
sp.append([S('paper',[["tick",360,190,1.8],["txt","HỢP PHONG THỦY = TIỆN NHẤT",360,340,40,"#ffd25a"]],[],hl="CHỖ HỢP PHONG THỦY LÀ CHỖ TIỆN NHẤT"),
 S('khach',[["sofa",240,388,1.0],M(560,'plant',0,140,190),["sparkle",360,260,10]],[],hl="SOI ĐƯỢC, SÁNG THÊM, RỘNG MẮT")])
sp.append([S('khach',[["sofa",360,388,1.0],M(560,'plant',0,140,190)],[F(ME,230,388,2.7,"smile",talk=1)],hl="NHÀ NHỎ KHÔNG PHẢI BỎ GƯƠNG"),
 S('khach',[M(540,'plant',0,140,190),["tick",540,90,1.0]],[F(OG,300,388,2.6,"smile",talk=1)],hl="CHỌN CHỖ CHIẾU THỨ ĐÁNG NHÂN ĐÔI")])
# ===== KẾT QUẢ (53-58) =====
sp.append([S('ngu',[["bed",190,330,1.2],["tick",360,100,1.0]],[F(ME,330,388,2.5,"smile"),F(BA,440,388,2.4,"smile",face=-1)],hl="KẾT QUẢ: MẸ CHUYỂN GƯƠNG RA LỐI VÀO"),
 S('khach',[["door",620,390,1.1,0],M(150,'mirror',0,120,180),["arrow",300,150,170,150,"#2a9a4a"]],[F(ME,380,388,2.5,"smile")]),
 S('ngudem',[["bed",230,330,1.3,{"dark":1}],["zzz",250,240],["lantern",600,100,1]],[F(T,215,372,1.9,"smile")],hl="TÈO NGỦ MỘT MẠCH ĐẾN SÁNG")])
sp.append([S('sang',[["sparkle",360,260,14],["mai",600,388,1.0]],[F(ME,300,388,2.6,"smile"),F(OG,430,388,2.6,"smile")],hl="ĐẶT ĐÚNG CHỖ, NHÀ SẼ KHÁC")])
sp.append([S('ngudem',[["bed",230,330,1.3,{"dark":1}],["zzz",250,240],["lantern",600,100,1]],[F(T,215,372,1.9,"smile")],hl="ĐÊM NGỦ KHÔNG CÒN BÓNG LẠ")])
sp.append([S('khach2',[["dtable",260,388,1.8],["glow",400,170,170,"255,240,190",.35],["sparkle",360,250,10]],[F(ME,430,388,2.5,"smile",face=-1)],hl="PHÒNG ĂN, PHÒNG KHÁCH SÁNG THÊM"),
 S('khach',[["sofa",300,388,1.0],M(560,'plant',0,140,190),["sparkle",360,260,10]],[F(T,200,388,2.1,"smile")])])
sp.append([S('khach',[["door",620,390,1.1,1]],[F(T,300,388,2.7,"smile",mx=380,walk=1)],hl="RA CỬA CÓ CHỖ SOI QUẦN ÁO"),
 S('khach',[M(130,'mirror',0,110,170),["sparkle",360,250,8]],[F(T,420,388,2.6,"smile")])])
sp.append([S('khach',[M(130,'plant',0,120,180),["sparkle",360,250,10]],[F(ME,300,388,2.5,"smile"),F(T,430,388,2.1,"smile",face=-1)],hl="NHÀ VẪN RỘNG NHỜ GƯƠNG"),
 S('sang',[["sparkle",360,260,12]],[F(BA,230,388,2.4,"smile"),F(ME,360,388,2.5,"smile"),F(T,490,388,2.0,"smile",face=-1)],hl="LÒNG YÊN HƠN, KHÔNG TỐN ĐỒNG NÀO")])
sp.append([S('khach',[M(540,'empty',0,140,190),["q",360,130,100]],[F(T,250,388,2.7,"doubt")],hl="NHÀ BẠN, GƯƠNG CHIẾU VÀO ĐÂU?")])
sp.append([S('khach',[["bubble",470,100,260,60,"Bình luận nhé!",24],["sparkle",360,300,8]],[F(ME,230,388,2.7,"smile",talk=1)],hl="BÌNH LUẬN SỐ CHỖ NHÀ BẠN TRÚNG")])
TARGET=[int(x) for x in open('t103_counts.txt').read().split()] if __import__('os').path.exists('t103_counts.txt') else None

def focus(sc):
    if sc.get("f"):return sc["f"][0][1]
    for o in sc.get("o",[]):
        if o[0]=="mirror":return o[1]
    return 360
def extra(sc,cam):
    c=copy.deepcopy(sc);fx=focus(sc);c.pop("hl",None);c["cam"]=[1.5,fx,230,0];return c
if TARGET:
    for i,n in enumerate(TARGET):
        while len(sp[i])>n:sp[i].pop()
        while len(sp[i])<n:sp[i].append(extra(sp[i][-1],[1.3,300,250,0]))

# cảnh liền kề giống hệt (bỏ cam, hl, post) thì đổi góc máy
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
json.dump(sp,open('specs/e103.json','w'),ensure_ascii=False)
print(len(sp),sum(len(x) for x in sp))
