import json,sys
def P(bg,o=None,hl=None,cam=None,post=None):
    d={"pt":1,"bg":bg}
    if o:d["o"]=o
    if hl:d["hl"]=hl
    if cam:d["cam"]=cam
    if post:d["post"]=post
    return d
TX=lambda t,x,y,sz,c="#ffd25a":["txt",t,x,y,sz,c]
A2=lambda k,x,y,s,f=1:["animal2",k,x,y,s,f]
H=lambda k,x,y,s=1.0,lab=None:["head",k,x,y,s,lab] if lab else ["head",k,x,y,s]
W="#ffffff";DK="#7a1a10"

CP=lambda x,y,s=1,f=1,ph=0:["carp",x,y,s,f,ph]
HO=lambda x,y,s=1,f=1:["paperhorse",x,y,s,f]
SU=lambda x,y,s=1,w=0:["suit",x,y,s,w]
ST=lambda x,y,s=1:["stove3",x,y,s]
BD=lambda x,y,k,lab,s=.9:["badge",x,y,s,k,lab]
LA=lambda x,y,s=1:["lantern",x,y,s]
sp=[]
# 0 Cuối năm nhà nào cũng tiễn ông Táo về trời
sp.append([P('nhaviet',[["altar",360,392,1.5],LA(110,110),LA(610,110)],hl="CUỐI NĂM"),
 P('heaven',[["gate",360,345,1.25],CP(360,385,.6,1),["sparkle",360,230,10]],hl="TIỄN ÔNG TÁO VỀ TRỜI")])
# 1 thả cá chép, đốt ngựa giấy, dâng mũ áo hia
sp.append([P('lake',[CP(360,330,1.7)],hl="THẢ CÁ CHÉP"),
 P('sanvuon',[HO(250,390,1.35),SU(540,375,.75)],hl="NGỰA GIẤY, MŨ ÁO, HIA")])
# 2 Cùng tiễn một ông, sao mỗi nơi một kiểu
sp.append([P('paper',[CP(130,230,.85),HO(360,340,.8),SU(590,330,.5),["q",360,90,110]],hl="SAO MỖI NƠI MỘT KIỂU?"),
 P('day',[["gate",360,250,.9],["arrow",130,380,320,260],["arrow",360,390,360,270],["arrow",600,380,400,260],CP(110,385,.4),HO(360,400,.4),SU(600,395,.3)],hl="CÙNG MỘT ÔNG, BA CÁCH ĐI")])
# 3 Trước hết, ông Táo là ai
sp.append([P('bep',[ST(300,385,1.1),["q",560,170,130]],hl="ÔNG TÁO LÀ AI?")])
# 4 thần coi bếp núc, không xa lạ
sp.append([P('nhaviet',[["altar",360,392,1.4],["sparkle",360,160,10]],hl="THẦN COI VIỆC BẾP NÚC"),
 P('bep',[["table",300,395,300],["pot",560,385,1.1],LA(120,110,.9)],hl="GẦN GŨI NHƯ NGƯỜI NHÀ")])
# 5 hai ông một bà / có tình có nghĩa / phong thần bếp
sp.append([P('sang',[BD(180,200,'ông','ÔNG',1.2),BD(360,200,'ông','ÔNG',1.2),BD(540,200,'bà','BÀ',1.2)],hl="HAI ÔNG MỘT BÀ"),
 P('night',[BD(180,200,'ông','ÔNG',1.1)+['#fff3d6'],BD(360,200,'bà','BÀ',1.1)+['#fff3d6'],BD(540,200,'ông','ÔNG',1.1)+['#fff3d6'],["sparkle",360,120,12],["sparkle",200,260,8]],hl="SỐNG CÓ TÌNH CÓ NGHĨA"),
 P('sanvuon',[["gate",360,345,1.25],["rays2",360,170,300],BD(360,250,'bà','THẦN BẾP',.55)],hl="ĐƯỢC PHONG THẦN BẾP")])
