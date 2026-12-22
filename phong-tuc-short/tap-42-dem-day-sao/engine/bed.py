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
for k in('c1_uot_chieu','c2_ca_xom_biet','c3_lay_ba','c4_ngua_co','c6_yen_tam','c7_hoi_ai','c10_ngo_troi_mot_cai','c11_lien_quan_gi','c22_thu_ngua_co','c23b_binh_luan'): de(k,k,.013)
s=K('c1_uot_chieu')[0];put(vut(.2),w(1,3)-.1,.15);lien('c1_uot_chieu',.3,1,.16,300,600,off=max(.1,w(1,7)-s-.1))
put(pop(),K('c2_ca_xom_biet')[0]+.5,.2)
for i in range(6): put(nz(.09,300,1100)*np.hanning(int(SR*.09)),K('c2_ca_xom_biet')[0]+.9+i*.17,.1)
for i in range(4): put(nz(.12,150,700)*np.hanning(int(SR*.12)),K('c3_lay_ba')[0]+.1+i*.2,.2)
buoc('c4_ngua_co',3.2,.11,0,w(4,8)-K('c4_ngua_co')[0]-.2);lap(w(4,9),.05)
s,d=K('c5_rac_vung');x=.2
while x<d-.1: put(ting(rng.uniform(1700,3800),.35),s+x,.03);x+=.09
put(ting(1568),w(6,5),.07);put(pop(),K('c7_hoi_ai')[0]+.2,.13)
for i in range(5): put(pop(),K('c8_hoi_ngoi_sao')[0]+.1+i*.1,.16)
lap(K('c8_hoi_ngoi_sao')[0]+.6,.05);lap(K('c9_nhieu_sao_vang_sao')[0]+.2,.05);put(ting(880,1.0),w(9,9)-.05,.12);put(vut(.3),w(9,10)-.2,.18);s,d=K('c9_nhieu_sao_vang_sao');nen(w(9,10),s+d,700,8000,.13,.1,.2);put(sam(),w(9,10)+.1,.25)
for q in(3,5,7): put(pop(),w(10,q)-.1,.2)
put(pop(),K('c11_lien_quan_gi')[0]+.05,.16);put(pop(),K('c11_lien_quan_gi')[0]+.35,.16);put(vut(.6),K('c12_tai_may')[0]+.2,.16);put(pop(),K('c12_tai_may')[0]+.8,.15)
put(vut(1.4),w(13,5)-.2,.2);put(thud(),w(13,9),.25);put(vut(1.2),K('c14_it_may')[0]+.2,.2);lap(w(14,5),.06,7)
s=w(15,5)-.2;t=tt(1.2);put(np.sin(2*pi*(900*t-300*t*t))*np.sin(pi*t/1.2)*.7,s,.09);put(thud(),s+1.4,.3);put(ting(1046),s+1.4,.09)
s,d=K('c16_chan_day');x=.4
while x<d-1: y=nz(1.1,60,240);put(y*np.sin(pi*np.linspace(0,1,len(y)))**2,s+x,.16);x+=1.8
lien('c16_chan_day',.13,1,.14,700,1500,off=max(.1,w(16,15)-s-.2))
def gay():
    y=[]
    for f0,f1,L in((560,640,.18),(640,700,.16),(720,900,.55),(880,560,.4)):
        t=tt(L);f=np.linspace(f0,f1,len(t));ph=2*pi*np.cumsum(f)/SR;y.append((np.sin(ph)+.6*np.sin(2*ph)+.4*np.sin(3*ph))*np.minimum(1,t/.03)*np.minimum(1,(L-t)/.05));y.append(np.zeros(int(.03*SR)))
    return np.concatenate(y)
put(gay(),K('c17_nang_vang')[0]+.15,.13);buoc('c18_len_phoi_chieu',2.6,.09,0,w(18,6)-K('c18_len_phoi_chieu')[0])
x=w(18,7)+.3
for f in(988,1175,1319,1175,988): t=tt(.22);put(np.sin(2*pi*(f*t+4*np.sin(2*pi*6*t)/6))*np.sin(pi*t/.22),x,.05);x+=.25
for k in('c17_nang_vang','c18_len_phoi_chieu','c19_tuoi_cay_trong_mo'): put(chim(),K(k)[0]+1.1,.04)
put(pop(),K('c19_tuoi_cay_trong_mo')[0]+.2,.12);s=w(20,8)
for i in range(6): put(nz(.1,120,500)*np.hanning(int(SR*.1)),s+i*.27,.16)
s,d=K('c21_pho_nhieu_den');nen(s,s+d,80,350,.1,.3,.3);t=tt(.3);put((np.sin(2*pi*420*t)+np.sin(2*pi*530*t))*np.minimum(1,t/.03)*np.minimum(1,(.3-t)/.05),s+.7,.05);put(ting(1760),w(21,9),.07)
put(vut(.9),K('c22_thu_ngua_co')[0]+1.0,.1);lap(K('c22_thu_ngua_co')[0]+1.6,.05);lap(K('c23a_cho_ban')[0]+.3,.05,7);put(pop(),K('c23b_binh_luan')[0]+.2,.15)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
