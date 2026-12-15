import json
def P(bg,o,hl=None,cam=None):
    d={"pt":1,"bg":bg,"o":o}
    if hl:d["hl"]=hl
    if cam:d["cam"]=cam
    return d
TW=lambda nm,kf,rest=None,op=None:["tw2",nm,kf,rest or [],op or {}]
TAO=["taoong",-12,-58,.62,1]
S=[
 P('lake',[["clouds",70,14,3,22,.35],TW("carp",[[0,90,330,1.2,0.05],[.6,400,300,1.2,-.05],[1,600,175,1.0,-.9]],[-1,0],{"bob":[6,5],"ride":[TAO]}),["streak",230,380,-1,6]],"ÔNG TÁO CƯỠI CÁ CHÉP NGƯỢC DÒNG"),
 P('heaven',[["clouds",90,40,6,34,.85],["gate",360,345,1.25],TW("carp",[[0,130,420,.6,-.6],[1,360,290,.9,-1.2]],[-1,0],{"bob":[5,6],"ride":[TAO]}),["sparkle",360,230,10]],"VƯỢT CỔNG TRỜI"),
 P('night',[["flame",360,372,1.6,7],TW("paperhorse",[[0,360,368,1.05,0],[1,360,350,1.05,0]],[1],{"alpha":[1,.15]}),["sparkle",360,300,14],["flame",300,380,1.0,3],["flame",420,380,1.0,3]],"LỬA ĐỐT, NGỰA RỜI TRẦN"),
 P('heaven',[["clouds",70,150,7,38,.9],TW("paperhorse",[[0,-40,380,.8,-.35],[1,780,70,.9,-.25]],[1],{"bob":[7,9],"trail":22,"filter":"sepia(1) saturate(6) hue-rotate(-8deg) brightness(1.25)","glow":26})],"KHÓI HÓA NGỰA PHI LÊN TRỜI"),
]
flat=[];scenes=[];t=0.0
for i,sp in enumerate(S):
    sp=dict(sp);sp['id']=f'prot{i}';flat.append(sp)
    scenes.append({'a':round(t,3),'b':round(t+3.0,3),'scene':sp['id'],'p':{'nt':1},'label':'','dark':0,'cam':{'k':'wide','z0':1.0,'z1':1.0}});t+=3.0
sent=[[0,2.9,'Ông Táo cưỡi cá chép ngược dòng'],[3,5.9,'Vượt cổng trời'],[6,8.9,'Ngựa giấy cháy, tro hóa ngựa'],[9,11.9,'Ngựa phi lên trời']]
json.dump({'title':'THỬ CHUYỂN ĐỘNG','labs':['A','B','C','D'],'src':'','scenes':scenes,'sent':sent,'total':round(t+.5,2),'paras':[{'s':0,'e':11.9}],'lead':0.3,'fx':1},open('tl13.json','w'),ensure_ascii=False)
open('hsx_data.js','w').write('HSX_SET('+json.dumps(flat,ensure_ascii=False)+');\nwindow.PT_HL='+json.dumps({f['id']:f.get('hl') for f in flat if f.get('hl')},ensure_ascii=False)+';\n')
