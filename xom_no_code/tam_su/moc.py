import sys;TAPN=sys.argv[1]
# gióng lời kịch bản với giọng: ra mốc bắt đầu/kết thúc từng chữ
exec(open('/tmp/claude-0/s/109112141039/scratchpad/v/tap.py').read().split("B='/home")[0].replace("'m/sherpa","'/tmp/claude-0/s/109112141039/scratchpad/v/m/sherpa"))
import json,re,difflib,numpy as np
from concurrent.futures import ThreadPoolExecutor
B='/home/user/fact-video/'
M=[]
for l in open(B+'ke-hoach/tam-su-1-hai-cai-vi.md'):
  if l.startswith('### '):M.append([l[4:].strip(),[]])
  elif l.startswith('>') and l[1:].strip():M[-1][1].append(l[1:].strip())
M=[m for m in M if m[1]]
y=librosa.load(B+'assets/xom_no/ts1/giong.mp3',sr=16000)[0]
J=json.load(open(B+'assets/xom_no/ts1/giong.json'))
out=[]
for m,j in zip(M,J):
  a0=max(0,int((j['bat_dau']-.2)*16000));e=int((j['ket_thuc']+.4)*16000);H=[];a=a0
  while a<e:
    b=e
    if b-a>16*16000:
      en=librosa.feature.rms(y=y[a+7*16000:a+16*16000],frame_length=640,hop_length=320)[0]
      en=np.convolve(en,np.ones(12)/12,'same');b=a+7*16000+int(np.argmin(en))*320
    s=r.create_stream();s.accept_waveform(16000,np.pad(y[a:b],(3200,4800)));r.decode_stream(s);first=True
    for k,t in zip(s.result.tokens,s.result.timestamps):
      if k[:1] in ' ▁' or first:H.append([k.strip(' ▁').lower(),a/16000+t-.2]);first=False
      else:H[-1][0]+=k.lower()
    a=b
  W=[];
  for pi,p in enumerate(m[1]):
    for w in p.split():W.append([w,pi])
  n=[re.sub(r'[^\w]','',w[0].lower()) for w in W];T=[None]*len(n)
  for t,a1,b1,c,d in difflib.SequenceMatcher(None,n,[h[0] for h in H],autojunk=False).get_opcodes():
    if t=='equal' or (t=='replace' and b1-a1==d-c):
      for q in range(b1-a1):T[a1+q]=H[c+q][1]
  kn=[i for i,v in enumerate(T) if v is not None]
  T=list(np.interp(range(len(T)),kn,[T[i] for i in kn]))
  out.append(dict(muc=m[0],bd=j['bat_dau'],kt=j['ket_thuc'],chu=[[w[0],w[1],round(float(t),2)] for w,t in zip(W,T)],hut=len(n)-len(kn)))
json.dump(out,open(B+'assets/xom_no/ts1/moc.json','w'),ensure_ascii=False)
for o in out:
  print('##',o['muc'],o['bd'],o['kt'],'hut',o['hut']);l=''
  for w,p,t in o['chu']:
    l+=(f'[{t}]' if not l or l.rstrip()[-1] in '.,?!' else '')+w+' '
  print(l)
