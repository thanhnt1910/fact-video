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
def rao(a,b,g=.12): # gạo rào rào
    x=a
    while x<b: n=int(SR*.012);put(nz(.012,3000,11000)*np.exp(-np.arange(n)/n*4),x,g*rng.uniform(.3,1));x+=rng.exponential(.012)
def kenrao(x,g=.12): # kèn lính nho nhỏ
    for i,f in enumerate((523,659,784)): t=tt(.2);put((np.sin(2*pi*f*t)+.5*np.sin(4*pi*f*t)+.3*np.sin(6*pi*f*t))*np.minimum(1,t/.02)*np.minimum(1,(.2-t)/.05),x+i*.15,g)
def he(x,g=.1,n=3,f0=700):
    for q in range(n): t=tt(.13);put(np.sign(np.sin(2*pi*(f0-q*60)*t))*.3*np.exp(-t*14),x+q*.17,g)
for k in('c2_ai_danh_roi','c3a_de_yen','c4_canh_ai','c10_phoi_that_kho','c17_phai_bo_het','c20_thung_kin','c23b_binh_luan'): put(chim(),K(k)[0]+.4,.045);put(chim(2700),K(k)[0]+1.2,.03)
s=K('c1_loi_ra_toi_ot')[0];rao(s,w(1,7)-.1,.16);put(pop(),w(1,7)-.05,.28);put(pop(),w(1,14)-.05,.28)
buoc('c3a_de_yen',6,.16,0,K('c3a_de_yen')[1]*.9);kenrao(K('c3b_linh_canh')[0]+.05)
put(pop(),K('c4_canh_ai')[0]+.2,.13);he(K('c5_con_mot')[0]+.35,.13);rao(K('c5_con_mot')[0]+.1,K('c5_con_mot')[0]+.45,.2)
s,d=K('c6_quen_day_nap');rao(s,s+d*.45,.12);buoc('c6_quen_day_nap',5,.13,d*.45);put(thud(),s+d*.45,.2)
s,d=K('c7_mot_an_tiec');x=.2
while x<d-.1: put(nz(.05,1500,6000)*np.exp(-tt(.05)*70),s+x,.24);x+=.13
he(s+1.0,.08);he(s+2.2,.08,3,640)
s,d=K('c8_sang_gao');x=0
while x<d-.3: y=nz(.34,2500,9000);put(y*np.sin(pi*np.linspace(0,1,len(y)))**2,s+x,.17);x+=.7
s,d=K('c9_mot_thich_nhat');lien('c9_mot_thich_nhat',.45,1,.12,700,1300);put(xeo(.5,190),s+.4,.05);put(xeo(.5,190),s+1.9,.05);he(w(9,13),.09)
s,d=K('c10_phoi_that_kho');x=.2
while x<d-.3: put(cao(),s+x,.22);x+=.8
s,d=K('c11_lau_chum');x=.1
while x<d-.2: y=nz(.2,1200,5000);put(y*np.hanning(len(y)),s+x,.13);x+=.29
put(vut(.3),s+.9,.2);s,d=K('c12_mot_tron');put(ting(1900),s+d*.5,.09);put(thud(),s+d*.5,.2)
s=K('c13_day_kin')[0];rao(s,w(13,8)-.25,.2);put(thud(),w(13,8)+.12,.5);put(thud(),w(13,12)+.15,.35)
s=K('c14_nhay_du')[0]
for q in(.2,w(14,8)-s-.1,w(14,12)-s-.2): put(vut(1.0),s+q,.14);put(pop(),s+q+1.25,.2)
kenrao(w(14,6),.05)
x=w(15,3)-.05;y=nz(.35,900,5000);put(y*np.exp(-tt(.35)*11),x,.45);put(vut(.35),x-.35,.12)
s,d=K('c15b_xach_vali')
for i in range(int(d*4)): put(pop(),s+i/4,.08)
put(pop(),K('c16a_linh_phu')[0]+.2,.12);s,d=K('c16b_gao_am_thua');lien('c16b_gao_am_thua',.4,1,.12,700,1300);he(s+.4,.1,4);put(np.sin(2*pi*(420*tt(.9)-120*tt(.9)**2))*np.exp(-tt(.9)*2),s+1.0,.08)
for q in(1,6,8): put(vut(.25),w(18,q)-.15,.15);put(pop(),w(18,q)+.05,.18)
s=K('c18_sang_vo_nau')[0];rao(w(18,2),w(18,5),.12);put(giot(5),w(18,6),.16);nen(w(18,8),sum(K('c18_sang_vo_nau')),200,1400,.1,.1,.2)
put(thud(),w(19,11)-.05,.35);put(thud(),K('c20_thung_kin')[0]+.7,.35);put(ting(),w(20,14)-.1,.07)
put(pop(),K('c21_tha_them_hanh')[0]+.3,.2);kenrao(w(21,14)-.1,.08);put(giot(5,300,700),w(22,4),.2);put(thud(),w(22,4)-.05,.25)
for i in range(3): put(pop(),K('c23a_giu_gao_cach_nao')[0]+.1+i*.25,.18)
put(pop(),K('c23b_binh_luan')[0]+.2,.15)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
