#!/usr/bin/env python3
"""Ghép index.html tập 29: mốc từ (asr.json) + lời kể (loi.json) + eng.js + scenes.js."""
import json,re,difflib,subprocess,sys,os
import numpy as np
L=json.load(open('loi.json')); LEAD=.25; FPS=30
vd=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','assets/voice.mp3']))
TOTAL=round(LEAD+vd+.9,2)
nm=lambda w:re.sub(r'[^\w]','',w.lower())
W=[(w,i) for i,s in enumerate(L) for w in s.split()]; n=len(W)
if os.path.exists('asr.json'):
    A=[(a+LEAD,b+LEAD,nm(w)) for a,b,w in json.load(open('asr.json')) if nm(w)]
    st=[None]*n; en=[None]*n
    for x in difflib.SequenceMatcher(None,[nm(w) for w,_ in W],[a[2] for a in A],autojunk=False).get_opcodes():
        t,i1,i2,j1,j2=x
        if t=='equal' or (t=='replace' and i2-i1==j2-j1):
            for k in range(i2-i1): st[i1+k],en[i1+k]=A[j1+k][:2]
        elif t=='replace':
            a,b=A[j1][0],A[j2-1][1]
            for k in range(i2-i1): st[i1+k]=a+(b-a)*k/(i2-i1); en[i1+k]=a+(b-a)*(k+1)/(i2-i1)
    known=[i for i in range(n) if st[i] is not None]
    for i in range(n):
        if st[i] is None:
            p=max([k for k in known if k<i],default=None); q=min([k for k in known if k>i],default=None)
            a=en[p] if p is not None else LEAD; b=st[q] if q is not None else a+.3*(i-(p or 0))
            m=(q or n)-(p if p is not None else -1)-1; r=i-(p if p is not None else -1)-1
            st[i]=a+(b-a)*r/m; en[i]=a+(b-a)*(r+1)/m
    print('khớp',len(known),'/',n)
else:
    st=[LEAD+vd*i/n for i in range(n)]; en=[LEAD+vd*(i+.9)/n for i in range(n)]
for i in range(1,n): st[i]=max(st[i],st[i-1]+.02)
rs=[min(st[i] for i in range(n) if W[i][1]==s) for s in range(len(L))]
rs=[0]+[r-.06 for r in rs[1:]]+[TOTAL]
# đường bao giọng để mở miệng
pcm=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar','12000','-'],capture_output=True).stdout,np.int16)/32768
h=12000//FPS; ev=np.array([np.sqrt((pcm[i:i+h]**2).mean()) for i in range(0,len(pcm)-h,h)]); ev=np.clip(ev/np.percentile(ev,93),0,1)
ENV=[0]*round(LEAD*FPS)+[round(float(x),2) for x in ev]
# cụm phụ đề
C=[];cur=[]
def flush():
    global cur
    if cur: C.append(cur); cur=[]
for i,(w,s) in enumerate(W):
    if cur and (W[cur[-1]][1]!=s or len(cur)>=4 or sum(len(W[k][0])+1 for k in cur)+len(w)>19): flush()
    cur.append(i)
    if w[-1] in ',.?!': flush()
flush()
CAP=[]
for k,q in enumerate(C):
    e=st[C[k+1][0]] if k+1<len(C) else en[q[-1]]+.5
    CAP.append([round(st[q[0]]-.04,2),round(min(e-.04,en[q[-1]]+.7),2),[[W[i][0].strip(',.!') ,round(st[i],2)] for i in q]])
WTS=[[round(st[i],2) for i in range(n) if W[i][1]==s] for s in range(len(L))]
src=open('scenes.js').read()
plan=[(int(a),float(b),float(c_),t) for a,b,c_,t in re.findall(r"canh\((\d+),([\d.]+),([\d.]+),'(\w+)'",src)]
P=[]
for s,a,b,t in plan:
    x,y=rs[s-1],rs[s]; P.append([s,round(x+(y-x)*a,3),round((y-x)*(b-a),3),t])
# điểm cắt theo từ: tên cảnh -> số thứ tự từ (1 = từ đầu câu)
CUT=dict(c1b_ca_xom_chay=9,c2b_chay_dau_trom_dau=8,c3b_lay_tren_gac_bep=7,c4b_khong_go_choi=8,c5b_chuong_bao_dong=5,c6b_diem_canh=5,c7b_ca_lang_ngu=8,c8b_ra_dinh=11,c9b_ba_viec=10,c11b_lan_khap_lang=5,c13b_dap_xong=9,c15b_doi_qua_doi_lai=9,c16b_vang_cuoi_lang=10,c17b_mot_chay=11,c19b_chang_ai_ra=5,c20b_xin_loi_tung_nha=4,c21b_ho_to=5,c21c_goi_114=15,c22b_chay_toi_giup=9,c23b_binh_luan=14)
P=sorted(P,key=lambda q:q[1])
for i,q in enumerate(P):
    if q[3] in CUT: x=WTS[q[0]-1][CUT[q[3]]-1]-.07; e_=q[1]+q[2]; q[1]=round(x,3); q[2]=round(e_-x,3); P[i-1][2]=round(x-P[i-1][1],3)
