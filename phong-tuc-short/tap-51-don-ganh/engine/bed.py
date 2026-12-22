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
def ket(x,g=.1,f=300): # đòn gánh kẽo kẹt
    t=tt(.28);h=f*(1+.5*np.sin(pi*t/.28));ph=2*pi*np.cumsum(h)/SR;put((np.sign(np.sin(ph))*.2+.5*np.sin(ph*2.7))*np.sin(pi*t/.28)*(.6+.4*np.sin(2*pi*42*t)),x,g)
def di(k,v,a=0,b=99,g=.09):
    s,d=P[k];buoc(k,v*2,.09,a,b);x=a
    while x<min(d,b)-.2: ket(s+x,g,300);ket(s+x+.5/v,g*.8,390);x+=1/v
di('c1_phang_phang',2.2,0,w(1,9)-K('c1_phang_phang')[0]-.2);put(mo(200,30),w(1,10)-.1,.25);put(mo(200,30),w(1,10)+.15,.25)
[ket(K('c2_khong_nhuc_nhich')[0]+.6+i*.5,.12,220) for i in range(5)];put(pop(),w(2,6),.12)
s=K('c3_ngoi_bet')[0];t=tt(max(.6,w(3,10)-s-.3));put(np.sign(np.sin(2*pi*(120*t+30*t*t)))*.2*env(len(t),.3,.05),s+.1,.14);put(thud(),w(3,10)-.05,.6);put(vut(.2),w(3,10)-.2,.12)
put(mo(330),w(4,3),.2);di('c4_nang_bang_chau',2.2,w(4,8)-K('c4_nang_bang_chau')[0],99,.06);put(pop(),w(5,8),.13)
[put(mo(620,40),w(6,2)+i*.22,.35) for i in range(2)];put(vut(.3),w(6,7)-.15,.15);put(ting(1319),w(6,8),.13);lap(w(6,8),.05)
[put(pop(),K('c7_tre_gia')[0]+.1+i*.1,.1) for i in range(5)];s=w(7,7)-.1;[put(nz(.3,1500,6500)*np.hanning(int(SR*.3)),s+i*.42,.14) for i in range(max(1,int((w(7,10)-s)/.42)))];ket(w(7,10),.16,260);ket(w(7,12),.16,340)
di('c8_nhun_xuong',.9);ket(w(8,9)-.1,.2,240);put(vut(.35),w(8,9)-.1,.12);di('c9_lo_xo',1.8)
def boing(x,g=.12): t=tt(.6);put(np.sin(2*pi*(220*t+18*np.sin(2*pi*11*t)*np.exp(-t*4)))*np.exp(-t*6),x,g)
boing(w(9,10)-.1,.18);boing(w(9,10)+.45,.12);put(ting(1046),w(10,9),.08);s,d=K('c10_em_vai');x=w(10,12)-.1
while x<s+d-.1: put(mo(180,30),x+.13,.35);put(thud(),x+.13,.35);x+=1/2.2
di('c11_theo_nhip',2.0);[put(ting([784,988,1175,988][i%4],.4),K('c11_theo_nhip')[0]+.1+i*.25,.045) for i in range(13)]
buoc('c12_gay_cung',4,.11,.4,w(12,13)-K('c12_gay_cung')[0]-.2);[put(mo(240,30),w(12,9)+i*.32,.3) for i in range(3)];put(xeo(.45,640),w(12,13),.14)
di('c13_em_that',2.2);lap(w(13,10),.05);put(ting(1319),w(14,6),.09);put(thud(),w(14,9),.35);ket(w(14,9)-.1,.16,200)
put(keu(),w(15,3)+.1,.09);s=w(15,8)-.15;[put(vut(.4),s+i*.39,.17) for i in range(5)];put(keu(860),s+.5,.13)
for k in('c16_ganh_bo','c17_ngu_trong_thung'): di(k,1.9,0,99,.07)
put(chim(),K('c16_ganh_bo')[0]+.8,.045);di('c18_ganh_du_thu',2.2,0,99,.05);[put(vut(.25),w(18,q)-.12,.14) for q in(6,10)]
s,d=K('c19_hang_rong');nen(s,s+d,80,350,.1,.3,.3);di('c19_hang_rong',2.1,0,99,.06);t=tt(.3);put((np.sin(2*pi*420*t)+np.sin(2*pi*530*t))*np.minimum(1,t/.03)*np.minimum(1,(.3-t)/.05),s+1.6,.04)
put(xeo(.3,320),w(20,4),.09);put(ting(1568),w(20,8),.1);put(vut(.3),w(21,8)-.25,.16);put(thud(),w(21,8),.25);put(pop(),w(21,10),.12)
put(vut(.35),w(22,8)-.2,.14);buoc('c22_ong_oi',3.2,.1,w(22,9)-K('c22_ong_oi')[0]);di('c23a_ong_ganh',1.5,0,99,.1);put(keu(),K('c23a_ong_ganh')[0]+.9,.06);put(pop(),K('c23b_binh_luan')[0]+.2,.15)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
