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
[S(N,[["altar",540,388,1.0],["mai",110,388,1.0]],[F("vn_mom",270,388,2.4,"neutral",talk=1)]),
 S(N,[["broom",170,340,1,-.3,0],["altar",560,388,.9]],[F("vn_dad",370,388,2.3,"neutral",talk=1)],[["q",360,150,200]])],
[S('sanvuon',[["broom",130,350,1,.2,0],["mai",600,388,1.1]],[F("vn_grandma",320,388,2.3,"smile")],[T("BA NGÀY TẾT KHÔNG QUÉT",360,48,28)]),
 S('sanvuon',[["pile",560,386,1.3],["xacphao",430,370,200,24]],[F("vn_farmer",240,388,2.3,"neutral")],[["cross",560,250,1.1]])],
[S(N,[["altar",560,388,1.0]],[F("vn_grandpa",230,388,2.4,"neutral",talk=1)],[T("ÔNG BÀ DẶN VẬY",360,48,32)]),
 S('paper',[],[],[["q",360,215,260],T("VÌ SAO LẠI THẾ?",360,60,40,"#6a2a1c")])],
[S(N,[["broom",300,340,1,-.7,.5],["coins",430,300,640,360,6,15]],[F("vn_mom",170,388,2.3,"sad")],[T("QUÉT NHÀ = QUÉT MAY MẮN",360,48,28,"#ffd8a0")]),
 S(N,[["door",620,390,1.1,0],["coins",330,330,600,360,7,14]],[F("vn_dad",170,388,2.3,"sad")],[["arrow",360,300,560,350,"#d8302a"]])],
[S(N,[["mai",110,388,1.1],["sparkle",360,300,12],["lantern",630,90,1]],[F("vn_dadAo",330,388,2.3,"smile")],[T("LỘC MỚI VÀO NHÀ",360,48,32)]),
 S(N,[["pile",580,386,1.3],["glow",580,330,90,"255,220,120",.45]],[F("vn_grandma",220,388,2.3,"neutral")],[T("RÁC CŨNG LÀ CỦA QUÝ",360,48,30,"#ffe8a0")])],
[S('lake',[["glow",500,240,120,"180,210,255",.3]],[F("vn_trader",200,388,2.2,"smile"),F("vn_nhuyet",500,388,2.2,"smile",face=-1)],[T("CHUYỆN KỂ TRUNG QUỐC",360,50,30,"#ffe8a0")])],
[S('lake',[["ingot",600,380,1.2]],[F("vn_trader",250,388,2.3,"smile")],[T("ÔNG LÁI BUÔN",360,50,34,"#ffe8a0")]),
 S('room',[["coins",300,250,650,230,7,15],["ingot",580,380,1.2]],[F("vn_trader",200,388,2.2,"smile"),F("vn_nhuyet",420,388,2.1,"smile")],[T("LÀM ĂN PHÁT ĐẠT",360,50,32,"#f0d0a0")])],
[S('room',[["pile",580,386,1.3],["arrow",420,330,540,360,"#e8c050"]],[F("vn_nhuyet",300,388,2.1,"sad",mx=480)],[T("CÔ TRỐN VÀO ĐỐNG RÁC",360,50,28,"#ffe8a0")]),
 S('sanvuon',[["broom",150,350,1,.2,0],["pile",560,386,1.2],["arrow",300,320,520,360,"#d8302a"]],[F("vn_momLong",230,388,2.3,"neutral")],[T("VỢ ÔNG ĐEM ĐỔ ĐI",360,48,28,"#6a2a1c")]),
 S('room',[["pile",360,386,1.4],["dust",300,330,12],["coins",300,250,650,230,7,15]],[F("vn_trader",160,388,2.2,"sad")],[T("NHÀ NGHÈO DẦN",360,50,34,"#f0d0a0")],["#c8b8a0","#a89880"])],
[S('night',[["rubglow",360,386,1.5]],[],[T("CÔ HẦU CHÍNH LÀ THẦN TÀI",360,50,28,"#ffe8a0")]),
 S('room',[["pile",580,386,1.3],["glow",580,330,80,"255,210,90",.4]],[F("vn_grandma",200,388,2.3,"neutral")],[["tick",600,170,1.1]],["#4a3a32","#2a2018"])],
[S(N,[["broom",560,350,1.4,-.1,0],["mai",110,388,1.0]],[F("vn_grandpa",270,388,2.2,"neutral")],[T("CHUYỆN CÁI CHỔI",360,48,34)]),
 S('paper',[["broom",360,300,2,0,0]],[],[T("SỰ TÍCH CÁI CHỔI",360,60,38,"#6a2a1c")])],
