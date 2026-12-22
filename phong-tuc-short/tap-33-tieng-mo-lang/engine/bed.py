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
s,d=K('c1a_go_choi');goi(s+pi/11,s+d,2*pi/11,.42,600,2)
chan('c1b_ca_xom_chay',3.4,.17);chan('c1b_ca_xom_chay',2.9,.12,.1);put(vut(.35),K('c2a_xo_nuoc_gay')[0]+.05,.2);put(tum(.35),K('c2a_xo_nuoc_gay')[0]+.4,.18)
put(pop(),K('c3a_ngo_ngac')[0]+.3,.15);put(mo(600),K('c3b_lay_tren_gac_bep')[0]+.9,.25)
s=K('c5a_cai_mo')[0];vang(s+.12,.45,520,3)
t=tt(1.1);rg=np.sin(2*pi*1900*t)*(.5+.5*np.sign(np.sin(2*pi*22*t)))*np.minimum(1,(1.1-t)/.3);put(rg+.6*np.sin(2*pi*2350*t)*(.5-.5*np.sign(np.sin(2*pi*22*t)))*np.minimum(1,(1.1-t)/.3),w(5,9)-.05,.07)
put(pop(),K('c6a_ong_con_be')[0]+.2,.14);chan('c6b_diem_canh',1.7,.08,.3,2.5);de('c6b_diem_canh','c7b_ca_lang_ngu',.012)
s,d=K('c7a_go_thong_tha');[vang(s+.95*(i+.68),.46,500,3) for i in range(6) if .95*(i+.68)<d-.1]
vang(w(7,9)-.03,.4,500,4);vang(w(7,10)-.03,.4,480,4)
n=[w(8,7)-.05,w(8,8)+.05,(w(8,8)+w(8,9))/2+.12]
for x in n:
    for q in range(4): vang(x+q*.075,.32,540+q*8,1)
for q in range(3): vang(w(8,9)+.02+q*.2,.45,520,2)
chan('c8b_ra_dinh',1.8,.09)
s,d=K('c9a_don_dap');goi(w(9,3)-.05,s+d,.143,.33,600,1);s,d=K('c9b_ba_viec');goi(s,s+d,.16,.13,590,1)
lua_('c9b_ba_viec',.06);put(tum(.8),w(9,12)-.05,.28);put(vut(.3),w(9,16)-.1,.15)
s,d=K('c10_bat_day');goi(w(10,8)-.05,s+d,.16,.34,590,1);put(thud(),w(10,8),.3)
s,d=K('c11a_nha_dau_xom');goi(s+.05,s+d,.1745,.38,610,1)
s,d=K('c11b_lan_khap_lang');D=d*.86
for i,f in enumerate((610,540,660,500)): goi(s+i*D/3.6,min(s+d,s+i*D/3.6+1.3),.175,.3,f,2)
chan('c11b_lan_khap_lang',3,.08)
lua_('c12_bep_bat_lua',.16);lua_('c13a_chuyen_xo',.06);chan('c13a_chuyen_xo',1.15,.1)
s,d=K('c13a_chuyen_xo');x=s+.2
while x<s+d-.2: put(giot(3),x,.12);x+=.55
s=K('c13b_dap_xong')[0];put(tum(1.1),s+.3,.5);y=nz(1.6,3000,9000);put(y*np.exp(-tt(1.6)*2.2),s+.6,.2)
vang(K('c14_ap_tai')[0]+.3,.25,600,2)
s=K('c15a_ruot_rong')[0];put(pop(),s+.2,.2);put(pop(),w(15,6),.2)
s,d=K('c15b_doi_qua_doi_lai');vang(s+.05,.5,560,1);tx=w(15,17)-s-.05;x=.3;q=0
while x<tx: put(mo(700+(q%5)*70,45),s+x,.13);x+=.12;q+=1
for i in range(5): put(vut(.35),s+tx+i*.08,.12);put(pop(),s+tx+i*.08,.12)
h=w(16,7)-.05;y=nz(.07,250,900)*np.exp(-tt(.07)*70);put(y,h,.55);put(thud(),h+.55,.22)
s,d=K('c16b_vang_cuoi_lang')
for i in range(12):
    x=i*pi/10
    if x<d-.2: vang(s+x,.4*max(.3,1-i*.07),560,4)
lua_('c17a_gac_bep',.05);
for i in range(8): t=tt(.05);put(np.sin(2*pi*(1500+i*90)*t)*np.exp(-t*60),K('c17b_mot_chay')[0]+.1+i*.11,.08)
s,d=K('c19a_go_dua_vai_lan');goi(s+pi/13,s+d,2*pi/13,.36,600,1)
s,d=K('c19b_chang_ai_ra');goi(s,w(19,9)-.1,pi/17,.33,600,1);lua_('c19b_chang_ai_ra',.1,0,w(19,9)-s);de('c19b_chang_ai_ra','c19b_chang_ai_ra',.012)
put(pop(),K('c20a_do_mat')[0]+.2,.14);chan('c20b_xin_loi_tung_nha',2.5,.1,0,.5)
lua_('c21b_ho_to',.08)
s,d=K('c21c_goi_114');t=tt(d);ph=2*pi*np.cumsum(700+260*np.sin(2*pi*1.3*t))/SR;put((np.sin(ph)+.3*np.sin(2*ph))*np.minimum(1,t/.7)*np.minimum(1,(d-t)/.2),s,.06);nen(s+.4,s+d,60,300,.1,.3,.2)
lua_('c22a_nam_yen',.03);s=K('c22b_chay_toi_giup')[0]
for i in range(6): put(thud(),s+.1+i*.09,.12)
chan('c22b_chay_toi_giup',3,.12,.15,1.4)
vang(w(23,8)-.05,.5,560,3)
t=tt(.6);put(np.sin(2*pi*(105*t-3*np.exp(-t*25)))*np.exp(-t*7)+.3*nz(.6,200,900)*np.exp(-t*40),w(23,10)-.05,.5)
t=tt(1.2);put(sum(a*np.sin(2*pi*f*t)*np.exp(-t*r) for f,a,r in((870,1,3.5),(1410,.7,4.5),(2230,.5,6),(3170,.3,9))),w(23,13)-.05,.17)
for k in('c4a_xin_loi','c14_ap_tai','c18_khong_go_dua','c23b_binh_luan'): put(chim(),K(k)[0]+.4,.04);put(chim(2700),K(k)[0]+1.2,.028)
put(ga(),K('c22b_chay_toi_giup')[0]+2,.05)
for k in('c4a_xin_loi','c4b_khong_go_choi','c8b_ra_dinh','c17a_gac_bep','c21a_dien_thoai','c23b_binh_luan'): put(pop(),K(k)[0]+.25,.1)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
