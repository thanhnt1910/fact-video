import json,sys
old=json.load(open('specs/e106_cu.json'))
def P(bg,o,**k):
    d={"pt":1,"bg":bg,"o":o};d.update(k);return d
TW=lambda nm,kf,rest=None,op=None:["tw2",nm,kf,rest or [],op or {}]
R=lambda cos,x,s=1.55,y=372,**o:["rfp",x,y,s,dict(cos=cos,**o)]
WK=lambda cos,x0,x1,s=1.55,y=372,sp=1.5,**o:TW("rfp",[[0,x0,y,s],[1,x1,y,s]],[dict(cos=cos,walk=sp,**o)])
STV=lambda x=580,s=1.25:["rfstove",x,300,s]
TAG=lambda t,x=360,y=70,s=1:["rftag",x,y,s,t]
GOLD="sepia(1) saturate(6) hue-rotate(-8deg) brightness(1.25)"
PN=lambda x,w,col,objs:["panel",x,0,w,405,col,objs]
sp=[]
# 0 Cuối năm nhà nào cũng tiễn ông Táo về trời
sp.append([P('rfnha',[["rfcalflip",170,170,1.4,5,23],STV(590,1.2),R('tao',590,.8,182,sit=1,face=-1,look=[-1,0])]),
 P('rfnha',[R('mom',200,1.55,pose='bow'),["rfbasin",400,350,1.1],TW("carpO",[[0,400,60,.4,.3],[1,400,325,.4,.2]],[1]),R('kid',560,1.3,face=-1,look=[-1,0])])])
# 1 thả cá chép, đốt ngựa giấy, dâng mũ áo hia
sp.append([P('rfnha',[PN(0,240,'#cfdcd8',[["rfbasin",120,330,1.0],R('kid',50,1.1,372,pose='point')]),PN(240,240,'#cbc6b9',[R('dad',60,1.1,372,pose='point'),["horseO",160,372,.6,1,{"sp":.001}],["flame",160,372,.8,4]]),PN(480,240,'#cbc6b9',[R('mom',70,1.1,372,pose='bow'),["rfhatset",160,372,1.1]])]),
 P('rfnha',[R('dad',170,1.5,look=[1,-1]),TW("horseO",[[0,380,372,1.3],[1,380,350,1.3]],[1,{"sp":.001}],{"alpha":[1,.1]}),["flame",380,372,1.4,5],["sparkle",380,230,14],R('kid',590,1.3,face=-1,look=[-1,-1])])])
# 2 cùng tiễn một ông, sao mỗi nơi một kiểu
sp.append([P('rfsky',[["rfhouse",120,350,.9],["rfhouse",360,350,.9],["rfhouse",600,350,.9],["gate",360,200,.7],["rfpath",120,290,180,230,330,205],["rfpath",360,290,360,260,360,215],["rfpath",600,290,540,230,390,205],R('tao',360,1.3,395,pose='wave',talk=1)]),
 P('rfsky',[["carpO",120,200,.55,1],["horseO",360,230,.55,1,{"sp":.001}],["rfhatset",600,250,.9],["rfq",360,110,1.2],R('tao',360,1.5,395,pose='point',talk=1)])])
# 3 Trước hết, ông Táo là ai
sp.append([P('rfnha',[STV(360,1.5),["smoke",360,160,1.2,150],TW("rfp",[[0,360,300,1.2]],[{"cos":"tao","talk":1}],{"alpha":[.1,.85]}),R('kid',130,1.45,look=[1,0]),["rfq",600,150,1]])])
# 4 thần coi bếp, gần gũi
sp.append([P('rfnha',[PN(0,360,'#bcd6e4',[["rfthrone",180,300,.9],R('jade',180,.9,300,sit=1,talk=1)]),PN(360,360,'#cbc6b9',[["rfstove",260,300,1.0],R('tao',110,1.4,372,talk=1),R('kid',200,1.2,372,look=[-1,0],face=-1)])]),
 P('rfnha',[STV(560,1.3),["sparkle",560,260,10],R('tao',400,1.6,pose='point',talk=1),R('kid',250,1.4,look=[1,0])]),
 P('rfnha',[STV(540,1.3),R('tao',360,1.6,talk=1),R('mom',200,1.5,pose='wave')])])
