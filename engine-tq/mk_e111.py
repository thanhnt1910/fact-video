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
FD=lambda x,y=430,s=1.2,sg=0:["dgfield",x,y,CL(x,150,s),sg]
BT=lambda x,y=430,s=1.3,it=0:["dgboat",x,y,CL(x,130,s),it]
A=lambda *a:list(a)
# 0-3 hook
sp.append([P(RM,[AL(450,440,2.0),D('grandpa',200,2.0,look=1,talk=1)]),P(RM,[AL(360,440,2.4),TAGT(360,90,1.6,'hương hỏa')])])
sp.append([P(V,[FD(360,440,1.5,1),D('grandpa',190,1.8,look=1,talk=1)]),P(V,[FD(360,440,1.9,1)])])
sp.append([P(RM,[D('grandpa',200,2.0,pose='point',talk=1),TB(),SCR(470,260,1.5,190,1)]),P(V,[FD(250,440,1.3,1),IT('nha',470,430,1.9)]),P(RM,[D('dad',230,2.0,pose='hold',look=1),AL(470,440,1.6)])])
sp.append([P(RM,[D('kid',230,2.1,look=1,talk=1),AL(470,440,1.6),RFQ(360,60,1.5)]),P(RM,[AL(360,440,2.6),RFQ(360,30,1.4)])])
# 4-8 người xưa nghĩ gì
sp.append([P(RM,[D('grandpa',200,2.0,look=1,talk=1),AL(470,440,1.7)])])
sp.append([P(RM,[D('mom',210,2.0,look=1),AL(470,440,1.8),SP(470,160,10)]),P(SKY,[AL(360,520,2.0),SP(360,120,12),SP(300,420,8)]),P(RM,[D('dad',240,2.1,pose='bow'),AL(470,440,1.7),["dgsteam",470,200,1.2]])])
sp.append([P(PP,[BT(360,330,1.6,0),SP(360,200,8)]),P(PP,[["dgwind",180,520,1.1],BT(360,330,1.9,0)])])
sp.append([P(PP,[BT(360,320,2.0,1),TAGT(360,100,1.7,'2.500 năm')]),P(PP,[BT(360,320,2.2,1),TAGT(360,100,1.6,'107 món')]),P(PP,[IT('coin',240,340,2.4),IT('pot',360,350,2.2),IT('man',490,350,2.2)])])
sp.append([P(SKY,[BT(360,330,2.0,1),SP(360,260,12),SP(220,300,8)]),P(SKY,[BT(360,330,2.2,0),["dgat",.3,"sparkle",360,240,14]])])
# 9-13 nguồn gốc
sp.append([P(RM,[D('kid',360,2.4,y=450,talk=1,look=0),RFQ(500,50,1.7)])])
sp.append([P(RM,[D('quan',200,2.0,look=1,talk=1),D('grandpa',520,2.0,look=-1),RFQ(360,60,1.6)]),P(RM,[D('quan',200,2.0,pose='hold',look=1),D('grandpa',520,2.0,pose='hold',look=-1),SP(360,80,8)])])
sp.append([P(RM,[D('quan',230,2.1,talk=1,pose='point'),TB(),SCR(470,260,1.5,190,0),TAGT(360,80,1.5,"phương bắc")]),P(V,[D('quan',200,1.9,look=1,talk=1),TAGT(480,200,1.5,"phương bắc")])])
sp.append([P(RM,[D('grandpa',200,2.0,pose='hold',talk=1),AL(470,440,1.7)]),P(RM,[D('quan',200,2.0,look=1),TB(),SCR(480,270,1.5,190,1),["dgbrush",330,300,1.2,-.5]]),P(RM,[AL(360,440,2.3),SP(360,100,10)])])
sp.append([P(RM,[D('kid',175,1.9,pose='bow'),D('dad',545,1.9,pose='bow'),AL(360,440,1.4),TAGT(360,120,1.6,'hiếu')]),P(RM,[D('kid',250,2.1,pose='bow'),AL(480,440,1.8),TAGT(360,80,1.5,'hiếu')])])
# 14-18 thành nếp
sp.append([P(RM,[D('grandpa',210,2.0,talk=1,look=1),D('kid',500,1.7,look=-1),SP(360,80,8)])])
sp.append([P(RM,[SCR(360,250,2.0,220,1),["dgbrush",470,300,1.6,-.6]]),P(V,[IT('nha',200,430,1.5),IT('nha',360,430,1.5),IT('nha',520,430,1.5)]),P(RM,[D('quan',200,2.0,look=1),TB(),SCR(480,260,1.5,200,1)])])
sp.append([P(RM,[D('quan',230,2.1,pose='hold',look=1,talk=1),TB(),SCR(470,255,1.6,210,1)]),P(RM,[SCR(360,250,2.1,230,1),SP(360,80,8)])])
sp.append([P(V,[FD(360,440,1.6,1),TAGT(360,120,1.5,'một phần')]),P(RM,[AL(450,440,1.8),D('mom',200,2.0,look=1,talk=1),SCR(480,230,1.0,150,1)]),P(V,[FD(250,440,1.2,1),AL(500,440,1.4,0)])])
sp.append([P(RM,[D('mom',190,1.8,pose='bow'),D('dad',530,1.8,look=-1),AL(360,440,1.6),TAGT(360,60,1.3,'cưới hỏi')]),P(RM,[D('mom',200,1.9,pose='hold',look=1),AL(480,440,1.7),TAGT(360,80,1.4,'sinh con')]),P(RM,[D('dad',220,2.0,pose='bow'),AL(480,440,1.7),["dgsteam",480,200,1.2]])])
# 19-22 góc nhìn
sp.append([P(RM,[D('kid',240,2.1,pose='bow'),AL(480,440,1.8)]),P(RM,[D('dad',230,2.0,pose='hold',look=1,talk=1),AL(470,440,1.7),TAGT(360,80,1.4,'nhớ ơn')])])
sp.append([P(RM,[D('grandpa',200,2.0,look=1,talk=1),AL(470,440,1.8),SP(470,150,10)])])
sp.append([P(RM,[D('mom',175,1.8,look=1),D('kid',320,1.5,look=-1),AL(500,440,1.5),D('dad',420,1.7,y=520,talk=1,look=1) if False else SP(500,150,8)])])
sp.append([P(RM,[IT('mam',200,420,1.8),AL(480,440,1.8),TAGT(360,60,1.4,'tấm lòng')]),P(RM,[D('grandpa',200,2.0,pose='hold',talk=1),AL(470,440,1.8)])])
# 23-25 câu hỏi
sp.append([P(V,[IT('nha',360,430,2.4),RFQ(360,60,1.6)])])
sp.append([P(RM,[D('mom',190,2.0,look=1),D('dad',330,1.8,look=1,talk=1),AL(510,440,1.4),RFQ(360,40,1.3)])])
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
