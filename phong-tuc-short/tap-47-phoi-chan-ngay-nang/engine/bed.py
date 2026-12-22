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
def sot(k,a=0,b=99,st=.2,g=.12,lo=400,hi=3000):
    s,d=P[k];x=a
    while x<min(d,b)-.1: put(nz(.2,lo,hi)*np.hanning(int(SR*.2)),s+x,g*rng.uniform(.6,1.1));x+=st
de('c1_nhay_ra','c2_ba_ngui',.009);sot('c1_nhay_ra',0,1.2);put(vut(.35),w(1,6)-.15,.2);put(thud(),w(1,6)+.25,.2);put(xeo(.3,520),w(1,11),.1)
for q in(0,.25): put(nz(.18,1200,5000)*np.hanning(int(SR*.18)),K('c2_ba_ngui')[0]+.2+q,.13)
nen(w(2,8),K('c2_ba_ngui')[0]+K('c2_ba_ngui')[1],700,8000,.05,.3,.2);put(chim(),K('c3_nhin_troi')[0]+.5,.05);put(ting(1319),w(4,1)+.1,.1);lap(w(4,2),.04);put(vut(.4),w(4,9),.14)
s,d=K('c5_noi_duoi');x=.05
while x<d: put(pop() if int(x*10)%2 else step(),s+x,.13);x+=.175
for i in range(6): put(vut(.2),K('c6_ca_xom')[0]+.1+i*.18,.1)
put(ting(1568),w(6,13),.08);put(pop(),w(7,5),.13)
de('c8_uong_mo_hoi','c8_uong_mo_hoi',.01);lien('c8_uong_mo_hoi',.33,1,.14,350,600)
for i in range(3): put(nz(.16,120,600)*np.hanning(int(SR*.16)),w(8,11)+i*.26,.3)
t=tt(.45);put(np.sign(np.sin(2*pi*(95*t-30*t*t)))*.3*np.sin(pi*t/.45),w(9,9)-.1,.16);[put(pop(),w(9,13)-.2+i*.08,.12) for i in range(7)]
put(ting(880,1.2),w(10,1)+.1,.08);y=nz(1.6,2500,9000);put(y*np.sin(pi*np.linspace(0,1,len(y)))**2,w(10,8)-.1,.12)
s,d=K('c11_gio_loi');nen(s,s+d,350,1500,.12,.3,.3);put(vut(.4),s+1.2,.16)
for i in range(9): put(tum(.2),w(12,9)-.2+.12+i*.349*2,.0)
s,d=K('c12_dap');x0=w(12,9)-.2;q=pi/2/9
while x0+q<s+d: put(thud(),x0+q,.4);put(nz(.12,300,2500)*np.exp(-tt(.12)*30),x0+q,.25);q+=2*pi/9
for i in range(3): y=nz(.3,700,7000);put(y*np.exp(-tt(.3)*12),w(13,8)-.1+i*.42,.32)
put(pop(),w(14,10),.14);put(ting(1568),w(14,11),.09);buoc('c15_om_vao',3,.12,max(0,w(15,8)-K('c15_om_vao')[0]-.2));put(vut(.3),w(15,8)-.2,.14)
de('c16_suong_dem','c16_suong_dem',.014);lien('c16_suong_dem',.28,1,.13,700,1400);put(xeo(.45,300),w(16,14),.12)
for i in range(4): put(ting(2200+i*130,.12),K('c17_cuu_chan')[0]+.2+i*.3,.06)
put(sam(),w(17,6)-.1,.4);buoc('c17_cuu_chan',9,.13,w(17,11)-K('c17_cuu_chan')[0]-.2,99);put(vut(.35),w(17,16),.18)
for k in('c18_om_ho','c23a_chay_mua'): s,d=P[k];nen(s,s+d,700,8000,.08,.3,.2);buoc(k,5,.12)
de('c19_mui_nang','c21_ngay',.009);lap(w(19,11),.05,7);s,d=K('c20_cuon_nem');nen(s,s+d,200,900,.1,.2,.2);sot('c20_cuon_nem',0,99,.3,.1);put(thud(),s+.6,.15);put(thud(),s+1.8,.15)
put(pop(),K('c21_ngay')[0]+.05,.13);put(pop(),w(21,3),.13);x=w(21,6)
for i in range(2): y=nz(1.0,70,300)*np.sin(pi*np.linspace(0,1,int(SR*1.0)))**2*(1+.6*np.sin(tt(1.0)*170));put(y,x+i*1.15,.2)
s,d=K('c22_ban_cong');nen(s,s+d,350,1500,.07,.3,.3);[put(nz(.03,1500,6000)*np.exp(-tt(.03)*150),w(22,12)+i*.16,.25) for i in range(3)];put(pop(),K('c23b_binh_luan')[0]+.2,.15)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
