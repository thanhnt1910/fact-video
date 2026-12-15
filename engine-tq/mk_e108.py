import json,sys
def P(bg,o,**k):
    d={"pt":1,"bg":bg,"o":o};d.update(k);return d
TW=lambda nm,kf,rest=None,op=None:["tw2",nm,kf,rest or [],op or {}]
R=lambda cos,x,s=1.55,y=372,**o:["rfp",x,y,s,dict(cos=cos,**o)]
WK=lambda cos,x0,x1,s=1.55,y=372,sp=1.5,**o:TW("rfp",[[0,x0,y,s],[1,x1,y,s]],[dict(cos=cos,walk=sp,**o)])
STV=lambda x=580,s=1.25:["rfstove",x,300,s]
TAG=lambda t,x=360,y=60,s=1:["rftag",x,y,s,t]
CL=lambda:["clouds",70,60,5,30,.95]
GOLD="sepia(1) saturate(6) hue-rotate(-8deg) brightness(1.25)"
sp=[]
# S1 Mỗi năm đến ngày 23 tháng Chạp, nhà nào cũng chuẩn bị cá chép để tiễn ông Công ông Táo về trời
sp.append([
 P('rfsang',[["rfhouse",110,300,.8],["rfhouse",600,300,.8],["smoke",110,190,.7,110],["smoke",600,190,.7,110],WK('kid',-40,500,1.1,y=380,sp=2.3),WK('mom',-120,760,1.5,y=380,sp=1.3,item=['rfbasin',34,-118,.6])],hl="23 THÁNG CHẠP"),
 P('rfsang',[["rfhouse",240,300,.8],["smoke",240,190,.7,110],WK('dad',-100,800,1.55,y=380,sp=1.3,item=['rfbasin',-30,-120,.6]),["rflumps",600,360,.9]]),
 P('rfnha',[R('mom',200,1.55,pose='bow'),["rfbasin",400,350,1.2],TW("carpO",[[0,400,60,.4,.3],[1,400,325,.4,.2]],[1]),STV(590,1.2),R('tao',590,.8,182,sit=1,face=-1,look=[-1,0]),R('kid',520,1.2,face=-1,look=[-1,0])]),
 P('rfnha',[R('mom',200,1.55,pose='bow'),["rfbasin",400,350,1.2],STV(590,1.2),R('tao',590,.8,182,sit=1,face=-1,look=[-1,0],talk=1)])])
# S2 Nhưng có một điều khá lạ.
sp.append([P('rfnha',[STV(560,1.3),R('tao',360,1.8,look=[1,-.3],talk=1),["rfq",500,120,1.3]]),P('rfnha',[R('tao',360,1.8,look=[1,-.3]),["rfq",500,120,1.3]])])
# S3 sao ông Táo không cưỡi ngựa mà lại chọn một con cá
sp.append([
 P('rfsky',[CL(),TW("horseTaoO",[[0,-120,330,1.4],[1,860,300,1.4]],[1]),["streak",0,300,720,10]],hl="NGỰA CHO NHANH"),
 P('rfao',[["rfbasin",360,350,2.2],TW("carpTaoO",[[0,360,300,1.0],[1,360,296,1.0]],[1]),["rfq",560,120,1.2]]),
 P('rfao',[["carpTaoO",360,310,1.3,1],["rfq",560,120,1.2]])])
# S4 Câu trả lời nằm trong một truyền thuyết ... cá chép vượt Vũ Môn hóa rồng
sp.append([
 P('rfnha',[R('tao',190,1.6,pose='hold',talk=1),["rfroll",470,200,1.4]],hl="CÁ CHÉP VƯỢT VŨ MÔN"),
 P('rfpaper',[["rfroll",360,200,2.2]]),
 P('rfpaper',[["rfthac",360,390,1.1],TW("carpO",[[0,250,390,.6,-.6],[.5,285,170,.6,-.4],[1,240,330,.6,.9]],[1])])])
# S5 con cá chép nào vượt qua được cửa Vũ Môn sẽ hóa thành rồng và rồng thì bay được lên trời
sp.append([
 P('rfpaper',[["rfthac",360,390,1.1],TW("carpO",[[0,250,390,.6,-.6],[.5,285,170,.6,-.4],[1,240,330,.6,.9]],[1]),TW("carpO",[[0,470,390,.6,-.4],[.5,440,190,.6,0],[1,480,330,.6,.9]],[1]),TW("carpO",[[0,360,390,.5,-.3],[.5,360,120,.5,0],[1,380,330,.5,.8]],[1])]),
 P('rfthien',[CL(),["rfthac",360,390,1.0],TW("carpToDragon",[[0,300,380,.8,-.9],[.5,360,150,.8,-1.1],[1,520,100,.9,-.5]],[1],{"glow":20,"trail":12}),["sparkle",360,120,14]],hl="HÓA RỒNG"),
 P('rfthien',[CL(),TW("dragonO",[[0,-140,250,.8,.15],[1,860,90,.8,-.2]],[1],{"trail":16,"glow":16}),["sparkle",360,150,12]])])
