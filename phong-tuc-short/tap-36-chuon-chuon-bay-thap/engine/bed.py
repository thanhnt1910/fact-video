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
def vo(k,g=.05,f=95,a=0,b=99):  # cánh vo ve
    s,d=P[k];d=min(d,b)-a;t=tt(d);y=np.sign(np.sin(2*pi*(f*t+1.5*np.sin(2*pi*1.3*t))))*.4*(.6+.4*np.sin(2*pi*2.1*t));y=bp(y,80,900);put(y*env(len(y),.1,.15),s+a,g)
def gio_(k,g=.12,a=0): s,d=P[k];y=nz(d-a,200,900);t=tt(d-a);put(y[:len(t)]*(.6+.4*np.sin(2*pi*.5*t))*env(len(t),.3,.3),s+a,g)
def mua_(k,g,a=0): s,d=P[k];nen(s+a,s+d,700,8000,g,.2,.3)
for k in('c1a_vac_can_cau','c2_nang_dep_the','c3_hai_ao_mua','c5_chi_ra_bo_ao','c16a_tha_cau','c19a_cung_co_luc_sai','c22a_dien_thoai','c23b_binh_luan'): put(chim(),K(k)[0]+.4,.045);put(chim(2700),K(k)[0]+1.2,.03)
buoc('c1a_vac_can_cau',3.6,.14,0,K('c1a_vac_can_cau')[1]*.8);put(xeo(.3,260),K('c1b_quay_ngoat')[0]+.02,.1);buoc('c1b_quay_ngoat',6,.17,.3)
buoc('c2_nang_dep_the',5,.14,0,K('c2_nang_dep_the')[1]*.4);put(vut(.3),K('c3_hai_ao_mua')[0]+.1,.2);put(ting(),K('c3_hai_ao_mua')[0]+.4,.05)
s,d=K('c4a_cuoi_ngat_ngheo')
for i in range(int(d/.24)): t=tt(.13);put(np.sin(2*pi*(520-60*(i%3))*t)*np.exp(-t*16),s+i*.24,.12)
for k in('c1a_vac_can_cau','c5_chi_ra_bo_ao','c6_ngang_dau_goi','c9_sao_biet','c12a_bam_vao_canh','c15_bua_an','c19b_tim_moi'): vo(k,.06)
for q in(7,11,15): put(vut(.3),w(7,q)-.15,.16);put(pop(),w(7,q)+.05,.14)
put(ting(1300),K('c8b_tho_bay')[0]+.1,.07);put(ting(1700),K('c8b_tho_bay')[0]+.3,.06)
put(pop(),K('c10_canh_mong')[0]+.15,.16);put(ting(2000),w(10,10),.05)
s,d=K('c11_hoi_nuoc')
for i in range(26):
    if .1+i*.07<d: put(giot(1,400,1300),s+.1+i*.07,.12)
for i in range(7): put(pop(),K('c12a_bam_vao_canh')[0]+.5+i*.16,.17)
s,d=K('c12b_nang_qua');t=tt(d);put(np.sin(2*pi*(620*t-150*t*t/d))*np.minimum(1,t/.1)*np.minimum(1,(d-t)/.2),s,.05);vo('c12b_nang_qua',.08,60)
buoc('c13_ao_uot',4.4,.16);lien('c13_ao_uot',.24,2,.13,250,700)
vo('c14_muoi_sa_xuong',.05,230);
for i in range(4): t=tt(.12);put(nz(.12,300,2200)*np.exp(-t*30),K('c15_bua_an')[0]+.6+i*.55,.25)
s,d=K('c16a_tha_cau');put(giot(3,300,700),s+.3,.2);gio_('c16b_may_den_keo_toi',.18);put(sam(),K('c16b_may_den_keo_toi')[0]+.5,.25)
mua_('c17_mua_nhu_trut',.2);put(tum(1.0),K('c17_mua_nhu_trut')[0],.35);mua_('c18_kho_rao',.12);lien('c18_kho_rao',.3,2,.08)
for i in range(4): t=tt(.12);put(nz(.12,300,2200)*np.exp(-t*30),K('c19b_tim_moi')[0]+.5+i*.6,.2)
for q in(3,10,12): put(pop(),w(20,q)-.1,.2)
mua_('c21_vao_nha_ngay',.15);put(sam(),K('c21_vao_nha_ngay')[0]+.05,.55);put(sam(),K('c21_vao_nha_ngay')[0]+1.6,.4);buoc('c21_vao_nha_ngay',6,.15,w(21,8)-K('c21_vao_nha_ngay')[0])
put(ting(1800),K('c22a_dien_thoai')[0]+.2,.06);vo('c22b_dau_mui_bin',.05,95,0,.5);put(pop(),K('c22b_dau_mui_bin')[0]+.5,.15)
for q in(.3,.65,1.0,1.35): put(pop(),K('c23a_con_gi')[0]+q,.18)
put(ga(),K('c23a_con_gi')[0]+.75,.08);put(pop(),K('c23b_binh_luan')[0]+.2,.15)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
