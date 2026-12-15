# Âm thanh riêng của kênh Nếp Xưa: giọng + nền Tết + hiệu ứng theo cảnh (không dùng nền Hán Sở)
import numpy as np,json,subprocess,sys
from scipy.io import wavfile
from scipy.signal import lfilter
SR=44100;TL=json.load(open('tl13.json'));OUT=sys.argv[2];DUR=TL['total'];N=int(SR*DUR);rng=np.random.default_rng(7)
SP=[s for g in json.load(open(sys.argv[3] if len(sys.argv)>3 else 'specs/e102.json')) for s in g]
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',sys.argv[1],'-ac','1','-ar',str(SR),'t.wav'],check=True)
_,x=wavfile.read('t.wav');x=x.astype(float)/32768;voice=np.zeros(N);a0=int(TL['lead']*SR);voice[a0:a0+len(x)]+=x[:N-a0]
def lp(x,a):return lfilter([a],[1,-(1-a)],x)
def put(buf,y,t0,g=1.0):
    k=int(t0*SR)
    if k<0 or k>=N:return
    buf[k:k+len(y)]+=g*y[:N-k]
t=np.arange(N)/SR
# --- nền: tiếng phòng rất nhẹ + đàn gảy ngũ cung thưa + pháo xa
bed=np.zeros(N)
w=lp(rng.standard_normal(N),.02);w/=np.abs(w).max();bed+=.02*w
def pluck(f,d=1.4):
    n=int(SR*d);L=int(SR/f);buf=rng.uniform(-1,1,L);o=np.zeros(n)
    for i in range(n):
        o[i]=buf[i%L];buf[i%L]=.5*(buf[i%L]+buf[(i+1)%L])*.996
    return o*np.exp(-np.arange(n)/SR*2.2)
notes=[293.7,329.6,392.0,440.0,493.9,587.3]
import os
for _ in range(int(DUR/9) if os.environ.get('PHAO','1')=='1' else 0):   # pháo xa
    tt=rng.uniform(2,DUR-3);n=int(SR*.5);e=np.exp(-np.arange(n)/SR/.04)*rng.standard_normal(n);e=lp(e,.25)
    for j in range(int(rng.integers(2,5))):put(bed,e*.7,tt+j*rng.uniform(.05,.12),.12)
bed*=np.minimum(1,np.minimum(t/1.5,(DUR-t)/3))
# nhường chỗ cho giọng
env=lp(np.abs(voice),.0006);env=env/max(1e-6,np.percentile(env,95));duck=1-.55*np.clip(env*1.5,0,1)
bed*=duck
# --- hiệu ứng theo cảnh
import sfxlib
sf=np.zeros(N)
def swish(d=.38):
    n=int(SR*d);y=lp(rng.standard_normal(n),.22)-lp(rng.standard_normal(n),.04);y*=np.sin(np.pi*np.arange(n)/n)**2;return y/np.abs(y).max()
def thud():
    n=int(SR*.12);return np.sin(2*np.pi*95*np.arange(n)/SR)*np.exp(-np.arange(n)/SR/.03)
def coin():
    n=int(SR*.35);a=np.arange(n)/SR;return (np.sin(2*np.pi*2400*a)+.5*np.sin(2*np.pi*3600*a))*np.exp(-a*18)
def rain(d):
    n=int(SR*d);return lp(rng.standard_normal(n),.5)*np.minimum(1,np.minimum(np.arange(n)/SR/.3,(n/SR-np.arange(n)/SR)/.3))
prev=None
for i,sc in enumerate(TL['scenes']):
    if i>=len(SP):break
    s=SP[i];a,b=sc['a'],sc['b'];names=[(o[1] if o[0]=='tw2' else o[0]) for o in s.get('o',[])]
    hl=s.get('hl')
    prev=hl or prev
    if 'broom' in names and 'dust' in names:
        for j in range(int((b-a)/.8)):put(sf,swish(),a+.2+j*.8,.16)
    if 'broom' in names and 'pile' in names and 'dust' not in names:pass
    if any(p[0]=='shout' for p in s.get('post',[])):
        put(sf,sfxlib.get('bonk'),a+.1,.3);put(sf,sfxlib.get('whoosh'),a+.02,.12)
    if 'lightsw' in names:put(sf,sfxlib.get('pop'),a+.1,.16)
    if 'flash' in names:put(sf,sfxlib.get('pop'),a+.05,.18)
    if 'excl' in names:put(sf,sfxlib.get('pop'),a+.3,.12)
    if 'coin' in names or 'coins' in names:
        for j in range(3):put(sf,coin(),a+.3+j*.35,.06)
    if 'sparkle' in names:put(sf,sfxlib.get('sparkle'),a+.2,.04)
    if 'rain' in names:put(sf,rain(b-a),a,.025)
    if 'rfthac' in names:put(sf,rain(b-a),a,.035)
    if 'flame' in names or 'rfstove' in names:
        for j in range(int((b-a)*7)):put(sf,thud()*.4*rng.random(),a+j*.14+rng.random()*.05,.05)
    if 'horseO' in names or 'horseTaoO' in names:
        for j in range(int((b-a)*3.2)):put(sf,sfxlib.get('clop'),a+.05+j*.31,.07)
    if any(n in names for n in ('carpO','carpTaoO','rfbasin')):
        for j in range(int((b-a)/.9)):put(sf,swish(.3)*.6,a+.1+j*.9,.07)
    if any(len(f)>5 and isinstance(f[5],dict) and f[5].get('walk') for f in s.get('f',[])):
        for j in range(int((b-a)*3.5)):put(sf,thud(),a+.1+j*.286,.1)
    if 'door' in names and 'coins' in names:pass
mix=voice*1.0+bed*.7+sf
mix/=max(1,np.abs(mix).max()/.9)
wavfile.write(OUT,SR,(mix*32767).astype(np.int16));print('ok',DUR,'giọng rms',round(float(np.sqrt((voice**2).mean())),3),'nền rms',round(float(np.sqrt(((bed*.7)**2).mean())),3),'hiệu ứng rms',round(float(np.sqrt((sf**2).mean())),3))
