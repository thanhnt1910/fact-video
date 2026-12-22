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
def bo_():
    t=tt(1.1);f=150+35*np.sin(pi*t/1.1);ph=2*pi*np.cumsum(f)/SR;y=np.sin(ph)+.7*np.sin(2*ph)+.5*np.sin(3*ph)+.3*np.sin(5*ph);return y*np.minimum(1,t/.12)*np.minimum(1,(1.1-t)/.3)*.4
def mua_(k,g=.1,b=99): s,d=P[k];e=min(s+d,s+b);nen(s,e,700,6000,g,.15,.2);lach(s,e,g*1.3,30)
def ngay_(x,L=1.6,g=.1): y=nz(L,60,240)*np.sin(pi*np.linspace(0,1,int(SR*L)))**2*(1+.8*np.sin(tt(L)*160));put(y,x,g)
mua_('c1_mua_ba_ngay',.11);put(sam()*.6,K('c1_mua_ba_ngay')[0]+.1,.35);put(tum(.4),w(1,10)-.1,.15)
mua_('c2_kho_cong',.07,w(2,10)-K('c2_kho_cong')[0]-.2);sot(w(2,7)-.1,6,.16);lap(w(2,10)-.1,.06,8);sot(w(2,11),4,.12)
sot(w(3,4)-.1,8,.15);put(pop(),w(3,9)-.1,.14);mua_('c4_khong_o',.05);[put(pop(),w(4,i)-.1,.13) for i in(5,7)];[put(xeo(.18,260),w(4,i)-.05,.07) for i in(6,9)]
put(ting(1568),w(5,3)-.05,.09);lap(w(5,4),.045,6)
put(thud(),w(6,3)-.05,.7);put(mo(180,12),w(6,3)-.05,.25);t=tt(.7);put(np.sin(2*pi*(140*t+8*np.sin(2*pi*12*t)/12))*np.exp(-t*5),w(6,3),.18);put(mo(320,40),w(6,8)-.05,.18)
s=K('c7_xep_giam')[0];[sot(q,4,.12) for q in np.arange(s+.1,w(7,9)-.3,.4)];s2=w(7,9);[put(step(),q,.22) for q in np.arange(s2,s2+K('c7_xep_giam')[1]-(s2-s)-.1,.39)]
t=tt(1.6);put(np.sin(2*pi*np.cumsum(260+300*t/1.6)/SR)*env(len(t),.2,.3),w(8,2),.045);put(ting(1568),w(8,10)-.05,.09);put(pop(),w(8,9)-.1,.13)
s,d=K('c9_truot');mua_('c9_truot',.04)
for i in range(int(d/.48)):
    t=tt(.5);put(np.sin(2*pi*np.cumsum(900-900*t)/SR)*np.sin(pi*t/.5)**2,s+.2+i*.48,.04);put(giot(2,500,1000),s+.55+i*.48,.13)
mua_('c10_bung_kho',.03);put(vut(.5),w(10,8)-.2,.15);lap(w(10,12)-.1,.055,8);mua_('c11_mai_ra',.07);lien('c11_mai_ra',.3,2,.1);put(ting(1568),w(11,9),.08)
put(pop(),w(12,5)-.05,.1);put(bo_(),w(12,9)-.1,.15);sot(w(12,11),4,.12);put(vut(.3),w(12,13)-.2,.14);s,d=K('c12_yen_tam');a=w(12,13)-.1;nen(a,s+d,200,1300,.09,.1,.2);lach(a,s+d,.18,16)
buoc('c13_tron_tim',9,.12);cuoi(w(13,4),.05,720);cuoi(w(13,8),.045,640)
sot(w(14,2)-.1,5,.17);sot(w(14,5)-.1,8,.16,.12);[put(mo(1100,70),w(14,12)-.1+i*.16,.12) for i in range(2)]
buoc('c15_tim_mai',3,.11);put(mo(240,16),w(15,5),.13);put(xeo(.3,330),w(15,10),.08)
t=tt(1.8);put((np.sin(2*pi*262*t)+.7*np.sin(2*pi*330*t))*np.sin(pi*t/1.8)**2,w(16,3),.03);ngay_(w(16,8),1.4,.12);ngay_(w(16,11),1.3,.11)
sot(w(17,6)-.05,5,.17);sot(w(17,8),6,.18);put(bo_(),w(17,3)-.05,.13);put(pop(),w(17,12)-.1,.17);put(xeo(.3,560),w(17,13),.06)
put(xeo(.3,230),w(18,7)-.05,.1);s,d=K('c18_dung_treo');a=w(18,10)-.2;nen(a,s+d,200,1300,.12,.1,.2);lach(a,s+d,.24,18);put(xeo(.3,210),w(18,12)-.05,.1)
put(ting(1568),w(19,8)-.1,.09);buoc('c19_hut_hoi',10,.14,w(19,9)-K('c19_hut_hoi')[0]-.2)
put(xeo(.3,480),K('c20a_tron_o_dau')[0]+.2,.07);sot(K('c20a_tron_o_dau')[0]+.5,5,.12);put(pop(),K('c20b_binh_luan')[0]+.2,.15);sot(K('c20b_binh_luan')[0]+.3,6,.12)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