# S6 Vì thế ... cá chép không chỉ là một con cá để cưỡi mà còn là biểu tượng của vượt khó thành đạt thăng tiến
sp.append([
 P('rfsky',[CL(),["rfsteps",330,395,1.0],TW("carpO",[[0,200,335,.45,-.1],[.25,260,285,.45,-.4],[.5,340,235,.45,-.4],[.75,420,190,.45,-.4],[1,500,160,.45,-.3]],[1]),["rflight",520,0,150,260]],hl="VƯỢT KHÓ"),
 P('rfao',[["rflight",360,0,170,300],["carpTaoO",360,320,1.5,1],["sparkle",360,120,10]],hl="THÀNH ĐẠT"),
 P('rfsky',[CL(),TW("carpTaoO",[[0,150,350,.9,-.15],[1,560,110,.9,-.5]],[1],{"trail":12}),["sparkle",560,100,14]],hl="THĂNG TIẾN"),
 P('rfsky',[CL(),["carpTaoO",360,250,1.4,1],["sparkle",360,150,14]])])
# S7 Nói vui một chút, nâng cấp từ cá thường lên hạng rồng
sp.append([
 P('rfthien',[CL(),["rfquay",360,350,1.4],R('tao',120,1.5,y=372,pose='hold',look=[1,0]),R('grandpa',600,1.5,y=372,face=-1,look=[-1,0])],hl="HẠNG RỒNG"),
 P('rfthien',[CL(),R('tao',200,1.6,y=380,pose='wave',talk=1),TW("carpToDragon",[[0,520,300,.6,1],[1,520,230,.7,1]],[1])]),
 P('rfthien',[CL(),R('tao',200,1.6,y=380,pose='wave',talk=1),["dragonO",520,230,.5,1],["sparkle",520,200,10]])])
# S8 Nhưng sao lại là cá chép, mà không phải một con vật khác
sp.append([
 P('rfthien',[CL(),["horseO",90,330,.5,1,{"sp":.001}],["rftrau",220,340,.8],["rfhac",350,340,.8],["rfga",450,345,.9],["rfbasin",600,340,1.2],WK('tao',-20,500,1.3,y=395,sp=1.1)]),
 P('rfthien',[CL(),["rfbasin",420,340,2.0],R('tao',170,1.7,y=395,look=[1,0],talk=1),["rfq",560,110,1.2]])])
# S9 văn hóa lúa nước
sp.append([
 P('rfdong',[["rftrau",560,330,.9,-1],R('mom',160,1.0,y=345),R('dad',270,1.0,y=345,pose='point'),["rflotus",420,380,1.2]],hl="VĂN HÓA LÚA NƯỚC"),
 P('rfdong',[TW("carpO",[[0,720,352,.3,0],[1,-40,352,.3,0]],[-1]),["rflotus",200,385,1.2],["rflotus",500,388,1.0],R('kid',360,1.0,y=335,look=[1,0])]),
 P('rfdong',[["rftrau",200,330,.9],["rflotus",420,380,1.2],R('mom',560,1.0,y=345,face=-1)])])
# S10 Ngựa quen đất liền, người Việt gắn bó sông ngòi ao hồ ruộng đồng
sp.append([
 P('rfpaper',[["horseO",360,372,1.6,1,{"sp":.001}],["smoke",300,372,.7,40],["smoke",440,372,.7,40],["sparkle",360,250,6]]),
 P('rfao',[TW("carpO",[[0,100,300,.6],[1,640,330,.6]],[1]),["rflotus",200,360,1.3],["rflotus",440,350,1.1],["rflotus",560,372,1.4]]),
 P('rfdong',[R('mom',160,1.2,y=350),["rftrau",520,330,.9,-1],["rflotus",330,385,1.2]])])
# S11 cá chép trở thành hình ảnh gần gũi, mang đậm dấu ấn của người Việt
sp.append([
 P('rfao',[R('kid',200,1.6,y=300,pose='bow'),TW("carpO",[[0,260,250,.4,.6],[.5,330,290,.4,.1],[1,420,335,.4,0]],[1]),R('mom',600,1.5,y=300,face=-1,pose='wave')]),
 P('rfao',[TW("carpO",[[0,200,330,.5],[1,480,310,.5]],[1]),TW("carpO",[[0,560,340,.45],[1,300,350,.45]],[-1]),["sparkle",360,300,12],R('mom',640,1.3,y=290,face=-1),R('kid',60,1.3,y=290)])])
