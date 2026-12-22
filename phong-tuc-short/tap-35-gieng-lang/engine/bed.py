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
def buoc(k,fr,g=.14,a=0,b=99):
    s,d=P[k];x=s+a
    while x<min(s+d,s+b): put(step(),x,g);x+=1/fr
def ket(d=.22,f=430): return xeo(d,f)
def vong(x,g):  # tiếng gàu chạm nước dội trong giếng
    y=tum(.5)
    for q in range(4): put(y,x+q*.11,g*.45**q)
for k in('c1a_tho_chan','c4a_keo_ra_xa','c8_vui_nhu_cho','c17_ba_do_mat','c20a_day_nap','c23b_binh_luan'): put(chim(),K(k)[0]+.4,.045);put(chim(2700),K(k)[0]+1.2,.03)
put(thud(),K('c1b_dung_lai')[0]+.06,.35);buoc('c1b_dung_lai',7,.2,0,.55)
s,d=K('c2_suyt_roi_dep')
for i in range(3): put(vut(.25),s+d*.72*i/3,.18);put(nz(.05,400,1500)*np.exp(-tt(.05)*60),s+d*.72*(i+1)/3-.02,.3)
put(ting(),s+d*.72,.06);buoc('c4a_keo_ra_xa',4,.13);lien('c4b_ca_lang_uong_chung',.7,3,.09)
s,d=K('c5a_lam_gi_co_voi');nen(s,s+d*.7,700,5000,.07,.1,.3);put(pop(),s+d*.75,.15)
buoc('c5b_ra_gieng_ganh',4,.13)
def gay():
    y=[]
    for f0,f1,L in((560,640,.18),(640,700,.16),(720,900,.55),(880,560,.4)):
        t=tt(L);f=np.linspace(f0,f1,len(t));ph=2*pi*np.cumsum(f)/SR;y.append((np.sin(ph)+.6*np.sin(2*ph)+.4*np.sin(3*ph))*np.minimum(1,t/.03)*np.minimum(1,(L-t)/.05));y.append(np.zeros(int(.03*SR)))
    return np.concatenate(y)
s,d=K('c6_ga_gay');put(gay(),max(s,w(6,3)-.15),.14);buoc('c6_ga_gay',3.4,.09)
x=w(6,5)-s
while x<d-.2: put(ket(),s+x,.07);put(ket(.18,360),s+x+.24,.06);x+=.62
s,d=K('c7_som_trong_muon_duc');vong(s+.3,.22);vong(w(7,7),.25);lien('c7_som_trong_muon_duc',.6,3,.1)
s,d=K('c8_vui_nhu_cho');x=.1
while x<d-.2: put(nz(.09,300,1100)*np.hanning(int(SR*.09)),s+x,.09*rng.uniform(.5,1));x+=rng.uniform(.09,.2)
put(thud(),w(9,7)-.05,.3);lien('c10_mang_ra_xa',.3,3,.13)
s=K('c11_ngam_nguoc_ve')[0];put(tum(.8),s+.35,.35)
for i in range(4): put(giot(2,200,420),w(11,9)-.1+i*.18,.16);put(giot(2,300,600),w(11,13)+.4+i*.16,.18)
s,d=K('c12_uong_nuoc_rua_chan');x=.2
while s+x<w(12,8): t=tt(.12);put(np.sin(2*pi*(190*t-260*t*t))*np.exp(-t*18),s+x,.28);x+=.27
put(thud(),w(12,9)-.1,.32)
buoc('c14_thau_gieng',6,.13)
s,d=K('c15_tat_can_vet_bun');x=.25
while x<w(15,8)-s-.4: vong(s+x,.2);put(ket(.2,300),s+x+.4,.05);x+=.9
x=w(15,8)-s
while x<d-.2: put(nz(.18,150,900)*np.hanning(int(SR*.18)),s+x,.22);x+=.5
for q in(5,8,10): put(pop(),w(16,q)-.05,.24)
put(ting(1300),w(16,10)+.1,.08)
s,d=K('c18_mach_nuoc_dun_len');nen(w(18,3)-.2,s+d,200,1500,.12,.3,.3);lien('c18_mach_nuoc_dun_len',.18,2,.1,300,800,off=.5);put(ting(),w(18,8),.07)
put(ting(1300),K('c19_ca_lang_cung_giu')[0]+.4,.06);put(thud(),w(20,8)+.25,.4);t=tt(.08);put(np.sin(2*pi*1500*t)*np.exp(-t*50),w(20,10)-.1,.2)
put(thud(),K('c20b_dung_ra_mot_minh')[0]+.35,.2)
s,d=K('c21_dun_soi');nen(s,s+d,200,1400,.1,.1,.2);lach(s,s+d,.12,16);lien('c21_dun_soi',.13,1,.08,250,700)
buoc('c22a_xach_nuoc_ra',4.6,.15);lien('c22a_xach_nuoc_ra',.4,2,.09);lien('c22b_sach_bong',.22,4,.14);put(ting(),w(22,11),.08)
vong(K('c23a_que_ban')[0]+.5,.2);s,d=K('c23a_que_ban')
for q in range(4): put(ket(),s+.4+q*.6,.045)
put(pop(),K('c23b_binh_luan')[0]+.2,.15)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
