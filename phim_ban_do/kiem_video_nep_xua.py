#!/usr/bin/env python3
"""Kiểm video Nếp Xưa sau khi dựng (trước khi render hoặc gửi duyệt).
Dùng: python3 kiem_video_nep_xua.py <thư mục dựng có index.html, timing.json, asr.json, assets/voice.mp3> [video.mp4]
Kiểm: (1) mỗi thời điểm chỉ một cảnh hiện, không lỗi script; (2) chữ trong cảnh không chồng nhau, không đè vùng phụ đề, không tràn khung;
(3) giọng đọc phủ hết video, thẻ audio đủ dài; (4) từ nghe được lệch lời kể; (5) video thật còn tiếng ở cuối.
In ra bảng LỖI / CẢNH BÁO. Không nghe được giọng: mục (4) chỉ là gợi ý để người nghe lại."""
import sys, os, json, re, subprocess, difflib, textwrap, unicodedata
bo_dau = lambda w: ''.join(c for c in unicodedata.normalize('NFD', w) if unicodedata.category(c) != 'Mn').replace('đ','d')
D = os.path.abspath(sys.argv[1]); VID = sys.argv[2] if len(sys.argv) > 2 else None
errs, warns = [], []
T = json.load(open(f'{D}/timing.json')); TOTAL = T['total']; LEAD = T['lead']
html = open(f'{D}/index.html').read()
# (3) giọng
vdur = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{D}/assets/voice.mp3']).decode())
m = re.search(r'id="voice"[^>]*data-duration="([\d.]+)"', html)
if not m: errs.append('không có thẻ audio voice')
elif float(m.group(1)) < vdur - 0.3: errs.append(f'thẻ voice chỉ dài {m.group(1)} s, giọng dài {vdur:.1f} s: giọng bị cắt')
if LEAD + vdur > TOTAL + 0.2: errs.append(f'giọng ({LEAD+vdur:.1f} s) dài hơn video ({TOTAL} s)')
if TOTAL - (LEAD + vdur) > 3.5: warns.append(f'video dài hơn giọng {TOTAL-LEAD-vdur:.1f} s (đuôi im lặng)')
# (1)(2) trình duyệt
js = r'''
const p=require('/opt/npm-tools/node_modules/puppeteer-core');
(async()=>{const b=await p.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--allow-file-access-from-files']});const pg=await b.newPage();
const out={errs:[],multi:[],overlap:[],zone:[],out:[]};pg.on('pageerror',e=>out.errs.push(e.message));
await pg.setViewport({width:1080,height:1920});await pg.goto('file://'+process.argv[2]+'/index.html');await new Promise(r=>setTimeout(r,1500));
const plan=JSON.parse(process.argv[3]);
for(const [r,a,d,name] of plan){for(const f of [.25,.6,.9]){const t=a+d*f;const res=await pg.evaluate((t)=>{window.__timelines.main.seek(t);
 const vis=[...document.querySelectorAll('.scene')].filter(e=>parseFloat(getComputedStyle(e).opacity)>0.5);
 const texts=[];vis.forEach(s=>s.querySelectorAll('text').forEach(x=>{const o=parseFloat(getComputedStyle(x).opacity);const q=x.getBoundingClientRect();if(q.width>2&&q.height>2&&o>0.3){let el=x,op=1;while(el&&el!==s){op*=parseFloat(getComputedStyle(el).opacity);el=el.parentElement}if(op>0.5)texts.push({s:x.textContent,l:q.left,t:q.top,r:q.right,b:q.bottom})}}));
 return {vis:vis.map(e=>e.id),texts}},t);
 if(res.vis.length!==1)out.multi.push([name,+t.toFixed(2),res.vis.join('+')]);
 const T=res.texts;
 for(let i=0;i<T.length;i++){const x=T[i];if(x.l<-5||x.r>1085)out.out.push([name,+t.toFixed(2),x.s]);
  if(x.t<1330&&x.b>1085&&!/^[\s]*$/.test(x.s))out.zone.push([name,+t.toFixed(2),x.s]);
  for(let j=i+1;j<T.length;j++){const y=T[j];const ox=Math.min(x.r,y.r)-Math.max(x.l,y.l),oy=Math.min(x.b,y.b)-Math.max(x.t,y.t);if(ox>12&&oy>12)out.overlap.push([name,+t.toFixed(2),x.s,y.s])}}}}
{const q=await pg.evaluate(()=>{window.__timelines.main.seek(1.5);const e=document.querySelector('#title');if(!e)return null;const r=e.getBoundingClientRect();return {t:r.top,b:r.bottom,l:r.left,r:r.right}});if(q&&(q.b>520||q.l<0||q.r>1080))out.out.push(['dòng hook đầu video',1.5,'hook cao quá '+Math.round(q.b)+' hoặc tràn ngang (tối đa 2 dòng, đáy dưới 520)'])}
console.log(JSON.stringify(out));await b.close()})();'''
open('/tmp/_kiem_nx.cjs','w').write(js)
r = subprocess.run(['node','/tmp/_kiem_nx.cjs',D,json.dumps(T['plan'])],capture_output=True,text=True,timeout=600)
try: R = json.loads(r.stdout.strip().splitlines()[-1])
except Exception: R = None; errs.append('không chạy được trình duyệt kiểm: '+r.stderr[-200:])
if R:
    for e in set(R['errs']): errs.append('lỗi script: '+e)
    for x in R['multi']: errs.append(f'cảnh {x[0]} giây {x[1]}: hiện {x[2]}')
    for x in R['overlap']: errs.append(f'cảnh {x[0]} giây {x[1]}: chữ "{x[2]}" chồng chữ "{x[3]}"')
    for x in R['out']: errs.append(f'cảnh {x[0]} giây {x[1]}: chữ "{x[2]}" tràn khung')
    seen=set()
    for x in R['zone']:
        k=(x[0],x[2])
        if k not in seen: seen.add(k); warns.append(f'cảnh {x[0]}: chữ "{x[2]}" nằm vùng phụ đề (y 1085 đến 1330)')
