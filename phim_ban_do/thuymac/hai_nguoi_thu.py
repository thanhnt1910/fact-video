# Thử khung dọc 9:16: nửa trên là cảnh thủy mặc đổi theo lời kể, nửa dưới hai người ngồi yên bên bàn trà (nhân người nhân vật lên nền giấy)
import numpy as np,cv2,subprocess,sys
from PIL import Image
W,H=1080,1920
fig=np.asarray(Image.open(sys.argv[1]).convert('RGB').resize((W,int(W*1344/768)),Image.LANCZOS),np.float32)/255
fig=fig[-H:] if fig.shape[0]>=H else np.vstack([np.ones((H-fig.shape[0],W,3),np.float32),fig])
fig=np.clip(fig/np.percentile(fig.reshape(-1,3),97,axis=0),0,1)
paper=np.array([.93,.895,.81],np.float32)
rg=np.random.default_rng(3);n=cv2.resize(rg.random((H//40,W//40)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
bg=paper*(0.95+0.08*n[...,None])
PH=int(W*540/960);y0=150
m=np.zeros((H,W),np.float32);m[y0+70:y0+PH-60,60:W-60]=1;m=cv2.GaussianBlur(m,(0,0),45)
rd=subprocess.Popen(['ffmpeg','-loglevel','error','-i',sys.argv[2],'-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{PH}','-'],stdout=subprocess.PIPE)
wr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20',sys.argv[3]],stdin=subprocess.PIPE)
fb=W*PH*3;f=0
while True:
    b=rd.stdout.read(fb)
    if len(b)<fb: break
    p=np.frombuffer(b,np.uint8).reshape(PH,W,3).astype(np.float32)/255
    im=bg.copy();pan=np.zeros((H,W,3),np.float32);pan[y0:y0+PH]=p
    im=im*(1-m[...,None])+pan*m[...,None]
    # hơi nước và lửa nhấp nháy rất nhẹ ở lớp người
    fl=1+.025*np.sin(f/3.0);out=im*np.clip(fig*fl,0,1)
    wr.stdin.write((np.clip(out,0,1)*255).astype(np.uint8).tobytes());f+=1
wr.stdin.close();wr.wait()
