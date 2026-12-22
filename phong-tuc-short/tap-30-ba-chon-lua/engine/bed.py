#!/usr/bin/env python3
"""Tiếng của cảnh: nền sân quê, gió, mưa, sấm, bước chân, cào thóc... nhỏ dưới giọng đọc."""
import json,subprocess,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR=44100;T=json.load(open('timing.json'));TOT=T['total'];N=int(SR*TOT);rng=np.random.default_rng(29)
P={q[3]:(q[1],q[2]) for q in T['plan']};out=np.zeros(N)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def put(y,t,g=1):
    i=int(t*SR); 
    if 0<=i<N: k=min(len(y),N-i); out[i:i+k]+=g*y[:k]
tt=lambda d:np.arange(int(SR*d))/SR
def nz(d,a,b): y=bp(rng.standard_normal(int(SR*d)),a,b);return y/np.abs(y).max()
def env(n,a,r): x=np.ones(n);a=int(a*SR);r=int(r*SR);x[:a]=np.linspace(0,1,a);x[-r:]*=np.linspace(1,0,r);return x
def pop(): t=tt(.12);return np.sin(2*np.pi*(420*t-22*np.exp(-t*30)))*np.exp(-t*32)
def step(): return nz(.09,120,900)*np.exp(-tt(.09)*45)
def cao(): y=nz(.32,1500,6000);return y*np.sin(np.pi*np.linspace(0,1,len(y)))**2
def chim(f=3200):
    y=np.zeros(int(SR*.5))
    for k in range(3): t=tt(.09);s=np.sin(2*np.pi*(f+900*np.sin(np.pi*t/.09))*t)*np.sin(np.pi*t/.09);i=int(k*.14*SR);y[i:i+len(s)]+=s
    return y
def ga():
    y=np.zeros(int(SR*.5))
    for k in range(2): t=tt(.12);s=(np.sin(2*np.pi*420*t)+.6*np.sin(2*np.pi*850*t)+.4*np.sin(2*np.pi*1290*t))*np.exp(-t*22);i=int(k*.2*SR);y[i:i+len(s)]+=s
    return y
def thud(): t=tt(.35);return np.sin(2*np.pi*(65*t-2*np.exp(-t*30)))*np.exp(-t*12)
def sam(): y=nz(2.6,30,170);return y*np.exp(-tt(2.6)*1.5)*(1+.5*np.sin(tt(2.6)*23))
def vut(d=.3): y=nz(d,500,3500);return y*np.sin(np.pi*np.linspace(0,1,len(y)))**2
def span(a,b): return P[a][0],P[b][0]+P[b][1]
def nen(a,b,lo,hi,g,fi=.3,fo=.4):
    y=nz(b-a,lo,hi);put(y*env(len(y),fi,fo),a,g)
nen(0,TOT,120,500,.014,1,1)
def lach(a,b,g,mat=16):
    x=a
    while x<b: n=int(SR*rng.uniform(.003,.014));put(rng.standard_normal(n)*np.exp(-np.arange(n)/n*5),x,g*rng.uniform(.25,1));x+=rng.exponential(1/mat)
def chay(k,g=.1,mat=20):
    s,d=P[k];nen(s,s+d,200,1200,g,.1,.2);lach(s,s+d,g*2.2,mat)
def de(k0,k1,g=.02):
    a,_=P[k0];s,d=P[k1];x=a
    while x<s+d:
        for q in range(4): t=tt(.045);put(np.sin(2*np.pi*4200*t)*np.hanning(len(t)),x+q*.07,g)
        x+=1.15
de('c1a_than_do_ruc','c6a_ba_ke');de('c14a_bin_cuoi','c14b_sao_khong_tat');de('c20_tat_lua_toi_den','c21b_quy_nhau');de('c24a_nep_xua','c25b_binh_luan')
for k in('c1a_than_do_ruc','c1b_dem_chon','c2a_gat_than','c11_gap_cuc_than','c13_lem_nhem_nhu_meo','c18b_van_con_do'):
    s,d=P[k];lach(s,s+d,.12,9)
for k in('c12c_manh_thi_bung','c16a_chay_ao_ao','c19b_lua_bung'): chay(k,.13,26);put(vut(.5),P[k][0]+.05,.3)
for k in('c25a_nha_ban_giu_lua','c25b_binh_luan'): chay(k,.05,14)
def tro(k,g=.12):
    s,d=P[k];x=.1
    while x<d-.2: y=nz(.35,900,4500);put(y*np.sin(np.pi*np.linspace(0,1,len(y)))**2,s+x,g);x+=.8
for k in('c1b_dem_chon','c2a_gat_than','c2b_phu_tro','c7_me_vui_than','c18a_sang_hom_sau'): tro(k)
put(vut(.45),P['c17a_dap_tro'][0]+.05,.25);put(thud(),P['c17a_dap_tro'][0]+.42,.25)
def nuoc():
    y=np.zeros(int(SR*.6))
    for q in range(6): t=tt(.08);f=rng.uniform(500,1100);s=np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*30);i=int(q*.09*SR);y[i:i+len(s)]+=s
    return y
for x in(.2,.9,1.5): put(nuoc(),P['c3a_bin_xach_nuoc'][0]+x,.12)
put(nuoc(),P['c4a_giu_tay'][0]+.1,.16)
def chan(k,fr,g=.16):
    s,d=P[k]
    for i in range(int(d*fr*2)): put(step(),s+i/(fr*2),g)
chan('c3a_bin_xach_nuoc',2.3,.16);chan('c10a_chay_xin_lua',3.2,.2);chan('c12a_vua_chay_vua_thoi',2.2,.16);chan('c6b_xom_xua',1.7,.1);chan('c24a_nep_xua',1.7,.1)
s,d=P['c8a_mai_choi']
for i in range(int(d*7.5/(2*np.pi))+1): put(vut(.18),s+.2+i*2*np.pi/7.5,.14);put(step(),s+.62+i*2*np.pi/7.5,.2)
for k in('c12a_vua_chay_vua_thoi','c19a_bin_thoi'):
    for x in(.3,1.0): y=nz(.4,1200,5000);put(y*np.sin(np.pi*np.linspace(0,1,len(y))),P[k][0]+x,.14)
for k in('c6b_xom_xua','c9a_bep_lanh','c10a_chay_xin_lua','c18a_sang_hom_sau'): put(chim(),P[k][0]+.4,.05);put(chim(2700),P[k][0]+1.2,.035)
def meow():
    t=tt(.55);f=620+260*np.sin(np.pi*t/.55);p=2*np.pi*np.cumsum(f)/SR;return (np.sin(p)+.5*np.sin(2*p)+.25*np.sin(3*p))*np.sin(np.pi*t/.55)**.8
put(meow(),P['c13_lem_nhem_nhu_meo'][0]+2.5,.1)
def clang(): t=tt(.6);return (np.sin(2*np.pi*740*t)+.6*np.sin(2*np.pi*1830*t))*np.exp(-t*9)
put(clang(),P['c9b_gao_song'][0]+.12,.14)
t0=P['c22_bep_ga'][0]+.52;put(nz(.03,1500,6000)*np.exp(-tt(.03)*90),t0,.3);put(vut(.35),t0+.03,.2)
for i in range(4): put(nz(.04,2500,7000)*np.exp(-tt(.04)*80),P['c16a_chay_ao_ao'][0]+i*.4,.08)
NOPOP={'c3a_bin_xach_nuoc','c6a_ba_ke','c5_cat_duoc_ha','c20_tat_lua_toi_den'}
for k,(s,d) in P.items():
    if k not in NOPOP: put(pop(),s+.25,.12)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
