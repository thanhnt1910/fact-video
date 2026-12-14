import json
def S(bg,o=None,f=None,post=None,hl=None,cam=None):
    d={"pt":1,"bg":bg}
    if o:d["o"]=o
    if f:d["f"]=f
    if post:d["post"]=post
    if hl:d["hl"]=hl
    if cam:d["cam"]=cam
    return d
def F(c,x,y,s,e,**k):return [c,x,y,s,e,k]
N='nhaviet'
sp=[
[S(N,[["mai",90,388,1.1],["lantern",620,90,1],["dust",330,360,14],["broom",385,335,1.3,-.5,.4]],[F("vn_kid",300,388,2.6,"smile")],hl="SÁNG MÙNG MỘT TẾT"),
 S(N,[["dust",300,360,22],["broom",400,335,1.5,-.5,.5],["altar",100,388,.8]],[F("vn_kid",290,388,3.1,"smile")],cam=[1.25,300,260,0])],
[S(N,[["altar",90,388,.8],["excl",470,170,1.0],["broom",335,335,1.3,-.5,.4]],[F("vn_kid",240,388,2.7,"smile"),F("vn_mom",660,388,2.6,"shock",face=-1,mx=520)],hl="MẸ BƯỚC VÀO, GIẬT MÌNH"),
 S('khach',[["flash","#ff3a2a"],["rays",360,210,190],["broom",150,335,1.3,-.8,.2]],[F("vn_kid",190,388,2.9,"fear",jump=1),F("vn_mom",500,388,3.1,"shout",face=-1)],[["shout",350,92,80,"ĐỪNG QUÉT!"]],hl="ĐIỀU KIÊNG ĐẦU NĂM",cam=[1.1,360,220,0])],
[S('pho',[["broom",600,360,1.1,.4,0],["mai",110,388,1.1]],[F("vn_grandma",330,388,2.6,"smile",talk=1)],hl="TỤC VIỆT: BA NGÀY KIÊNG QUÉT NHÀ"),
 S('sanvuon',[["pile",560,386,1.3],["xacphao",430,370,200,24],["cross",560,250,1.1]],[F("vn_farmer",240,388,2.6,"think")],hl="KHÔNG ĐỔ RÁC")],
[S(N,[["altar",560,388,1.0]],[F("vn_grandpa",230,388,2.7,"doubt",talk=1)],hl="ÔNG BÀ DẶN VẬY"),
 S('paper',[["q",360,225,260]],[],hl="VÌ SAO LẠI THẾ?")],
[S('khach',[["broom",300,340,1,-.7,.5],["coins",430,300,640,360,6,15],["sofa",600,388,1.0]],[F("vn_mom",170,388,2.6,"sad")],hl="QUÉT NHÀ = QUÉT MAY MẮN",cam=[1.1,200,250,0]),
 S('sanvuon',[["door",620,390,1.1,0],["coins",330,330,600,360,7,14],["arrow",360,300,560,350,"#d8302a"]],[F("vn_dad",170,388,2.6,"sad")])],
[S('pho',[["lixi",580,250,1.2],["sparkle",360,300,12],["mai",110,388,1.1]],[F("vn_dadAo",330,388,2.6,"smile")],hl="LỘC MỚI VÀO NHÀ"),
 S('bep',[["pile",560,386,1.3],["glow",560,330,90,"255,220,120",.45]],[F("vn_grandma",300,388,2.6,"think")],hl="RÁC TẾT = CỦA QUÝ")],
[S('paper',[["broom",360,300,2,0,0]],[],hl="SỰ TÍCH CÁI CHỔI")],
[S('heaven',[["glow",360,200,150,"255,240,200",.35],["pot",550,388,1.1]],[F("vn_cook",250,388,2.6,"fear")],hl="BÀ ĐẦU BẾP TRÊN TRỜI"),
 S('heaven',[["fall",420,40,330,.3],["rain",0,0,0]],[F("vn_cook",250,388,2.4,"sad")],hl="BỊ ĐÀY XUỐNG TRẦN LÀM CHỔI")],
[S('triều',[["glow",360,150,160,"255,230,150",.4]],[F("vn_jade",360,388,2.6,"smile")],hl="NGỌC HOÀNG THƯƠNG TÌNH",cam=[1.1,360,230,0]),
 S('sang',[["calendar",250,150,1.0,"MÙNG 1 – 2 – 3"],["broom",160,350,1,.15,0],["zzz",230,300,1]],[F("vn_grandma",440,388,2.6,"smile",face=-1)],hl="BA NGÀY CHỔI ĐƯỢC NGHỈ")],
[S('khach',[["teatable",420,388,1.1]],[F("vn_grandpa",260,388,2.8,"think")],[["bubble",460,110,240,70,"Cổ tích thôi...",22]],hl="NGHE NHƯ CỔ TÍCH",cam=[1.12,260,230,0]),
 S(N,[["mai",600,388,1.0],["excl",360,150,.8]],[F("vn_grandpa",300,388,2.7,"smile",talk=1)],hl="NHƯNG CÓ Ý ĐỜI THƯỜNG")],
[S('bep',[["dust",230,350,10],["broom",330,335,1.3,-.5,.5]],[F("vn_mom",230,388,2.6,"sad")],hl="QUANH NĂM QUÉT DỌN",cam=[1.1,230,240,0]),
 S('sanvuon',[["dust",330,350,14],["broom",420,335,1.3,-.5,.5]],[F("vn_nam",320,388,2.7,"sad")])],
[S('khach',[["sofa",430,388,1.0],["teatable",230,388,1.0],["zzz",600,300,1]],[F("vn_dad",330,388,2.5,"smile"),F("vn_grandma",500,388,2.4,"smile",face=-1)],hl="KỲ NGHỈ BA NGÀY"),
 S('cong',[["lixi",300,260,1.0],["mai",600,388,1.1],["sparkle",360,280,10]],[F("vn_mom",230,388,2.6,"smile"),F("vn_girl",430,388,2.2,"smile",face=-1)],hl="CẢ NHÀ ĐƯỢC NGHỈ")],
[S('paper',[["sparkle",360,260,14]],[],[["excl",360,250,1.6]],hl="ĐIỂM THÚ VỊ")],
[S(N,[["altar",90,388,.8]],[F("vn_scholar",350,388,2.7,"think",talk=1)],[["bubble",470,110,260,70,"Không cấm dọn nhà",22]],hl="KHÔNG CẤM DỌN NHÀ"),
 S('sanvuon',[["door",600,390,1.1,0],["pile",300,386,1.1],["arrow",300,330,520,350,"#d8302a"],["cross",420,250,1.0]],[F("vn_dad",180,388,2.6,"doubt")],hl="KIÊNG ĐEM RÁC RA KHỎI NHÀ")],
[S('dem',[["lantern",90,90,1],["lantern",630,90,1],["broom",250,330,1.2,-.3,.45],["dust",300,350,12]],[F("vn_momLong",330,388,2.6,"smile",talk=1)],hl="DỌN SẠCH TRƯỚC GIAO THỪA"),
 S('khach',[["pile",600,388,1.0],["calendar",250,150,.9,"ĐẾN MÙNG BA"]],[F("vn_grandma",420,388,2.5,"smile",face=-1)],hl="GIỮ RÁC ĐẾN MÙNG BA")],
[S(N,[["door",620,390,1.1,0],["coins",300,300,300,300,5,15],["sparkle",360,280,12]],[F("vn_dadAo",250,388,2.6,"smile")],hl="KIÊNG TIỄN LỘC ĐI"),
 S('sang',[["sparkle",360,260,14],["mai",600,388,1.0]],[F("vn_dad",230,388,2.4,"smile"),F("vn_mom",360,388,2.5,"smile"),F("vn_kid",470,388,2.0,"smile",face=-1)],hl="KHÔNG KIÊNG SẠCH SẼ")],
[S('khach',[["sofa",300,388,1.0]],[F("vn_grandma",330,388,2.5,"smile",talk=1),F("vn_girl",470,388,2.1,"smile",face=-1),F("vn_kid",190,388,2.0,"smile")],hl="CHUYỆN KỂ GIÚP DỄ NHỚ"),
 S('bep',[["pot",560,388,1.0]],[F("vn_cook",300,388,2.6,"smile",talk=1)],hl="CÂU CHUYỆN BÀ ĐẦU BẾP")],
[S('paper',[["q",460,230,170]],[F("vn_scholar",230,388,2.7,"doubt")],hl="LỜI DẶN KHÔ KHAN = DỄ QUÊN"),
 S('bep',[["broom",160,345,1.2,.2,0],["sparkle",360,280,10]],[F("vn_grandma",300,388,2.5,"smile",talk=1),F("vn_girl",470,388,2.1,"shock",face=-1)],hl="CÒN CHUYỆN KỂ THÌ NHỚ"),
 S('cong',[["sparkle",360,260,12],["mai",600,388,1.1]],[F("vn_kid",330,388,2.9,"smile")],hl="TRẺ CON CŨNG NHỚ")],
[S('pho',[["lantern",90,90,1],["sparkle",360,260,10]],[F("vn_grandpa",200,388,2.4,"smile"),F("vn_dad",350,388,2.3,"smile"),F("vn_kid",490,388,1.9,"smile",face=-1)],hl="TRUYỀN TỪ ĐỜI NÀY SANG ĐỜI KHÁC"),
 S('dem',[["lantern",90,90,1],["lantern",630,90,1],["broom",360,335,1.3,0,.1],["sparkle",360,250,10]],[F("vn_grandma",220,388,2.5,"smile"),F("vn_girl",500,388,2.1,"smile",face=-1)],hl="TRUYỀN LẠI CHO CON CHÁU")],
[S(N,[["pile",620,386,.9],["arrow",260,330,540,360,"#d8302a"],["broom",300,340,1,-.5,.4]],[F("vn_mom",180,388,2.6,"smile")],hl="GOM RÁC VÀO MỘT GÓC"),
 S('day',[["calendar",360,170,1.2,"MÙNG BA MỚI ĐỔ"]],[F("vn_dad",600,388,2.5,"smile",face=-1)],hl="MÙNG BA MỚI ĐỔ")],
[S('khach',[["sparkle",360,260,12],["teatable",570,388,1.0]],[F("vn_dad",240,388,2.4,"smile"),F("vn_mom",360,388,2.5,"smile")],hl="GIỮ NẾP XƯA, GIỮ NHÀ SẠCH"),
 S('pho',[["mai",600,388,1.1]],[F("vn_mom",250,388,2.4,"smile"),F("vn_girl",400,388,2.0,"smile")],hl="GIỮ NHÀ SẠCH")],
[S(N,[["mai",600,388,1.0],["broom",150,340,1,.2,0]],[F("vn_dad",350,388,2.8,"doubt",talk=1)],hl="KIÊNG HAY VẪN QUÉT?"),
 S('cong',[["q",360,160,120]],[F("vn_grandma",230,388,2.5,"think"),F("vn_girl",470,388,2.1,"doubt",face=-1)],hl="NHÀ BẠN THÌ SAO?")],
[S(N,[["bubble",470,120,250,70,"Bình luận nhé!",24],["sparkle",360,300,8]],[F("vn_mom",230,388,2.7,"smile",talk=1)],hl="BÌNH LUẬN CHO MÌNH BIẾT")],
]
import copy
def extra(sc,cam):
    c=copy.deepcopy(sc);c['cam']=cam;return c
