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
# ===== âm riêng dùng chung (tập 63 trở đi) =====
def cuoi(x,g=.05,f=620):
    for i in range(6): t=tt(.13);h=f*(1-.25*t/.13);ph=2*pi*np.cumsum(h)/SR;put((np.sin(ph)+.5*np.sin(2*ph))*np.hanning(len(t)),x+i*.16,g)
def hat(x,L=.8,g=.12):  # hạt khô rơi lạo xạo
    for q in np.arange(0,L,.022): y=nz(.03,3000,9000);put(y*np.exp(-np.linspace(0,6,len(y))),x+q+rng.uniform(0,.012),g*rng.uniform(.4,1.2))
def bb(x,g=.12): t=tt(.12);put(np.sin(2*pi*(700*t+2600*t*t))*np.exp(-t*26),x,g)
def truot(x,g=.1,a=420,b=-260,L=.6): t=tt(L);put(np.sin(2*pi*(a*t+b*t*t))*np.hanning(len(t)),x,g)
def xu_(x,n=4,g=.08,st=.1):
    for i in range(n): put(ting(2100+260*(i%3),.25),x+i*st,g)
def nuoc(x,L=1,g=.1): y=nz(L,500,2600);put(y*np.hanning(len(y))*(1+.4*np.sin(tt(L)*60)),x,g);[bb(x+q,g*.7) for q in np.arange(.1,L,.16)]
def bay(x,g=.14): put(vut(.35),x,g)
def bup(x,g=.14): put(pop(),x,g)
def choang(x,g=.5):
    for f in(2300,3150,3980,5200,6400): t=tt(.7);put(np.sin(2*pi*f*t*(1+rng.uniform(-.01,.01)))*np.exp(-t*rng.uniform(7,14)),x+rng.uniform(0,.03),g*.22)
    y=nz(.35,2500,9000);put(y*np.exp(-np.linspace(0,7,len(y))),x,g*.8)
    for i in range(9): t=tt(.18);put(np.sin(2*pi*rng.uniform(2600,6200)*t)*np.exp(-t*30),x+.08+i*.055,g*.12)

def lu2(x,L=1,g=.12): nen(x,x+L,200,1300,g,.2,.3)
def ken(x,g=.1,n=4):
    for i in range(n):
        f=[620,780,700,930][i%4];t=tt(.2);y=(np.sign(np.sin(2*pi*f*t))*.35+np.sin(2*pi*f*t)*.6+.25*np.sin(4*pi*f*t));put(y*np.hanning(len(t)),x+i*.21,g)
def quac(x,g=.12): t=tt(.35);f=620-260*t/.35;ph=2*pi*np.cumsum(f)/SR;put((np.sign(np.sin(ph))*.4+np.sin(ph)*.5)*np.exp(-t*7),x,g)
bup(w(1,9)-.1,.13);put(ting(1500),w(1,12),.11);put(ting(1980),w(1,13)+.05,.09)
quac(w(2,2)-.1,.09);put(tum(.7),w(2,8)-.1,.38);put(xeo(.4,190),w(2,10),.09)
bup(w(3,3)-.1,.09);put(xeo(.35,200),w(3,7),.08);lachcach(w(3,8),.07);put(tum(.3),w(3,13)-.05,.18)
bup(w(4,8)-.1,.11);bup(w(4,10)-.1,.11);put(ting(1500),w(4,12)-.05,.12);lachcach(w(4,14),.1)
[bup(w(5,i)-.12,.14) for i in (10,12,15)];lachcach(w(5,10)-.05,.09)
[put(xeo(.12,300+40*i),w(6,2)+i*.13,.05) for i in range(8)];bay(w(6,10)-.2,.12);put(tum(.5),w(6,10)-.05,.3);[lap(w(6,10)+i*.2,.06,5) for i in range(2)]
[bup(w(7,6)-.05+i*.12,.1) for i in range(6)];[quac(w(7,8)+.1+i*.5,.05) for i in range(2)]
bup(w(8,5)-.1,.12);ken(w(8,9)-.1,.12,6)
put(ting(1320),w(9,3),.08);ken(w(9,6)-.1,.09,2);put(tum(.5),w(9,6)-.05,.24)
[bup(K('c10_quay_kin')[0]+.2+i*.15,.11) for i in range(4)];cuoi(w(10,10),.07,600);cuoi(w(10,13),.05,520)
bup(w(11,6)-.12,.13);put(xeo(.5,150),w(11,8),.09);bup(w(11,10)-.12,.13);put(xeo(.5,220),w(11,14),.07)
lachcach(w(12,8)-.05,.13);bay(w(12,11)-.15,.13);lachcach(w(12,13)-.05,.13)
put(tum(.5),w(13,8)-.1,.26);put(xeo(.7,260),w(13,10),.09);put(xeo(.8,200),w(13,11)+.3,.08)
bup(w(14,7)-.12,.13);put(ting(1500),w(14,12)-.05,.12);[put(tum(.12),w(14,15)-.1+i*.14,.14) for i in range(4)]
put(ting(1760),w(15,7),.12);bay(w(15,8)-.15,.12);put(xeo(.4,170),w(15,11),.11)
bup(w(16,4)-.1,.12);put(vut(.6),w(16,6)-.05,.24);put(tum(.7),w(16,9)-.1,.38);quac(w(16,12)-.05,.1);put(xeo(.4,180),w(16,15),.08)
cuoi(w(17,4)-.05,.09,430);cuoi(w(17,6),.07,470);bup(w(17,11)-.1,.12);put(xeo(.4,220),w(17,15),.08)
[bup(K('c18a_con_nao')[0]+.15+i*.12,.11) for i in range(3)];bup(K('c18b_binh_luan')[0]+.2,.15)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
