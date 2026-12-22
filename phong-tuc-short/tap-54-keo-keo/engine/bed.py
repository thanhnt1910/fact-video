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
def leng(f=1250): t=tt(.6);return (np.sin(2*pi*f*t)+.7*np.sin(2*pi*f*2.41*t)*np.exp(-t*9)+.4*np.sin(2*pi*f*3.9*t)*np.exp(-t*18))*np.exp(-t*7)
def cuoi(x,g=.05,f=520):
    for i in range(5): t=tt(.13);h=f*(1-.25*t/.13);ph=2*pi*np.cumsum(h)/SR;put((np.sin(ph)+.5*np.sin(2*ph))*np.hanning(len(t)),x+i*.16,g)
s=K('c1_leng_keng')[0];[put(leng(1250 if i%2 else 1050),s+.06+i*.2,.11) for i in range(int((w(1,7)-s)/.2))];buoc('c1_leng_keng',9,.11,w(1,7)-s-.1);[put(leng(1150),w(1,9)+i*.3,.03) for i in range(4)]
put(xeo(.25,520),K('c2_lam_gi')[0]+.1,.09);put(pop(),w(2,6)-.05,.14)
put(pop(),w(3,5),.13);lap(w(3,5),.045);s=w(3,8);[put(nz(.12,180,260)*np.hanning(int(SR*.12)),s+i*.13,.09) for i in range(9)]
[put(pop(),w(4,i),.14) for i in(1,3,5)];put(leng(700),w(4,3),.09);put(ting(1568),w(4,13),.09)
s=w(5,4);[put(nz(.02,1800,5000)*np.exp(-tt(.02)*200),s+i*.05,.09) for i in range(14)];put(xeo(.5,330),w(5,9)-.25,.1);lap(w(5,11),.06,8)
lap(w(6,6),.055,7);put(vut(.35),w(6,9)-.2,.11)
s,d=K('c7_keo_dai');t=tt(1.5);put(np.sin(2*pi*np.cumsum(260+260*t/1.5)/SR)*env(len(t),.1,.3),w(7,8)-.1,.055);put(vut(.5),w(7,5)-.1,.12)
s=w(8,6);[put(xeo(.35,300+80*(i%2)),s+i*1.95,.06) for i in range(2)];put(mo(200,14),K('c8_nin_tho')[0]+.2,.14);put(mo(200,14),K('c8_nin_tho')[0]+.75,.14)
put(mo(900,40),w(9,2)-.05,.4);put(nz(.05,2500,8000)*np.exp(-tt(.05)*90),w(9,2)-.05,.25);[put(pop(),w(9,8)+i*.25,.13) for i in range(3)]
t=tt(.3);put(np.sin(2*pi*(190*t-140*t*t))*np.hanning(len(t)),w(10,2),.22);put(xeo(.6,240),w(10,5)-.1,.06)
s,d=K('c11_deo_queo');e=w(11,9)-.2;nen(s,e,200,1200,.07,.1,.2);[put(giot(2,220,480),q,.1) for q in np.arange(s+.1,e-.2,.24)];put(pop(),w(11,2),.13);put(pop(),w(11,5),.13);[put(xeo(.3,260+60*(i%2)),w(11,9)+i*.4,.07) for i in range(4)]
s,d=K('c12_trang_xop');[put(vut(.4),s+.1+i*.75,.09) for i in range(int(d/.75))];[put(pop(),w(12,9)+i*.17,.09) for i in range(8)];lap(w(12,14),.055,7)
put(rit(1.3,500),K('c13_u_vai')[0]+.05,.12);[put(nz(.02,2500,7000)*np.exp(-tt(.02)*220),K('c13_u_vai')[0]+.2+i*.08,.09) for i in range(12)];put(vut(.3),w(13,8)-.2,.14);put(ting(1568),w(13,13),.08)
put(rit(1.2,300),K('c14_dep_moi')[0]+.1,.06);s=w(14,8);[put(step(),s+i*.24,.11) for i in range(12)]
put(vut(.25),w(15,6)-.1,.13);put(thud(),w(15,11)-.15,.45);put(mo(180,12),w(15,11)-.1,.22)
s,d=K('c16_rua_bat');lien('c16_rua_bat',.35,3,.12);[put(leng(1700+200*(i%3)),s+.3+i*.55,.03) for i in range(int(d/.55))]
cuoi(K('c17_lien_nhin_dep')[0]+.15,.07,620);put(thud(),K('c17_lien_nhin_dep')[0]+.05,.3);put(vut(.25),w(17,6)-.15,.12);put(pop(),w(17,10)-.05,.12)
put(vut(.2),w(18,3)-.15,.15);[put(step(),w(18,3)+i*.35,.13) for i in range(5)]
put(xeo(.5,250),w(19,3)-.1,.07);s=w(19,10);[put(nz(.1,2500,6500)*np.hanning(int(SR*.1)),s+i*.2,.12) for i in range(8)];lap(w(19,11),.05)
[put(nz(.05,900,3500)*np.exp(-tt(.05)*60),K('c20_gom_lai')[0]+.2+i*.13,.11) for i in range(6)];put(ting(1568),w(20,8),.09);put(xeo(.4,480),w(20,9),.05)
[put(pop(),K('c21a_doi_gi')[0]+.2+i*.25,.12) for i in range(3)];put(pop(),K('c21b_binh_luan')[0]+.2,.15);put(leng(1200),K('c21b_binh_luan')[0]+.5,.05)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