# 5 hai ông một bà, có tình có nghĩa
sp.append([P('rfnha',[STV(580,1.25),R('tao',150,1.45,pose='point'),R('tao',290,1.45,pose='point'),R('grandma',430,1.45,pose='bow',talk=1)]),
 P('rfnha',[R('kid',90,1.15,look=[1,0]),R('grandma',280,1.5,pose='point',talk=1),["rfmam",470,350,.9],["smoke",470,300,.8,90]]),
 P('rfnha',[["rflight",360,0,200,340],R('tao',200,1.45,talk=1),R('tao',360,1.45),R('grandma',520,1.45),TW("rfscroll",[[0,360,30,1.2],[1,360,200,1.2]],[])]),
 P('rfnha',[R('grandma',360,1.7,talk=1,pose='wave')])])
# 6 ba ông đầu rau
sp.append([P('rfnha',[R('tao',258,1.5,talk=1),R('tao',360,1.5),R('grandma',462,1.5),["flame",360,372,1.2,3]]),
 P('rfnha',[TW("rfp",[[0,258,372,1.5],[1,258,372,1.5]],[{"cos":"tao"}],{"alpha":[1,0]}),TW("rfp",[[0,360,372,1.5],[1,360,372,1.5]],[{"cos":"tao"}],{"alpha":[1,0]}),TW("rfp",[[0,462,372,1.5],[1,462,372,1.5]],[{"cos":"grandma"}],{"alpha":[1,0]}),TW("rflumps",[[0,360,372,1.7],[1,360,372,1.7]],[],{"alpha":[0,1]}),["sparkle",360,230,12]]),
 P('rfnha',[["rflumps",360,372,1.7],["flame",360,372,1.1,3],["smoke",360,240,1,110]]),
 P('rfnha',[["rflumps",360,372,1.7],["flame",360,372,1.1,3],R('kid',130,1.5,pose='point',talk=1),R('mom',600,1.5,face=-1)])])
# 7 hai chuyện khác nhau nhưng đều là người nhà trong bếp
sp.append([P('rfnha',[PN(0,360,'#cbc6b9',[R('tao',90,1.0,372),R('tao',180,1.0,372),R('grandma',270,1.0,372,talk=1),["smoke",180,250,1,100]]),PN(360,360,'#cbc6b9',[["rflumps",180,372,1.2],["smoke",180,250,1,100]])]),
 P('rfnha',[STV(110,.9),STV(610,.9),R('kid',360,1.7,pose='point',talk=1),["smoke",110,160,.9,90],["smoke",610,160,.9,90]])])
# 8 cúng ông, tiễn ông
sp.append([P('rfnha',[["rfaltar",560,300,1.2],["smoke",560,170,.7,100],R('mom',380,1.6,pose='bow',talk=1)]),
 P('rfnha',[R('mom',140,1.5,pose='wave',look=[1,0]),WK('tao',300,640,1.55,sp=1.3,item=['rfbundle',6,-4,.9])])])
# 9 Vậy ông đi đâu
sp.append([P('rfsky',[["clouds",70,60,5,30,.95],["smoke",360,410,1.6,380],TW("rfp",[[0,360,390,1.0],[1,360,110,1.0]],[{"cos":"tao","sit":1}])])])
# 10 lên trời báo Ngọc Hoàng, giao thừa trở về
sp.append([P('rfsky',[["clouds",70,60,5,30,.95],["rfthrone",530,330,1.0],R('jade',530,1.0,300,sit=1,face=-1,talk=1),R('tao',250,1.3,330,pose='bow'),["rfscroll",350,270,1]]),
 P('rfpaper',[["rfso",380,200,1.6],R('tao',110,1.6,395,pose='point',talk=1)]),
 P('rfnha',[["rfcalflip",190,170,1.3,20,"GIAO THỪA","THÁNG CHẠP"],STV(570,1.25),WK('tao',340,480,1.5,sp=1.2)])])
# 11 lau bếp, dọn nhà
sp.append([P('rfnha',[STV(560,1.25),R('mom',330,1.55,pose='point',talk=1),["rfmop",440,372,1.4,7],["sparkle",560,230,10]]),
 P('rfnha',[R('dad',230,1.55,pose='wave',talk=1),["rfmop",340,330,1.5,5],["sparkle",230,120,10],R('kid',520,1.3,face=-1)]),
 P('rfnha',[["rfaltar",420,300,1.3],R('kid',260,1.4,pose='wave'),["sparkle",420,190,16],R('mom',600,1.5,face=-1,talk=1)]),
 P('rfnha',[STV(560,1.25),["sparkle",560,200,16],R('mom',150,1.5),R('dad',300,1.5,talk=1)])])
