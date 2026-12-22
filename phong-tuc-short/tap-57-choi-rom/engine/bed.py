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
    for i in range(5): t=tt(.13);h=f*(1-.25*t/.13);ph=2*pi*np.cumsum(h)/SR;put((np.sin(ph)+.5*np.sin(2*ph))*np.hanning(len(t)),x+i*.16,g)
def sot(x,n=6,g=.12,st=.07):
    for i in range(n): y=nz(.11,1800,7500);put(y*np.hanning(len(y)),x+i*st,g*rng.uniform(.6,1.1))
def quet(k,st=.6,g=.16,lo=900,hi=5000,off=0,b=99):
    s,d=P[k];x=s+off
    while x<min(s+d,s+b)-.35: y=nz(.38,lo,hi);put(y*np.sin(pi*np.linspace(0,1,len(y)))**2,x,g);x+=st
sot(K('c1_chon_rom')[0]+.15,4,.1);sot(w(1,6),4,.1);lap(w(1,14)-.15,.06,8)
s,d=K('c2_ca_san_rom');[sot(s+q,3,.07) for q in np.arange(.2,d-.3,.7)];put(xeo(.3,520),w(2,13),.08)
put(vut(.3),w(3,4)-.1,.13);put(pop(),w(3,10)-.2,.13);lap(w(3,12),.055,7)
[put(pop(),K('c4_y_het')[0]+.1+i*.2,.12) for i in range(2)];put(ting(1568),w(4,11),.08)
put(xeo(.7,210),w(5,4),.08);put(nz(.09,1200,8000)*np.exp(-tt(.09)*50),w(5,11)-.1,.5);put(mo(900,40),w(5,11)-.1,.2)
put(xeo(.7,190),w(6,6)-.1,.07);t=tt(.9);put(np.sin(2*pi*(170*t+9*np.sin(2*pi*13*t)/13))*np.exp(-t*4),w(6,9)-.1,.3);put(ting(1568),w(6,11),.08)
quet('c7_choi_gion',.45,.17);s,d=K('c7_choi_gion');[put(nz(.02,2500,7000)*np.exp(-tt(.02)*200),q,.08) for q in np.arange(s+.3,s+d-.2,.12)];put(xeo(.35,280),w(7,14),.07)
[sot(q,5,.15,.05) for q in np.arange(K('c8_ben_chat')[0]+.1,w(8,6)-.3,.76)];[put(pop(),w(8,6)-.1+i*.16,.12) for i in range(3)];[put(xeo(.25,170+30*(i%2)),w(8,10)+i*.34,.07) for i in range(4)];sot(w(8,11),6,.08,.2)
[sot(K('c9_ra_choi')[0]+.1+i*.28,3,.11) for i in range(int((w(9,11)-K('c9_ra_choi')[0])/.28))];put(vut(.4),w(9,12)-.15,.17);lap(w(9,14)-.1,.06,8)
quet('c10_em_ru',1.25,.045,400,1800);y=nz(1.6,60,240)*np.sin(pi*np.linspace(0,1,int(SR*1.6)))**2*(1+.8*np.sin(tt(1.6)*160));put(y,w(10,7),.09)
quet('c11_lua_bui',.8,.13,500,3000);[put(pop(),w(11,7)-.1+i*.13,.08) for i in range(6)];put(vut(.5),w(11,12)-.1,.13)
s=K('c12_chay_dau')[0];[put(step(),s+i*.09,.12) for i in range(int((w(12,7)-s)/.09))];put(vut(.4),w(12,7)-.2,.16);put(thud(),w(12,8),.35);t=tt(.9);put(np.sin(2*pi*(430*t+12*np.sin(2*pi*9*t)/9))*env(len(t),.1,.3),w(12,9),.045)
put(ting(1568),w(13,11),.08);lap(w(13,12)-.1,.055,7)
[put(mo(1500,60),K('c14_xu')[0]+.1+i*.25,.09) for i in range(3)];put(tum(.4),w(14,5)-.2,.13);put(xeo(.4,360),w(14,5)-.1,.1);put(xeo(.3,240),w(14,13),.06)
put(xeo(.2,600),w(15,4),.05);cuoi(w(15,6)-.2,.07,560);[put(pop(),w(15,11)+i*.16,.12) for i in range(4)]
put(mo(300,40),w(16,7)-.1,.2);put(pop(),w(16,10),.12);lap(w(16,13),.045,6)
put(pop(),w(17,3)-.2,.13);put(tum(.35),w(17,10)-.1,.1);cuoi(w(17,12),.05,480)
put(ting(1568),w(18,8)-.1,.09);lien('c18_treo_kho',.18,3,.13,600,1200,off=max(0,w(18,9)-K('c18_treo_kho')[0]-.1),b=w(18,12)-K('c18_treo_kho')[0]-.2);s,d=K('c18_treo_kho');a=w(18,12)-.15;nen(a,s+d,200,1300,.13,.1,.2);lach(a,s+d,.25,18)
s,d=K('c19_may_hut_bui');a=w(19,10)-.2;t=tt(s+d-a);put((np.sign(np.sin(2*pi*118*t))*.3+np.sin(2*pi*236*t)*.4)*env(len(t),.15,.2),a,.05);nen(a,s+d,400,3000,.06,.15,.2);put(keu(850),w(19,12)-.15,.17);put(vut(.3),w(19,12)-.2,.15)
[put(pop(),K('c20a_con_khong')[0]+.15+i*.25,.13) for i in range(2)];put(pop(),K('c20b_binh_luan')[0]+.2,.15);sot(K('c20b_binh_luan')[0]+.5,5,.1)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