# 6 ba ông đầu rau
sp.append([P('bep',[ST(360,390,1.5)],hl="BA ÔNG ĐẦU RAU"),
 P('night',[ST(360,385,1.4),["sparkle",360,120,12]],hl="BA HÒN ĐẤT KÊ NỒI"),
 P('sang',[ST(360,390,1.2),["sparkle",360,150,10]],hl="ĐẤT NUNG KÊ NỒI")])
# 7 hai bản khác nhau, đều là người nhà
sp.append([P('paper',[BD(60,140,'ông','',.5),BD(130,140,'ông','',.5),BD(200,140,'bà','',.5),["txt","CHUYỆN 1",130,230,32,"#7a1a10"],ST(540,360,.75),["txt","CHUYỆN 2",540,120,32,"#7a1a10"],["txt","≠",360,215,90,"#b82a1e"]],hl="HAI CHUYỆN KHÁC NHAU"),
 P('khach2',[["tick",200,200,2.2],ST(480,385,.9)],hl="ĐỀU LÀ NGƯỜI NHÀ TRONG BẾP")])
# 8 không chỉ cúng mà còn tiễn
sp.append([P('nhaviet',[["altar",360,392,1.4]],hl="KHÔNG CHỈ CÚNG ÔNG"),
 P('cong',[["arrow",150,330,580,330],HO(250,340,.7),LA(610,150)],hl="MÀ CÒN TIỄN ÔNG")])
# 9 Vậy ông đi đâu
sp.append([P('day',[["gate",360,215,.7],["arrow",360,395,360,240],["q",580,200,150],["sparkle",360,120,10]],hl="ÔNG ĐI ĐÂU?")])
# 10 lên trời báo cáo, giao thừa trở lại
sp.append([P('heaven',[["gate",360,350,1.3],["sparkle",360,180,12]],hl="LÊN TRỜI BÁO NGỌC HOÀNG"),
 P('paper',[["lich",190,215,1.0,"23","THÁNG CHẠP"],["lich",530,215,1.0,"30","GIAO THỪA"],["arrow",300,215,420,215]],hl="BÁO CÁO CHUYỆN TRONG NHÀ"),
 P('night',[["altar",360,395,1.3],LA(110,120),LA(610,120),["sparkle",360,150,12]],hl="ĐÊM GIAO THỪA TRỞ LẠI")])
# 11 lau bếp, dọn nhà, nhìn lại
sp.append([P('bep',[["broom",300,380,1.2,.3,.35],["dust",260,380,12],["pot",560,385,1.1]],hl="CUỐI NĂM LAU BẾP"),
 P('khach2',[["broom",520,390,1.2,-.2,.3],["dust",480,390,12],["pot",200,395,.9]],hl="DỌN NHÀ"),
 P('paper',[["lich",360,215,1.5,"HẾT","MỘT NĂM"]],hl="NHÌN LẠI MỘT NĂM")])
# 12 thêm lý do dừng lại sửa soạn Tết
sp.append([P('khach',[["mai",300,390,1.2],["banhchung",500,390,1.3],LA(630,120)],hl="THÊM LÝ DO ĐỂ DỪNG LẠI"),
 P('sang',[LA(180,140,1.2),LA(540,140,1.2),["banhchung",360,380,1.5],["sparkle",360,200,12]],hl="SỬA SOẠN ĐÓN TẾT")])
# 13 có lẽ ngày 23, kịp về trước giao thừa
sp.append([P('paper',[["lich",360,215,1.6,"23","THÁNG CHẠP"]],hl="CÓ LẼ ĐI NGÀY HAI MƯƠI BA"),
 P('night',[["gate",360,345,1.25],["sparkle",360,180,14],LA(110,130),LA(610,130)],hl="KỊP VỀ TRƯỚC GIAO THỪA")])
# 14 người đi xa thì cần cách đi
sp.append([P('cong',[["arrow",120,350,600,350],LA(360,130,1.2),["txt","?",600,280,90,"#d8301f"]],hl="NGƯỜI ĐI XA CẦN CÁCH ĐI")])
# 15 đường lên trời xa, con vật có phép
sp.append([P('heaven',[["gate",360,200,.8],["arrow",360,395,360,230],CP(360,385,.5,1)],hl="ĐƯỜNG LÊN TRỜI QUÁ XA"),
 P('sang',[["rays2",360,210,300],CP(360,230,1.5)],hl="CON VẬT CÓ PHÉP")])
