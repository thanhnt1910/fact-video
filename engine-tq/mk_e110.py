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
# ---- P0 hook (0-4)
sp.append([P(RM,[D('dad',230,pose='hold',look=1),TB(),MONEY(470,333,1.9,8)]),P(RM,[D('dad',360,2.3,talk=1),TB(),MONEY(200,333,1.6,9),MONEY(520,333,1.6,9)])])
sp.append([P(RM,[D('mom',190,1.9,look=1),D('kid',520,1.7,look=-1),["dgbox",360,430,1.1,0],BURN(360,330,1.1)]),P(RM,[D('mom',210,1.9,look=1),BURN(430,430,2.0),["dgat",.2,"dgsheet",430,200,1.3,.3]]),P(RM,[D('dad',360,1.9,y=470,talk=1),["dgbox",360,470,1.1,.2],D('mom',170,1.5,look=1),D('kid',560,1.4,look=-1)])])
sp.append([P(RM,[D('dad',360,2.0,y=470,pose='wave',talk=1),["dgbox",360,470,1.1,.5],D('mom',170,1.5,look=1),D('kid',560,1.4,look=-1),SP(360,60,12)]),P(SKY,[TW("dgwind",[[0,200,500,1]],[]) if False else ["dgwind",180,520,1.4],["dgmoney",360,480,1.6,6],SP(360,120,12)]),P(SKY,[IT('coin',360,300,3.0),SP(360,200,12),["dgwind",200,560,1.2]])])
sp.append([P(RM,[D('kid',250,2.0,look=1,pose='point'),SCR(470,250,1.5,200,1)]),P(RM,[SCR(360,250,1.9,200,1),D('grandpa',190,1.6,y=470,look=1,talk=1)]),P(RM,[D('mom',210,2.0,look=1),D('dad',500,2.0,look=-1,talk=1),RFQ(360,60)])])
sp.append([P(RM,[D('kid',360,2.4,y=450,look=0,talk=1),RFQ(500,40,1.7),BURN(180,430,1.3)]),P(PP,[RFQ(360,120,2.4),["dgsheet",360,360,2.0,.2,'#f4d060']])])
# ---- P1 (5-11)
sp.append([P(RM,[D('grandpa',200,2.0,talk=1),["rfaltar",470,350,1.8],["incense",470,270,1.2] if False else SP(470,160,8)]),P(SKY,[["dgwind",200,560,1.3],MONEY(360,520,1.8,6),D('grandpa',470,1.6,y=520,look=-1,talk=1)]),P(RM,[D('mom',360,2.0,pose='bow'),["rfaltar",360,350,1.6]])])
sp.append([P(PP,[IT('coin',250,400,3.0),IT('coin',470,400,3.0),SP(360,200,10)]),P(PP,[D('grandpa',190,1.9,look=1,talk=1),IT('coin',470,420,3.2),IT('coin',400,350,2.2)])])
sp.append([P(PP,[["dgchain",360,300,1.3,['pot','wood']]]),P(PP,[IT('pot',230,410,2.4),IT('wood',360,410,2.4),IT('man',490,410,2.4)]),P(PP,[D('grandpa',200,1.8,pose='point',talk=1),IT('wood',480,420,3.4)])])
sp.append([P(PP,[IT('coin',210,400,2.6),IT('coin',250,380,2.4),IT('coin',290,400,2.6),["dgchain",420,300,.8,['pot']],["dgat",.4,"sparkle",420,330,8]]),P(RM,[D('grandpa',230,1.9,pose='hold',talk=1),TB(),IT('pot',470,333,2.6)])])
sp.append([P(PP,[["tw2","dgsheet",[[0,560,-60,2.2,1.2],[1,360,320,2.2,-.1]],["#f4d060"],{}],SP(360,320,12)]),P(PP,[["dgsheet",360,300,3.0,0,'#f4d060'],SP(360,300,14)])])
sp.append([P(PP,[["tw2","dgsheet",[[0,360,360,2.0,.3],[1,360,240,2.0,-.3]],["#f4d060"],{}]]),P(RM,[D('kid',230,2.0,pose='hold',look=1),TB(),MONEY(470,333,1.4,3),TAGT(470,200,1.6,'rẻ')]),P(RM,[D('mom',230,2.0,look=1),BURN(480,430,1.7)])])
sp.append([P(PP,[D('grandpa',200,1.9,pose='hold',talk=1),MONEY(470,420,2.2,7),SP(470,250,10)]),P(PP,[MONEY(360,440,3.0,9),SP(360,200,12)]),P(RM,[D('kid',240,1.9,look=1),SCR(470,240,1.3,180,0),["dgmoney",470,430,1.6,4]])])
# ---- P2 (12-17)
sp.append([P(RM,[D('quan',230,2.0,talk=1),TB(),SCR(470,260,1.4,190,0)]),P(RM,[D('grandpa',200,2.0,pose='hold'),TB(),SCR(480,270,1.5,190,1),["dgbrush",330,300,1.2,-.5]])])
sp.append([P(RM,[D('quan',200,2.0,pose='point',talk=1),["rfaltar",460,350,1.8],BURN(470,430,1.3)]),P(RM,[BURN(360,440,2.3),["dgwind",200,540,1.4],D('quan',190,1.4,y=330,look=1)]),P(RM,[D('quan',240,2.0,pose='hold',look=1),MONEY(480,420,2.0,6)])])
sp.append([P(RM,[D('grandpa',250,2.4,y=450,talk=1,look=0),SCR(470,250,1.4,190,1)]),P(RM,[D('grandpa',360,2.4,y=450,look=0,talk=1),RFQ(500,60,1.6)])])
sp.append([P(RM,[D('grandpa',190,2.0,look=1,pose='hold'),TB(),SCR(480,255,1.6,210,1),["dgbrush",420,300,1.3,-.5]]),P(RM,[SCR(360,250,2.0,230,1),["dgbrush",470,300,1.6,-.6]])])
sp.append([P(RM,[SCR(360,200,1.8,230,0),BURN(360,440,1.8),["dgwind",200,540,1.1]]),P(NI,[["dgwind",180,520,1.5],BURN(360,420,1.8),SP(360,60,8)])])
sp.append([P(RM,[D('quan',200,2.0,pose='hold',look=1),MONEY(480,420,2.0,5),RFQ(480,160,1.3)]),P(RM,[D('grandpa',200,2.0,pose='point',talk=1),SCR(480,250,1.5,200,1)]),P(RM,[D('quan',360,2.4,y=450,look=0),SP(360,60,8)])])
# ---- P3 (18-21)
sp.append([P(RM,[D('dad',230,2.0,pose='hold',look=1),TB(),MONEY(470,333,1.9,8),RFQ(480,150,1.3)]),P(RM,[D('kid',250,2.2,talk=1),RFQ(480,80,1.8)])])
sp.append([P(RM,[D('dad',190,1.8,pose='hold',look=1),MONEY(190,333,1.0,0),TB(),D('mom',530,1.8,look=-1),BURN(360,430,1.3),SP(360,200,8)]),P(RM,[D('dad',210,2.0,pose='hold',look=1),D('mom',510,2.0,look=-1),SP(360,160,12)])])
sp.append([P(PP,[D('dad',230,2.0,pose='hold',look=1,talk=1),["dgsheet",470,250,2.0,.2,'#f4d060']]),P(PP,[["dgsheet",250,300,2.2,0,'#f4d060'],BURN(480,430,1.6),["dgat",.5,"sparkle",360,330,10]]),P(RM,[D('grandpa',200,2.0,pose='point',talk=1),["dgsheet",470,240,2.0,.2,'#f4d060'],BURN(470,430,1.3)])])
sp.append([P(RM,[D('grandpa',200,2.0,talk=1),D('kid',500,1.8,look=-1),SCR(360,200,1.3,170,0)]),P(RM,[D('kid',360,2.4,y=450,talk=1,look=0),SP(480,80,10)])])
# ---- P4 (22-28)
sp.append([P(V,[TW("dgp",[[0,60,425,1.8],[1,700,425,1.8]],["mom",{"walk":2.2}]),TW("dgp",[[0,-200,425,1.8],[1,440,425,1.8]],["dad",{"walk":2.2}])]),P(V,[["rfhouse",360,360,1.6],MONEY(360,440,1.6,4),D('grandpa',200,1.8,look=1,talk=1)])])
sp.append([P(RM,[D('grandpa',200,2.0,pose='hold',talk=1),TB(),SCR(480,250,1.6,210,1)]),P(RM,[SCR(360,250,2.0,230,0),D('kid',200,1.5,y=480,look=1)])])
sp.append([P(V,[D('mom',200,2.0,look=1),BURN(450,430,1.6),["dgat",.2,"dgsheet",450,230,1.2,.3],TAGT(360,60,2.0,'mùng 4')])])
sp.append([P(RM,[TAGT(210,200,2.0,'mùng 3'),TAGT(360,200,2.0,'mùng 4','#fff2a0'),TAGT(510,200,2.0,'mùng 5')]),P(RM,[TAGT(360,190,2.6,'mùng 7','#fff2a0'),SP(360,120,10),D('kid',360,1.8,y=470,look=0)]),P(V,[D('mom',190,1.9,look=1),BURN(470,430,1.6),["dgat",.3,"dgsheet",470,250,1.2,.2]])])
sp.append([P(NI,[D('mom',210,2.0,pose='bow'),["rfaltar",470,350,1.7],SP(470,150,8)]),P(RM,[D('dad',200,2.0,talk=1,look=1),TB(),MONEY(450,333,2.0,8),D('mom',540,1.4,y=450,look=-1)])])
sp.append([P(V,[BURN(210,430,1.7),BURN(510,430,1.7),TAGT(210,100,1.8,'1'),TAGT(510,100,1.8,'2')])])
sp.append([P(V,[BURN(360,430,1.9),MONEY(360,300,1.5,3),TAGT(360,60,2.0,'mã biếu')]),P(V,[BURN(240,430,1.6),IT('ao',480,300,2.2),TAGT(300,60,2.0,'mã dâng','#fff2a0')]),P(V,[BURN(360,430,1.9),IT('nha',360,300,1.8),["dgwind",200,540,1.2]])])
# ---- P5 (29-32)
sp.append([P(PP,[MONEY(200,330,2.0,6),["dgat",.3,"dgitem","nha",470,380,2.2]]),P(PP,[MONEY(360,380,3.0,6)])])
sp.append([P(PP,[IT('chan',215,400,2.0),IT('ao',360,400,2.0),IT('hom',505,400,2.0)]),P(PP,[IT('mam',215,400,1.8),IT('cho',360,400,1.8),IT('meo',505,400,1.8)]),P(PP,[IT('chan',205,260,1.5),IT('ao',360,260,1.5),IT('hom',515,260,1.5),IT('mam',205,460,1.5),IT('cho',360,460,1.5),IT('meo',515,460,1.5)])])
sp.append([P(RM,[D('dad',220,2.0,talk=1,look=1),TB(),MONEY(470,333,2.2,9),IT('nha',470,250,1.6)]),P(RM,[D('mom',200,2.0,pose='hold',look=1),TB(),IT('nha',470,333,2.2),MONEY(330,333,1.5,6)])])
sp.append([P(PP,[IT('nha',360,420,2.8),IT('hom',200,440,1.6),IT('chan',520,440,1.6)]),P(PP,[D('grandpa',190,2.0,pose='point',talk=1),IT('nha',450,420,2.0),IT('hom',420,330,1.6)])])
# ---- P6 (33-40)
sp.append([P(V,[IT('nha',240,430,2.0),IT('xe',480,430,1.9)]),P(V,[TW("dgitem",[[0,-100,430,2.2],[1,340,430,2.2]],["xe"],{}),IT('nha',480,430,1.7)])])
sp.append([P(RM,[D('mom',230,2.1,pose='bow'),["rfaltar",480,350,1.7],SP(480,160,8)])])
sp.append([P(V,[D('dad',230,2.1,look=1,talk=1),BURN(480,430,1.7),["dgsteam",480,260,2.0]])])
sp.append([P(RM,[D('mom',190,1.9,pose='bow'),D('dad',530,1.9,look=-1),BURN(360,430,1.5),["dgsteam",360,270,1.6]])])
sp.append([P(PP,[["dgchain",360,300,.95,['coin','man','nha']]]),P(PP,[D('grandpa',200,2.0,talk=1,pose='point'),["dgchain",470,380,.9,['man','nha']]])])
sp.append([P(PP,[IT('coin',250,400,3.0),["dgat",.3,"dgitem","man",470,400,3.0],SP(360,200,10)]),P(PP,[D('grandpa',200,2.0,pose='hold',talk=1),IT('coin',470,420,3.0)])])
sp.append([P(V,[MONEY(190,430,1.6,3),["dgat",.3,"dgitem","nha",340,430,1.8],["dgat",.6,"dgitem","xe",490,430,1.6]]),P(V,[D('mom',190,1.8,look=1),["dgitem","nha",320,430,2.0],["dgat",.4,"dgitem","xe",500,430,1.5]])])
sp.append([P(RM,[D('mom',180,1.6,look=1),D('dad',360,1.7,talk=1),D('kid',540,1.5,look=-1),RFQ(360,40,1.5)]),P(RM,[D('mom',180,1.6,look=1),D('dad',360,1.7,look=0),D('kid',540,1.5,look=-1),SP(360,60,10)])])
# ---- P7 (41-43)
sp.append([P(V,[D('kid',360,2.4,y=450,talk=1,look=0),BURN(190,430,1.2),RFQ(520,60,1.6)])])
sp.append([P(V,[D('mom',230,2.1,look=1),D('dad',490,2.1,look=-1),RFQ(230,40,1.2),RFQ(490,40,1.2)])])
sp.append([P(V,[D('kid',250,2.2,pose='wave',talk=1),D('mom',490,1.9,f=-1),["bubble",360,60,300,60,"Bình luận nhé!",28]])])
assert len(sp)==44,len(sp)
TRM={5:'may',12:'cuon',18:'giay',22:'lich',24:'lich',29:'cuon',33:'giay',37:'may',41:'giay'}
for i,t in TRM.items(): sp[i][0]['tr']=t
T0=[int(x) for x in open('t110_counts.txt').read().split()] if len(sys.argv)<2 else [1]*44
assert len(T0)==44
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
json.dump(out,open('specs/e110.json','w'),ensure_ascii=False)
print('cảnh',sum(len(g) for g in out))
