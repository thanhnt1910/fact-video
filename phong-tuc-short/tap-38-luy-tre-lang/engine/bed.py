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
def gio_(k,g=.14,a=0,b=99,rung=.7):
    s,d=P[k];e=min(d,b);t=tt(e-a);y=nz(e-a,180,800)[:len(t)];h=nz(e-a,500,1300)[:len(t)];m=.55+.45*np.sin(2*pi*rung*t);put((y*m+.35*h*m**2)*env(len(t),.25,.3),s+a,g)
def xao(k,g=.06,a=0,b=99): # lá tre xào xạc
    s,d=P[k];e=min(d,b);t=tt(e-a);y=nz(e-a,2500,9000)[:len(t)];put(y*(.5+.5*np.sin(2*pi*1.1*t))**2*env(len(t),.2,.3),s+a,g)
def ket(x,f=240,g=.07,L=.5): t=tt(L);ph=2*pi*np.cumsum(f*(1+.25*np.sin(pi*t/L)))/SR;put(np.sign(np.sin(ph))*.3*np.sin(pi*t/L)*(.5+.5*np.sign(np.sin(2*pi*38*t))),x,g)
for k in('c1a_moc_ao','c10_nhin_quanh','c12_sao_khong_do','c19_tuoi_tre','c23b_binh_luan'): put(chim(),K(k)[0]+.4,.045);put(chim(2700),K(k)[0]+1.2,.03)
for k in('c1a_moc_ao','c1b_doi_chat','c2_ong_giu_tay','c7a_ga_khong_lot','c9_hong_mat','c12_sao_khong_do','c19_tuoi_tre','c20_xin_loi_tre','c23b_binh_luan'): xao(k,.05)
s=K('c1a_moc_ao')[0];y=nz(.4,1200,7000);put(y*np.linspace(.3,1,len(y))*np.exp(-tt(.4)*3)[:len(y)],s+1.0,.5)
put(thud(),K('c1b_doi_chat')[0]+.2,.25)
gio_('c3_gio_u_u',.26);xao('c3_gio_u_u',.08);gio_('c4a_chui_vao_long_ong',.14);gio_('c4b_nhin_qua_khe',.17)
gio_('c5a_rap_bat',.24);xao('c5a_rap_bat',.13);ket(K('c5a_rap_bat')[0]+.5,180,.1,.7);put(vut(.35),w(5,9)-.15,.3);gio_('c5b_gio_yeu_di',.1,0,1.6);t=tt(1.0);put(np.sin(2*pi*(520*t-190*t*t))*np.exp(-t*2)*.8,K('c5b_gio_yeu_di')[0]+.4,.07)
s,d=K('c6_vong_tre');m=w(6,13)-s
for i in range(15): put(pop(),s+.3+i*max(.05,(m-.3)/15),.1)
s,d=K('c7a_ga_khong_lot');x=.3
while x<d: put(ga(),s+x,.09);put(nz(.06,300,1500)*np.exp(-tt(.06)*50),s+x,.2);x+=.67
for i in range(5): put(xeo(.16,620+i%2*120),K('c7b_ke_trom')[0]+.2+i*.3,.1)
xao('c7b_ke_trom',.09);lien('c8_re_nhu_luoi',.5,2,.09);ket(w(8,9)-.2,150,.09,.9)
de('c9_hong_mat','c9_hong_mat',.014)
for q in(1,3,5,7,9): put(pop(),w(11,q)-.05,.22)
put(ting(1568),w(11,14),.06);s,d=K('c13_khong_mot_minh');put(vut(.4),s+d*.42,.25);put(ting(1300),s+d*.42+.2,.07)
for i in range(4): put(pop(),K('c14_re_nam_tay')[0]+1.1+i*.08,.16)
s=K('c15_cui_roi_dung')[0];gio_('c15_cui_roi_dung',.2,max(0,w(15,4)-s-.3));ket(w(15,5),170,.1,.8);put(vut(.35),w(15,9)-.1,.3)
gio_('c16_cay_to_gay',.24);x=w(16,13)-.15;y=nz(.5,300,5000);put(y*np.exp(-tt(.5)*14)[:len(y)],x,.7);put(thud(),x+.4,.6)
s=K('c17_chat_gia_chua_mang')[0];x=.35
while s+x<w(17,10)-.15: put(nz(.07,500,3000)*np.exp(-tt(.07)*60),s+x,.4);x+=.52
put(ting(1568),w(17,11),.06)
for q in(.1,.75,1.4): put(pop(),K('c18_bao_nhieu_doi')[0]+q,.2)
lien('c19_tuoi_tre',.35,3,.13)
s,d=K('c21_coi_chung_ran');t=tt(.8);put(nz(.8,4000,11000)[:len(t)]*np.sin(pi*t/.8),w(21,12)-.1,.2);put(thud(),w(21,12)+.05,.25)
gio_('c22_khong_dung_duoi_cay',.22);s,d=K('c22_khong_dung_duoi_cay');nen(s,s+d,700,8000,.12,.2,.3);put(sam(),s+.3,.3);buoc('c22_khong_dung_duoi_cay',6,.13,0,d*.75)
for i in range(4): put(pop(),K('c23a_mon_do_tre')[0]+.1+i*.12,.17)
put(pop(),K('c23b_binh_luan')[0]+.2,.15)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