# S12 không phải vùng nào cũng dùng cá chép
sp.append([P('rfsang',[["rfdoor",150,350,1.0,0],["rfdoor",360,350,1.0,0],["rfdoor",570,350,1.0,0]]),P('rfsang',[["rfdoor",150,350,1.0,.2],["rfdoor",360,350,1.0,.2],["rfdoor",570,350,1.0,.2]])])
# S13 Bắc thả cá chép sống / Trung cúng ngựa giấy / Nam cò bay ngựa chạy giấy
sp.append([
 P('rfao',[R('dad',150,1.5,y=300,pose='hold'),["rfbasin",230,300,1.1],TW("carpO",[[0,250,230,.5,.6],[.5,330,300,.5,-.2],[1,450,335,.5,0]],[1]),TAG('MIỀN BẮC')],hl="THẢ CÁ CHÉP SỐNG"),
 P('rfnha',[["horseO",430,372,1.6,1,{"sp":.001}],["flame",430,372,1.2,5],["sparkle",430,170,14],R('mom',200,1.5,pose='bow'),TAG('MIỀN TRUNG')],hl="NGỰA GIẤY"),
 P('rfnha',[["rfto",400,330,1.6],R('mom',150,1.55,pose='point',talk=1),["sparkle",420,240,8],TAG('MIỀN NAM')],hl="CÒ BAY NGỰA CHẠY"),
 P('rfnha',[["rfto",400,330,2.0],["sparkle",420,240,8],TAG('MIỀN NAM')])])
# S14 Hóa ra ngay cả chuyện đưa ông Táo về trời cũng có phiên bản riêng theo từng vùng
sp.append([
 P('rfthien',[["rfgate",360,300,1.0],["rfpath",110,395,200,330,330,205],["rfpath",360,395,360,330,360,215],["rfpath",610,395,520,330,390,205],R('tao',360,1.0,y=392,pose='wave',talk=1)]),
 P('rfthien',[CL(),["rfgate",360,330,1.2],R('tao',360,1.5,y=392,pose='wave',talk=1),["sparkle",360,200,14]])])
# S15 Vậy nên, cá chép không chỉ là phương tiện đưa ông Táo về trời
sp.append([
 P('rfdem',[TW("carpTaoO",[[0,-120,230,1.1,.15],[1,840,150,1.1,-.1]],[1],{"trail":16,"glow":10}),["rfhouse",120,380,.7],["rfhouse",600,380,.7]]),
 P('rfdem',[["carpTaoO",360,220,1.3,1],["sparkle",200,170,10],["sparkle",520,250,10]])])
# S16 mong ước năm mới vượt qua khó khăn, hanh thông, tốt đẹp hơn
sp.append([
 P('rfdem',[["rfhouse",120,385,.9],["rfhouse",360,385,.9],["rfhouse",600,385,.9],["sparkle",120,230,12],["sparkle",360,200,14],["sparkle",600,230,12],["sparkle",240,120,10],["sparkle",480,140,10]]),
 P('rfnha',[["rfaltar",470,300,1.3],["smoke",470,170,.7,100],R('kid',250,1.7,pose='bow'),R('mom',120,1.4,face=1,look=[1,0])]),
 P('rfdem',[["rfhouse",360,385,1.4],["rflight",360,200,120,185],["sparkle",360,200,14]])])
# S17 chọn cá chép hóa rồng hay một chú ngựa thần?
sp.append([
 P('rfsang',[["rfdoor",170,350,1.3,1],["dragonO",170,260,.3,1],["rfdoor",550,350,1.3,1],["horseO",550,330,.45,1,{"sp":.001}],["sparkle",170,210,8],["sparkle",550,210,8],R('kid',360,1.6,y=380,look=[0,0],talk=1)]),
 P('rfsang',[R('kid',360,2.0,y=400,pose='point',talk=1),["rfq",150,120,1.3],["rfq",570,120,1.3]]),
 P('rfsang',[R('kid',360,2.0,y=400,talk=1),["rfq",560,110,1.3]])])
# S18 Bình luận cho mình biết nhé.
sp.append([P('rfnha',[STV(560,1.3),["smoke",560,190,.8,90],TW("rfp",[[0,560,330,1.0],[1,560,270,1.0]],[{"cos":"tao","pose":"wave"}]),R('kid',250,1.6,pose='wave',talk=1),["bubble",400,60,260,56,"Bình luận nhé!",26]])])
HL={7:"VÌ SAO KHÔNG PHẢI CON KHÁC",9:"NGỰA QUEN ĐẤT LIỀN",10:"GẦN GŨI NGƯỜI VIỆT",11:"MỖI VÙNG MỘT KIỂU",13:"PHIÊN BẢN RIÊNG TỪNG VÙNG",14:"KHÔNG CHỈ LÀ PHƯƠNG TIỆN",15:"MONG ƯỚC NĂM MỚI",16:"CÁ CHÉP HÓA RỒNG HAY NGỰA THẦN",17:"BÌNH LUẬN CHO MÌNH BIẾT"}
for i,h in HL.items(): sp[i][0]["hl"]=h
T0=[int(x) for x in open('t108_counts.txt').read().split()]
assert len(T0)==len(sp),(len(T0),len(sp))
bad=[(i,len(p),n) for i,(p,n) in enumerate(zip(sp,T0)) if len(p)<n]
if bad: print('thiếu cảnh (câu,có,cần):',bad); sys.exit(1)
out=[p[:n] for p,n in zip(sp,T0)]
json.dump(out,open('specs/e108.json','w'),ensure_ascii=False)
print('cảnh',sum(len(g) for g in out))
