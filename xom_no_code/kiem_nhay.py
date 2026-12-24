# tìm đoạn nháy: hình đổi mạnh rồi trong <=1.5 s quay về gần như hình cũ
import sys,subprocess,numpy as np
f=sys.argv[1];W,H=64,36
r=subprocess.run(['ffmpeg','-v','error','-threads','1','-i',f,'-vf',f'scale={W}:{H}:flags=area,format=rgb24','-f','rawvideo','-'],capture_output=True).stdout
A=np.frombuffer(r,np.uint8).reshape(-1,H,W,3)[:,:30].astype(np.int16)
d=np.abs(A[1:]-A[:-1]).mean((1,2,3));cut=np.where(d>12)[0]+1
o=[]
for c in cut:
  for e in cut:
    if c<e<=c+36 and np.abs(A[e]-A[c-1]).mean()<d[c-1]*.35: o.append((round(c/24,2),int(e-c),round(float(d[c-1]),1)));break
print(f.split('/')[-1],len(A),'cắt',len(cut),'NHÁY (giây, số khung, độ lệch):',o)
