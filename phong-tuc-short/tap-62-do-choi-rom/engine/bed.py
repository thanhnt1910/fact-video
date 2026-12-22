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
def cuoi(x,g=.05,f=620):
    for i in range(6): t=tt(.13);h=f*(1-.25*t/.13);ph=2*pi*np.cumsum(h)/SR;put((np.sin(ph)+.5*np.sin(2*ph))*np.hanning(len(t)),x+i*.16,g)
def sot(x,n=6,g=.12,st=.07):
    for i in range(n): y=nz(.11,1800,7500);put(y*np.hanning(len(y)),x+i*st,g*rng.uniform(.6,1.1))
def bb(x,g=.12): t=tt(.12);put(np.sin(2*pi*(700*t+2600*t*t))*np.exp(-t*26),x,g)
s=K('c1_chan_qua')[0];[put(mo(800+90*(i%4),40),s+.1+i*.15,.1) for i in range(6)];put(xeo(.5,230),w(1,10)-.05,.1)
put(pop(),w(2,3)-.05,.1);lap(w(2,6)-.15,.07,9);put(ting(1568),w(2,7),.08)
put(pop(),w(3,6)-.15,.14);put(vut(.5),w(3,6),.13);put(pop(),w(3,11)-.15,.14);[put(ting(900+300*(i%2),.2),w(3,12)+i*.13,.07) for i in range(3)]
put(vut(.3),w(4,4)-.2,.14);lap(w(4,4),.06,9);sot(w(4,8),6,.1)
[sot(q,3,.12) for q in np.arange(K('c5_tet_duoc')[0]+.1,w(5,8)-.3,.4)];[put(pop(),w(5,i)-.1,.15) for i in(8,10,12)];put(ga(),w(5,8)+.1,.12)
sot(w(6,3),4,.1);put(pop(),w(6,10)-.15,.14);lap(w(6,11)-.1,.06,8)
s,d=K('c7_phai_tet');[put(mo(1500,60),s+q,.06) for q in np.arange(.1,d-.1,.5)];[sot(s+q,3,.09) for q in np.arange(.25,d-.4,.5)];[put(pop(),s+d*(i+1)/5.4,.1) for i in range(4)]
lap(K('c8_phep_nua')[0]+.2,.055,9);lap(w(8,8),.05,7)
lien('c9_phu_bong',.25,2,.12,500,900,b=w(9,8)-K('c9_phu_bong')[0]);y=nz(.9,600,2600);put(y*np.hanning(len(y)),w(9,9)-.1,.2);[bb(w(9,9)+.2+i*.17) for i in range(9)]
bb(K('c10_sao_thoi')[0]+.15);put(xeo(.3,540),w(10,4)-.1,.08);bb(w(10,7),.1)
y=nz(1.2,500,2000);put(y*np.hanning(len(y)),w(11,3),.1);[bb(w(11,3)+.3+i*.4,.09) for i in range(5)];put(pop(),w(11,6)-.1,.13);put(ting(1568),w(11,9),.08)
cuoi(w(12,3),.05,720);cuoi(w(12,5),.05,640);put(vut(.3),w(12,8)-.1,.13);put(tum(.3),w(12,10),.13)
put(vut(.35),K('c13_trung_dan')[0]+.05,.16);put(tum(.25),w(13,5)-.05,.3);sot(w(13,5),8,.15);cuoi(w(13,9),.07,700)
s,d=K('c14_bin_tet');[sot(q,4,.12) for q in np.arange(s+.1,s+d-.4,.42)]
lap(K('c15_con_gi')[0]+.05,.07,6);put(ting(1047),K('c15_con_gi')[0]+.05,.12);put(xeo(.3,280),w(15,3),.07);put(pop(),w(15,7)-.1,.13);put(pop(),w(15,10)-.1,.13)
buoc('c16_ga_that',4,.08,0,w(16,5)-K('c16_ga_that')[0]);put(ga(),K('c16_ga_that')[0]+.2,.14);x=w(16,10)-.1;[put(ga(),x+i*.33,.2) for i in range(3)];put(tum(.4),x,.12)
cuoi(w(17,2),.08);put(pop(),w(17,5)-.1,.12);lap(w(17,10)-.15,.06,9)
[bb(K('c18_dung_hut')[0]+.2+i*.25,.1) for i in range(5)];put(ting(1568),w(18,4),.08);put(vut(.3),w(18,6)-.2,.14);t=tt(.6);put(np.sin(2*pi*(420*t-260*t*t))*np.hanning(len(t)),w(18,7),.1);put(xeo(.3,220),w(18,9)-.1,.09)
de('c19_nam_im','c19_nam_im',.009);sot(w(19,4),4,.08);cuoi(w(19,9),.045);sot(w(19,11),5,.09)
[put(pop(),K('c20a_tu_lam')[0]+.15+i*.22,.12) for i in range(3)];put(pop(),K('c20b_binh_luan')[0]+.2,.15)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
