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
def lua_(k,g,a=0,b=99): s,d=P[k];e=min(d,b);nen(s+a,s+e,200,1300,g,.2,.3);lach(s+a,s+e,g*2,16)
def soi(k,g=.1,a=0): s,d=P[k];nen(s+a,s+d,200,1200,g,.2,.2);lien(k,.12,1,g*.8,250,700,off=a)
def cach(x,g=.5): t=tt(.2);put((np.sin(2*pi*1250*t)+.6*np.sin(2*pi*2700*t))*np.exp(-t*30)*.7+nz(.2,1500,6000)[:len(t)]*np.exp(-t*80)*.5,x,g)
def xi(x,L=1.0,g=.1): y=nz(L,2500,9000);put(y*np.sin(pi*np.linspace(0,1,len(y))**.6),x,g)
def oc(x,g=.3): y=nz(.8,60,230);put(y*(1+np.sin(2*pi*9*tt(.8)[:len(y)]))*np.sin(pi*np.linspace(0,1,len(y))),x,g)
for k in('c1_go_dua','c2_khoan','c3_ngo_mot_ti','c4_ba_cung_noi_the','c16_ngoi_canh','c21_nghieng_vung','c22_mot_chut_doi','c23a_ai_mo_som_nhat','c23b_binh_luan'): lua_(k,.025)
cach(w(1,15)-.05,.5);put(thud(),K('c2_khoan')[0]+.05,.3);oc(K('c3_ngo_mot_ti')[0]+.2);put(vut(.4),w(4,3)-.05,.14)
s=K('c5_ngo_lai_ngo')[0]
for q in(4,7,10): cach(w(5,q)-.05,.16);xi(w(5,q)+.1,.6,.09);cach(w(5,q)+.6,.3)
lua_('c5_ngo_lai_ngo',.05)
for i in range(6):
    put(nz(.07,1800,7000)*np.exp(-tt(.07)*50),K('c6a_com_san_sat')[0]+.3+i*.32,.3)
put(np.sin(2*pi*(420*tt(.9)-150*tt(.9)**2))*np.exp(-tt(.9)*2),w(6,12),.08)
s=w(7,9)-.2
for i in range(6): put(pop(),s+i*.12,.18)
s,d=K('c8_chin_cai_loi');x=.3
while x<d-.3: put((np.sin(2*pi*1900*tt(.06))*np.exp(-tt(.06)*60)),s+x,.09);x+=.3
put(ting(1568),w(8,14),.09);s=K('c9_bay_di_mat')[0];cach(s+.1,.25);xi(s+.2,1.6,.12)
for i in range(8): put(vut(.4),s+.3+i*.13,.05)
s,d=K('c10_chiu_suong');t=tt(d);put(nz(d,500,1500)[:len(t)]*(.5+.5*np.sin(2*pi*.6*t)),s,.05)
lua_('c11_dau_co_nut',.1);lua_('c12_lua_to_dao_deu',.12);soi('c12_lua_to_dao_deu',.1)
for i in range(4): put(nz(.2,500,2500)*np.hanning(int(SR*.2)),w(12,10)+i*.4,.12)
put(xeo(.3,150),w(13,4)-.1,.06);cach(w(13,8),.5);put(thud(),w(13,8),.3)
s=K('c14_van_noi')[0]
for i in range(3): put(nz(.35,150,900)*np.hanning(int(SR*.35)),s+.4+i*.5,.22)
lua_('c14_van_noi',.05);soi('c15_vung_nang',.05)
s,d=K('c15_vung_nang');x=.3
while x<d-.3: cach(s+x,.08);x+=.35
s,d=K('c16_ngoi_canh');oc(s+.5,.3);oc(s+1.9,.3);x=.1
while x<d: put(np.sin(2*pi*2300*tt(.03))*np.exp(-tt(.03)*120),s+x,.1);x+=.5
cach(w(17,5)-.05,.25);xi(w(17,5),1.6,.13);put(ting(1568),w(17,5)+.35,.09)
s=K('c18_ba_bat_va_chay')[0]
for i in range(3): put(pop(),s+.3+i*.4,.12)
for i in range(3):
    for q in range(3): put(nz(.05,1500,7000)*np.exp(-tt(.05)*70),w(18,10)-.05+i*.3+q*.06,.32)
cach(w(19,7)-.05,.4);put(ting(1760),w(19,7)+.05,.07)
s=K('c20_doi_muoi_phut')[0]
for i in range(int((w(20,6)-s)/.25)): put(np.sin(2*pi*2300*tt(.03))*np.exp(-tt(.03)*120),s+.2+i*.25,.1)
for i in range(4): put(pop(),w(20,6)+i*.12,.16)
cach(w(21,4)-.1,.2);xi(w(21,5),1.8,.11);put(ting(),w(21,9)-.1,.05);put(pop(),K('c23b_binh_luan')[0]+.2,.15)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
