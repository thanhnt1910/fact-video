import json
env=json.load(open('/tmp/env.json'))
def P(bg,o,hl=None,cam=None):
    d={"pt":1,"bg":bg,"o":o}
    if hl:d["hl"]=hl
    if cam:d["cam"]=cam
    return d
TW=lambda nm,kf,rest=None,op=None:["tw2",nm,kf,rest or [],op or {}]
S=[
 P('nhaviet',[["altar",560,392,1.4],["lantern",110,110,1],TW("nxp",[[0,-60,400,2.1],[1,260,400,2.1]],[{"cos":"vn_mom","walk":1.7,"talk":1}])],"CUỐI NĂM, MẸ ĐI SẮM LỄ"),
 P('nhaviet',[["altar",560,392,1.4],["lantern",110,110,1],["nxp",250,400,2.1,{"cos":"vn_mom","pose":"wave","talk":1,"look":[1,0]}],["nxp",470,400,1.7,{"cos":"vn_kid","face":-1,"talk":0,"look":[-1,0]}]],"MẸ KỂ CHUYỆN ÔNG TÁO"),
 P('lake',[["clouds",70,14,3,22,.35],TW("carpTao",[[0,60,300,1.25],[.7,400,285,1.25],[1,620,200,1.1,-.45]],[1],{}),["streak",230,380,-1,6]],"ÔNG TÁO CƯỠI CÁ CHÉP",[1.12,360,202,60]),
 P('heaven',[["clouds",90,40,6,34,.85],["gate",420,345,1.1],TW("carpTao",[[0,120,400,.9,-.5],[1,340,310,1.15,-.9]],[1],{})],"VƯỢT CỔNG TRỜI"),
 P('heaven',[["clouds",70,150,7,38,.9],TW("horseR",[[0,-80,390,1.3,0],[1,800,120,1.3,-.18]],[1,{"gold":1}],{"trail":22})],"NGỰA VÀNG PHI LÊN TRỜI"),
]
flat=[];scenes=[];t=0.0
for i,sp in enumerate(S):
    sp=dict(sp);sp['id']=f'prot{i}';flat.append(sp)
    scenes.append({'a':round(t,3),'b':round(t+3.0,3),'scene':sp['id'],'p':{'nt':1},'label':'','dark':0,'cam':{'k':'wide','z0':1.0,'z1':1.0}});t+=3.0
sent=[[0,2.9,'Cuối năm, mẹ đi sắm lễ'],[3,5.9,'Mẹ kể chuyện ông Táo'],[6,8.9,'Ông Táo cưỡi cá chép'],[9,11.9,'Vượt cổng trời'],[12,14.9,'Ngựa vàng phi lên trời']]
json.dump({'title':'THỬ NHÂN VẬT CÓ KHỚP','labs':['A','B','C','D','E'],'src':'','scenes':scenes,'sent':sent,'total':round(t+.3,2),'paras':[{'s':0,'e':14.9}],'lead':0.3,'fx':1},open('tl13.json','w'),ensure_ascii=False)
open('hsx_data.js','w').write('window.ENV='+json.dumps(env)+';HSX_SET('+json.dumps(flat,ensure_ascii=False)+');\nwindow.PT_HL='+json.dumps({f['id']:f.get('hl') for f in flat if f.get('hl')},ensure_ascii=False)+';\n')
