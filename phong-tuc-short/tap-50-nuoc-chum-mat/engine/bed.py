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
def keu(f=700): t=tt(.45);h=f*(1+.35*np.sin(pi*t/.45));ph=2*pi*np.cumsum(h)/SR;return (np.sin(ph)+.5*np.sin(2*ph)+.25*np.sin(3*ph))*np.sin(pi*t/.45)*.6
def ve_sau(k,g=.02): # ve sầu trưa hè
    s,d=P[k];y=nz(d,3800,5200);put(y*(.6+.4*np.sign(np.sin(tt(d)*2*pi*38)[:len(y)]))*env(len(y),.3,.3),s,g)
for k in('c1_tu_lanh_hong','c2_nong_nhu_canh','c3_ong_vay','c4_moi_cai_chum','c6_tim_day_dien','c8_thung_roi','c14_nhu_chau','c15_goc_ram','c19_om_chum','c20_meo_ga','c22b_binh_luan'): ve_sau(k)
s=K('c1_tu_lanh_hong')[0];y=nz(w(1,10)-s,60,200)*(1+.5*np.sin(tt(w(1,10)-s)*60)[:int(SR*(w(1,10)-s))]);put(y,s,.14);put(thud(),w(1,10)+.22,.6);put(tum(.4),w(1,10)+.22,.35)
put(giot(3,250,500),w(2,2),.25);put(xeo(.35,420),w(2,8),.12);put(vut(.2),w(3,3),.1);put(ting(1319),w(3,7),.12);put(xeo(.2,320),w(3,10),.1)
buoc('c4_moi_cai_chum',5,.11,0,w(4,5)-K('c4_moi_cai_chum')[0]);put(pop(),w(4,7),.14)
[put(nz(.14,150,650)*np.hanning(int(SR*.14)),w(5,6)+i*.22,.28) for i in range(5)];lap(w(5,10),.06,8);buoc('c6_tim_day_dien',4,.09);put(pop(),w(6,10),.12)
[put(giot(1,900,1500),K('c7_uon_uot')[0]+.3+i*.33,.12) for i in range(8)];put(xeo(.45,640),w(8,8)-.05,.12);put(pop(),w(9,3),.12);put(ting(1175),w(9,10),.1)
put(vut(.3),w(10,2)-.1,.15);put(ting(1568,.5),w(10,2)+.1,.08)
s,d=K('c11_chui_ham');[put(giot(1,700,1500),s+q,.12) for q in np.arange(.1,d-.2,.21)];nen(w(11,11)-.1,s+d,350,1400,.1,.2,.2)
s,d=K('c12_om_cai_nong');y=nz(d,2500,8000);put(y*env(len(y),.3,.4),s,.05);[put(pop(),w(12,10)-.1+i*.13,.09) for i in range(6)]
s,d=K('c13_mat_dan');t=tt(d-.4);put(np.sin(2*pi*(900*t-300*t*t/(d-.4)))*env(len(t),.2,.4),s+.2,.035);lap(w(13,14),.06,8)
nen(w(14,8)-.2,sum(K('c14_nhu_chau')),350,1400,.12,.3,.3);nen(K('c15_goc_ram')[0],sum(K('c15_goc_ram')),350,1200,.07,.3,.3)
put(xeo(.4,300),w(16,5),.1);put(vut(.3),w(16,9)-.2,.15);put(ting(2093,.6),w(16,10),.07)
s=K('c17_dun_soi')[0];e=w(17,9)-.2;nen(s,e,200,900,.1,.2,.2);t=tt(max(.6,e-s-1.2));put(np.sin(2*pi*2300*t+4*np.sin(2*pi*7*t))*env(len(t),.3,.15),e-len(t)/SR,.05);lien('c17_dun_soi',.22,4,.17,500,1100,off=max(.1,w(17,13)-s))
put(mo(330),w(18,3)-.05,.45);put(thud(),w(18,3)-.05,.3);s,d=K('c18_day_kin');t=tt(d);put(np.sin(2*pi*(620*t)+6*np.sin(2*pi*3*t))*(.5+.5*np.sin(2*pi*1.3*t))*env(len(t),.3,.3),s,.03);[put(mo(700,45),s+.6+i*.4,.12) for i in range(6)]
put(pop(),w(19,4),.1);lap(w(19,8),.05,6);put(keu(),w(20,7),.1);t=tt(.12);[put(np.sign(np.sin(2*pi*(560+40*q)*t))*.25*np.hanning(len(t)),w(20,12)+q*.17,.1) for q in range(3)]
put(ting(1568),w(21,4),.1);put(xeo(.6,240),w(21,11),.09);[put(pop(),w(22,q)-.1,.14) for q in(6,8,11)];put(pop(),K('c22b_binh_luan')[0]+.2,.15)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
