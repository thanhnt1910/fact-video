# Kiểm bố cục video bảng điều tra TRƯỚC khi gửi duyệt.
# Chạy: RAIZ=/home/claude/fact-video/ BI=bi4 python3 phim_ban_do/trinhtham/kiem_bo_cuc.py [sheet.png]
# Lỗi (❌) phải sửa hết; ⚠️ phải xem. Bảng "sheet" = khung hình cuối mỗi đoạn lời (chữ đã gõ xong) để mắt người soát.
import sys,os,importlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
BI=os.environ.get('BI','bi4');sheet=sys.argv[1] if len(sys.argv)>1 else None
sys.argv=[sys.argv[0],'cues']
D=importlib.import_module('dai_'+BI)
from fontTools.ttLib import TTFont
W=D.W;ERR=[];WARN=[];_cm={}
def cmap(f):
    p=getattr(f,'path',None)
    if p not in _cm: _cm[p]=set(TTFont(p).getBestCmap())
    return _cm[p]
LOGO=(W-44-130-10,150-10+40,W-44+10,280+10+40)   # hộp logo theo toạ độ trước khi cắt 40 px đầu
def box_card(sp): return (sp['cx']-sp['w']/2,sp['cy']-sp['h']/2,sp['cx']+sp['w']/2,sp['cy']+sp['h']/2)
def inter(a,b):
    w=min(a[2],b[2])-max(a[0],b[0]);h=min(a[3],b[3])-max(a[1],b[1]);return max(0,w)*max(0,h) if w>0 and h>0 else 0
V=[]   # (tên, hộp, t0, t1, loại)
for it in D.ITEMS:
    k,d,t0,t1=it[0],it[1],it[2],it[3]
    if k=='card':
        b=box_card(d);head=''
        for r in d['rows']:
            ty=r['ty'];f=r['font'];txt=ty.text if hasattr(ty,'text') else ''
            if not head: head=txt
            miss={c for c in txt if c.strip() and ord(c)>127 and ord(c) not in cmap(f)}
            if miss: ERR.append(f'❌ thiếu glyph {sorted(miss)} trong "{txt}" @{t0:.1f}s')
            if r['font'].path.endswith('BeVietnamPro-Bold.ttf') and r['y']<50 and 'dark' not in d and 'sil' not in d: ERR.append(f'❌ chữ "{txt[:30]}" sát mép trên thẻ (y={r["y"]}), đè đinh ghim hoặc bị cắt @{t0:.1f}s')
            if txt and 'dark' not in d:
                wd=f.getlength(txt);lim=d['w']-(50 if r['center'] else r['x']+30)
                if wd>lim: ERR.append(f'❌ chữ dài {int(wd)}>{int(lim)} px bị che/cắt: "{txt}" @{t0:.1f}s')
        isTag='dark' in d
        if b[0]<10 or b[2]>W-10: ERR.append(f'❌ thẻ ra ngoài khung hình "{head}" @{t0:.1f}s')
        if not isTag and b[1]<330: ERR.append(f'❌ thẻ "{head}" @{t0:.1f}s cao hơn y=330 (đè thẻ mục/logo)')
        if not isTag and inter(b,LOGO)>0: ERR.append(f'❌ thẻ "{head}" @{t0:.1f}s đè logo')
        if b[3]>1440: ERR.append(f'❌ thẻ "{head}" @{t0:.1f}s thấp hơn y=1440 (đè phụ đề)')
        V.append((head,b,t0,t1,'tag' if isTag else 'card'))
    elif k=='stamp':
        cx,cy,txt,fs=d;w=len(txt)*fs*.6+40;h=fs*1.3;m=25
        if t1-t0>10: ERR.append(f'❌ dấu {txt} hiện {t1-t0:.0f}s (>10s) @{t0:.1f}s, có thể kéo sang đoạn sau')
        V.append(('dấu '+txt,(cx-w/2-m,cy-h/2-m,cx+w/2+m,cy+h/2+m),t0,t1,'stamp'))
    elif k=='text':
        ty,f,y,col=d;txt=ty.text;wd=f.getlength(txt)
        miss={c for c in txt if c.strip() and ord(c)>127 and ord(c) not in cmap(f)}
        if miss: ERR.append(f'❌ thiếu glyph {sorted(miss)} trong "{txt}"')
        if wd>W-60: ERR.append(f'❌ dòng chữ dài {int(wd)} px vượt khung: "{txt}"')
        V.append((txt,(W/2-wd/2,y-5,W/2+wd/2,y+f.size*1.3),t0,t1 if t1 else D.TEND,'text'))
for i in range(len(V)):
    for j in range(i+1,len(V)):
        a,b=V[i],V[j];ov=min(a[3],b[3])-max(a[2],b[2])
        if ov<.4: continue
        ar=inter(a[1],b[1])
        if 'stamp' in (a[4],b[4]) and 'card' in (a[4],b[4]): continue   # đóng dấu lên thẻ là chủ ý
        if ar>300: ERR.append(f'❌ chồng nhau {ov:.1f}s: [{a[4]}] "{a[0][:28]}" và [{b[4]}] "{b[0][:28]}" @{max(a[2],b[2]):.1f}s')
# khoảng trống: không có thẻ/chữ nào hiện
vis=sorted((v[2],v[3]) for v in V if v[4]!='tag');t=4.0
for a,b in vis:
    if a>t+2.5: WARN.append(f'⚠️ màn hình trống {t:.1f}s đến {a:.1f}s')
    t=max(t,b)
if t<D.TEND-3: WARN.append(f'⚠️ màn hình trống {t:.1f}s đến {D.TEND:.1f}s')
print('\n'.join(ERR+WARN) or '✅ bố cục sạch');print(f'{len(ERR)} lỗi, {len(WARN)} cảnh báo')
if sheet:
    import cv2,numpy as np
    ids=sorted(n for n in D.B);ims=[]
    for n in ids:
        t=max(D.B[n]['t0']+1,D.B[n]['t1']-.25);ims.append(cv2.resize(D.khung(int(t*D.FPS)),(270,480)))
    while len(ims)%9: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(sheet,cv2.cvtColor(np.vstack([np.hstack(ims[i:i+9]) for i in range(0,len(ims),9)]),cv2.COLOR_RGB2BGR));print('đã ghi',sheet)
sys.exit(1 if ERR else 0)
