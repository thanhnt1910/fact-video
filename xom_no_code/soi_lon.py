# canhto.py <tập…>: mỗi cảnh một khung (gần cuối cảnh) từ video, 16 cảnh một tấm, dưới khung ghi trọn lời của cảnh -> $S/to/<tập>_<k>.jpg
import sys,json,os,subprocess,glob,textwrap
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
S=os.environ.get("XN_SOI","/tmp/xn_soi");TAM=os.environ.get("XN_TAM","output/_tap");R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.makedirs(S+"/to",exist_ok=True)
f=glob.glob('/usr/share/fonts/**/DejaVuSans*.ttf',recursive=True);F=ImageFont.truetype([x for x in f if x.endswith('Sans-Bold.ttf')][0],18);F2=ImageFont.truetype([x for x in f if x.endswith('Sans.ttf')][0] if [x for x in f if x.endswith('Sans.ttf')] else f[0],14);W=512;Q=288;H=326
for t in sys.argv[1:]:
    j=f'{S}/to/{t}.json';subprocess.run(['node','xom_no_code/dung.js',f'xom_no_code/{t}.js','kiem',j],cwd=R,capture_output=True);X=json.load(open(j))
    try:L=json.load(open(f'{TAM}/{t}/goc/ds.json'))
    except Exception:L=[]
    M=f'{S}/to/_{t}';subprocess.run(['rm','-rf',M]);q=[X[i::3] for i in range(3)]
    ps=[subprocess.Popen(['node','xom_no_code/dung.js',f'xom_no_code/{t}.js','still',','.join(map(str,z)),M],cwd=R,stdout=subprocess.DEVNULL) for z in q];[p.wait() for p in ps]
    G=[f'{M}/k_{x:05.1f}.jpg' for x in X]
    n=0
    for k in range(0,len(X),25):
        q=G[k:k+25];im=Image.new('RGB',(2560,H*((len(q)+4)//5)))
        for i,p in enumerate(q):
            x,y=i%5*W,i//5*H;d=ImageDraw.Draw(im)
            if os.path.exists(p):im.paste(Image.open(p).resize((W,Q),3),(x,y));os.remove(p)
            d.text((x+6,y+4),f'{X[k+i]:.0f}',font=F,fill='yellow',stroke_width=2,stroke_fill='black')
            c=min(L,key=lambda z:abs(z['t']-X[k+i]))['loi'] if L else ''
            for r,s in enumerate(textwrap.wrap(c,70)[:2]):d.text((x+4,y+Q+1+r*17),s,font=F2,fill='white')
        n+=1;im.save(f'{S}/to/{t}_{n}.jpg',quality=82)
    print(t,len(X),'cảnh',n,'tấm')
