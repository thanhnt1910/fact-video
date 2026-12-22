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

import re
WTS=json.loads(re.search(r'WTS=(\[\[.*?\]\]),',open('index.html').read()).group(1))
w=lambda n,i:WTS[n-1][i-1]
def mo(f=560,dec=26):
    t=tt(.34);y=(np.sin(2*np.pi*f*t)+.55*np.sin(2*np.pi*f*1.52*t)*np.exp(-t*20)+.3*np.sin(2*np.pi*f*2.7*t)*np.exp(-t*45))*np.exp(-t*dec);k=nz(.02,1500,7000)*np.exp(-tt(.02)*250);y[:len(k)]+=.7*k;return y
def vang(x,g,f=560,n=3):
    for q in range(n): put(mo(f*(1-.01*q)),x+q*.13,g*.35**q)
def goi(a,b,st,g,f=560,vg=1):
    x=a;k=0
    while x<b-.05: vang(x,g*rng.uniform(.85,1.1),f*(1 if k%2 else 1.03),vg);x+=st;k+=1
def chan(k,fr,g=.16,a=0,b=99):
    s,d=P[k];x=s+a
    while x<min(s+d,s+b): put(step(),x,g);x+=1/(fr*2)
def lua_(k,g=.12,a=0,b=99): s,d=P[k];e=min(s+d,s+b);nen(s+a,e,200,1300,g,.2,.3);lach(s+a,e,g*2,18)
pi=np.pi;K=P.get
def ao(d=.8): return tum(d)
def ting(f=1568,d=.7): t=tt(d);return (np.sin(2*pi*f*t)+.6*np.sin(2*pi*f*1.5*t))*np.exp(-t*6)
def lien(k,step_,n=3,g=.12,lo=500,hi=1100,off=0,b=99):
    s,d=P[k];x=off
    while x<min(d,b)-.2: put(giot(n,lo,hi),s+x,g);x+=step_
def eng(n=3,f=520):
    y=np.zeros(int(SR*(n*.22+.3)))
    for q in range(n): t=tt(.2);h=f*(1+.5*np.sin(pi*t/.2));ph=2*pi*np.cumsum(h)/SR;s=(np.sin(ph)+.6*np.sin(2*ph)+.5*np.sin(3*ph))*np.sin(pi*t/.2);i=int(q*.23*SR);y[i:i+len(s)]+=s*.4
    return y
def xeo(d=.3,f=700): t=tt(d);ph=2*pi*np.cumsum(f*(1+.35*np.sin(pi*t/d)))/SR;return np.sign(np.sin(ph))*.25*np.sin(pi*t/d)
de_=0
for k in('c1a_be_chau','c4a_nuoc_vo_gao','c19_hai_dieu','c22a_khong_keo_kiet','c23b_binh_luan'): put(chim(),K(k)[0]+.4,.045);put(chim(2700),K(k)[0]+1.2,.03)
s,d=K('c1a_be_chau')
for i in range(int(d*4)): put(step(),s+i/4,.15)
lien('c1a_be_chau',.4,2,.12)
s=K('c1b_hat_ao')[0];put(vut(.35),s+.12,.25);put(tum(1.1),s+.35,.55);put(giot(8,300,700),s+.75,.14)
s,d=K('c2a_ba_chay_ra')
for i in range(int(d*6)): put(step(),s+i/6,.17)
put(pop(),K('c3_nuoc_ban_ma')[0]+.2,.12)
s,d=K('c4b_tranh_nhau');x=.1
while x<d: put(giot(2),s+x,.12);put(thud(),s+x,.08);x+=.35
lien('c5a_gao_tam',.4,3,.12,350,800);put(vut(.4),K('c5b_khong_phai_dat')[0]+.35,.2)
lien('c6_khong_ai_dam_do',.35,3,.12);put(thud(),w(6,8),.25)
s,d=K('c7a_rua_rau_ca');lien('c7a_rua_rau_ca',.3,4,.14);nen(s,s+d,600,3500,.04,.1,.1)
put(ting(),K('c7b_bot_tanh')[0]+.6,.08);put(thud(),K('c8_bat_dinh_mo')[0]+.1,.15)
s,d=K('c9a_keo_mo');x=w(9,6)-s
while x<d-.3: put(xeo(.28,300+x*60),s+x,.09);x+=.42
s=K('c9b_het_nhon')[0];put(pop(),s,.25);put(tum(.7),s+.05,.3);put(ting(),s+.5,.09)
put(pop(),K('c10_chua_co_nuoc_rua_bat')[0]+.3,.12);put(vut(.3),K('c10_chua_co_nuoc_rua_bat')[0]+K('c10_chua_co_nuoc_rua_bat')[1]*.55,.12)
lien('c11_goi_dau',.35,4,.13);de('c11_goi_dau','c11_goi_dau',.012)
s=K('c12_toc_muot')[0];nen(s,w(12,7)-.1,700,5000,.1,.1,.1);put(vut(.5),w(12,7)-.12,.28);put(ting(1800),w(12,7)+.2,.07)
lua_=lambda k,g:(nen(K(k)[0],sum(K(k)),200,1300,g,.2,.3),lach(K(k)[0],sum(K(k)),g*2,16))
lua_('c13_noi_cam',.05);s=K('c13_noi_cam')[0];put(giot(12,250,600),s+.6,.18)
t=tt(.2);put(np.sin(2*pi*820*t)*np.exp(-t*25)+.5*np.sin(2*pi*1900*t)*np.exp(-t*35),w(14,6)-.05,.3)
s,d=K('c14_eng_ec');put(eng(4,560),w(14,10)-.1,.4);put(eng(2,620),min(w(14,10)+1.1,s+d-.7),.33)
lien('c15_tuoi_goc_cay',.3,4,.13);put(ting(1300),K('c15_tuoi_goc_cay')[0]+1.3,.06)
s=K('c16_mot_vong')[0];st=(w(16,13)-s-.2)/5
for i in range(5): put(pop(),s+.35+i*st,.22)
put(eng(1,430),K('c17a_nhin_nhau')[0]+.2,.22)
s=K('c17b_bua_toi_con_lon')[0];y=nz(1.1,60,260);put(y*(1+np.sin(2*pi*9*tt(1.1)))*np.sin(pi*np.linspace(0,1,len(y))),s+.1,.4)
put(eng(1,480),K('c18_ba_cuoi')[0]+1.6,.2);put(pop(),K('c19_hai_dieu')[0]+.15,.18);put(pop(),K('c19_hai_dieu')[0]+.32,.18)
s,d=K('c20a_qua_dem');de('c20a_qua_dem','c20a_qua_dem',.015);lien('c20a_qua_dem',.22,1,.1,250,600,off=d*.45)
put(ting(),w(20,13),.07);lien('c21a_tuoi_it_thoi',.4,3,.13);put(ting(),w(21,7),.06)
s,d=K('c21b_keo_ruoi');t=tt(d);put(np.sign(np.sin(2*pi*(210*t+3*np.sin(2*pi*1.7*t))))*.3*(.6+.4*np.sin(2*pi*2.3*t)),s,.05);put(thud(),s+.15,.2)
s,d=K('c22b_dung_cho_het');x=.2
while x<d-.3: put(giot(2,200,420),s+x,.2);x+=.27
put(eng(1,430),s+.9,.18);put(ga(),s+2,.05);put(eng(2,500),K('c23b_binh_luan')[0]+.8,.22)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
