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
de('c10_khieng_chong_ra_ngo','c10_khieng_chong_ra_ngo',.025)
def gio(k,g,lo=250,hi=1100): s,d=P[k];nen(s,s+d,lo,hi,g,.3,.3)
gio('c8a_la_che_kin',.07);gio('c11_sau_nha_trong_tron',.08);gio('c12a_gio_thoc_lung_nha',.2,200,1000);gio('c12b_om_chan_run',.12,200,1000);gio('c15a_gio_luon_vao_nha',.08,400,1800);gio('c16a_buc_tuong_xanh',.14,200,1000);gio('c17b_hai_luong_gio',.07);gio('c18b_mo_cua_chan_cua',.05);gio('c20_gio_tu_dau',.05);gio('c21b_nhin_gio',.07,400,1800)
def chan(k,fr,g=.16):
    s,d=P[k]
    for i in range(int(d*fr*2)): put(step(),s+i/(fr*2),g)
chan('c1b_nho_len_ngay',2.4,.14);chan('c10_khieng_chong_ra_ngo',1.9,.16);chan('c22_khieng_ra_sau_nha',2.7,.12);chan('c23a_om_nai_chuoi',2.4,.16)
s,d=P['c2_hi_huc_dao_dat']
for i in range(int(d*1.9)+1): put(thud(),s+(i+.5)/1.9,.32);put(nz(.12,600,3000)*np.exp(-tt(.12)*30),s+(i+.52)/1.9,.14)
y=nz(.45,900,5000);put(y*np.exp(-tt(.45)*7),P['c5a_ong_sac_tra'][0]+.55,.32)
s,d=P['c6_ong_trong_mot_hang']
for i in range(4): put(thud(),s+d*i/4+.1,.25)
s,d=P['c7b_thanh_ca_rung']
for i in range(9): put(pop(),s+d*.3+i*.13,.14)
put(pop(),P['c7a_mot_bui'][0]+.1,.2)
s,d=P['c13_doi_lai_het']
for i in range(4): put(vut(.35),s+d*.4+i*.09,.12);put(thud(),s+d*.55+i*.09,.18);put(vut(.35),s+d*.68+i*.09,.12);put(thud(),s+d*.86+i*.09,.18)
put(vut(1.4),P['c14a_cau_lon_len'][0]+.2,.16);put(vut(.5),P['c11_sau_nha_trong_tron'][0]+.6,.1)
for x in(0,.7,1.4): put(cao(),P['c15b_nang_du_cho_thoc'][0]+x+.1,.1)
y=nz(.7,700,6000);put(y*np.exp(-tt(.7)*5),P['c19_dat_am_chuoi_tot'][0]+.6,.26)
put(thud(),P['c18b_mo_cua_chan_cua'][0]+P['c18b_mo_cua_chan_cua'][1]*.55,.3)
for k in('c1a_bin_khoe_cay','c4b_chuoi_sau_cau_truoc','c6_ong_trong_mot_hang','c14b_tit_tren_ngon','c15b_nang_du_cho_thoc','c18a_bin_gat_gu','c21a_nhin_nang','c23a_om_nai_chuoi','c24a_truoc_nha_ban'): put(chim(),P[k][0]+.4,.05);put(chim(2700),P[k][0]+1.3,.035)
for k in('c1a_bin_khoe_cay','c3_bin_phung_phiu','c10_khieng_chong_ra_ngo','c24b_binh_luan'): put(ga(),P[k][0]+.7,.08)
NOPOP={'c3_bin_phung_phiu','c5a_ong_sac_tra','c11_sau_nha_trong_tron','c13_doi_lai_het','c23b_ong_be_trom','c4b_chuoi_sau_cau_truoc'}
for k,(s,d) in P.items():
    if k not in NOPOP: put(pop(),s+.25,.12)
raw=subprocess.run(['ffmpeg','-v','error','-i','assets/voice.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
v=np.zeros(N);x=np.frombuffer(raw,np.int16)/32768;i=int(T['lead']*SR);k=min(len(x),N-i);v[i:i+k]=x[:k]
w=int(.12*SR);en=np.convolve(np.abs(v),np.ones(w)/w,'same');en=np.clip(en/np.percentile(en,90),0,1);out*=1-.42*en
out*=min(1,.7/np.abs(out).max());wavfile.write('assets/bed.wav',SR,(out*32767).astype(np.int16));print('bed',round(float(20*np.log10(np.sqrt((out**2).mean()))),1),'dB; giọng',round(float(20*np.log10(np.sqrt((v**2).mean()))),1),'dB')
