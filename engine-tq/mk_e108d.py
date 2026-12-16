import json,sys
def P(bgp,o,**k):
    d={"pt":1,"bg":"rfpaper","o":[bgp]+o+[["dgfx"]]};d.update(k);return d
TW=lambda nm,kf,rest=None,op=None:["tw2",nm,kf,rest or [],op or {}]
D=lambda kind,x,s=1.7,y=395,**o:["dgp",x,y,s,kind,o]
DW=lambda kind,x0,x1,s=1.4,y=392,sp=1.4,**o:TW("dgp",[[0,x0,y,s],[1,x1,y,s]],[kind,dict(walk=sp,**o)])
TAG=lambda t,x=360,y=60,s=1:["rftag",x,y,s,t]
CL=lambda:["clouds",70,60,5,30,.95]
V=["dgvillage"];K=lambda bx=500,tao=0,talk=0:["dgkitchen",bx,330,tao,talk]
sp=[]
# 0
sp.append([
 P(V,[DW('kid',-60,500,1.15,sp=2.3),DW('mom',-200,760,1.55,sp=1.2,item=1)],hl="23 THÁNG CHẠP"),
 P(K(520,1,0),[D('mom',200,1.8,pose='bow'),["dgbasin",360,372,1.5],TW("carpO",[[0,360,40,.4,.3],[1,360,345,.4,.2]],[1]),D('kid',640,1.4,f=-1,look=-1)]),
 P(V,[DW('dad',-100,800,1.55,sp=1.2,item=1),["rfhouse",600,330,.8]]),
 P(K(520,1,1),[D('mom',200,1.8,pose='bow'),["dgbasin",360,372,1.5]])])
# 1
sp.append([P(K(560,0),[D('tao',300,2.0,look=-1,talk=1),["rfq",520,120,1.3]]),P(K(560,0),[D('tao',300,2.0,look=-1),["rfq",520,120,1.3]])])
# 2
sp.append([
 P(["dgsky"],[CL(),TW("horseTaoO",[[0,-140,375,1.2],[1,860,365,1.2]],[1]),["streak",0,300,720,10]],hl="NGỰA CHO NHANH"),
 P(K(600,0),[["dgbasin",340,350,2.0,0,1],["carpTaoO",340,330,.75,1],["rfq",560,120,1.2]]),
 P(K(600,0),[["dgbasin",340,370,2.6,0,1],["carpTaoO",340,340,1.0,1],["rfq",560,120,1.2]])])
# 3
sp.append([
 P(K(600,0),[D('tao',190,2.0,pose='hold',look=1,talk=1),["rfroll",470,200,1.4]],hl="CÁ CHÉP VƯỢT VŨ MÔN"),
 P(["dgpaper"],[["rfroll",360,200,2.2]]),
 P(["dgsky"],[["rfthac",360,390,1.1],TW("carpO",[[0,250,390,.6,-.6],[.5,285,170,.6,-.4],[1,240,330,.6,.9]],[1])])])
# 4
sp.append([
 P(["dgsky"],[["rfthac",360,390,1.1],TW("carpO",[[0,250,390,.6,-.6],[.5,285,170,.6,-.4],[1,240,330,.6,.9]],[1]),TW("carpO",[[0,470,390,.6,-.4],[.5,440,190,.6,0],[1,480,330,.6,.9]],[1]),TW("carpO",[[0,360,390,.5,-.3],[.5,360,120,.5,0],[1,380,330,.5,.8]],[1])]),
 P(["dgthien"],[["rfthac",360,390,1.0],TW("carpToDragon",[[0,300,380,.8,-.9],[.5,360,150,.8,-1.1],[1,520,100,.9,-.5]],[1],{"glow":20,"trail":12}),["sparkle",360,120,14]],hl="HÓA RỒNG"),
 P(["dgsky"],[CL(),TW("dragonO",[[0,-140,250,.8,.15],[1,860,90,.8,-.2]],[1],{"trail":16,"glow":16}),["sparkle",360,150,12]])])
