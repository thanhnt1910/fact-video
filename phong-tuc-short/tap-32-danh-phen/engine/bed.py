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
def giot(n=6,lo=500,hi=1100):
    y=np.zeros(int(SR*(n*.09+.15)))
    for q in range(n): t=tt(.08);f=rng.uniform(lo,hi);s=np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*30);i=int(q*.09*SR);y[i:i+len(s)]+=s
    return y
def tum(d=.7,g=1): y=nz(d,300,4500);return y*np.exp(-tt(d)*5)*g
# sóng sông nhè nhẹ ở các cảnh ngoài bến
for k in('c2a_xach_nuoc_ve','c3_ai_dam_dung','c4a_mo_hu','c4b_nhu_duong_phen','c5b_dung_dung_vao','c6_bin_ngoi_canh','c7a_mo_nap','c9a_phen_chua','c9b_nha_nao_cung_co','c10_trong_vao_con_song','c11_ca_ngay_van_duc','c16a_ron_ren','c19a_dinh_uong','c24a_song_gieng_mua','c24b_binh_luan'):
    s,d=P[k];nen(s,s+d,250,900,.035,.3,.3)
def lien(k,step_,n=3,g=.12,lo=500,hi=1100,off=0):
    s,d=P[k];x=off
    while x<d-.2: put(giot(n,lo,hi),s+x,g);x+=step_
s,d=P['c1a_duc_nhu_ca_phe_sua'];lien('c1a_duc_nhu_ca_phe_sua',.35,3,.13,off=d*.45);lien('c5a_khoang_vai_vong',.35,3,.14);lien('c2a_xach_nuoc_ve',.6,2,.09)
for k in('c12_lo_lung_khong_chim','c13_dam_bong_dinh','c14_ru_nhau_thanh_cuc','c15_chim_xuong_day','c21a_chi_keo_bun'):
    s,d=P[k];nen(s,s+d,90,400,.07,.2,.3);lien(k,.7,2,.07,250,600)
s,d=P['c13_dam_bong_dinh']
for i in range(5): put(pop(),s+.5+i*.1,.2)
s,d=P['c14_ru_nhau_thanh_cuc']
for i in range(10): put(pop(),s+.2+i*(d-1.1)/10+.5,.17)
s,d=P['c15_chim_xuong_day']
for i in range(3): put(thud(),s+d*.27+.75+i*.12,.32)
t=tt(.7);ting=(np.sin(2*np.pi*1568*t)+.6*np.sin(2*np.pi*2352*t))*np.exp(-t*6)
for k in('c1b_trong_veo','c7b_soi_thay_mat'): put(ting,P[k][0]+.12,.08)
put(vut(.6),P['c8b_ba_phu_thuy'][0]+.05,.2)
for i in range(6): t=tt(.3);put(np.sin(2*np.pi*(1200+i*230)*t)*np.exp(-t*12),P['c8b_ba_phu_thuy'][0]+.2+i*.09,.06)
put(thud(),P['c5b_dung_dung_vao'][0]+.32,.25);put(thud(),P['c7a_mo_nap'][0]+.35,.14)
for x in(.55,1.6,2.65): put(thud(),P['c6_bin_ngoi_canh'][0]+x,.12)
put(tum(.9),P['c16b_tum'][0]+.5,.5);put(giot(8,300,700),P['c16b_tum'][0]+.75,.16)
def chan(k,fr,g=.16):
    s,d=P[k]
    for i in range(int(d*fr*2)): put(step(),s+i/(fr*2),g)
chan('c2a_xach_nuoc_ve',1.8,.14);chan('c16a_ron_ren',1.7,.07);chan('c10_trong_vao_con_song',1.7,.08)
s,d=P['c10_trong_vao_con_song'];lach(s,s+d,.08,7);lien('c10_trong_vao_con_song',.8,2,.07)
for x in(.4,.9): y=nz(.35,900,3500);put(y*np.sin(np.pi*np.linspace(0,1,len(y))),P['c17_canh_chua_chat'][0]+x,.12)
put(tum(.3),P['c19b_giu_tay_lai'][0]+.05,.2);put(giot(6),P['c19b_giu_tay_lai'][0]+.15,.13)
def hehe():
    y=np.zeros(int(SR*.6))
    for q in range(3): t=tt(.13);f=900-q*60;s=np.sign(np.sin(2*np.pi*f*t))*.3*np.exp(-t*14);i=int(q*.17*SR);y[i:i+len(s)]+=s
    return y
put(hehe(),P['c20_vi_trung'][0]+P['c20_vi_trung'][1]*.5,.09)
for k,g in(('c21b_phai_dun_soi',.16),('c22b_am_soi',.12)): s,d=P[k];nen(s,s+d,200,1400,g,.1,.2);lach(s,s+d,g*1.5,18);lien(k,.12,1,.1,250,700)
s,d=P['c22b_am_soi'];t=tt(d);put(np.sin(2*np.pi*(1900*t+120*t*t))*np.minimum(1,t/.5)*np.minimum(1,(d-t)/.15),s,.045)
s,d=P['c22a_gan_nuoc'];nen(s,s+d,700,4000,.08,.1,.1);lien('c22a_gan_nuoc',.25,2,.1)
s,d=P['c22c_uong_ung_uc']
for i in range(4): t=tt(.12);put(np.sin(2*np.pi*(190*t-260*t*t))*np.exp(-t*18),s+.6+i*.26,.3)
s,d=P['c23a_nuoc_may'];nen(s,s+d,600,7000,.13,.1,.1)
s,d=P['c23b_mua_mua_lu'];nen(s,s+d,700,8000,.16,.15,.3);put(sam(),s+.1,.22)
for k in('c2a_xach_nuoc_ve','c4a_mo_hu','c9a_phen_chua','c18a_ba_nho','c24a_song_gieng_mua'): put(chim(),P[k][0]+.4,.045);put(chim(2700),P[k][0]+1.2,.03)
put(ga(),P['c6_bin_ngoi_canh'][0]+1.0,.07)
NOPOP={'c2a_xach_nuoc_ve','c4a_mo_hu','c7a_mo_nap','c13_dam_bong_dinh','c14_ru_nhau_thanh_cuc','c16b_tum'}
for k,(s,d) in P.items():
    if k not in NOPOP: put(pop(),s+.25,.11)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