for i in range(len(P)-1): P[i][2]=round(P[i+1][1]-P[i][1],3)
for q in P:
    if q[2]<.9: print('NGẮN',q)
for i in range(len(P)-1): assert abs(P[i][1]+P[i][2]-P[i+1][1])<.02,(P[i],P[i+1])
json.dump({'total':TOTAL,'lead':LEAD,'plan':P},open('timing.json','w'),ensure_ascii=False)
html=f'''<!doctype html><html lang="vi"><head><meta charset="utf-8"><script src="gsap.min.js"></script><style>
@font-face{{font-family:Baloo;font-weight:800;src:url(assets/baloo-2-vietnamese-800-normal.woff2) format("woff2");unicode-range:U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB}}
@font-face{{font-family:Baloo;font-weight:800;src:url(assets/baloo-2-latin-800-normal.woff2) format("woff2");unicode-range:U+0000-00FF,U+2000-206F}}
*{{margin:0}}body{{width:1080px;height:1920px;overflow:hidden;background:#3b2117}}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920"><canvas id="cv" width="1080" height="1920"></canvas>
<audio id="voice" src="assets/voice.mp3" data-start="{LEAD}" data-duration="{vd:.2f}" data-track-index="9" data-volume="1"></audio>
<audio id="bed" src="assets/bed.wav" data-start="0" data-duration="{TOTAL}" data-track-index="10" data-volume="1"></audio></div>
<script>const PLAN={json.dumps(P)},CAP={json.dumps(CAP,ensure_ascii=False)},WTS={json.dumps(WTS)},ENV={json.dumps(ENV)};</script>
<script src="eng.js"></script><script src="chung.js"></script><script src="world.js"></script><script src="scenes.js"></script><script>
c=document.getElementById('cv').getContext('2d');c.lineJoin=c.lineCap='round';let CUR=null;
TALK=()=>ENV[Math.round(NOW*30)]||0;function WT(n){{return WTS[n-1].map(x=>x-CUR[1])}}
const FN={{}};S.forEach(s=>FN[s.ten]=s.f);
const CY={{c7b_ca_lang_ngu:1480,c10_bat_day:1620,c1a_go_choi:1560,c2b_chay_dau_trom_dau:1560,c3a_ngo_ngac:1700,c4a_xin_loi:1500,c4b_khong_go_choi:1600,c14_ap_tai:1580,c18_khong_go_dua:1600,c16a_go_dac:1600,c20a_do_mat:1700,c22b_chay_toi_giup:1540,c13a_chuyen_xo:1480,c11a_nha_dau_xom:1600,c7a_go_thong_tha:1290,c5a_cai_mo:1400,c5b_chuong_bao_dong:1400,c8a_ba_hoi_ba_tieng:1420,c9b_ba_viec:1800,c15a_ruot_rong:1460,c15b_doi_qua_doi_lai:1540,c17b_mot_chay:1500,c21c_goi_114:1560,c23a_mo_trong_keng:1460}};
function phude(t,y){{const q=CAP.find(k=>t>=k[0]&&t<k[1]);if(!q||!y)return;c.font='800 74px Baloo';c.textBaseline='middle';c.textAlign='left';const sp=19,w=q[2].map(a=>c.measureText(a[0]).width);let tot=w.reduce((a,b)=>a+b)+sp*(w.length-1);const p=.86+.14*back((t-q[0])/.14);c.save();c.translate(540,y);c.scale(p,p);let x=-tot/2;c.lineJoin='round';q[2].forEach((a,i)=>{{c.lineWidth=20;c.strokeStyle='#2a140c';c.strokeText(a[0],x,5);c.strokeText(a[0],x,0);x+=w[i]+sp}});x=-tot/2;q[2].forEach((a,i)=>{{const on=t>=a[1]-.02&&(i==q[2].length-1||t<q[2][i+1][1]-.02);c.fillStyle=on?'#ffd23c':'#fff';c.fillText(a[0],x,0);x+=w[i]+sp}});c.restore()}}
function draw(t){{NOW=t;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.lineJoin=c.lineCap='round';let i=PLAN.findIndex((q,k)=>t>=q[1]&&(k==PLAN.length-1||t<PLAN[k+1][1]));if(i<0)i=0;const q=PLAN[i];CUR=q;const lt=t-q[1];
 c.save();const z=1+.07*Math.pow(1-cl(lt/.22),3);if(i&&z>1){{c.translate(540,960);c.scale(z,z);c.translate(-540,-960)}}FN[q[3]](lt,q[2],cl(lt/q[2]));c.restore();
 phude(t,CY[q[3]]===undefined?1290:CY[q[3]])}}
const tl=gsap.timeline({{paused:true}});tl.to({{}},{{duration:{TOTAL}}});tl.eventCallback('onUpdate',()=>draw(tl.time()));window.__timelines={{main:tl}};
window.READY=document.fonts.load('800 80px Baloo','ẮắẠđĐƯưabc').then(()=>document.fonts.ready).then(()=>{{draw(0);return document.fonts.size}});
</script></body></html>'''
open('index.html','w').write(html); print(len(P),'cảnh',TOTAL,'s')