# 12 ông đi báo cáo, cả nhà sửa soạn đón Tết
sp.append([P('rfnha',[R('dad',200,1.55,pose='wave',talk=1),["rfscroll",262,120,1.3],R('mom',480,1.5,pose='point'),["rfbanh",410,350,1.3]]),
 P('rfnha',[STV(580,1.25),R('mom',180,1.5,look=[1,0]),R('dad',320,1.5,look=[1,0],talk=1),R('kid',450,1.3,look=[1,0])])])
# 13 ngày hai mươi ba
sp.append([P('rfnha',[["rfcalflip",360,255,1.6,23,23],R('tao',360,.8,128,sit=1,look=[1,0],talk=1)]),
 P('rfnha',[["rfcalflip",190,250,1.3,23,23],["rfcalflip",530,250,1.3,30,"GIAO THỪA","THÁNG CHẠP"],TW("rfp",[[0,190,140,.7],[1,530,140,.7]],[{"cos":"tao","sit":1}])])])
# 14 người đi xa thì cần cách đi
sp.append([P('rfsky',[["clouds",70,70,5,30,.95],["rfpath",120,390,300,330,640,120],R('tao',130,1.5,395,look=[1,-.5],talk=1,item=['rfbundle',6,-4,.9])])])
# 15 đường xa, con vật có phép
sp.append([P('rfsky',[["carpO",230,320,.6,1],["horseO",390,340,.6,1,{"sp":.001}],["rfhatset",560,360,.9],TW("rfp",[[0,60,395,1.4],[1,330,395,1.4]],[{"cos":"tao","walk":1.2,"talk":1}])]),
 P('rfsky',[TW("carpO",[[0,400,300,.6],[1,400,270,1.3]],[1],{"filter":GOLD,"glow":22}),["sparkle",400,220,14],R('tao',170,1.5,395,pose='point',talk=1)])])
# 16 miền Bắc: cá chép
sp.append([P('rfao',[TW("carpO",[[0,300,300,.8],[1,640,290,.8]],[1]),TW("carpTaoO",[[0,100,315,1.2],[1,520,305,1.2]],[1])]),
 P('rfao',[TW("carpO",[[0,200,300,.9],[1,420,330,.9]],[1]),TW("carpO",[[0,500,350,.7],[1,300,345,.7]],[-1]),TAG('MIỀN BẮC',360,60)])])
# 17 vượt Vũ Môn hóa rồng
sp.append([P('rfpaper',[["rfthac",360,390,1.1],TW("carpO",[[0,250,390,.6,-.6],[.5,285,170,.6,-.4],[1,240,330,.6,.9]],[1]),TW("carpO",[[0,470,390,.6,-.4],[.5,440,190,.6,0],[1,480,330,.6,.9]],[1]),TAG('VŨ MÔN',360,50)]),
 P('rfpaper',[["rfthac",360,390,1.1],TW("carpO",[[0,300,380,.9,-.5],[.55,360,120,.9,-1.2],[1,520,120,.9,-.3]],[1],{"filter":GOLD,"glow":24,"trail":16}),["sparkle",360,60,14]])])
# 18 ao hồ nơi nào cũng có cá chép
sp.append([P('rfao',[TW("rfhouse",[[0,300,250,1.1],[1,150,250,1.1]],[]),TW("rfbasin",[[0,560,345,1.5],[1,430,345,1.5]],[]),R('kid',110,1.4,300,pose='point',talk=1)]),
 P('rfao',[TW("rfhouse",[[0,600,250,1.1],[1,450,250,1.1]],[]),TW("rfbasin",[[0,300,345,1.5],[1,180,345,1.5]],[]),R('mom',560,1.4,300,face=-1,talk=1)]),
 P('rfao',[["rfbasin",360,345,1.7],["sparkle",360,300,14],R('tao',130,1.4,300,pose='point',talk=1)])])
# 19 Trung ngựa giấy, Nam mũ áo hia
sp.append([P('rfnha',[["rfhouse",120,300,1.0],["flame",420,372,1.2,5],TW("horseO",[[0,420,372,1.1],[.45,420,372,1.1],[1,780,100,1.1,-.35]],[1,{"sp":9}],{"trail":18,"filter":GOLD,"glow":20}),TAG('MIỀN TRUNG',360,60)]),
 P('rfnha',[["rfhatset",430,372,1.7],["sparkle",430,250,12],R('mom',240,1.55,pose='point',talk=1),TAG('MIỀN NAM',360,60)])])
