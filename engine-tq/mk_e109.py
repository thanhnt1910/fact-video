import json,sys
def P(bgp,o,**k):
    d={"pt":1,"bg":"rfpaper","o":[bgp]+o+[["dgfx"]]};d.update(k);return d
TW=lambda nm,kf,rest=None,op=None:["tw2",nm,kf,rest or [],op or {}]
D=lambda kind,x,s=1.7,y=425,**o:["dgp",x,y,s,kind,o]
RM=["dgroom"];TB=lambda y=335:["dgtable",y]
ONG=lambda x,s=1.7,**o:D('grandpa',x,s,**o)
TI=lambda x,s=1.7,**o:D('kid',x,s,**o)
CAL=lambda x,y,s,yr,ic,can='':["dgcal",x,y,s,yr,ic,{"can":can}]
V=["dgvillage"]
sp=[]
# 0 Giáp Tý 1984, Ất Sửu liền sau, đều Kim
sp.append([P(RM,[TI(190,look=1),CAL(480,210,1.4,1984,'kim','Giáp Tý')],hl="GIÁP TÝ VÀ ẤT SỬU ĐỀU KIM"),
 P(RM,[TI(190,look=1),CAL(480,210,1.4,1985,'kim','Ất Sửu')]),
 P(RM,[CAL(270,220,1.3,1984,'kim','Giáp Tý'),CAL(450,220,1.3,1985,'kim','Ất Sửu'),["sparkle",360,120,12]])])
# 1 Tân Dậu 1981: can chi Kim, mệnh Mộc
sp.append([P(RM,[TI(160,look=1),CAL(520,210,1.3,1981,'moc','Tân Dậu'),["dgtag",300,150,1.2,'#f0e0b0','Tân'],["dgingot",300,215,1.2,1],["dgtag",400,150,1.2,'#f0e0b0','Dậu'],["dgingot",400,215,1.2,1]]),
 P(RM,[TI(200,pose='hold',look=1),CAL(480,210,1.5,1981,'moc','Tân Dậu')]),
 P(RM,[CAL(360,215,1.8,1981,'moc','Tân Dậu')])])
# 2 Mệnh được tính ra sao
sp.append([P(RM,[TI(360,2.2,y=450,look=0,talk=1),["rfq",520,110,1.3]],hl="MỆNH TÍNH RA SAO?"),P(RM,[TI(360,2.2,y=450,look=0),["rfq",520,110,1.3]])])
# 3 Trước hết ngũ hành là gì
sp.append([P(RM,[ONG(500,talk=1,look=-1),TI(210,look=1),TB(),["dglamp",330,333,1,1]],hl="NGŨ HÀNH LÀ GÌ"),P(RM,[ONG(480,pose='hold',talk=1),TB(),["dgbowl",330,335,1]])])
# 4 năm thứ
FIVE=lambda:[["dgat",.05,"dgplough",90,333,1.2,0],["dgat",.22,"dgbranch",205,308,.9,.3],["dgat",.4,"dgbowl",320,335,1,0,1],["dgat",.58,"dglamp",430,333,1,1],["dgat",.75,"dgsprout",545,335,1,0]]
sp.append([P(RM,[ONG(680,1.5,talk=1,pose='point')]+[TB()]+FIVE(),hl="NĂM THỨ QUANH TA"),P(RM,[TB()]+FIVE()+[["sparkle",360,260,10]]),P(RM,[TI(150,look=1),ONG(560,talk=1),TB()]+FIVE())])
# 5 mỗi thứ một tính riêng
sp.append([P(RM,[ONG(660,1.5,pose='point',talk=1),TB()]+[["dgicon",k,x,300,1.3] for k,x in zip(['kim','moc','thuy','hoa','tho'],[70,180,290,400,510])]+[["sparkle",360,200,8]],hl="MỖI THỨ MỘT TÍNH RIÊNG")])
# 6 nước xuống, lửa lên, cây cong thẳng, kim loại đổi hình, đất gieo trồng
sp.append([
 P(RM,[TI(160,look=1),TB(),TW("dgbowl",[[0,430,310,1.4,0],[1,430,310,1.4,1.1]],[1.1,1]),["dglamp",560,333,1.3,1]],hl="NƯỚC CHẢY XUỐNG, LỬA BỐC LÊN"),
 P(RM,[TI(230,pose='hold',talk=1),TB(),TW("dgbranch",[[0,420,300,1.3,.1],[.4,420,300,1.3,1],[1,420,300,1.3,.05]],[]),["dgsprout",560,335,1,0]]),
 P(RM,[ONG(150,pose='point'),TB(),TW("dgplough",[[0,360,325,1.6,1],[1,360,325,1.6,1]],[1]),["dgsprout",560,335,1.1,.9]]),
 P(RM,[TI(200,look=1),TB(),["dgsprout",480,335,1.5,.9],["sparkle",480,250,8]])])