# 5
sp.append([
 P(["dgsky"],[["rfsteps",330,395,1.0],TW("carpO",[[0,200,335,.45,-.1],[.25,260,285,.45,-.4],[.5,340,235,.45,-.4],[.75,420,190,.45,-.4],[1,500,160,.45,-.3]],[1]),["rflight",520,0,150,260]],hl="VƯỢT KHÓ"),
 P(["dgao"],[["rflight",360,0,170,300],["carpTaoO",360,320,1.5,1],["sparkle",360,120,10]],hl="THÀNH ĐẠT"),
 P(["dgsky"],[TW("carpTaoO",[[0,150,350,.9,-.15],[1,560,110,.9,-.5]],[1],{"trail":12}),["sparkle",560,100,14]],hl="THĂNG TIẾN"),
 P(["dgsky"],[["carpTaoO",360,250,1.4,1],["sparkle",360,150,14]])])
# 6
sp.append([
 P(["dgthien"],[["rfquay",360,350,1.4],D('tao',120,1.5,y=380,pose='hold',look=1),D('grandpa',600,1.5,y=380,f=-1,look=-1)],hl="HẠNG RỒNG"),
 P(["dgthien"],[D('tao',200,1.9,y=392,pose='wave',talk=1),TW("carpToDragon",[[0,520,310,.6,0],[.6,520,250,.7,-.12],[1,520,235,.7,0]],[1])]),
 P(["dgthien"],[D('tao',200,1.9,y=392,pose='wave',talk=1),["dragonO",520,230,.5,1],["sparkle",520,200,10]])])
# 7
sp.append([
 P(["dgthien"],[["horseO",90,330,.5,1,{"sp":.001}],["rftrau",220,340,.8],["rfhac",350,340,.8],["rfga",450,345,.9],["rfbasin",600,340,1.2],DW('tao',-40,520,1.6,sp=1.1,look=1)],hl="VÌ SAO KHÔNG PHẢI CON KHÁC"),
 P(["dgthien"],[["rfbasin",420,340,2.0],D('tao',170,2.0,y=395,look=1,talk=1),["rfq",560,110,1.2]])])
# 8
sp.append([
 P(["dgdong"],[["rftrau",560,330,.9,-1],D('mom',160,1.2,y=342),D('dad',270,1.2,y=342,pose='point'),["rflotus",420,380,1.2]],hl="VĂN HÓA LÚA NƯỚC"),
 P(["dgdong"],[TW("carpO",[[0,720,358,.3,0],[1,-40,358,.3,0]],[-1]),["rflotus",200,390,1.2],["rflotus",500,392,1.0],D('kid',360,1.2,y=342,look=1)])])
# 9
sp.append([
 P(V,[["horseO",360,385,1.4,1,{"sp":.001}],["smoke",300,385,.7,40],["smoke",440,385,.7,40]],hl="NGỰA QUEN ĐẤT LIỀN"),
 P(["dgao"],[TW("carpO",[[0,260,330,.6],[1,600,335,.6]],[1]),["rflotus",300,350,1.3],["rflotus",450,345,1.1],["rflotus",560,358,1.2]]),
 P(["dgdong"],[D('mom',160,1.3,y=342),["rftrau",520,330,.9,-1],["rflotus",330,390,1.2]])])
# 10
sp.append([
 P(["dgao"],[D('kid',110,1.7,y=345,pose='bow'),TW("carpO",[[0,170,270,.4,.6],[.5,260,300,.4,.3],[1,370,338,.4,0]],[1]),D('mom',660,1.5,y=345,f=-1,pose='wave')],hl="GẦN GŨI NGƯỜI VIỆT"),
 P(["dgao"],[TW("carpO",[[0,290,335,.5],[1,520,320,.5]],[1]),TW("carpO",[[0,570,345,.45],[1,340,350,.45]],[-1]),["sparkle",430,320,12],D('mom',670,1.3,y=345,f=-1),D('kid',70,1.3,y=345)])])
