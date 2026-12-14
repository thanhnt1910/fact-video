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
[S(N,[["mai",90,388,1.1],["lantern",620,90,1],["dust",330,360,14],["broom",385,335,1.3,-.5,.4]],[F("vn_kid",300,388,2.6,"smile")],[T("MÙNG MỘT TẾT",360,48,34)]),
 dict(S(N,[["altar",570,388,.9],["dust",230,360,16],["broom",260,330,1.5,-.55,.45]],[F("vn_kid",330,388,3.0,"smile")],[]),cam=[1.18,330,250,0])],
[S(N,[["altar",90,388,.8],["excl",470,170,1.0],["broom",335,335,1.3,-.5,.4]],[F("vn_kid",240,388,2.7,"smile"),F("vn_mom",660,388,2.6,"shock",face=-1,mx=520)],[]),
 dict(S(N,[["flash","#ff3a2a"],["rays",360,210,190],["broom",150,335,1.3,-.8,.2]],[F("vn_kid",190,388,2.9,"fear",jump=1),F("vn_mom",500,388,3.1,"shout",face=-1)],[["shout",350,92,80,"ĐỪNG QUÉT!"]]),cam=[1.12,360,220,0])],
[S(N,[["broom",600,360,1.1,.4,0],["mai",110,388,1.1]],[F("vn_grandma",330,388,2.7,"smile",talk=1)],[T("BA NGÀY TẾT: CẤT CHỔI",360,48,28)]),
 S('sanvuon',[["pile",560,386,1.3],["xacphao",430,370,200,24]],[F("vn_farmer",240,388,2.6,"think")],[["cross",560,250,1.1]])],
[S(N,[["altar",560,388,1.0]],[F("vn_grandpa",230,388,2.7,"doubt",talk=1)],[T("ÔNG BÀ DẶN VẬY",360,48,32)]),
 S('paper',[],[],[["q",360,215,260],T("VÌ SAO LẠI THẾ?",360,60,40,"#6a2a1c")])],
[dict(S(N,[["broom",300,340,1,-.7,.5],["coins",430,300,640,360,6,15]],[F("vn_mom",170,388,2.7,"sad")],[T("QUÉT NHÀ = QUÉT MAY MẮN",360,48,28,"#ffd8a0")]),cam=[1.1,200,250,0]),
 S(N,[["door",620,390,1.1,0],["coins",330,330,600,360,7,14]],[F("vn_dad",170,388,2.7,"sad")],[["arrow",360,300,560,350,"#d8302a"]])],
[S(N,[["mai",110,388,1.1],["sparkle",360,300,12],["lantern",630,90,1]],[F("vn_dadAo",330,388,2.7,"smile")],[T("LỘC MỚI VÀO NHÀ",360,48,32)]),
 S(N,[["pile",580,386,1.3],["glow",580,330,90,"255,220,120",.45]],[F("vn_grandma",220,388,2.7,"think")],[T("RÁC CŨNG LÀ CỦA QUÝ",360,48,30,"#ffe8a0")])],
[S('dem',[["lantern",90,90,1],["lantern",630,90,1],["broom",250,330,1.2,-.3,.45],["dust",300,350,12]],[F("vn_mom",330,388,2.6,"smile",talk=1)],[T("DỌN SẠCH TRƯỚC GIAO THỪA",360,48,26,"#ffe8a0")]),
 S('dem',[["sparkle",360,300,14],["mai",110,388,1.1]],[F("vn_dad",280,388,2.6,"smile"),F("vn_kid",470,388,2.2,"smile",face=-1)],[T("NHÀ SẠCH ĐÓN TẾT",360,48,30,"#ffe8a0")])],
