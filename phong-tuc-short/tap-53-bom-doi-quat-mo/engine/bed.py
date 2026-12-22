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
def bo_(x,g=.13,f=150,L=.9): # trâu bò rống
    t=tt(L);h=f*(1+.35*np.sin(pi*np.minimum(1,t/(L*.7))));ph=2*pi*np.cumsum(h)/SR;put((np.sin(ph)+.7*np.sin(2*ph)+.5*np.sin(3*ph)+.3*np.sin(5*ph))*np.sin(pi*t/L)**.6*.45,x,g)
bo_(w(1,5),.13);bo_(w(1,11)-.1,.12,190);bo_(w(1,14),.1,130);[put(pop(),w(1,5)-.1+i*.09,.07) for i in range(12)]
put(xeo(.25,520),w(2,5)-.15,.12);[put(thud(),w(2,7)+i*.35,.14) for i in range(4)]
def lac(k,a,b=99): 
    s,d=P[k];x=s+a
    while x<min(s+d,s+b)-.1: put(vut(.16),x,.1);x+=.286
lac('c3_lac_dau',.1);bo_(w(3,5),.08,170,.6);lien('c4_ao_ca',.3,4,.15,400,900);lac('c4_ao_ca',max(0,w(4,9)-K('c4_ao_ca')[0]-.1))
put(thud(),K('c5_go_chim')[0]+.7,.4);put(mo(220,30),K('c5_go_chim')[0]+.7,.25);put(chim(2600),w(5,6),.09);put(chim(3000),w(5,8),.07);lac('c5_go_chim',max(0,w(5,10)-K('c5_go_chim')[0]-.1))
put(pop(),w(6,5)-.05,.16);put(ting(1175),w(6,9)-.1,.13);put(ting(1568),w(6,9)+.05,.12);lap(w(6,9)+.2,.05,7)
put(xeo(.4,380),w(7,7),.12);put(mo(260),w(8,8)-.1,.2);put(thud(),w(8,10),.35);put(vut(.4),w(8,10),.14)
for i in range(4): t=tt(.16);put(np.sin(2*pi*(500+120*(i%2))*t)*np.exp(-t*16),K('c9_sai_sai')[0]+.3+i*.4,.08)
put(thud(),K('c10_de_lam')[0]+.5,.35);[put(nz(.05,2500,9000)*np.exp(-tt(.05)*60),w(10,6)-.3+i*.2,.17) for i in range(4)];put(pop(),w(10,9)-.05,.16)
s=K('c11_loi_hua_to')[0];e=w(11,13)-.2;t=tt(max(.6,e-s));put(np.sin(2*pi*(180*t+60*t*t/len(t)*SR))*env(len(t),.3,.05)*.5+nz(max(.6,e-s),200,800)[:len(t)]*env(len(t),.3,.05)*.3,s,.08);put(tum(.35),e,.6);put(pop(),e,.35)
put(ting(1319),w(12,5),.1);put(vut(.3),w(12,12)-.2,.12);put(ting(1568),w(12,13),.12)
for k,x in(('a',w(13,3)-.1),('b',w(19,4))): t=tt(.5);put(np.sin(2*pi*(95*t+22*np.sin(2*pi*6*t)/6))*env(len(t),.08,.2),x,.24)
nen(w(13,7)-.2,sum(K('c13_ai_cung_vui')),350,1300,.09,.15,.2);put(pop(),w(14,5)-.1,.16);put(pop(),w(14,10)-.1,.16)
lap(w(15,8),.05,6);buoc('c16_lay_quat',6.4,.13,w(16,6)-K('c16_lay_quat')[0]-.1);put(vut(.35),w(16,6)-.1,.17)
put(pop(),w(17,7)-.1,.14);[put(ting(2100,.4),w(17,8)+i*.18,.07) for i in range(2)];put(xeo(.35,300),w(18,3),.09);put(pop(),w(18,7)-.1,.16);lap(w(18,8),.04);put(ting(1175),w(19,8),.12);put(ting(1568),w(19,8)+.13,.11)
for i in range(3): t=tt(.34);put((np.sin(2*pi*980*t)+np.sin(2*pi*1240*t))*np.sign(np.sin(2*pi*18*t))*env(len(t),.01,.03),K('c20_loi_hua_nay')[0]+.2+i*.5,.05)
put(vut(.3),w(20,9)-.2,.13);put(xeo(.5,260),w(20,15)-.1,.15);buoc('c21_hoi_nguoi_lon',6,.12,.2,w(21,8)-K('c21_hoi_nguoi_lon')[0]);put(ting(1568),w(21,10),.11);bo_(K('c22a_trau_hay_xoi')[0]+.1,.12,160,.7);put(pop(),K('c22a_trau_hay_xoi')[0]+.35,.15);put(pop(),K('c22b_binh_luan')[0]+.2,.15);bo_(K('c22b_binh_luan')[0]+.9,.06,170,.7)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