# 20 mỗi nơi chọn thứ gần đời mình
sp.append([P('rfao',[["rfhouse",130,350,.9],["rfhouse",360,350,.9],["rfhouse",590,350,.9],TW("carpO",[[0,130,280,.5],[1,130,170,.5]],[1]),TW("horseO",[[0,360,290,.5],[1,360,180,.5]],[1,{"sp":.001}]),TW("rfhatset",[[0,590,300,.9],[1,590,190,.9]],[])]),
 P('rfsky',[TW("carpO",[[0,130,260,.5],[1,330,190,.5]],[1]),TW("horseO",[[0,360,260,.5],[1,360,190,.5]],[1,{"sp":.001}]),TW("rfhatset",[[0,590,260,.9],[1,420,200,.9]],[]),["sparkle",360,170,14]])])
# 21 Tóm lại
sp.append([P('rfsky',[["rfpath",110,380,200,240,330,205],["rfpath",360,380,360,300,360,215],["rfpath",610,380,520,240,390,205],["gate",360,200,.8],["carpO",110,350,.5,1],["horseO",360,360,.5,1,{"sp":.001}],["rfhatset",610,380,.8],TAG('TÓM LẠI',360,60,1.2)])])
# 22 Ông Táo là người nhà trong bếp
sp.append([P('rfnha',[["rfmam",360,345,1.4],R('mom',160,1.4,330),R('tao',330,1.5,330,talk=1),R('kid',490,1.2,330,face=-1,pose='point'),R('dad',610,1.4,330,face=-1)])])
# 23 đi báo cáo rồi về ăn Tết
sp.append([P('rfnha',[STV(570,1.3),TW("carpTaoO",[[0,200,30,.8,.6],[1,500,215,.8,.9]],[1])]),
 P('rfnha',[STV(540,1.3),["sparkle",540,230,14],["rfbanh",160,350,1.2],["rfbanh",230,350,1.2],R('kid',360,1.4,pose='wave',talk=1),R('tao',460,.9,200,sit=1,face=-1,look=[-1,0])])])
# 24 cá chép, ngựa, hia chỉ là cách đi
sp.append([P('rfsky',[["clouds",70,60,5,30,.95],["carpTaoO",360,300,1.5,1]]),
 P('rfsky',[["clouds",70,60,5,30,.95],["horseTaoO",360,370,1.3,1]]),
 P('rfnha',[["rfhatset",560,372,1.4],WK('tao',80,460,1.7,sp=1.1,talk=1)]),
 P('rfnha',[R('tao',320,1.7,talk=1),R('kid',500,1.3,face=-1,pose='wave')])])
# 25 tiễn người thân đi xa
sp.append([P('rfsky',[["clouds",70,60,5,30,.95],R('mom',150,1.4,382,pose='wave'),R('kid',270,1.2,382,pose='wave'),TW("carpTaoO",[[0,420,300,.8,-.2],[1,740,120,.8,-.5]],[1])]),
 P('rfsky',[WK('kid',80,440,1.3,y=382,sp=1.9),TW("carpTaoO",[[0,480,200,.8,-.15],[1,760,60,.8,-.4]],[1])])])
# 26 Nhà bạn tiễn ông Táo bằng gì
sp.append([P('rfnha',[PN(0,240,'#bcd6e4',[["rfbasin",120,170,1.0]]),PN(240,240,'#cbc6b9',[["horseO",120,190,.8,1,{"sp":.001}]]),PN(480,240,'#cbc6b9',[["rfhatset",110,190,1.3]]),R('kid',360,1.25,400,pose='point',talk=1)]),
 P('rfnha',[R('kid',190,1.7,talk=1,look=[1,0]),["rfq",190,90,1.3],["bubble",500,200,250,60,"Nhà bạn chọn cửa nào?",22]])])
# 27 Bình luận nhé
sp.append([P('rfnha',[STV(560,1.3),["smoke",560,190,.8,90],TW("rfp",[[0,560,330,1.0],[1,560,270,1.0]],[{"cos":"tao","pose":"wave"}]),R('kid',250,1.6,pose='wave',talk=1),["bubble",400,60,260,56,"Bình luận nhé!",26]])])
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
