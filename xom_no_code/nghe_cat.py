# nghe_cat.py <mô hình> <log của nghe_ky.py> [tập…]: mỗi chữ nghi được cắt riêng bằng nhiều cửa sổ rồi nghe lại; chỉ in chữ KHÔNG cửa sổ nào nghe ra
import sys,json,subprocess,glob,re,unicodedata,numpy as np,sherpa_onnx
d=sys.argv[1].rstrip('/')+'/'
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=glob.glob(d+'encoder*.int8.onnx')[0],decoder=glob.glob(d+'decoder*.onnx')[0],joiner=glob.glob(d+'joiner*.int8.onnx')[0],tokens=d+'tokens.txt',num_threads=1)
def nghe(x,k):
    z=np.zeros(4800,np.float32);x=np.interp(np.arange(0,len(x),k),np.arange(len(x)),x).astype(np.float32);x=x/(abs(x).max()+1e-6)*.7
    s=r.create_stream();s.accept_waveform(16000,np.concatenate([z,x,z]));r.decode_stream(s);return s.result.text.lower()
def gon(s):   # bỏ dấu thanh để so gần đúng
    return re.sub('[\u0300\u0301\u0303\u0309\u0323]','',unicodedata.normalize('NFD',s.lower())).replace('đ','d')
am={}
for l in open(sys.argv[2]):
    m=re.match(r'(s\d+t\d) ([\d.]+) (.*?)\[(.*?)\] → \[(.*?)\]',l)
    if not m or sys.argv[3:] and m[1] not in sys.argv[3:] or not m[4]: continue
    t,g,can=m[1],float(m[2]),m[4]
    if t not in am:
        f=glob.glob(f'assets/xom_no/{t}/fm93*fenrir.mp3')[0]
        am={t:(np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32),[w for q in json.load(open(f'xom_no_code/{t}_moc.json')) for w in q['chu']])}
    Y,W=am[t];sach=lambda w:re.sub(r'[^\w]','',w.lower());c=can.split()
    ung=[i for i in range(len(W)-len(c)+1) if [sach(w[0]) for w in W[i:i+len(c)]]==c and abs(W[i][2]-g)<6] or [min(range(len(W)),key=lambda i:abs(W[i][2]-g))]
    i=min(ung,key=lambda i:abs(W[i][2]-g));a=W[i][2];e=W[min(i+len(c),len(W)-1)][2];ra=[]
    thieu=set(c)
    for tr in(.05,.2,.4,.8,-.05):
        for sa in(.05,.25,.6):
            for k in(1,.85):
                x=Y[max(0,int((a-tr)*16000)):int((e+sa)*16000)];s=nghe(x,k);ra.append(s);co=gon(s).split();thieu-={w for w in thieu if gon(w) in co}
    if thieu: print(t,g,m[3]+'['+can+']','| THIẾU',' '.join(sorted(thieu)),'|',' / '.join(sorted(set(ra),key=ra.count,reverse=True)[:5]),flush=True)
print('HẾT')