# 16 miền Bắc là cá chép
sp.append([P('lake',[CP(360,320,2.1)],hl="MIỀN BẮC LÀ CÁ CHÉP"),
 P('day',[CP(360,350,1.6),["sparkle",360,200,10]],hl="CÁ CHÉP SỐNG")])
# 17 vượt Vũ Môn hóa rồng
sp.append([P('night',[["gate",520,160,.7],["splash",230,350],CP(300,300,1.0,1,0)],hl="CÁ CHÉP VƯỢT VŨ MÔN"),
 P('heaven',[A2('rong',360,370,2.0),["sparkle",360,200,12]],hl="HÓA RỒNG THÌ BAY ĐƯỢC")])
# 18 ao hồ nào cũng có cá chép, quen thuộc, phép lạ
sp.append([P('lake',[CP(150,360,1.1,1,0),CP(360,310,1.1,-1,2),CP(570,370,1.1,1,4)],hl="AO HỒ NƠI NÀO CŨNG CÓ"),
 P('sanvuon',[["house",200,380,.9],CP(520,380,.9)],hl="QUEN THUỘC, GẦN NHÀ"),
 P('day',[["rays2",360,215,300],CP(360,230,1.4),["sparkle",360,200,14]],hl="TRAO PHÉP LẠ")])
# 19 miền Trung ngựa giấy, miền Nam mũ áo hia
sp.append([P('sanvuon',[HO(360,395,1.6)],hl="MIỀN TRUNG: NGỰA GIẤY"),
 P('khach2',[SU(360,380,1.45)],hl="MIỀN NAM: MŨ ÁO VÀ HIA")])
# 20 mỗi nơi chọn thứ gần đời mình
sp.append([P('paper',[CP(130,230,.85),["txt","BẮC",130,392,30,"#7a1a10"],HO(360,335,.8),["txt","TRUNG",360,392,30,"#7a1a10"],SU(590,325,.5),["txt","NAM",590,392,30,"#7a1a10"]],hl="MỖI NƠI MỘT CÁCH"),
 P('cong',[["house",200,380,.8],HO(500,385,.6),LA(620,130)],hl="CHỌN THỨ GẦN ĐỜI MÌNH")])
# 21 Tóm lại
sp.append([P('teal',[["txt","TÓM LẠI",360,215,110,"#ffd25a"]])])
# 22 ông Táo là người nhà trong bếp
sp.append([P('bep',[ST(360,390,1.3),LA(120,110,.9)],hl="NGƯỜI NHÀ TRONG BẾP")])
# 23 đi cuối năm báo cáo rồi về ăn Tết
sp.append([P('sang',[["gate",250,350,1.1],["arrow",340,300,470,300],["banhchung",560,380,1.3]],hl="ĐI BÁO CÁO RỒI VỀ ĂN TẾT"),
 P('nhaviet',[["mai",300,390,1.2],["banhchung",500,390,1.3],LA(110,120),LA(610,120)],hl="VỀ ĂN TẾT")])
# 24 cá chép, ngựa, hia chỉ là cách đi mà mỗi nơi chọn theo đời sống
sp.append([P('paper',[CP(130,230,.85),HO(360,340,.8),SU(590,330,.5)],hl="CÁ CHÉP, NGỰA, HIA"),
 P('night',[CP(120,350,.55),HO(330,360,.5),SU(580,350,.35),["gate",360,170,.7],["arrow",360,280,360,200]],hl="CHỈ LÀ CÁCH ĐI"),
 P('day',[CP(200,365,.8),HO(520,385,.8)],hl="CHỌN THEO ĐỜI SỐNG")])
# 25 tiễn người thân đi xa hơn là cúng thần
sp.append([P('cong',[["arrow",150,340,560,340],LA(360,130,1.2)],hl="TIỄN NGƯỜI THÂN ĐI XA"),
 P('nhaviet',[["altar",360,392,1.4]],hl="HƠN LÀ CÚNG MỘT VỊ THẦN")])