# 7 nuôi nhau và chế nhau
sp.append([P(["dgpaper"],[["dgcircle",360,205,120,0]],hl="NUÔI NHAU VÀ CHẾ NHAU"),
 P(RM,[TI(200,pose='hold',look=1),TB(),["dglamp",470,333,1.5,1],TW("dgbowl",[[0,300,300,1.2,0],[1,470,250,1.2,.8]],[.8,1])]),
 P(RM,[TI(200,look=1),TB(),["dglamp",470,333,1.5,0],["dgsteam",470,260,1.2]])])
# 8 gắn hành cho can chi
sp.append([P(RM,[ONG(150,pose='point',talk=1),TB(310),["dgrows",470,215,.75,[]]],hl="GẮN HÀNH CHO CAN CHI"),P(RM,[["dgrows",360,205,1.0,[]]])])
# 9 Tân và Dậu đều Kim
sp.append([P(RM,[["dgrows",360,150,.9,['Tân','Dậu']],TI(220,look=1,y=440),["sparkle",360,260,10]],hl="TÂN VÀ DẬU ĐỀU KIM"),P(RM,[["dgtag",270,200,2.0,'#fff2a0','Tân'],["dgingot",270,290,2.0,1],["dgtag",450,200,2.0,'#fff2a0','Dậu'],["dgingot",450,290,2.0,1]])])
# 10 mười can đi cặp mười hai chi, vòng sáu mươi năm
sp.append([P(RM,[["dggear",260,230,70,10,.8],["dggear",430,235,84,12,-.67],TI(590,pose='point',look=-1,y=440)],hl="VÒNG SÁU MƯƠI NĂM"),
 P(["dgpaper"],[["dggear",280,215,80,10,.8],["dggear",460,220,96,12,-.67],["sparkle",370,215,10]]),
 P(RM,[["dggear",260,230,70,10,.8],["dggear",430,235,84,12,-.67],TI(590,look=-1,y=440)])])
# 11 nạp âm, tên hình ảnh Hải Trung Kim
sp.append([P(["dgsea"],[["dgingot",360,330,1.8,1],["sparkle",360,300,10]],hl="HẢI TRUNG KIM"),
 P(RM,[ONG(480,pose='hold',talk=1),TB(),["dgrows",250,255,.55,['Giáp','Tý']]]),
 P(["dgsea"],[["dgingot",360,350,2.2,1],["sparkle",330,320,12]]),
 P(["dgsea"],[["dgtag",260,250,1.5,'#f0e0b0','Giáp Tý'],["dgingot",360,330,1.8,1]])])