# 11
sp.append([P(V,[["rfdoor",150,350,1.0,0],["rfdoor",360,350,1.0,0],["rfdoor",570,350,1.0,0]],hl="MỖI VÙNG MỘT KIỂU"),P(V,[["rfdoor",150,350,1.0,.2],["rfdoor",360,350,1.0,.2],["rfdoor",570,350,1.0,.2]])])
# 12
sp.append([
 P(["dgao"],[D('dad',110,1.6,y=345,pose='hold'),["dgbasin",125,218,.75],TW("carpO",[[0,150,210,.45,.5],[.5,260,250,.45,.5],[1,380,335,.45,.3]],[1]),TAG('MIỀN BẮC')],hl="THẢ CÁ CHÉP SỐNG"),
 P(V,[["horseO",430,385,1.05,1,{"sp":.001,"paper":1}],["flame",430,385,.9,5],["sparkle",430,230,14],D('mom',200,1.8,pose='bow'),TAG('MIỀN TRUNG')],hl="NGỰA GIẤY"),
 P(K(640,0),[["rfto",380,340,1.7],D('mom',150,1.8,pose='point',talk=1),["sparkle",400,250,8],TAG('MIỀN NAM')],hl="CÒ BAY NGỰA CHẠY"),
 P(K(640,0),[["rfto",380,340,2.1],["sparkle",400,250,8],TAG('MIỀN NAM')])])
# 13
sp.append([
 P(["dgthien"],[["rfgate",360,300,1.0],["rfpath",110,395,200,330,330,205],["rfpath",360,395,360,330,360,215],["rfpath",610,395,520,330,390,205],D('tao',360,1.1,y=392,pose='wave',talk=1)],hl="PHIÊN BẢN RIÊNG TỪNG VÙNG"),
 P(["dgthien"],[["rfgate",360,330,1.2],D('tao',360,1.7,y=392,pose='wave',talk=1),["sparkle",360,200,14]])])
# 14
sp.append([P(["dgdem"],[TW("carpTaoO",[[0,-120,230,1.1,.15],[1,840,150,1.1,-.1]],[1],{"trail":16,"glow":10}),["rfhouse",120,380,.7],["rfhouse",600,380,.7]],hl="KHÔNG CHỈ LÀ PHƯƠNG TIỆN"),
 P(["dgdem"],[["carpTaoO",360,220,1.3,1],["sparkle",200,170,10],["sparkle",520,250,10]])])
# 15
sp.append([
 P(["dgdem"],[["rfhouse",120,385,.9],["rfhouse",360,385,.9],["rfhouse",600,385,.9],["sparkle",120,230,12],["sparkle",360,200,14],["sparkle",600,230,12],["sparkle",240,120,10],["sparkle",480,140,10]],hl="MONG ƯỚC NĂM MỚI"),
 P(K(560,0),[["rfaltar",450,330,1.3],["smoke",450,200,.7,100],D('kid',230,1.9,pose='bow'),D('mom',100,1.5,look=1)]),
 P(["dgdem"],[["rfhouse",360,385,1.4],["rflight",360,200,120,185],["sparkle",360,200,14]])])
# 16
sp.append([
 P(V,[["rfdoor",170,350,1.3,1],["dragonO",170,250,.4,1],["rfdoor",550,350,1.3,1],["horseO",550,330,.45,1,{"sp":.001}],["sparkle",170,210,8],["sparkle",550,210,8],D('kid',360,1.6,y=390,talk=1)],hl="CÁ CHÉP HÓA RỒNG HAY NGỰA THẦN"),
 P(V,[D('kid',360,2.0,y=405,pose='point',talk=1),["rfq",150,120,1.3],["rfq",570,120,1.3]]),
 P(V,[D('kid',360,2.0,y=405,talk=1),["rfq",560,110,1.3]])])
# 17
sp.append([P(K(560,1,0),[D('kid',250,1.9,pose='wave',talk=1),["bubble",400,60,260,56,"Bình luận nhé!",26]],hl="BÌNH LUẬN CHO MÌNH BIẾT")])
T0=[int(x) for x in open('t108_counts.txt').read().split()]
assert len(T0)==len(sp),(len(T0),len(sp))
bad=[(i,len(p),n) for i,(p,n) in enumerate(zip(sp,T0)) if len(p)<n]
if bad: print('thiếu cảnh',bad);sys.exit(1)
out=[p[:n] for p,n in zip(sp,T0)]
json.dump(out,open('specs/e108.json','w'),ensure_ascii=False)
print('cảnh',sum(len(g) for g in out))
