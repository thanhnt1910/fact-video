import json,sys
old=json.load(open('specs/e106_cu.json'))
def P(bg,o,**k):
    d={"pt":1,"bg":bg,"o":o};d.update(k);return d
TW=lambda nm,kf,rest=None,op=None:["tw2",nm,kf,rest or [],op or {}]
R=lambda cos,x,s=1.55,y=372,**o:["rfp",x,y,s,dict(cos=cos,**o)]
W=lambda cos,x0,x1,s=1.55,y=372,**o:TW("rfp",[[0,x0,y,s],[1,x1,y,s]],[dict(cos=cos,walk=1.6,**o)])
STV=lambda x=580,s=1.25:["rfstove",x,300,s]
TAG=lambda t,x=360,y=70,s=1:["rftag",x,y,s,t]
CARP=lambda x,y,s=1.0:["carpO",x,y,s,1]
sp=[]
# 0 Cuối năm nhà nào cũng tiễn ông Táo về trời
sp.append([P('rfnha',[STV(),W('mom',-60,250,talk=1)]),
 P('rfnha',[STV(),R('mom',200,pose='bow'),R('tao',420,pose='wave',talk=1,face=-1)])])
# 1 thả cá chép, đốt ngựa giấy, dâng mũ áo hia
sp.append([P('rfao',[R('kid',150,1.4,320,pose='point',talk=1),TW("carpO",[[0,250,345,.8],[1,560,335,.8]],[1])]),
 P('rfnha',[R('dad',230,pose='point',talk=1),["horseO",470,372,.9,1,{"sp":.001}],["flame",470,372,1.2,5]]),
 P('rfnha',[R('mom',230,talk=1,pose='point'),["rfhatset",480,372,1.5]])])
# 2 cùng tiễn một ông, sao mỗi nơi một kiểu
sp.append([P('rfnha',[R('mom',170,1.4,talk=1),R('dad',360,1.4,look=[-1,0]),R('grandpa',550,1.4,face=-1),["rfq",360,120,1.3]]),
 P('rfnha',[R('tao',360,1.7,pose='wave',talk=1),["rfq",150,170,1],["rfq",580,170,1]]),
 P('rfnha',[R('kid',200,1.5,pose='point'),R('mom',520,1.5,face=-1,talk=1)])])
# 3 Ông Táo là ai
sp.append([P('rfnha',[STV(540,1.3),R('tao',330,1.7,talk=1,pose='point'),["rfq",190,170,1],["rfq",640,170,0.7]]),
 P('rfnha',[R('kid',200,1.5,pose='point',look=[1,0]),R('tao',460,1.6,face=-1,talk=1)])])
# 4 thần coi việc bếp núc, không xa lạ
sp.append([P('rfnha',[STV(540,1.3),R('tao',360,1.6,talk=1,pose='wave',face=-1)]),
 P('rfnha',[STV(560,1.3),R('tao',330,1.6,talk=1,pose='point'),R('kid',180,1.3,look=[1,0])]),
 P('rfnha',[STV(540,1.3),R('tao',380,1.6,talk=1),R('mom',220,1.5,pose='wave')])])
# 5 hai ông một bà
sp.append([P('rfnha',[R('tao',190,1.45,talk=1),R('tao',360,1.45),R('grandma',530,1.45),TAG('ÔNG',190,68),TAG('ÔNG',360,68),TAG('BÀ',530,68)]),
 P('rfnha',[STV(600,1.1),R('tao',150,1.4),R('tao',300,1.4),R('grandma',450,1.4,pose='wave',talk=1)]),
 P('rfnha',[R('tao',200,1.5,pose='point',talk=1),R('grandma',520,1.5,face=-1,pose='wave')]),
 P('rfnha',[R('grandma',360,1.7,talk=1,pose='wave')])])
# 6 ba ông đầu rau
sp.append([P('rfnha',[["rflumps",360,372,1.7],TAG('BA ÔNG ĐẦU RAU',360,70)]),
 P('rfnha',[["rflumps",430,372,1.6],R('kid',180,1.5,pose='point',talk=1)]),
 P('rfnha',[["rflumps",360,372,1.7],["rfstove",620,300,.9],R('tao',120,1.3)]),
 P('rfnha',[["rflumps",360,372,1.7],R('mom',160,1.5,talk=1,pose='point')])])
# 7 hai chuyện khác nhau nhưng đều người nhà
sp.append([P('rfnha',[R('tao',100,1.0),R('tao',190,1.0),R('grandma',280,1.0),["rflumps",560,372,1.1],TAG('KHÁC NHAU',360,60)]),
 P('rfnha',[STV(580,1.25),R('mom',160,1.5),R('dad',300,1.5,talk=1),R('kid',430,1.3)])])
