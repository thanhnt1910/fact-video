# Mốc chữ: xem moc.json (gióng giọng bằng nhận dạng). Cảnh tải từ kho Mixkit vào <tam>/clip, nhạc vào <tam>/nhac.
"""Ghép video tâm sự dọc: dung.py <tam_su/NAME>  (cảnh kho + giọng + nhạc + phụ đề hiện từng chữ). Đọc cau_hinh.json, moc.json"""
import json,sys,subprocess,os,re,math
R='/home/user/fact-video/';D=sys.argv[1];C=json.load(open(D+'/cau_hinh.json'));M=json.load(open(D+'/moc.json'))
T=C['tam'];os.makedirs(T+'/pd',exist_ok=True);DAU=.35
W=[[w,t+DAU] for m in M for w,p,t in m['chu']];noi_het=M[-1]['kt']+DAU
sach=lambda s:re.sub(r'[^\w ]','',s.lower());chu=[sach(w) for w,_ in W]
def tim(c,tu=0):
  c=sach(c).split()
  for i in range(tu,len(chu)):
    if chu[i:i+len(c)]==c:return i
  raise SystemExit('không thấy: '+' '.join(c))
# cảnh
k=0;S=[]
for cum,f,ss,x in C['canh']:
  k=tim(cum,k);S.append([max(0,W[k][1]-.25),f,ss,x])
S[0][0]=0;ket=noi_het+.5;S.append([ket,*C['ket']]);HET=ket+3.2;X=.5
inp=[];fl=[]
for i,(t,f,ss,x) in enumerate(S):
  e=S[i+1][0] if i+1<len(S) else HET;d=e-t+(X if i+1<len(S) else 0)
  dai=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f"{T}/clip/{f}.mp4"]))
  cham=max(1,(d+.1)/(dai-ss)) 
  print(f'{t:6.1f} {d:5.1f}s {f} nguồn {dai:.1f} chậm {cham:.2f}')
  inp+=['-ss',str(ss),'-i',f'{T}/clip/{f}.mp4']
  fl.append(f"[{i}:v]setpts={cham:.4f}*(PTS-STARTPTS),fps=30,scale=w='if(gt(a,9/16),-2,1188)':h='if(gt(a,9/16),2112,-2)',crop=1188:2112:(iw-1188)*{x}:(ih-2112)/2,zoompan=z='1+0.00022*on':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30,eq=saturation=.88:contrast=1.04:brightness=-.03,colorbalance=rs=.03:bs=-.03,trim=duration={d:.3f},setpts=PTS-STARTPTS,format=yuv420p,settb=1/30[v{i}]")
p='v0'
for i in range(1,len(S)):fl.append(f"[{p}][v{i}]xfade=transition=fade:duration={X}:offset={S[i][0]:.3f}[x{i}]");p=f'x{i}'
n=len(S)
# phụ đề: cắt theo dấu câu, tối đa 7 chữ
Q=[];q=[]
for i,(w,t) in enumerate(W):
  q.append(i)
  if w[-1] in '.,?!' and (w[-1]!=',' or len(q)>=3) or len(q)>=8:Q.append(q);q=[]
if q:Q.append(q)
js=[];L=[];cur=0
def them(a,b,f):
  if b-a>.001:L.append((f,b-a))
for j,q in enumerate(Q):
  a=W[q[0]][1];e=W[Q[j+1][0]][1] if j+1<len(Q) else noi_het+.3;cuoi=min(e,(W[q[-1]][1]+1.3))
  them(cur,a,'trong.png')
  for z,i in enumerate(q):
    b=W[q[z+1]][1] if z+1<len(q) else cuoi;b=max(b,W[i][1]);f=f'p{j}_{z}.png';js.append([f,[W[c][0] for c in q],z+1]);them(W[i][1],b,f)
  cur=cuoi
them(cur,ket+.5,'trong.png');them(ket+.5,HET,'ket.png')
json.dump(dict(js=js,ket=C['chu_ket']),open(T+'/pd/ds.json','w'),ensure_ascii=False)
subprocess.run(['node',os.path.dirname(os.path.abspath(__file__))+'/phude.js',T+'/pd'],check=True)
open(T+'/pd/l.txt','w').write('ffconcat version 1.0\n'+''.join(f"file '{f}'\nduration {d:.4f}\n" for f,d in L)+f"file '{L[-1][0]}'\n")
inp+=['-f','concat','-safe','0','-i',T+'/pd/l.txt','-i',D+'/giong.mp3','-i',f"{T}/nhac/{C['nhac']}.mp3"]
fl.append(f"[{n}:v]fps=30,format=rgba[s];[{p}][s]overlay=0:{C.get('y',1120)}:eof_action=pass,fade=t=in:d=0.3,fade=t=out:st={HET-.7:.2f}:d=0.7[v]")
fl.append(f"[{n+1}:a]aresample=48000,adelay={int(DAU*1000)}:all=1,apad,atrim=0:{HET:.3f},asplit[g1][g2];[{n+2}:a]aresample=48000,atrim={C.get('nhac_tu',0)}:{C.get('nhac_tu',0)+HET:.3f},asetpts=PTS-STARTPTS,loudnorm=I={C.get('nhac_lufs',-30)}:LRA=7:TP=-8,aresample=48000,afade=t=in:d=1.5,afade=t=out:st={HET-2.5:.2f}:d=2.5[m];[m][g2]sidechaincompress=threshold=.03:ratio=2.5:attack=80:release=700[m2];[g1]aformat=channel_layouts=stereo[g];[g][m2]amix=inputs=2:normalize=0,alimiter=limit=.8[a]")
if subprocess.run(['ffmpeg','-v','error','-stats','-y',*inp,'-filter_complex',';'.join(fl),'-map','[v]','-map','[a]','-t',f'{HET:.3f}','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',T+'/ra.mp4']).returncode:sys.exit('LỖI ffmpeg')
print('HET',round(HET,1))
