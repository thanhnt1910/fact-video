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
def cuoi(x,g=.05,f=520):
    for i in range(5): t=tt(.13);h=f*(1-.25*t/.13);ph=2*pi*np.cumsum(h)/SR;put((np.sin(ph)+.5*np.sin(2*ph))*np.hanning(len(t)),x+i*.16,g)
def soi(k,g=.1,a=0,b=99):
    s,d=P[k];e=min(s+d,s+b);nen(s+a,e,200,1300,g*.7,.15,.2);lach(s+a,e,g*1.5,12)
    for q in np.arange(s+a+.1,e-.3,.24): put(giot(2,220,460),q,g*.9)
def hit(x,g=.12): y=nz(.55,900,3800)*np.linspace(.2,1,int(SR*.55))**2;put(y*np.minimum(1,np.linspace(12,0,len(y))),x,g)
buoc('c1_giuc_tam',5,.12,0,w(1,10)-K('c1_giuc_tam')[0]);[put(nz(.03,2500,6000)*np.exp(-tt(.03)*120),K('c1_giuc_tam')[0]+.2+i*.4,.12) for i in range(5)];put(vut(.25),w(1,10)-.2,.15);put(pop(),w(1,15)-.05,.12)
soi('c2_noi_la');put(tum(.5),w(2,9)-.1,.14);soi('c3_xin_canh',.06);hit(w(3,2)-.1);buoc('c3_xin_canh',5,.12,w(3,6)-K('c3_xin_canh')[0],w(3,9)-K('c3_xin_canh')[0]);put(ting(1900,.3),w(3,13),.09)
cuoi(w(4,2),.07,480);cuoi(w(4,2)+.85,.05,460);put(xeo(.4,300),w(4,5)-.1,.09)
put(pop(),K('c5_rau_mui')[0]+.08,.15);lap(w(5,3),.05);[put(nz(.05,2000,6000)*np.exp(-tt(.05)*70),w(5,10)+.15+i*.08,.12) for i in range(12)]
[put(pop(),K('c6_de_gia')[0]+.1+i*.12,.1) for i in range(3)];put(xeo(.6,330),w(6,10)-.1,.07);put(ting(1568),w(6,14)-.05,.09);[put(pop(),w(6,16)+i*.05,.09) for i in range(6)]
s,d=K('c7_vua_kip');[put(nz(.18,1800,6000)*np.hanning(int(SR*.18)),s+(w(7,10)-s)*z-.15,.17) for z in(.25,.5,.75)];lap(w(7,10),.06,7)
put(xeo(.5,260),w(8,4),.06);[put(pop(),w(8,7)-.1+i*.07,.1) for i in range(11)];lap(w(8,11),.06,9)
soi('c9_thay_tet',.1,0,w(9,8)-K('c9_thay_tet')[0]-.2);hit(w(9,8)-.25,.1);lap(w(9,12),.06,8)
soi('c10_nho_bep',.09);[put(mo(260),w(10,3)-.05+i*.33,.14) for i in range(3)];put(ting(1568),w(10,12),.09)
put(pop(),K('c11_mai_tam')[0]+.15,.12);put(pop(),w(11,8)-.1,.14);put(xeo(.25,520),w(11,10),.06)
s,d=K('c12_troi_het');nen(s,s+d,300,1800,.09,.2,.3);lien('c12_troi_het',.16,3,.09,500,1100);put(vut(.5),w(12,6)-.1,.12)
put(xeo(.3,230),w(13,5),.08);put(xeo(.3,200),w(13,5)+.35,.07)
buoc('c14_dung_lai',8,.12,0,w(14,6)-K('c14_dung_lai')[0]-.2);hit(w(14,8)-.2,.09);lap(w(14,11),.05,8)
t=tt(1.2);put(np.sin(2*pi*np.cumsum(380+320*t/1.2)/SR)*env(len(t),.2,.4),w(15,6)-.1,.045);lap(w(15,11),.05,6)
buoc('c16_ngui_di',6,.13,0,w(16,8)-K('c16_ngui_di')[0]-.2);hit(w(16,12)-.3,.13)
hit(w(17,2)-.35,.12);hit(w(17,4)-.35,.12);hit(w(17,9)-.35,.09);y=nz(.35,1200,6500);put(y*np.exp(-tt(.35)*11),w(17,11)-.1,.34);put(keu(900),w(17,13),.05)
buoc('c18_pha_am',2.6,.12,0,w(18,10)-K('c18_pha_am')[0]-.2);lien('c18_pha_am',.17,3,.14,600,1200,off=w(18,10)-K('c18_pha_am')[0]-.1);put(ting(1568),w(18,13),.09)
put(xeo(.25,420),w(19,5)-.05,.07);[put(giot(1,700,1200),w(19,7)+i*1.1+.75,.2) for i in range(2)];put(ting(1568),w(19,9),.09)
s,d=K('c20_giao_thua');[put(mo(1500,60),s+q,.07) for q in np.arange(.1,d-.1,.5)];lap(w(20,10),.055,8)
soi('c21a_co_tam_khong',.08);put(pop(),K('c21a_co_tam_khong')[0]+.2,.12);put(pop(),K('c21b_binh_luan')[0]+.2,.15)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
