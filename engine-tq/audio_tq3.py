import numpy as np,json,subprocess
from scipy.io import wavfile
from scipy.signal import lfilter
SR=44100;import sys;TL=json.load(open('tl13.json'));FOLD,BASE,OUT=sys.argv[1:4];DUR=TL['total'];N=int(SR*DUR);P=TL['paras'];rng=np.random.default_rng(10)
D='/home/claude/fact-video/assets/thu_giong_hai/'+FOLD+'/'
voice=np.zeros(N)
for i,p in enumerate(P):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{D}{int(BASE)+i}.mp3','-ac','1','-ar',str(SR),'t.wav'],check=True)
    _,x=wavfile.read('t.wav');x=x.astype(float)/32768
    a=int(p['s']*SR);voice[a:a+len(x)]+=x[:N-a]
def lp(x,a):return lfilter([a],[1,-(1-a)],x)
t=np.arange(N)/SR;amb=np.zeros(N)
w=lp(rng.standard_normal(N),.015);w/=np.abs(w).max();amb+=.06*w*(.6+.4*np.sin(t*.25))
pad=(np.sin(2*np.pi*98*t)+.6*np.sin(2*np.pi*146.8*t)+.4*np.sin(2*np.pi*196*t))*(.5+.5*np.sin(2*np.pi*.04*t));amb+=.012*pad
cr=np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*6*t)>.3)*(.5+.5*np.sin(2*np.pi*.12*t));amb+=.004*cr
# lửa trại lách tách
for _ in range(int(DUR*3)):
    tt=rng.uniform(1,DUR-3);n=int(SR*.03);k=int(tt*SR);x=rng.standard_normal(n)*np.exp(-np.arange(n)/SR/.01)*rng.uniform(.01,.03);amb[k:k+n]+=x[:max(0,min(n,N-k))]
amb*=np.minimum(1,np.minimum(t/1,(DUR-t)/3))
mix=voice*1.0+amb
mix/=max(1,np.abs(mix).max()/.9)
wavfile.write(OUT,SR,(mix*32767).astype(np.int16));print('ok',DUR)
