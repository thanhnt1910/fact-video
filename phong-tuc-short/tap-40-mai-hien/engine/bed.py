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
def cop(x,g=.42): t=tt(.25);put(np.sin(2*pi*330*t)*np.exp(-t*30)+.6*np.sin(2*pi*760*t)*np.exp(-t*45)+.5*nz(.25,300,2500)[:len(t)]*np.exp(-t*70),x,g);[put(ting(2100+q*260,.5),x+.2+q*.14,.035) for q in range(4)]
def mua_(k,g,a=0): s,d=P[k];nen(s+a,s+d,700,8000,g,.2,.3)
for k in('c2_om_tran','c3_bin_thac_mac','c13_cho_song','c14_lia_doc_hien','c17_con_coc_dau','c18_loi_chao','c23a_hoi_be'): put(chim(),K(k)[0]+.4,.045);put(chim(2700),K(k)[0]+1.3,.03)
s=K('c1_cop')[0];buoc('c1_cop',3.6,.14,0,w(1,7)-s-.1);cop(w(1,7)-.05)
put(pop(),K('c3_bin_thac_mac')[0]+.2,.12);s=K('c4_ngoi_xuong_da')[0];nen(s+.3,s+1.3,900,3500,.06,.1,.1);put(giot(4,500,900),s+1.0,.13)
de('c5_san_bong_chan','c7_mat_ruoi',.016);s,d=K('c5_san_bong_chan');x=.2
while x<d-.2: put(ga(),s+x,.07);x+=.57
for i in range(3): put(vut(.5),w(6,11)-.5+i*.05,.12)
put(thud(),w(6,11)-.08,.45);put(np.sin(2*pi*(700*tt(.5)-400*tt(.5)**2))*np.exp(-tt(.5)*4),w(6,12),.09)
s,d=K('c7_mat_ruoi');x=.2
while x<d-.5: put(vut(.45),s+x,.07);x+=1.25
s,d=K('c8_nang_len_giuong');put(xeo(.7,170),s+.3,.09);[put(pop(),w(8,13)+.1+i*.1,.18) for i in range(3)]
s=K('c9_mua_rao')[0];put(sam(),s+.2,.3);mua_('c9_mua_rao',.17,w(9,5)-s-.1);mua_('c10_mai_do_het',.17);lien('c10_mai_do_het',.22,2,.1);mua_('c11_trong_nha_kho',.12);mua_('c12_gat_gu',.09)
for q in(4,8,14): put(ting(1568),w(11,q),.06)
for i in range(3): put(thud(),K('c13_cho_song')[0]+.3+i*.52,.25)
s=K('c14_lia_doc_hien')[0];put(vut(.5),w(14,6)-.3,.1);put(vut(.5),w(14,11)-.3,.1)
for i in range(5): put(nz(.08,1500,6000)*np.exp(-tt(.08)*40),s+.4+i*.33,.12);put(xeo(.1,900),w(14,6)+.3+i*.3,.03)
put(giot(5,500,900),w(14,12),.13)
mua_('c15_keo_do_vao',.15);buoc('c15_keo_do_vao',8,.16,0,1.5);mua_('c16_cho_meo',.06)
s,d=K('c16_cho_meo');x=.4
while x<d-1: y=nz(1.0,60,260);put(y*np.sin(pi*np.linspace(0,1,len(y)))**2,s+x,.12);x+=1.7
put(ting(1300),w(18,9),.05);buoc('c19_lan_nay_nho_cui',2.6,.11,.8);cop(w(20,6)-.05,.45)
put(vut(.4),w(21,16)-.2,.22);put(thud(),w(21,16)+.1,.3)
s,d=K('c22_ngoi_nha_tu_lo')
for i in range(int(d/.4)): put(pop(),s+i*.4,.07)
nen(w(22,13)-.1,s+d,700,8000,.13,.1,.2);put(pop(),K('c23b_binh_luan')[0]+.2,.15)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