# 26 nhà bạn tiễn ông Táo bằng gì
sp.append([P('paper',[CP(130,250,.8),["txt","CÁ SỐNG",130,392,30,"#7a1a10"],HO(360,335,.75),["txt","NGỰA GIẤY",360,392,30,"#7a1a10"],CP(590,250,.8,-1),["txt","CÁ GIẤY",590,392,30,"#7a1a10"]],hl="NHÀ BẠN TIỄN BẰNG GÌ?"),
 P('red',[["q",360,200,170],CP(150,350,.5),HO(580,360,.45)],hl="BẠN CHỌN CÁCH NÀO?")])
# 27 bình luận
sp.append([P('khach2',[CP(150,300,.75,1),HO(380,385,.8,1),SU(590,370,.5)],post=[["bubble",430,90,300,70,"Bình luận nhé!",30]],hl="BÌNH LUẬN CHO MÌNH BIẾT")])

# ---- tự khớp đồ vật vào khung 720x405 (bài học tập 4: cá chép bị cắt đáy) ----
def _ext(o):
    k=o[0]
    if k=='carp': x,y,s=o[1],o[2],o[3]; return (x-140*s,x+145*s,y-96*s-4,y+62*s+4),3
    if k=='paperhorse': x,y,s=o[1],o[2],o[3]; return (x-112*s,x+126*s,y-180*s,y+6*s),3
    if k=='stove3': x,y,s=o[1],o[2],o[3]; return (x-135*s,x+135*s,y-250*s,y+16*s),3
    if k=='gate': x,y,s=o[1],o[2],o[3]; return (x-122*s,x+122*s,y-212*s,y+2*s),3
    if k=='altar': x,y,s=o[1],o[2],o[3]; return (x-112*s,x+112*s,y-235*s,y+2*s),3
    if k=='badge': x,y,s=o[1],o[2],o[3]; return (x-58*s,x+58*s,y-58*s,y+92*s),3
    if k=='suit':
        x,y,S,w=o[1],o[2],o[3],o[4]
        if w==1: return (x-140*S,x+140*S,y-100*S,y+3),3
        if w==2: return (x-136*S,x+136*S,y-116*S,y+3),3
        if w==3: return (x-34*S-36*S,x+60*S+98*S,y-114*S,y+3),3
        return (x-122*S-70*S,x+140*S+60*S,y-72*S,y+3),3
    return None,None
def _fit(o):
    e,si=_ext(o)
    if not e: return
    l,r,t,b=e;x0,x1,y0,y1=8,712,6,399
    s=o[si]
    h=b-t;w=r-l
    f=min(1.0,(y1-y0)/h,(x1-x0)/w)
    if f<1.0:
        # thu nhỏ quanh điểm neo (x,y)
        o[si]=s*f
        e,_=_ext(o);l,r,t,b=e
    dy=0
    if b>y1: dy=y1-b
    elif t<y0: dy=y0-t
    o[2]+=dy
    dx=0
    if r>x1: dx=x1-r
    elif l<x0: dx=x0-l
    o[1]+=dx
for g in sp:
    for sc in g:
        for o in sc.get('o',[]):
            _fit(o)
T0=[int(x) for x in open('t106_counts.txt').read().split()]
assert len(T0)==len(sp),(len(T0),len(sp))
bad=[(i,len(p),n) for i,(p,n) in enumerate(zip(sp,T0)) if len(p)<n]
if bad: print('thiếu cảnh (câu,có,cần):',bad); sys.exit(1)
out=[p[:n] for p,n in zip(sp,T0)]
TXT=['paper','red','teal']
fl=[s for g in out for s in g]
for a,b in zip(fl,fl[1:]):
    if a['bg']==b['bg'] and b['bg'] in TXT:
        b['bg']=[x for x in TXT if x!=a['bg']][0]
json.dump(out,open('specs/e106.json','w'),ensure_ascii=False)
print('cảnh',len(fl),'liền kề cùng nền:',sum(1 for a,b in zip(fl,fl[1:]) if a['bg']==b['bg']))
