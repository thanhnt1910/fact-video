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
nen(0,TOT,150,700,.018,1,1)
# mưa: đổ to rồi nhỏ dần dưới hiên
a,b=P['c10b_mua_do'][0],sum(P['c12a_ba_ngoi_ke']);nen(a,P['c11_sao_ba_biet'][0]+.1,700,9000,.30,.05,.3);nen(P['c11_sao_ba_biet'][0],b,900,7000,.11)
for k,g in(('c15b_mua_rao_rat_to',.2),('c16_xuong_to_kien',.06),('c18a_nuoc_tran_vao_to',.13),('c20a_thoc_uot',.2)): s,d=P[k];nen(s,s+d,800,8000,g,.2,.3)
s,d=P['c23_phoi_lai_hay_uot'];nen(s+d*.5,s+d,800,8000,.17,.1,.2)
put(sam(),P['c10b_mua_do'][0],.5);put(sam(),P['c15b_mua_rao_rat_to'][0]+.6,.4);put(sam(),P['c7b_vet_may_den'][0]+.2,.22)
a,b=span('c7c_gio_doi','c10a_thung_cuoi');nen(a,b,250,1100,.10,.3,.3)
s,d=P['c13b_nhin_cay'];nen(s,s+d,250,1100,.08,.2,.3)
for k in('c1a_ba_goi_thu_thoc','c3_bin_ngoi_them','c12b_ngay_xua','c13a_nhin_troi','c21b_troi_van_nang','c24a_hom_sau','c25a_hoi_nguoi_xem'): put(chim(),P[k][0]+.5,.05);put(chim(2700),P[k][0]+1.5,.035)
for k in('c3_bin_ngoi_them','c13c_nhin_con_vat','c25b_binh_luan'): put(ga(),P[k][0]+.4,.09)
def chan(k,fr,g=.16):
    s,d=P[k]
    for i in range(int(d*fr*2)): put(step(),s+i/(fr*2),g)
chan('c10a_thung_cuoi',2.8,.2);chan('c12b_ngay_xua',1.9,.12);chan('c24a_hom_sau',2.2,.14);chan('c9c_bin_keo_bao',2.6,.12)
for k,g in(('c2_tu_tren_xuong',.09),('c9a_ca_nha_thu_thoc',.12),('c9b_ong_cao_ba_xuc',.12)):
    s,d=P[k];x=.1
    while x<d: put(cao(),s+x,g);x+=.75
put(cao(),P['c23_phoi_lai_hay_uot'][0]+.3,.1);put(thud(),P['c5_kien_trom_gao'][0]+.5,.3);put(thud(),P['c10a_thung_cuoi'][0]+P['c10a_thung_cuoi'][1]*.85,.25)
s,d=P['c14_ba_hoi_be']
for i in range(int(d*6.5/np.pi)): put(nz(.05,900,3500)*np.exp(-tt(.05)*70),s+(i+.5)*np.pi/6.5,.12)
for k in('c12b_ngay_xua','c16_xuong_to_kien'): put(vut(.5),P[k][0]-.1,.12)
NOPOP={'c4a_bin_thay_kien','c4c_bin_ngo_theo','c6a_ba_cui_nhin','c7a_ba_ngo_troi','c7c_gio_doi','c9a_ca_nha_thu_thoc','c9b_ong_cao_ba_xuc','c10a_thung_cuoi','c12a_ba_ngoi_ke','c15a_kien_den_tha_trung','c15b_mua_rao_rat_to','c24b_soi_dan_kien','c16_xuong_to_kien'}
for k,(s,d) in P.items():
    if k not in NOPOP: put(pop(),s+.3,.14)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