K='khach'
LT=["litter",330,350,520,26]
n0=[S(K,[["teatable",430,388,1.1],LT,["door",620,390,1.1,0]],[F("vn_nam",520,388,2.0,"smile",face=-1,mx=640,walk=1),F("vn_girl",440,388,1.7,"smile",face=-1,mx=610,walk=1)],hl="SÁNG MÙNG MỘT TẾT"),
 S(K,[["teatable",430,388,1.1],LT,["sofa",150,388,1.0]],[],hl="KHÁCH VỪA RA VỀ"),
 S(K,[LT,["teatable",470,388,1.1]],[],hl="VỎ KẸO, VỎ BÁNH LA LIỆT",cam=[1.5,330,340,0])]
n1=[S(K,[LT,["teatable",470,388,1.1],["sofa",600,388,1.0]],[F("vn_kid",260,388,2.7,"think")],hl="TÈO THẤY RÁC LA LIỆT"),
 S(K,[LT,["dust",300,360,20],["broom",360,335,1.4,-.5,.5],["teatable",560,388,1.0]],[F("vn_kid",270,388,2.8,"smile")],hl="TÈO NHANH NHẢU CẦM CHỔI",cam=[1.2,290,260,0])]
mom=[S(K,[LT,["excl",470,170,1.0],["broom",335,335,1.3,-.5,.4],["teatable",120,388,.9]],[F("vn_kid",240,388,2.7,"smile"),F("vn_mom",660,388,2.6,"shock",face=-1,mx=520)],hl="MẸ BƯỚC VÀO, GIẬT MÌNH"),
 sp[1][1]]
old=sp
rest=old[2:]
nsp=[n0,n1,mom]+rest
nsp[6]=nsp[6]+[extra(nsp[6][-1],[1.3,300,250,0])]
nsp[17]=nsp[17][:1]
nsp[18]=nsp[18][:2]
nsp[21]=nsp[21][:1]
nsp[22]=nsp[22][:1]
nsp[22]=nsp[22]+[extra(nsp[22][0],[1.3,300,250,0])]
nsp[1]=[nsp[1][1]]
nsp[1][0]['hl']='TÈO THẤY RÁC, CẦM CHỔI QUÉT'
TARGET=[3,1,2,2,2,2,2,1,2,2,2,2,2,1,2,2,2,2,3,2,2,2,1,1]
for i,n in enumerate(TARGET):
    while len(nsp[i])>n: nsp[i].pop()
    while len(nsp[i])<n: nsp[i].append(extra(nsp[i][-1],[1.3,300,250,0]))
sp=nsp
json.dump(sp,open('specs/e102.json','w'),ensure_ascii=False)
print(len(sp),sum(len(x) for x in sp),[len(x) for x in sp])