[S('paper',[["broom",360,300,2,0,0]],[],[T("SỰ TÍCH CÁI CHỔI",360,60,38,"#6a2a1c")])],
[S('heaven',[["glow",360,200,150,"255,240,200",.35],["pot",550,388,1.1]],[F("vn_cook",250,388,2.7,"fear")],[T("BÀ ĐẦU BẾP TRÊN TRỜI",360,50,30,"#fff2c8")]),
 dict(S('heaven',[["glow",360,150,160,"255,230,150",.4]],[F("vn_jade",360,388,2.7,"anger"),F("vn_cook",600,388,2.4,"sad",face=-1)],[T("BỊ ĐÀY XUỐNG TRẦN QUÉT NHÀ",360,50,26,"#fff2c8")]),cam=[1.1,360,230,0])],
[S('heaven',[["glow",360,150,160,"255,230,150",.4]],[F("vn_jade",360,388,2.7,"smile")],[T("NGỌC HOÀNG THƯƠNG TÌNH",360,50,30,"#fff2c8")]),
 S(N,[["calendar",250,150,1.0,"MÙNG 1 – 2 – 3"],["broom",160,350,1,.15,0],["zzz",230,300,1]],[F("vn_grandma",420,388,2.6,"smile",face=-1)],[T("CHỔI ĐƯỢC NGHỈ",360,48,30)])],
[dict(S(N,[["altar",90,388,.8]],[F("vn_grandpa",300,388,2.9,"think")],[["bubble",460,110,240,70,"Cổ tích thôi...",22]]),cam=[1.12,300,220,0]),
 S(N,[["mai",600,388,1.0],["excl",360,150,.8]],[F("vn_grandpa",300,388,2.7,"smile",talk=1)],[T("NHƯNG CÓ Ý ĐỜI THƯỜNG",360,48,28)])],
[dict(S(N,[["dust",330,350,16],["broom",345,335,1.3,-.5,.5]],[F("vn_mom",250,388,2.7,"sad")],[T("QUANH NĂM QUÉT DỌN",360,48,30)]),cam=[1.12,250,230,0]),
 S(N,[["calendar",420,150,1.0,"365 NGÀY"],["dust",230,350,10]],[F("vn_mom",200,388,2.7,"sad")],[])],
[S(N,[["zzz",560,300,1],["mai",110,388,1.1]],[F("vn_mom",330,388,2.6,"smile")],[T("BA NGÀY ĐƯỢC NGHỈ",360,48,30)]),
 S('sanvuon',[["table",560,388,260],["sparkle",360,270,10]],[F("vn_dad",200,388,2.5,"smile"),F("vn_grandma",360,388,2.4,"smile"),F("vn_kid",470,388,2.0,"smile",face=-1)],[T("KỲ NGHỈ CHO CẢ NHÀ",360,48,28,"#6a2a1c")])],
[S(N,[["pile",620,386,.9],["arrow",260,330,540,360,"#d8302a"],["broom",300,340,1,-.5,.4]],[F("vn_mom",180,388,2.7,"smile")],[T("GOM RÁC VÀO MỘT GÓC",360,48,30)]),
 S('day',[["calendar",360,170,1.2,"MÙNG BA MỚI ĐỔ"]],[F("vn_dad",600,388,2.5,"smile",face=-1)],[T("BÂY GIỜ",360,50,36,"#6a2a1c")])],
[S(N,[["sparkle",360,260,12],["mai",600,388,1.0],["altar",90,388,.8]],[F("vn_dad",240,388,2.4,"smile"),F("vn_mom",360,388,2.5,"smile"),F("vn_kid",470,388,2.0,"smile",face=-1)],[T("VỪA GIỮ NẾP, VỪA SẠCH NHÀ",360,48,26)])],
[S(N,[["mai",600,388,1.0],["broom",150,340,1,.2,0]],[F("vn_dad",350,388,2.8,"doubt",talk=1)],[T("KIÊNG HAY VẪN QUÉT?",360,48,32)])],
[S(N,[["hand",360,230,1.4],["sparkle",360,300,8]],[F("vn_mom",180,388,2.7,"smile",talk=1)],[T("BÌNH LUẬN CHO MÌNH BIẾT",360,48,30)])],
]
import json
json.dump(sp,open('specs/e102.json','w'),ensure_ascii=False)
print(len(sp),sum(len(x) for x in sp))
