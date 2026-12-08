import numpy as np
SR=44100
def _t(d):return np.arange(int(SR*d))/SR
def _env(n,a=.005,r=.05):
    e=np.ones(n);na=max(1,int(a*SR));nr=max(1,int(r*SR));e[:na]=np.linspace(0,1,na);e[-nr:]=np.minimum(e[-nr:],np.linspace(1,0,nr));return e
def _sweep(f0,f1,d,wave='sin',vib=0):
    t=_t(d);f=f0*(f1/f0)**(t/d)
    if vib:f=f*(1+vib*np.sin(2*np.pi*7*t))
    ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph) if wave=='sin' else np.sign(np.sin(ph))*.6+np.sin(ph)*.4
def pop():
    d=.12;x=_sweep(900,250,d)*np.exp(-_t(d)*30);return x
def boing():
    d=.6;t=_t(d);f=220+160*np.sin(2*np.pi*9*t)*np.exp(-t*4)+60*np.exp(-t*3);ph=2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph)+.3*np.sin(2*ph))*np.exp(-t*4.5)
def whoosh():
    d=.5;n=np.random.default_rng(1).standard_normal(int(SR*d));t=_t(d)
    from scipy.signal import lfilter
    y=lfilter([.12],[1,-.88],n)*np.sin(np.pi*t/d)**2;y=y-lfilter([.4],[1,-.6],y)*0;return y*3
def ding():
    d=.9;t=_t(d);return (np.sin(2*np.pi*1318*t)+.4*np.sin(2*np.pi*2637*t)+.2*np.sin(2*np.pi*3951*t))*np.exp(-t*5)
def bonk():
    d=.35;t=_t(d);return (np.sin(2*np.pi*(180*np.exp(-t*6)+90)*t*1.0)+.5*np.sin(2*np.pi*330*t))*np.exp(-t*12)
def drumroll():
    d=1.2;t=_t(d);rng=np.random.default_rng(2);n=rng.standard_normal(len(t))
    from scipy.signal import lfilter
    y=lfilter([.3],[1,-.7],n)*(.5+.5*np.sign(np.sin(2*np.pi*(14+16*t/d)*t)))*(t/d)*1.5
    return y*_env(len(t),.02,.1)
def whistle_up():return _sweep(400,1800,.5)*_env(int(SR*.5),.02,.06)
def whistle_down():return _sweep(1800,300,.7,vib=.03)*_env(int(SR*.7),.02,.08)
def tada():
    out=np.zeros(int(SR*1.1))
    for k,(f,o) in enumerate([(523,0),(659,.1),(784,.2),(1047,.35)]):
        t=_t(.7);x=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*3.2);i=int(o*SR);out[i:i+len(x)]+=x[:len(out)-i]
    return out
def wahwah():
    out=np.zeros(int(SR*1.6))
    for f0,f1,o,d in [(311,300,0,.35),(293,282,.4,.35),(277,265,.8,.35),(261,170,1.2,.4)]:
        x=_sweep(f0,f1,d,'sq',vib=.02 if o>1 else 0)*_env(int(SR*d),.02,.06)*.5;i=int(o*SR);out[i:i+len(x)]+=x
    return out
def squeak():
    d=.18;x=_sweep(1500,2600,d)*_env(int(SR*d),.01,.05);return x*.7
def scratch():
    d=.45;rng=np.random.default_rng(3);t=_t(d);n=rng.standard_normal(len(t))
    from scipy.signal import lfilter
    return lfilter([.5],[1,-.5],n)*np.sin(np.pi*t/d)*np.sign(np.sin(2*np.pi*3*t))*.5
def gulp():
    d=.3;t=_t(d);return _sweep(500,130,d)*np.exp(-t*7)*(1+.5*np.sin(2*np.pi*25*t))
def quack():
    d=.28;t=_t(d);f=420-120*t/d;ph=2*np.pi*np.cumsum(f*(1+.04*np.sign(np.sin(2*np.pi*70*t))))/SR
    x=(np.sign(np.sin(ph))*.5+np.sin(ph)*.5)*np.exp(-t*5);return x*_env(len(t),.01,.05)*.6
def cricket():
    out=np.zeros(int(SR*1.0));t=_t(.07)
    for o in (0,.12,.5,.62):
        x=np.sin(2*np.pi*4200*t)*np.sin(np.pi*t/.07)**2*.35;i=int(o*SR);out[i:i+len(x)]+=x
    return out
def clop():
    out=np.zeros(int(SR*.5))
    for o in (0,.18):
        t=_t(.1);x=(np.sin(2*np.pi*600*t*np.exp(-t*8))+.5*np.sin(2*np.pi*1100*t))*np.exp(-t*40);i=int(o*SR);out[i:i+len(x)]+=x
    return out
def sparkle():
    out=np.zeros(int(SR*.8))
    for k,f in enumerate([1568,1976,2349,2637,3136]):
        t=_t(.25);x=np.sin(2*np.pi*f*t)*np.exp(-t*14);i=int(k*.07*SR);out[i:i+len(x)]+=x*.6
    return out
def buzz():
    out=np.zeros(int(SR*.9))
    for k in range(2):
        t=_t(.3);ph=(t*118)%1;x=(np.sign(np.sin(2*np.pi*118*t))*.6+(2*ph-1)*.4+.25*np.sin(2*np.pi*236*t))*np.minimum(1,t*80)*np.minimum(1,(.3-t)*60)
        i=int(k*.38*SR);out[i:i+len(x)]+=x
    return out
LIB=dict(buzz=buzz,pop=pop,boing=boing,whoosh=whoosh,ding=ding,bonk=bonk,drumroll=drumroll,up=whistle_up,down=whistle_down,tada=tada,wah=wahwah,squeak=squeak,scratch=scratch,gulp=gulp,quack=quack,cricket=cricket,clop=clop,sparkle=sparkle)
def get(name):
    x=LIB[name]();return x/max(1e-6,np.abs(x).max())
if __name__=='__main__':
    from scipy.io import wavfile
    seq=[];gap=np.zeros(int(SR*.25))
    for k in LIB:seq+=[get(k),gap]
    y=np.concatenate(seq)*.8;wavfile.write('/tmp/sfx_demo.wav',SR,(y*32767).astype(np.int16));print(len(y)/SR,list(LIB))