# 8 cúng ông, tiễn ông
sp.append([P('rfnha',[STV(),R('mom',210,1.55,pose='bow',talk=1),R('tao',420,1.6,face=-1)]),
 P('rfnha',[STV(),R('mom',230,1.55,pose='wave',talk=1),R('tao',440,1.6,face=-1,pose='wave')])])
# 9 Vậy ông đi đâu?
sp.append([P('rfnha',[R('kid',260,1.6,pose='point',talk=1,look=[0,-1]),R('tao',480,1.6,face=-1,look=[0,-1]),["rfq",360,100,1]])])
# 10 lên trời báo Ngọc Hoàng, giao thừa trở lại
sp.append([P('rfsky',[["clouds",90,40,5,30,.95],TW("carpTaoO",[[0,120,360,.9,-.5],[1,560,150,.9,-.3]],[1])]),
 P('rfsky',[["clouds",230,300,4,34,.95],R('jade',500,1.5,y=330,face=-1,talk=1),R('tao',220,1.5,y=330,pose='point',talk=1),["rfscroll",360,230,1]]),
 P('rfnha',[W('tao',-60,330,1.55,talk=1),R('mom',500,1.5,face=-1,pose='wave'),TAG('GIAO THỪA',360,66)])])
# 11 lau bếp, dọn nhà
sp.append([P('rfnha',[STV(),R('mom',300,1.55,talk=1),["rfmop",410,372,1.5,6]]),
 P('rfnha',[R('dad',230,1.55,talk=1),["rfmop",340,372,1.5,5],R('kid',500,1.4,face=-1,pose='wave')]),
 P('rfnha',[STV(),R('mom',180,1.5),R('dad',320,1.5,talk=1),R('kid',450,1.3,pose='wave')]),
 P('rfnha',[R('mom',360,1.7,talk=1,pose='point'),["rfmop",500,372,1.5,6]])])
# 12 báo cáo, cả nhà sửa soạn đón Tết
sp.append([P('rfnha',[R('tao',300,1.6,talk=1,pose='point'),["rfscroll",460,250,1.2]]),
 P('rfnha',[R('mom',180,1.5,pose='wave'),R('dad',340,1.5,talk=1),R('kid',500,1.3,pose='wave',face=-1)])])
# 13 ông đi ngày hai mươi ba
sp.append([P('rfnha',[["rfcal",470,170,1.3,23,'THÁNG CHẠP'],R('tao',250,1.65,pose='point',talk=1)]),
 P('rfnha',[["rfcal",470,170,1.3,23,'THÁNG CHẠP'],R('mom',250,1.55,talk=1),R('tao',590,1.5,face=-1,pose='wave')])])
# 14 người đi xa cần cách đi
sp.append([P('rfnha',[W('tao',160,560,1.6,talk=1),["rfscroll",600,240,.8]])])
# 15 đường xa, con vật có phép
sp.append([P('rfsky',[["clouds",90,90,4,30,.95],R('tao',260,1.6,y=340,talk=1,look=[1,-1]),["rfq",520,160,1.2]]),
 P('rfsky',[["clouds",90,70,4,30,.95],R('tao',200,1.6,y=340,look=[1,-1]),["carpO",470,150,.6,1],["horseO",610,200,.6,1,{"sp":3}]])])
# 16 miền Bắc: cá chép
sp.append([P('rfao',[TW("carpO",[[0,140,310,1.3],[1,540,310,1.3]],[1]),TAG('MIỀN BẮC',360,60)]),
 P('rfao',[TW("carpTaoO",[[0,140,305,1.2],[1,560,300,1.2]],[1]),TAG('CÁ CHÉP',360,60)])])
# 17 vượt Vũ Môn hóa rồng
sp.append([P('rfao',[TW("carpO",[[0,100,340,1.2,.2],[.5,330,250,1.2,-.6],[1,560,180,1.1,-.9]],[1]),TAG('VŨ MÔN',360,60)]),
 P('rfsky',[["clouds",90,60,5,30,.95],TW("carpTaoO",[[0,-100,260,1.3,-.1],[1,800,200,1.3,-.1]],[1]),["sparkle",360,200,10]])])
# 18 ao hồ nơi nào cũng có cá chép
sp.append([P('rfao',[R('kid',120,1.4,300,pose='point',talk=1),TW("carpO",[[0,260,330,.7],[1,460,325,.7]],[1]),TW("carpO",[[0,400,360,.6],[1,580,355,.6]],[1])]),
 P('rfao',[R('mom',150,1.4,300,talk=1),R('dad',250,1.4,300),TW("carpO",[[0,330,330,.8],[1,560,340,.8]],[1])]),
 P('rfao',[R('tao',140,1.5,300,pose='wave',talk=1),TW("carpO",[[0,260,335,.8],[1,520,330,.8]],[1]),TW("carpO",[[0,520,365,.55],[1,300,362,.55]],[-1])])])