# (4) giọng so với lời kể
A = json.load(open(f'{D}/asr.json')) if os.path.exists(f'{D}/asr.json') else []
norm = lambda w: re.sub(r'[^\w]', '', w.lower())
rows = re.search(r'ROWS = (\[.*?\n\])\nN = len', open(f'{D}/head.py').read(), re.S)
ROWS = json.loads(rows.group(1)) if rows else []
sw, sid = [], []
for i, r_ in enumerate(ROWS):
    for w in r_.split():
        if norm(w): sw.append((norm(w), w)); sid.append(i)
aw = [(norm(w), s, w) for s, e, w in A if norm(w)]
sm = difflib.SequenceMatcher(None, [x[0] for x in sw], [x[0] for x in aw], autojunk=False)
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'replace' and (i2-i1) <= 3 and (j2-j1) <= 3:
        if (i2-i1) == (j2-j1) and all(bo_dau(a[0]) == bo_dau(b[0]) for a, b in zip(sw[i1:i2], aw[j1:j2])) and False: continue
        warns.append(f'câu {sid[i1]+1}: lời "{" ".join(x[1] for x in sw[i1:i2])}" nghe ra "{" ".join(x[2] for x in aw[j1:j2])}" (giây {aw[j1][1]:.1f}), nghe lại (bộ nhận dạng cũng có thể nghe sai)')
    elif op == 'delete': warns.append(f'câu {sid[i1]+1}: giọng không đọc "{" ".join(x[1] for x in sw[i1:i2])}"')
    elif op == 'insert' and j2-j1 >= 2: warns.append(f'giọng đọc thêm "{" ".join(x[2] for x in aw[j1:j2])}" quanh giây {aw[j1][1]:.1f}')
# (5) video thật
if VID:
    dur = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',VID]).decode())
    if abs(dur - TOTAL) > 0.5: errs.append(f'video dài {dur:.1f} s, kế hoạch {TOTAL} s')
    for t in (LEAD+vdur-3, LEAD+vdur-1):
        o = subprocess.run(['ffmpeg','-nostats','-hide_banner','-ss',f'{max(0,t):.1f}','-t','1','-i',VID,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
        mm = re.search(r'mean_volume: (-?[\d.]+)', o)
        if mm and float(mm.group(1)) < -45: errs.append(f'video im tiếng quanh giây {t:.1f}')
print('KIỂM VIDEO:', os.path.basename(D.rstrip('/')))
print(f'  {len(errs)} LỖI, {len(warns)} cảnh báo')
for e in errs: print('  LỖI    ', e)
for w in warns: print('  cảnh báo', w)
sys.exit(1 if errs else 0)