# 12 mỗi tên dùng cho hai năm liền
sp.append([P(["dgsea"],[["dgtag",290,240,1.5,'#f0e0b0','1984'],["dgtag",430,244,1.5,'#f0e0b0','1985'],["dgingot",360,330,2.0,1]],hl="MỘT TÊN, HAI NĂM")])
# 13 Giáp Tý và Ất Sửu cùng vàng trong biển
sp.append([P(["dgsea"],[CAL(270,250,1.0,1984,'kim','Giáp Tý'),CAL(450,254,1.0,1985,'kim','Ất Sửu'),["dgingot",360,330,1.8,1]]),P(["dgsea"],[["dgingot",360,300,2.6,1],["sparkle",360,260,14]],hl="CÙNG MỆNH KIM")])
# 14 mệnh tính theo năm âm lịch
sp.append([P(RM,[TI(190,look=1),CAL(480,210,1.5,1984,'','Tết 2/2')],hl="TÍNH THEO NĂM ÂM LỊCH"),P(RM,[CAL(360,215,1.9,1984,'','Tết 2/2')])])
# 15 Tết 1984 đầu tháng hai
sp.append([P(RM,[CAL(250,215,1.4,1984,'','Tết 2/2'),CAL(470,215,1.4,1983,'','Quý Hợi'),["sparkle",470,120,8]]),P(RM,[ONG(150,pose='point',talk=1),CAL(450,210,1.7,1983,'','Quý Hợi')]),P(RM,[CAL(360,215,1.9,1983,'','Quý Hợi')])])
# 16 cách tính nhẩm khớp bảng
sp.append([P(RM,[TI(200,look=1),ONG(540,pose='hold',talk=1),TB(),["dgsticks",360,336,1.3,5,18]],hl="CÁCH TÍNH NHẨM")])
# 17 mỗi can có một số
sp.append([P(RM,[["dgboard",360,205,1.05,[{"names":["Giáp","Ất"],"num":1},{"names":["Bính","Đinh"],"num":2},{"names":["Mậu","Kỷ"],"num":3},{"names":["Canh","Tân"],"num":4},{"names":["Nhâm","Quý"],"num":5}]]],hl="MỖI CAN MỘT SỐ")])
# 18 Giáp Ất là một ... Nhâm Quý là năm
BC=[{"names":["Giáp","Ất"],"num":1},{"names":["Bính","Đinh"],"num":2},{"names":["Mậu","Kỷ"],"num":3},{"names":["Canh","Tân"],"num":4},{"names":["Nhâm","Quý"],"num":5}]
sp.append([P(RM,[["dgboard",360,205,1.1,BC],TI(70,1.3,look=1)]),P(RM,[["dgboard",360,205,1.1,BC],ONG(660,1.3,look=-1,talk=1)]),P(RM,[["dgboard",360,205,1.3,BC]])])
# 19 mỗi chi cũng có số
sp.append([P(RM,[ONG(200,pose='point',talk=1),TB(),TW("dgboard",[[0,820,205,.9],[.5,520,205,.9],[1,520,205,.9]],[[{"names":["Tý","Sửu","Ngọ","Mùi"],"num":0}]])],hl="MỖI CHI CŨNG CÓ SỐ")])
# 20 Tý Sửu Ngọ Mùi là không ...
BCH=[{"names":["Tý","Sửu","Ngọ","Mùi"],"num":0},{"names":["Dần","Mão","Thân","Dậu"],"num":1},{"names":["Thìn","Tỵ","Tuất","Hợi"],"num":2}]
sp.append([P(RM,[["dgboard",360,205,1.2,BCH]]),P(RM,[["dgboard",360,205,1.4,BCH],["sparkle",360,120,8]]),P(RM,[["dgboard",360,205,1.2,BCH]])])
# 21 cộng hai số, quá năm thì trừ năm
sp.append([P(RM,[TI(200,look=1,pose='hold'),TB(),["dgsticks",330,336,1.2,4,18],["dgsticks",470,336,1.2,3,18],["rfq",360,110,1.1]],hl="QUÁ NĂM THÌ TRỪ NĂM"),P(RM,[TI(200,look=1),TB(),["dgsticks",400,336,1.2,5,18],["dgsticks",540,336,.8,2,14]])])
# 22 kết quả một là Kim ...
sp.append([P(RM,[["dgresult",360,200,1]],hl="1 KIM · 2 THỦY · 3 HỎA · 4 THỔ · 5 MỘC"),P(["dgpaper"],[["dgresult",360,210,1.1],["sparkle",360,120,10]]),P(RM,[["dgresult",360,200,1]])])
# 23 Giáp Tý: một cộng không được một, Kim
sp.append([P(RM,[TI(200,look=1),TB(),["dgsticks",330,336,1.4,1,18],["dgsticks",470,336,1.4,0,18],["dgingot",520,320,1.6,1]]),P(["dgsea"],[["dgingot",360,330,2.0,1],["dgsticks",200,380,1.0,1,16]]),P(RM,[ONG(150,talk=1),TB(),["dgingot",420,322,2.2,1]])])
# 24 thử với năm Tân Dậu
sp.append([P(RM,[ONG(190,pose='point',talk=1),CAL(500,210,1.6,1981,'','Tân Dậu')],hl="THỬ VỚI TÂN DẬU")])
# 25 Tân là bốn, Dậu là một, cộng lại là năm, Mộc
sp.append([P(RM,[TI(180,pose='hold',look=1),TB(),["dgsticks",360,336,1.3,4,18],["dgat",.45,"dgsticks",500,336,1.3,1,18],["dgat",.6,"dgsprout",620,335,.8,.5]],hl="TÂN DẬU: 4 + 1 = 5, MỘC"),
 P(RM,[TB(),TW("dgsprout",[[0,360,335,1.6,0]],[0]),["sparkle",360,200,12],TI(160,look=1)])])
