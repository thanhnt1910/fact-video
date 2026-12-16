import json,sys
def P(bgp,o,**k):
    d={"pt":1,"bg":"rfpaper","o":[bgp]+o+[["dgfx"]]};d.update(k);return d
TW=lambda nm,kf,rest=None,op=None:["tw2",nm,kf,rest or [],op or {}]
def D(kind,x,s=2.0,y=432,**o): return ["dgp",x,y,s,kind,o]
RM=["dgroom"];V=["dgvillage"];PP=["dgpaper"];SKY=["dgthien"];NI=["dgdem"]
TB=lambda y=335:["dgtable",y]
RFQ=lambda x,y,s=1.4:["rfq",x,y,s]
SP=lambda x,y,n=10:["sparkle",x,y,n]
def CL(x,hw,s): return min(s,max(.3,min(x-140,580-x))/hw)
BURN=lambda x,y=428,s=1.5:["dgburn",x,y,CL(x,48,s),1]
MONEY=lambda x,y,s=1.6,n=5:["dgmoney",x,y,CL(x,34,s),n]
IT=lambda k,x,y,s=1.8:["dgitem",k,x,y,CL(x,60,s)]
TAGT=lambda x,y,s,txt,c='#f0e0b0':["dglabel",x,y,s*.75,c,txt]
SCR=lambda x,y,s=1.3,w=200,red=0:["dgscroll2",x,y,CL(x,w/2+10,s),w,red]
sp=[]
AL=lambda x,y=432,s=1.5,sm=1:["dgaltar",x,y,s,sm]
BAT=lambda x,y,s=1.8,n=1,b=None:["dgbat",x,y,s,n,b]
HAND=lambda x,y,s=1.3,r=0,st=1:["dghand",x,y,s,r,st]
GH=lambda x,s=2.0,kind='grandpa',y=432,**o:["dgghost",x,y,s,kind,o]
CROP=lambda x,y=420,s=1.5,sg=1:["dgcrop",x,y,CL(x,150,s),sg]
DIG=lambda x,y,s,total,boat=0:["dgdig",x,y,s,total,boat]
ARW=lambda x1,y1,x2,y2,c='#c8281c',w=12:["dgarrow",x1,y1,x2,y2,c,w]
def BOATTW(x0,x1,y=300,s=1.3,it=1): return TW("dgboat",[[0,x0,y,s],[1,x1,y,s]],[it],{"bob":[4,3]})

