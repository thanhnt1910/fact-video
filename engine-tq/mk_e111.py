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
# 0 hương hỏa là nhang và đèn
sp.append([P(RM,[["dglamp",230,400,2.0],HAND(365,351,1.1,-1.2,3),SP(250,300,6)]),P(RM,[BAT(360,400,2.4,3,1)])])
# 1 tên thửa ruộng
sp.append([P(V,[CROP(360,420,1.8,1),["dgsteam",360,250,2.2]])])
# 2 luật cũ bảo để lại một phần
sp.append([P(RM,[SCR(360,240,2.1,230,1),SP(360,120,8)]),P(V,[CROP(300,420,1.4,1),IT('nha',500,430,1.8),TAGT(360,80,1.5,'một phần')])])
# 3 nén nhang vì sao vào luật
sp.append([P(RM,[BAT(200,400,1.4,1),SCR(460,250,1.9,230,1),RFQ(330,60,1.5)])])
# 4 người mất không biến đi hẳn
sp.append([P(RM,[D('dad',215,2.0,look=1),AL(480,440,1.5),GH(390,2.0,'grandpa')])])
# 5 khôn/thiêng, quở trách hoặc che chở
sp.append([P(RM,[D('kid',300,1.7,look=1),GH(420,2.1,'grandpa'),AL(530,440,1.1)]),P(RM,[D('kid',250,1.9,pose='bow'),["dgbowl",360,430,1.6],GH(470,2.1,'grandpa')])])
# 6 dấu vết nằm dưới đất
sp.append([P(PP,[DIG(360,270,1.1,0,1)])])
# 7 mộ 2.500 tuổi, 107 món
sp.append([P(PP,[DIG(360,270,1.1,0,1),TAGT(360,60,1.6,'2.500 năm')]),P(PP,[DIG(360,270,1.1,107,0)])])
# 8 thuyền đưa hồn
sp.append([P(SKY,[["dgriver",290],BOATTW(200,420,285),SP(300,200,10)]),P(SKY,[["dgriver",290],BOATTW(420,720,285),SP(520,200,12)])])
# 9 bắt đầu từ lúc nào
sp.append([P(PP,[ARW(360,380,360,90,'#8a5a32',16),RFQ(360,70,2.0)])])
# 10 chưa thống nhất
sp.append([P(RM,[SCR(235,250,1.1,150,0),SCR(485,250,1.1,150,0),ARW(330,340,230,340),ARW(390,340,490,340),RFQ(360,60,1.4)])])
# 11 thời bị đô hộ, phương bắc
sp.append([P(V,[ARW(360,40,360,250,'#2a5a8a',16),TAGT(360,300,1.6,'phương bắc')]),P(RM,[SCR(360,110,1.4,200,1),AL(360,440,1.3)])])
# 12 có sẵn từ trước, Nho giáo thành nghi lễ
sp.append([P(RM,[AL(360,440,2.2)]),P(RM,[D('quan',230,2.0,pose='hold'),TB(),SCR(470,260,1.5,190,1),["dgbrush",370,300,1.2,-.5]])])
# 13 chữ hiếu nền tảng
sp.append([P(RM,[["dgstone",360,420,2.2,'hiếu']]),P(RM,[["dgstone",360,420,2.0,'hiếu'],AL(360,280,1.4)])])
# 14 truyền miệng
sp.append([P(RM,[D('grandpa',175,1.9,look=-1),D('kid',380,1.6,look=1),D('kid',540,1.2,look=1),TW("dglabel",[[0,250,330,1.1],[1,370,330,1.1]],['#f4ecd0','lời dặn'],{"alpha":[1,.7]})])])
# 15 thế kỷ 18 chép sách; mỗi nhà một khác
sp.append([P(RM,[D('quan',215,2.0,pose='hold'),TB(),SCR(470,260,1.5,200,1),["dgbrush",340,300,1.3,-.5]]),P(RM,[TB(),BAT(230,330,1.0,1),BAT(360,330,1.0,3),BAT(490,330,1.0,2)])])
# 16 vào luật
sp.append([P(RM,[SCR(360,300,2.1,230,1),TW("dgseal",[[0,360,40,1.8],[1,360,230,1.8]],[],{})])])
# 17 phần của cải làm hương hỏa, lo nhang đèn, giữ phần mộ
sp.append([P(V,[IT('nha',230,430,1.8),CROP(480,420,1.2,1),TAGT(360,80,1.5,'hương hỏa')]),P(RM,[BAT(230,390,1.8,3),["dglamp",360,400,1.7],["dgstone",490,400,1.3,'mộ']])])
# 18 cưới hỏi, sinh con, làm nhà, đi xa
sp.append([P(RM,[D('mom',190,1.8,pose='bow'),D('dad',530,1.8,pose='bow'),AL(360,440,1.5),TAGT(360,60,1.4,'cưới hỏi')]),P(V,[IT('nha',200,430,1.7),TW("dgp",[[0,330,432,1.8],[1,640,432,1.8]],["dad",{"walk":2.2}]),TAGT(360,70,1.4,'đi xa')])])
# 19 đạo hiếu, nhớ ơn
sp.append([P(RM,[D('kid',190,1.9,pose='hold'),AL(480,440,1.8),TW("dgbowl",[[0,250,330,1.5],[1,440,300,1.5]],[],{})]),P(RM,[AL(360,440,2.4),["dgbowl",360,250,1.8]])])
# 20 người mất vẫn ở bên mình
sp.append([P(RM,[D('dad',215,2.0,look=-1,sit=1),GH(430,2.0,'grandpa',look=-1),["dgbowl",330,360,1.5],TB(380)])])
# 21 nếp quen nhà
sp.append([P(RM,[D('grandpa',170,1.7,pose='bow'),D('dad',270,1.7,pose='bow'),D('kid',365,1.4,pose='bow'),AL(500,440,1.4)])])
# 22 không cần cỗ cao, một nén nhang là tấm lòng
sp.append([P(RM,[IT('mam',360,400,2.4),BAT(540,380,1.0,3)]),P(RM,[BAT(360,400,2.4,1,1),SP(360,180,8)])])
# 23 nhà bạn đặt bàn thờ ở đâu
sp.append([P(V,[["dghouse",360,420,.95],RFQ(360,40,1.3)])])
# 24 ai thắp nén nhang đầu tiên: ba thế hệ quanh bát hương trống, một người cầm nén nhang chưa thắp
sp.append([P(RM,[D('grandpa',165,1.6,look=1),D('dad',255,1.6,look=1),D('kid',345,1.4,pose='hold',look=1),BAT(490,400,1.3,0),RFQ(300,60,1.5)])])
# 25 bình luận
sp.append([P(V,[D('kid',250,2.2,pose='wave',talk=1),D('mom',490,1.9,f=-1),["bubble",360,60,300,60,"Bình luận nhé!",28]])])
assert len(sp)==26,len(sp)
TRM={4:'may',9:'cuon',14:'lich',16:'giay',23:'may'}
for i,t in TRM.items(): sp[i][0]['tr']=t
T0=[int(x) for x in open('t111_counts.txt').read().split()] if len(sys.argv)<2 else [1]*26
assert len(T0)==26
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
json.dump(out,open('specs/e111.json','w'),ensure_ascii=False)
print('cảnh',sum(len(g) for g in out))