# 26 mệnh lấy theo cả cặp
sp.append([P(RM,[["dgpair",360,205,1.4,'moc'],TI(100,1.4,look=1)],hl="MỆNH LẤY THEO CẢ CẶP"),P(RM,[["dgpair",360,205,1.7,'moc']])])
# 27 can chi đều Kim vẫn Mộc
sp.append([P(RM,[TI(200,look=1),["dgingot",330,230,1.6,0],["dgingot",440,230,1.6,0],["dgicon","moc",560,230,1.8],["sparkle",560,170,10]]),P(RM,[TI(360,2.0,y=440,look=0,talk=1)])])
# 28 Nếp Xưa: bộ tên gọi, không phải thước đo
sp.append([P(RM,[ONG(180,pose='hold',talk=1)]+[["dgtag",x,170+8*(i%2),1.2,c,''] for i,(x,c) in enumerate(zip([310,400,490,580,670],['#f4f0e0','#9ad088','#7ab0e0','#f08a70','#e8c86a']))],hl="MỘT BỘ TÊN GỌI"),P(RM,[ONG(180,talk=1)]+[["dgicon",k,x,230,1.2] for k,x in zip(['kim','moc','thuy','hoa','tho'],[310,400,490,580,670])])])
# 29 gọi cả màu, hướng, vị
sp.append([P(RM,[ONG(200,pose='point',talk=1),TB(),["dgtag",350,230,1.5,'#9ad088',''],["dgtag",450,230,1.5,'#f08a70',''],["dgtag",550,230,1.5,'#7ab0e0',''],["dgtag",650,230,1.5,'#e8c86a','']],hl="MÀU, HƯỚNG, VỊ")])
# 30 gắn vào năm sinh, một cái nhãn
sp.append([P(RM,[TI(300,2.0,y=440,look=0),TW("dgtag",[[0,560,210,1.2],[1,300,300,1.0]],['#9ad088','']),["sparkle",300,300,6]],hl="NHÃN NĂM SINH")])
# 31 nhãn cho biết xếp vào đâu, không nói người thế nào
sp.append([P(V,[D('kid',360,1.9,y=420,pose='wave',look=1),TW("dgtag",[[0,360,300,1.0],[1,640,120,1.0]],['#9ad088',''])]),P(V,[TW("dgp",[[0,-60,420,1.5],[1,760,420,1.5]],['kid',{"walk":2.2}]),["rfhouse",600,330,.8]])])
# 32 Nhà bạn mệnh gì
sp.append([P(V,[D('mom',150,1.7,y=420,look=1),D('kid',360,1.9,y=425,talk=1,look=0),D('grandpa',580,1.7,y=420,look=-1)],hl="NHÀ BẠN MỆNH GÌ")])
# 33 Thử cộng số can chi
sp.append([P(V,[D('mom',150,1.7,y=420),D('kid',360,1.9,y=425,pose='point',talk=1),D('grandpa',580,1.7,y=420,look=-1),["rfq",360,90,1.1]])])
# 34 Bình luận cho mình biết
sp.append([P(V,[D('kid',250,1.9,y=425,pose='wave',talk=1),D('mom',480,1.6,y=420,f=-1),["bubble",400,50,270,56,"Bình luận nhé!",26]],hl="BÌNH LUẬN CHO MÌNH BIẾT")])
assert len(sp)==35,len(sp)
T0=[int(x) for x in open('t109_counts.txt').read().split()]
assert len(T0)==35
bad=[(i,len(p),n) for i,(p,n) in enumerate(zip(sp,T0)) if len(p)<n]
if bad: print('thiếu cảnh',bad);sys.exit(1)
TRM={1:'lich',2:'may',3:'giay',10:'cuon',11:'may',14:'lich',16:'cuon',22:'lich',28:'may',32:'giay'}
for i,t in TRM.items(): sp[i][0]['tr']=t
out=[p[:n] for p,n in zip(sp,T0)]
json.dump(out,open('specs/e109.json','w'),ensure_ascii=False)
print('cảnh',sum(len(g) for g in out))
