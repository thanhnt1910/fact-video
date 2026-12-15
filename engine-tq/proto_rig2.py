import json
env=json.load(open('/tmp/env.json'))
def P(bg,o,hl=None,cam=None):
    d={"pt":1,"bg":bg,"o":o}
    if hl:d["hl"]=hl
    if cam:d["cam"]=cam
    return d
TW=lambda nm,kf,rest=None,op=None:["tw2",nm,kf,rest or [],op or {}]
S=[
 P('rfnha',[["rfaltar",560,300,1.2],TW("rfp",[[0,-60,372,1.55],[1,250,372,1.55]],[{"cos":"mom","walk":1.6,"talk":1}])],"CUỐI NĂM, MẸ ĐI SẮM LỄ"),
 P('rfnha',[["rfaltar",560,300,1.2],["rfp",250,372,1.55,{"cos":"mom","pose":"wave","talk":1,"look":[1,0]}],["rfp",420,372,1.35,{"cos":"kid","face":-1,"look":[-1,0]}]],"MẸ KỂ CHUYỆN ÔNG TÁO"),
 P('rfnha',[["rfaltar",560,300,1.2],["rfp",230,372,1.55,{"cos":"tao","pose":"point","talk":1}],["rfp",430,372,1.45,{"cos":"grandpa","face":-1,"look":[-1,0]}]],"ÔNG TÁO GIAO VIỆC"),
]
flat=[];scenes=[];t=0.0
for i,sp in enumerate(S):
    sp=dict(sp);sp['id']=f'prot{i}';flat.append(sp)
    scenes.append({'a':round(t,3),'b':round(t+3.0,3),'scene':sp['id'],'p':{'nt':1},'label':'','dark':0,'cam':{'k':'wide','z0':1.0,'z1':1.0}});t+=3.0
sent=[[0,2.9,'Cuối năm, mẹ đi sắm lễ'],[3,5.9,'Mẹ kể chuyện ông Táo'],[6,8.9,'Ông Táo giao việc']]
json.dump({'title':'THỬ NHÂN VẬT CÓ KHỚP','labs':['A','B','C'],'src':'','scenes':scenes,'sent':sent,'total':round(t+.3,2),'paras':[{'s':0,'e':8.9}],'lead':0.3,'fx':1},open('tl13.json','w'),ensure_ascii=False)
open('hsx_data.js','w').write('window.ENV='+json.dumps(env)+';HSX_SET('+json.dumps(flat,ensure_ascii=False)+');\nwindow.PT_HL='+json.dumps({f['id']:f.get('hl') for f in flat if f.get('hl')},ensure_ascii=False)+';\n')
