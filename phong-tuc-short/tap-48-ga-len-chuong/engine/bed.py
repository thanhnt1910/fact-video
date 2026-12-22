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
def lap(x,g=.05,n=5): # sao lấp lánh
    for i in range(n): put(ting(rng.uniform(1500,3200),.5),x+i*.13,g)
def gay():
    y=[]
    for f0,f1,L in((560,640,.18),(640,700,.16),(720,900,.55),(880,560,.4)):
        t=tt(L);f=np.linspace(f0,f1,len(t));ph=2*pi*np.cumsum(f)/SR;y.append((np.sin(ph)+.6*np.sin(2*ph)+.4*np.sin(3*ph))*np.minimum(1,t/.03)*np.minimum(1,(L-t)/.05));y.append(np.zeros(int(.03*SR)))
    return np.concatenate(y)
def rit(d=1.2,f=500):  # gió rít
    y=nz(d,f,f*2.4);t=tt(d);return y*np.sin(pi*np.linspace(0,1,len(y)))**2*(1+.4*np.sin(t*9))
def gr(k,g=.16,st=1.0,off=0):
    s,d=P[k];x=off
    while x<d-.4: put(rit(1.3,rng.uniform(350,650)),s+x,g);x+=st
def keu(f=700):
    t=tt(.45);h=f*(1+.35*np.sin(pi*t/.45));ph=2*pi*np.cumsum(h)/SR;return (np.sin(ph)+.5*np.sin(2*ph)+.25*np.sin(3*ph))*np.sin(pi*t/.45)*.6
def lachcach(x,g=.1,n=6):
    for i in range(n): put(nz(.02,1800,6000)*np.exp(-tt(.02)*200),x+i*.09,g)
def cuc(x,g=.09,n=3,f=560):
    for q in range(n): t=tt(.09);put(np.sign(np.sin(2*pi*(f+50*(q%2))*t))*.25*np.hanning(len(t)),x+q*.16,g)
def quac(x,g=.14): t=tt(.42);h=620+380*np.sin(pi*t/.42);ph=2*pi*np.cumsum(h)/SR;put((np.sin(ph)+.6*np.sin(2*ph)+.4*np.sin(3*ph))*np.sin(pi*t/.42)*.5,x,g)
for k in('c1_di_ngu','c2_bin_tiec','c5_hong_mat','c10_quang_ga','c11_be_ve','c15_dem','c16_thieu','c17_di_tim','c18_lung_lon','c19_ve_som','c20_dam_cot'): de(k,k,.011)
buoc('c1_di_ngu',6,.07);cuc(K('c1_di_ngu')[0]+.5);cuc(K('c1_di_ngu')[0]+1.7,.08,4,620);put(pop(),w(2,4),.13)
buoc('c3_dam_chum',5,.09,w(3,5)-K('c3_dam_chum')[0]-.1,w(3,11)-K('c3_dam_chum')[0]-.15);put(mo(420),w(3,11)-.13,.4);put(thud(),w(3,11)-.13,.35);quac(w(3,11)+.05,.16)
buoc('c4_dam_chan_ong',5,.09,0,w(4,7)-K('c4_dam_chan_ong')[0]);put(thud(),w(4,7)+.05,.4);quac(w(4,7)+.2,.14)
cuc(K('c5_hong_mat')[0]+.6,.08);put(xeo(.35,420),w(5,10),.1);put(vut(.9),w(6,5)-.2,.12)
put(chim(),K('c7_ban_ngay_tinh')[0]+.6,.05);put(ting(1568),w(7,7)-.1,.12);cuc(w(7,9),.08);put(pop(),K('c8_mo_tit')[0]+.3,.12);put(xeo(.4,300),w(8,10),.1)
for i in range(8): put(nz(.02,2500,7000)*np.exp(-tt(.02)*220),K('c9_ve_som')[0]+.1+i*.5,.14)
buoc('c9_ve_som',5,.08,w(9,4)-K('c9_ve_som')[0]-.3);put(ting(1319),w(10,15)-.1,.13);cuc(w(10,15)+.4,.1);buoc('c11_be_ve',3,.1);cuc(w(11,7),.12,4)
s,d=K('c12_tranh_sao')
for i in range(6): cuc(s+.1+i*.5,.07,2,480+40*i)
for i in range(3): put(vut(.25),s+.1+i*1.62,.13)
de('c13_chuot','c13_chuot',.01)
for i in range(6): t=tt(.09);put(np.sin(2*pi*(3000+400*np.sin(pi*t/.09))*t)*np.sin(pi*t/.09),K('c13_chuot')[0]+.3+i*.55,.06);put(step(),K('c13_chuot')[0]+.55+i*.55,.13)
s=K('c14_gac_sao')[0];x=s+.05
while x<w(14,10)-.3: put(mo(700,40),x+.1,.25);x+=.785
put(vut(.4),w(14,10)-.15,.15)
for i in range(3): put(pop(),w(15,6+i)-.08,.16)
for i in range(7): put(ting(900+i*90,.25),w(15,9)+i*.11,.06)
put(nz(.4,400,2500)*np.hanning(int(SR*.4)),w(15,13)-.1,.16);put(thud(),w(15,14)+.2,.2)
put(xeo(.4,360),w(16,8),.12);buoc('c17_di_tim',4.5,.1);cuc(w(17,9),.03)
for i in range(2): y=nz(1.0,60,260)*np.sin(pi*np.linspace(0,1,int(SR*1.0)))**2*(1+.7*np.sin(tt(1.0)*150));put(y,K('c18_lung_lon')[0]+.8+i*1.3,.2)
put(ting(1319),w(18,9),.09);buoc('c19_ve_som',2.6,.09);T_=w(20,13)-.1;buoc('c20_dam_cot',5.5,.12,0,T_-K('c20_dam_cot')[0]);put(mo(380),T_,.4);put(thud(),T_,.4);cuc(T_+.5,.12,5,680)
put(ting(1568),w(21,13),.1);cuc(K('c22a_dem_thieu')[0]+.4,.07,4);put(pop(),K('c22b_binh_luan')[0]+.2,.15);put(eng(2),K('c22b_binh_luan')[0]+.8,.05)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
