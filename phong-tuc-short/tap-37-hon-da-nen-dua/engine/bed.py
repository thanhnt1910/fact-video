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
def bich(x,g=.6): put(thud(),x,g);put(nz(.08,150,1200)*np.exp(-tt(.08)*50),x,g*.6)
def buzz(k,g=.05,f=140): s,d=P[k];t=tt(d);y=bp(np.sign(np.sin(2*pi*(f*t+2*np.sin(2*pi*1.7*t)))),90,900);put(y*env(len(y),.1,.2),s,g)
for k in('c3_ai_lay_hon_da','c5a_ba_bat_cuoi','c12a_sao_phai_de','c20_an_vua_phai','c23b_binh_luan'): put(chim(),K(k)[0]+.4,.045);put(chim(2700),K(k)[0]+1.2,.03)
s=K('c1a_nhac_hon_da')[0];put(xeo(.35,220),s+.25,.1);buoc('c1a_nhac_hon_da',4.5,.16,1.0)
s=K('c1b_ca_nha_bit_mui')[0]
for i in range(3): put(vut(.2),s+i*.3,.2)
buzz('c2_vang_trang',.05);lien('c2_vang_trang',.3,1,.12,200,450)
put(thud(),w(3,2)-.05,.3);put(pop(),K('c4_tuong_ai_de_quen')[0]+.2,.12)
s=K('c5b_canh_cua')[0];put(ting(1568),s+.35,.09);put(ting(2093),s+.5,.07)
s,d=K('c6_nha_nao_cung_muoi');y=nz(d,300,1100);t=tt(d);put(y*(.6+.4*np.sin(2*pi*.6*t))*env(len(y),.3,.3),s,.14)
buzz('c7_cai_day_vuon',.0);put(np.sin(2*pi*(700*tt(.9)-260*tt(.9)**2))*np.exp(-tt(.9)*2),w(7,9),.08)
for i in range(3):
    for q in range(3): put(nz(.05,1500,6000)*np.exp(-tt(.05)*70),w(8,12)-.05+i*.28+q*.06,.35)
de('c9_phoi_heo','c9_phoi_heo',.013);put(ting(1300),K('c9_phoi_heo')[0]+.4,.05)
s=K('c10_xep_do_nuoc')[0]
for i in range(4): put(nz(.1,600,4000)*np.hanning(int(SR*.1)),s+.3+i*.22,.2)
s2=w(10,6)+.1;e=sum(K('c10_xep_do_nuoc'));nen(s2,e,300,3000,.13,.1,.2);lien('c10_xep_do_nuoc',.2,3,.12,300,800,off=s2-s)
put(nz(.12,300,2500)*np.exp(-tt(.12)*30),w(11,6),.25);bich(w(11,8)+.13,.75);put(vut(.3),w(11,8)-.15,.2)
s,d=K('c12b_dua_chay')
for i in range(int(d/.12)): put(pop(),s+.3+i*.12,.09)
lien('c13_noi_len',.3,2,.14,350,900)
for i in range(5): put(pop(),K('c13_noi_len')[0]+1.3+i*.3,.16)
T14=w(14,12)-.2;lien('c14_moc_bam',.5,2,.08)
for i in range(6): put(nz(.08,900,4000)*np.exp(-tt(.08)*40),T14+.35+i*.07,.28)
s,d=K('c15a_thu_xau_xiu');t=tt(1.2);put(np.sin(2*pi*(420*t-130*t*t))*np.exp(-t*1.6),s+.6,.09);lien('c15a_thu_xau_xiu',.5,1,.08)
s,d=K('c15b_thu_tot_khoe')
for i in range(int(d/.52)): put(nz(.05,1800,5000)*np.exp(-tt(.05)*60),s+.2+i*.52,.2)
lien('c16_giu_ca_vai',.8,2,.07,250,600)
s=K('c17_do_di')[0];nen(s+.7,sum(K('c17_do_di')),200,1500,.16,.1,.2);lien('c17_do_di',.16,2,.13,200,500,off=.7)
put(thud(),K('c18_dung_co_an')[0]+.45,.25);put(thud(),w(18,10)+.25,.25)
put(ting(1568),w(19,6),.09);put(pop(),K('c20_an_vua_phai')[0]+.2,.14)
lien('c21a_rua_hon_da',.2,3,.13)
s,d=K('c21a_rua_hon_da')
for i in range(int(d/.23)): put(nz(.12,1200,5000)*np.hanning(int(SR*.12)),s+i*.23,.13)
bich(K('c21b_dat_lai')[0]+.7,.45);put(ting(),K('c21b_dat_lai')[0]+.8,.07);de('c22_thieu_la_hong','c22_thieu_la_hong',.014)
bich(w(23,7),.3);t=tt(.5);put((np.sin(2*pi*1240*t)+.5*np.sin(2*pi*2900*t))*np.exp(-t*9),w(23,9)-.05,.14);put(giot(3,300,700),w(23,12)-.05,.24)
put(pop(),K('c23b_binh_luan')[0]+.2,.15)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