LAMP=["dglamp",230,400,2.0]
STONE=lambda x,y,s,t:["dgstone",x,y,s,t]
# 0 nghĩa gốc nhang và lửa đèn
sp.append([P(RM,[LAMP,HAND(365,351,1.1,-1.2,3),SP(250,300,6)]),P(RM,[BAT(360,400,2.4,3,1)])])
# 1 gọi thửa ruộng là ruộng hương hỏa
sp.append([P(V,[CROP(360,420,1.8,1),["dgsteam",360,250,2.2]]),P(V,[CROP(360,420,1.8,1),TAGT(360,80,1.5,'hương hỏa')])])
# 2 phần ruộng giữ lại riêng lo nhang đèn
sp.append([P(V,[CROP(230,430,1.2,1),D('kid',470,1.8,look=-1,pose='hold')]),P(V,[CROP(250,430,1.0,0),CROP(470,430,1.0,1),TAGT(360,80,1.4,'giữ lại')])])
# 3 luật cũ ghi hẳn; vì sao nén nhang quan trọng
sp.append([P(RM,[SCR(360,230,2.0,230,1),SP(360,110,8)]),P(RM,[BAT(200,400,1.4,1),SCR(460,250,1.9,230,1),RFQ(330,60,1.5)])])
# 4 người mất không biến đi hẳn
sp.append([P(RM,[D('dad',215,2.0,look=1),AL(480,440,1.5),GH(390,2.0,'grandpa')]),P(RM,[D('mom',215,2.0,look=1),AL(480,440,1.5),GH(390,2.0,'grandpa')])])
# 5 khôn khi sống thiêng khi mất
sp.append([P(RM,[D('kid',300,1.7,look=1),GH(420,2.1,'grandpa'),AL(530,440,1.1)]),P(RM,[AL(360,440,2.0),GH(360,2.2,'grandpa',y=300)])])
# 6 quở, che chở
sp.append([P(RM,[D('kid',250,1.9,pose='bow'),["dgbowl",360,430,1.6],GH(470,2.1,'grandpa')]),P(RM,[D('kid',300,1.7,look=1),GH(430,2.1,'grandpa'),AL(540,440,1.0)])])
# 7 việc lớn thưa ông bà
sp.append([P(RM,[D('mom',190,1.8,pose='bow'),D('dad',530,1.8,pose='bow'),AL(360,440,1.5),TAGT(360,60,1.4,'cưới hỏi')]),P(RM,[D('mom',200,1.9,pose='hold',look=1),AL(480,440,1.7),TAGT(360,80,1.4,'sinh con')]),P(V,[IT('nha',200,430,1.7),TW("dgp",[[0,330,432,1.8],[1,640,432,1.8]],["dad",{"walk":2.2}]),TAGT(360,70,1.4,'đi xa')])])
# 8 Việt Khê, mộ 2.500 tuổi
sp.append([P(PP,[DIG(360,270,1.1,0,1),TAGT(360,60,1.6,'2.500 năm')]),P(PP,[DIG(360,270,1.1,0,1)])])
# 9 quan tài thuyền, 107 món
sp.append([P(PP,[DIG(360,270,1.1,107,1)]),P(PP,[DIG(360,270,1.1,107,2)])])
# 10 thuyền đưa hồn
sp.append([P(SKY,[["dgriver",290],BOATTW(200,420,285),SP(300,200,10)]),P(SKY,[["dgriver",290],BOATTW(420,720,285),SP(520,200,12)])])
# 11 hai cách nói
sp.append([P(RM,[AL(360,440,1.7),ARW(300,260,200,260),ARW(420,260,520,260),RFQ(360,70,1.6)])])
# 12 theo sách vở từ phương bắc
sp.append([P(V,[ARW(360,40,360,250,'#2a5a8a',16),TAGT(360,300,1.6,'phương bắc')]),P(RM,[SCR(360,110,1.4,200,1),AL(360,440,1.3)])])
# 13 thắp nhang từ trước khi có sách; nhà Nho ghi lại
sp.append([P(RM,[AL(360,440,2.2)]),P(RM,[D('quan',230,2.0,pose='hold'),TB(),SCR(470,260,1.5,190,1),["dgbrush",370,300,1.2,-.5]])])
# 14 chữ hiếu làm nếp ăn sâu
sp.append([P(RM,[STONE(360,420,2.2,'hiếu')]),P(RM,[STONE(360,420,2.0,'hiếu'),AL(360,280,1.4)])])
# 15 lời ông dặn cháu
sp.append([P(RM,[D('grandpa',175,1.9,look=-1),D('kid',380,1.6,look=1),D('kid',540,1.2,look=1),TW("dglabel",[[0,250,330,1.1],[1,370,330,1.1]],['#f4ecd0','lời dặn'],{"alpha":[1,.7]})])])
# 16 thế kỷ 18 chép sách lễ
sp.append([P(RM,[D('quan',215,2.0,pose='hold'),TB(),SCR(470,260,1.5,200,1),["dgbrush",340,300,1.3,-.5]]),P(RM,[SCR(360,250,2.0,220,1),["dgbrush",470,300,1.6,-.6]])])
# 17 nhà nào cũng làm theo cách của mình
sp.append([P(RM,[TB(),BAT(230,330,1.0,1),BAT(360,330,1.0,3),BAT(490,330,1.0,2)]),P(V,[IT('nha',200,430,1.5),IT('nha',360,430,1.5),IT('nha',520,430,1.5)])])
# 18 ghi vào luật
sp.append([P(RM,[SCR(360,300,2.1,230,1),TW("dgseal",[[0,360,40,1.8],[1,360,230,1.8]],[],{})])])
# 19 phần ruộng giữ lại gọi hương hỏa, nhang đèn, phần mộ
sp.append([P(V,[CROP(250,430,1.3,1),["dglamp",470,400,1.7]]),P(RM,[BAT(230,390,1.8,3),["dglamp",360,400,1.7],STONE(490,400,1.3,'mộ')])])
# 20 ngày nay nhà nào cũng có bàn thờ
sp.append([P(V,[["dghouse",360,420,.95]])])
# 21 mâm cỗ hay một nén nhang
sp.append([P(RM,[IT('mam',360,400,2.4),BAT(540,380,1.0,3)]),P(RM,[BAT(360,400,2.4,1,1),SP(360,180,8)])])
# 22 cả hai là cách nhớ người đi trước
sp.append([P(RM,[D('grandpa',170,1.7,pose='bow'),D('dad',270,1.7,pose='bow'),D('kid',365,1.4,pose='bow'),AL(500,440,1.4)])])
# 23 bàn thờ ở đâu
sp.append([P(V,[["dghouse",360,420,.95],RFQ(360,40,1.3)])])
# 24 ai thắp nén nhang đầu tiên
sp.append([P(RM,[D('grandpa',165,1.6,look=1),D('dad',255,1.6,look=1),D('kid',345,1.4,pose='hold',look=1),BAT(490,400,1.3,0),RFQ(300,60,1.5)])])
# 25 bình luận
sp.append([P(V,[D('kid',250,2.2,pose='wave',talk=1),D('mom',490,1.9,f=-1),["bubble",360,60,300,60,"Bình luận nhé!",28]])])
o=sp
sp=[o[0],o[1],o[2],[o[3][0]],[o[3][1]],o[4],o[5],o[6],o[7]]+[[o[8][1]],[o[8][0]]]+[o[9],o[10]]
# old11 đã gồm cả hai ý: tách thành "Còn tục thờ có từ lúc nào?" và "Có hai cách nói"
sp+=[[P(RM,[AL(360,440,1.8),RFQ(360,70,2.0)])],[P(RM,[AL(360,440,1.7),ARW(300,260,200,260),ARW(420,260,520,260)])]]
sp+=o[12:]
sp[8]=o[7] if False else sp[8]
assert len(sp)==29,len(sp)
assert len(sp)==29,len(sp)
TRM={5:'may',9:'cuon',13:'lich',16:'giay',21:'lich',23:'may',26:'giay'}
for i,t in TRM.items(): sp[i][0]['tr']=t
T0=[int(x) for x in open('t112_counts.txt').read().split()] if len(sys.argv)<2 else [1]*29
assert len(T0)==29
bad=[(i,len(p),n) for i,(p,n) in enumerate(zip(sp,T0)) if len(p)<n]
if bad: print('thiếu cảnh',bad);sys.exit(1)
out=[p[:n] for p,n in zip(sp,T0)]

# QT17/21f: người chỉ minh hoạ; không talk, không chỉ tay/vẫy tay, trừ câu thoại cuối (bình luận)
def QT17(out):
    for gi,g in enumerate(out):
        if gi==len(out)-1: continue
        for sp in g:
            for o in sp['o']:
                if o[0]=='dgp' and isinstance(o[5],dict):
                    o[5].pop('talk',None)
                    if o[5].get('pose') in ('point','wave'): o[5].pop('pose')
QT17(out)
json.dump(out,open('specs/e112.json','w'),ensure_ascii=False)
print('cảnh',sum(len(g) for g in out))