[S('heaven',[["glow",360,200,150,"255,240,200",.35],["pot",550,388,1.1]],[F("vn_cook",250,388,2.3,"neutral")],[T("BÀ ĐẦU BẾP TRÊN TRỜI",360,50,30,"#fff2c8")]),
 S('heaven',[["glow",360,150,160,"255,230,150",.4]],[F("vn_jade",360,388,2.3,"sad"),F("vn_cook",600,388,2.1,"sad",face=-1)],[T("BỊ ĐÀY XUỐNG TRẦN QUÉT NHÀ",360,50,26,"#fff2c8")])],
[S('heaven',[["glow",360,150,160,"255,230,150",.4]],[F("vn_jade",360,388,2.3,"smile")],[T("NGỌC HOÀNG THƯƠNG TÌNH",360,50,30,"#fff2c8")]),
 S(N,[["calendar",250,150,1.0,"MÙNG 1 – 2 – 3"],["broom",560,350,1,-.3,0],["zzz",600,290,1]],[F("vn_mom",420,388,2.2,"smile",face=-1)],[]),
 S(N,[["altar",560,388,1.0],["broom",150,350,1,.15,0],["zzz",230,300,1]],[F("vn_grandma",360,388,2.2,"smile")],[T("TẾT LÀ LÚC CHỔI ĐƯỢC NGHỈ",360,48,26)])],
[S('paper',[],[],[T("CÙNG MỘT Ý",360,60,40,"#6a2a1c"),["txt","ĐỪNG COI THƯỜNG",360,150,34,"#8a3a22"],["txt","THỨ NHỎ BÉ",360,205,34,"#8a3a22"]]),
 S(N,[["pile",600,386,1.0],["broom",150,350,1,.2,0]],[F("vn_grandpa",360,388,2.2,"smile")],[T("ĐỐNG RÁC · CÁI CHỔI",360,48,30)]),
 S('sanvuon',[["mai",100,388,1.1],["sparkle",360,260,10]],[F("vn_mom",300,388,2.2,"smile"),F("vn_kid",470,388,1.8,"smile",face=-1)],[])],
[S(N,[["broom",160,340,1,.2,0],["zzz",250,290,1],["mai",600,388,1.0]],[F("vn_dad",360,388,2.3,"smile",talk=1)],[T("BA NGÀY KHÔNG QUÉT DỌN",360,48,28)]),
 S('sanvuon',[["table",560,388,260],["mai",110,388,1.0]],[F("vn_grandma",230,388,2.1,"smile"),F("vn_kid",400,388,1.8,"smile")],[T("MỘT KỲ NGHỈ CHO CẢ NHÀ",360,48,28,"#6a2a1c")])],
[S('day',[["calendar",360,170,1.2,"MÙNG BA MỚI ĐỔ"]],[],[T("BÂY GIỜ",360,50,36,"#6a2a1c")]),
 S(N,[["pile",620,386,.9],["arrow",260,330,540,360,"#d8302a"],["broom",300,340,1,-.5,.4]],[F("vn_mom",180,388,2.3,"smile")],[T("GOM RÁC VÀO MỘT GÓC",360,48,30)])],
[S(N,[["altar",560,388,1.0],["mai",110,388,1.0]],[F("vn_dadAo",300,388,2.3,"smile")],[T("GIỮ NẾP XƯA",360,48,34)]),
 S(N,[["sparkle",360,260,12],["mai",600,388,1.0]],[F("vn_mom",230,388,2.2,"smile"),F("vn_girl",420,388,1.8,"smile",face=-1)],[T("GIỮ NHÀ SẠCH",360,48,34)])],
[S('sanvuon',[["mai",90,388,1.0]],[F("vn_grandpa",230,388,2.1,"smile"),F("vn_mom",400,388,2.2,"smile"),F("vn_girl",560,388,1.8,"smile")],[T("NHÀ BẠN THÌ SAO?",360,48,34,"#6a2a1c")]),
 S('paper',[],[],[["q",360,215,250],T("KIÊNG HAY VẪN QUÉT?",360,60,38,"#6a2a1c")])],
[S(N,[["hand",360,230,1.4],["sparkle",360,300,8]],[F("vn_mom",180,388,2.2,"smile",talk=1)],[T("BÌNH LUẬN CHO MÌNH BIẾT",360,48,30)])],
]
import json
json.dump(sp,open('specs/e102.json','w'),ensure_ascii=False)
print(len(sp),sum(len(x) for x in sp))