# 19 miền Trung ngựa giấy, miền Nam mũ áo hia
sp.append([P('rfnha',[["horseO",470,372,1.0,1,{"sp":.001}],R('dad',240,1.55,pose='point',talk=1),TAG('MIỀN TRUNG',360,60)]),
 P('rfnha',[["rfhatset",470,372,1.6],R('mom',240,1.55,pose='point',talk=1),TAG('MIỀN NAM',360,60)])])
# 20 mỗi nơi chọn thứ gần đời mình
sp.append([P('rfnha',[R('mom',150,1.35,talk=1),R('dad',330,1.35),R('grandpa',510,1.35,face=-1),["carpO",150,170,.45,1],["horseO",330,170,.5,1,{"sp":.001}],["rfhatset",510,190,.7]]),
 P('rfnha',[R('mom',200,1.5,pose='wave'),R('dad',360,1.5,pose='wave',talk=1),R('kid',500,1.3,pose='wave',face=-1)])])
# 21 Tóm lại
sp.append([P('rfpaper',[R('tao',360,2.0,y=390,talk=1,pose='wave'),TAG('TÓM LẠI',360,56,1.3)])])
# 22 Ông Táo là người nhà trong bếp
sp.append([P('rfnha',[STV(580,1.25),R('mom',160,1.5),R('tao',330,1.6,talk=1),R('kid',470,1.3,face=-1)])])
# 23 đi cuối năm báo cáo rồi về ăn Tết
sp.append([P('rfsky',[["clouds",90,60,5,30,.95],TW("carpTaoO",[[0,120,360,.9,-.5],[1,560,150,.9,-.3]],[1])]),
 P('rfnha',[W('tao',-60,330,1.55,talk=1),R('mom',500,1.5,face=-1,pose='wave'),R('kid',620,1.3,face=-1,pose='wave'),TAG('ĂN TẾT',360,66)])])
# 24 cá chép, ngựa, hia chỉ là cách đi
sp.append([P('rfnha',[R('tao',200,1.6,talk=1,pose='point'),["carpO",500,300,1.0,1]]),
 P('rfnha',[R('tao',200,1.6,talk=1,pose='point'),["horseO",490,372,1.0,1,{"sp":.001}]]),
 P('rfnha',[R('tao',200,1.6,talk=1,pose='point'),["rfhatset",470,372,1.6]]),
 P('rfnha',[R('tao',360,1.7,talk=1)])])
# 25 tiễn một người thân đi xa
sp.append([P('rfsky',[["clouds",90,60,5,30,.95],R('mom',150,1.4,y=380,pose='wave'),R('kid',270,1.2,y=380,pose='wave'),TW("carpTaoO",[[0,420,300,.8,-.2],[1,720,120,.8,-.4]],[1])]),
 P('rfnha',[R('mom',220,1.55,pose='wave',talk=1),R('tao',440,1.6,face=-1,pose='wave')])])
# 26 Nhà bạn tiễn bằng gì
sp.append([P('rfnha',[["carpO",150,200,.55,1],["horseO",360,210,.6,1,{"sp":.001}],["rfhatset",560,230,.8],["rfq",360,90,1],R('mom',360,1.5,talk=1,pose='point')]),
 P('rfnha',[R('dad',200,1.55,talk=1,look=[1,0]),R('kid',500,1.4,face=-1,pose='point'),["rfq",360,130,1.4]])])
# 27 Bình luận nhé
sp.append([P('rfnha',[R('mom',300,1.7,talk=1,pose='wave'),R('tao',500,1.6,face=-1,pose='wave'),["bubble",360,70,280,60,"Bình luận nhé!",28]])])
# giữ thẻ điểm nhấn cũ theo (câu, cảnh)
for i,g in enumerate(sp):
    for j,s in enumerate(g):
        if i<len(old) and j<len(old[i]) and old[i][j].get('hl'): s['hl']=old[i][j]['hl']
T0=[int(x) for x in open('t106_counts.txt').read().split()]
assert len(T0)==len(sp),(len(T0),len(sp))
bad=[(i,len(p),n) for i,(p,n) in enumerate(zip(sp,T0)) if len(p)<n]
if bad: print('thiếu cảnh (câu,có,cần):',bad); sys.exit(1)
out=[p[:n] for p,n in zip(sp,T0)]
json.dump(out,open('specs/e106.json','w'),ensure_ascii=False)
print('cảnh',sum(len(g) for g in out))
