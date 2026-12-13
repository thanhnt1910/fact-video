import json
def S(bg,o=None,f=None,post=None,c=None):
    d={"pt":1,"bg":bg}
    if o:d["o"]=o
    if f:d["f"]=f
    if post:d["post"]=post
    if c:d["c"]=c
    return d
def T(s,x=360,y=48,sz=32,col="#fff2c8"):return ["txt",s,x,y,sz,col]
N='nhaviet';L=lambda x,y=388,s=2.2,e='neutral',**k:[x,y,s,e,k]
def F(c,x,y,s,e,**k):return [c,x,y,s,e,k]
sp=[
# 0 Nhà bạn có kiêng quét nhà không
[S(N,[["altar",520,388,1.0],["mai",110,388,1.0]],[F("vn_mom",250,388,2.3,"neutral",talk=1)]),
 S(N,[["broom",180,340,1,-0.3,0],["altar",560,388,.9]],[F("vn_dad",360,388,2.2,"neutral",talk=1)],[["q",360,150,200]])],
# 1 Nhiều gia đình không quét ba ngày Tết
[S('sanvuon',[["broom",120,350,1,.2,0],["mai",600,388,1.1]],[F("vn_grandma",300,388,2.2,"smile")],[T("MÙNG 1 · MÙNG 2 · MÙNG 3",360,48,30)]),
 S('sanvuon',[["pile",560,386,1.3],["xacphao",430,370,200,24]],[F("vn_farmer",230,388,2.2,"neutral")],[["cross",560,250,1.1]])],
# 2 dọn sạch trước giao thừa
[S('dem',[["lantern",90,80,1],["lantern",630,80,1],["broom",520,340,1,-.4,0],["dust",300,340,12]],[F("vn_mom",300,388,2.3,"smile")],[T("TRƯỚC GIAO THỪA",360,48,32)])],
# 3 vì sao
[S('paper',[],[],[["q",360,215,260],T("VÌ SAO?",360,60,44,"#6a2a1c")])],
# 4 quan niệm dân gian
[S(N,[["altar",560,388,1.0]],[F("vn_grandpa",230,388,2.3,"neutral",talk=1)],[T("QUAN NIỆM DÂN GIAN",360,48,32)]),
 S(N,[["mai",600,388,1.0],["lantern",110,90,1]],[F("vn_grandma",300,388,2.2,"smile",talk=1)],[["bubble",430,110,230,70,"Quét nhà là quét lộc!",22]])],
# 5 quét nhà = quét tài lộc
[S(N,[["broom",300,340,1,-.7,.5],["coins",430,300,640,360,6,15]],[F("vn_mom",170,388,2.2,"sad")],[T("QUÉT NHÀ = QUÉT TÀI LỘC",360,48,30,"#ffd8a0")]),
 S(N,[["door",620,390,1.1,0],["coins",330,330,600,360,7,14]],[F("vn_dad",170,388,2.2,"sad")],[["arrow",360,300,560,350,"#d8302a"]])],
# 6 Sơn Nam Nam Bộ xác pháo
[S('paper',[["book",360,215,1.6,"NAM BỘ XƯA VÀ NAY"]],[],[T("SƠN NAM",360,50,34,"#6a2a1c")]),
 S('sanvuon',[["xacphao",90,360,540,70],["broom",640,360,1,.3,0]],[F("vn_farmer",260,388,2.3,"neutral")],[T("SÂN ĐẦY XÁC PHÁO",360,48,30,"#6a2a1c")]),
 S('sanvuon',[["xacphao",90,360,540,70]],[F("vn_grandpa",200,388,2.2,"neutral"),F("vn_mom",500,388,2.2,"smile",face=-1)],[["cross",360,160,1.1]])],
# 7 Sưu thần ký
[S('paper',[["book",360,215,1.6,"SƯU THẦN KÝ"]],[],[T("CHUYỆN KỂ TRUNG QUỐC",360,50,32,"#6a2a1c")]),
 S('lake',[["glow",500,240,120,"180,210,255",.3]],[F("vn_trader",200,388,2.1,"smile"),F("vn_nhuyet",500,388,2.1,"smile",face=-1)],[T("NÀNG HẦU NHƯ NGUYỆT",360,50,30,"#ffe8a0")]),
 S('room',[["coins",300,250,650,230,7,15],["ingot",600,380,1.2]],[F("vn_trader",200,388,2.1,"smile")],[T("NHÀ GIÀU LÊN",360,50,36,"#f0d0a0")])],
# 8 Tết đánh nàng, vào đống rác
[S('room',[["lantern",90,80,1],["lantern",630,80,1]],[F("vn_trader",230,388,2.2,"sad"),F("vn_nhuyet",500,388,2.1,"sad",face=-1)],[T("ĐẾN NGÀY TẾT",360,50,34,"#ffe8a0")]),
 S('room',[["pile",580,386,1.3],["arrow",420,330,540,360,"#e8c050"]],[F("vn_nhuyet",300,388,2.1,"sad",mx=480)],[]),
 S('room',[["pile",360,386,1.4],["dust",300,330,12],["coins",300,250,650,230,7,15]],[F("vn_trader",160,388,2.2,"sad")],[T("BUÔN BÁN SA SÚT",360,50,34,"#f0d0a0")],["#c8b8a0","#a89880"])],
# 9 thần tài trốn trong rác
[S('night',[["rubglow",360,386,1.5]],[],[T("THẦN TÀI TRỐN TRONG RÁC",360,50,30,"#ffe8a0")]),
 S('room',[["pile",580,386,1.3],["glow",580,330,80,"255,210,90",.4],["broom",250,340,1,-.7,.4]],[F("vn_grandma",170,388,2.2,"neutral")],[["cross",360,200,1.1]])],
# 10 Sự tích cái chổi
[S('paper',[["book",360,215,1.6,"SỰ TÍCH CÁI CHỔI"]],[["broom",560,340,1.2,0,0]],[T("TRUYỆN DÂN GIAN VIỆT",360,50,32,"#6a2a1c")])],
# 11 bà đầu bếp
[S('heaven',[["glow",360,200,150,"255,240,200",.35],["pot",550,388,1.1]],[F("vn_cook",250,388,2.2,"neutral")],[T("BÀ ĐẦU BẾP TRÊN TRỜI",360,50,30,"#fff2c8")]),
 S('heaven',[["horse",560,388,.8,-1]],[F("vn_cook",200,388,2.2,"smile"),F("vn_groom",380,388,2.1,"smile",face=-1)],[T("LÉN MANG THỨC ĂN",360,50,32,"#fff2c8")]),
 S('heaven',[["glow",360,150,160,"255,230,150",.4]],[F("vn_jade",360,388,2.3,"sad"),F("vn_cook",600,388,2.0,"sad",face=-1)],[T("NGỌC HOÀNG ĐÀY XUỐNG TRẦN",360,50,28,"#fff2c8")])],
# 12 cho nghỉ ba ngày Tết
[S(N,[["broom",160,340,1,.2,0],["altar",560,388,1.0]],[F("vn_grandma",350,388,2.2,"smile")],[T("NGHỈ BA NGÀY TẾT",360,48,32)]),
 S(N,[["calendar",250,150,1.0,"MÙNG 1 – 2 – 3"],["broom",560,350,1,-.3,0],["zzz",600,290,1]],[F("vn_mom",400,388,2.1,"smile",face=-1)],[])],
# 13 Phạm Đình Hải thờ thổ thần
[S('paper',[["book",360,215,1.6,"PHẠM ĐÌNH HẢI"]],[],[T("NHÀ NGHIÊN CỨU",360,50,32,"#6a2a1c")]),
 S(N,[["shrine",560,388,1.0]],[F("vn_grandpa",250,388,2.2,"neutral",talk=1)],[T("THỜ THỔ THẦN",360,48,34)])],
# 14 tiểu thần tài bốn góc
[S('room',[["glow",110,330,60,"255,220,120",.5],["glow",610,330,60,"255,220,120",.5],["glow",360,360,60,"255,220,120",.5]],[],[T("BỐN GÓC VÀ GIỮA NHÀ",360,50,32,"#ffe8a0")],["#4a3a32","#2a2018"]),
 S('room',[["deity",180,388,1.2],["zzz",260,300,1]],[],[T("THÍCH YÊN TĨNH",360,50,34,"#ffe8a0")],["#4a3a32","#2a2018"]),
 S(N,[["broom",300,340,1,-.7,.5],["glow",560,330,90,"255,220,120",.4]],[F("vn_mom",170,388,2.2,"sad")],[["tick",600,160,1.2]])],
# 15 khởi đầu trọn vẹn
[S(N,[["banhchung",560,360,.9],["sparkle",360,300,10],["mai",110,388,1.0]],[F("vn_dadAo",300,388,2.2,"smile")],[T("MỘT KHỞI ĐẦU TRỌN VẸN",360,48,30)]),
 S('sanvuon',[["sparkle",360,250,12],["mai",600,388,1.2]],[F("vn_grandpa",200,388,2.2,"smile"),F("vn_kid",420,388,1.8,"smile",face=-1)],[])],
# 16 ngày nay
[S('day',[["calendar",360,170,1.2,"CHỈ KIÊNG MÙNG MỘT"]],[],[T("NGÀY NAY",360,50,36,"#6a2a1c")]),
 S(N,[["pile",600,386,.8],["arrow",260,330,540,360,"#d8302a"],["broom",300,340,1,-.5,.4]],[F("vn_mom",180,388,2.2,"smile")],[T("GOM RÁC VÀO MỘT GÓC",360,48,30)]),
 S(N,[["pile",620,386,.9],["calendar",250,150,.9,"1–2 NGÀY SAU MỚI ĐỔ"]],[F("vn_dad",160,388,2.2,"smile")],[])],
# 17 miền Nam mất chổi
[S(N,[["broom",420,350,1.2,-.2,0],["cross",420,260,1.1]],[F("vn_nam",200,388,2.2,"sad")],[T("MIỀN NAM: KIÊNG MẤT CHỔI",360,48,28)]),
 S('night',[["door",610,390,1.1,0],["lantern",90,80,1]],[F("vn_grandma",300,388,2.2,"sad")],[T("CẢ NĂM DỄ BỊ TRỘM",360,48,30,"#ffe8a0")])],
# 18 rác chất đống không tốt vệ sinh
[S(N,[["pile",400,386,1.6],["dust",300,330,12]],[F("vn_scholar",180,388,2.2,"neutral",talk=1)],[T("RÁC CHẤT ĐỐNG",360,48,32)]),
 S(N,[["pile",470,386,1.6],["cross",470,230,1.1]],[F("vn_scholar",220,388,2.2,"neutral")],[["bubble",330,110,250,70,"Rác chất đống ba ngày...",22]])],
# 19 nhiều lớp giải thích
[S('paper',[],[],[T("NHIỀU LỚP GIẢI THÍCH",360,60,36,"#6a2a1c"),["txt","TÀI LỘC",360,140,30,"#8a3a22"],["txt","THẦN LINH",360,200,30,"#8a3a22"],["txt","CHUYỆN KỂ",360,260,30,"#8a3a22"],["txt","NẾP NHÀ",360,320,30,"#8a3a22"]]),
 S(N,[["altar",560,388,1.0]],[F("vn_grandma",250,388,2.2,"smile",talk=1)],[]),
 S('sanvuon',[["mai",100,388,1.1],["sparkle",360,260,10]],[F("vn_mom",300,388,2.2,"smile"),F("vn_kid",470,388,1.8,"smile",face=-1)],[])],
# 20 mỗi nhà giữ theo cách riêng
[S('sanvuon',[["mai",90,388,1.0]],[F("vn_grandpa",230,388,2.0,"smile"),F("vn_mom",400,388,2.1,"smile"),F("vn_girl",560,388,1.8,"smile")],[T("MỖI NHÀ MỘT CÁCH",360,48,32,"#6a2a1c")])],
# 21 còn nhà bạn
[S(N,[["broom",160,340,1,.2,0],["mai",600,388,1.0]],[F("vn_dad",350,388,2.3,"smile",talk=1)],[T("NHÀ BẠN THÌ SAO?",360,48,34)]),
 S('paper',[],[],[["q",360,215,250],T("KIÊNG HAY VẪN QUÉT?",360,60,38,"#6a2a1c")])],
# 22 bình luận
[S(N,[["hand",360,230,1.4],["sparkle",360,300,8]],[F("vn_mom",180,388,2.2,"smile",talk=1)],[T("BÌNH LUẬN CHO MÌNH BIẾT",360,48,30)])],
]
json.dump(sp,open('specs/e102.json','w'),ensure_ascii=False)
print(len(sp),sum(len(x) for x in sp))
