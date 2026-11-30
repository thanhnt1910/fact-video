# Thử giọng VieNeu-TTS v3 Turbo: liệt kê giọng có sẵn, đọc 3 đoạn đầu tm29 bằng các giọng nam kể chuyện
import json,sys,subprocess,os,re
from vieneu import Vieneu
OUT='assets/thu_giong_hai/vieneu';os.makedirs(OUT,exist_ok=True)
tts=Vieneu()
vs=tts.list_preset_voices()
print('SO GIONG',len(vs))
for v in vs: print('GIONG',v)
d=json.load(open('ke-hoach/thu-giong-hai/tm29_full.json'))
txt=' '.join(x['text'] for x in d[:4])
want=['Thiện Minh','Thiên Tâm Đức','Thanh Bình','Thái Sơn','Đức Trí','Quốc Tuấn','Adam']
def slug(s): return re.sub(r'[^a-z0-9]+','_',__import__('unicodedata').normalize('NFD',s.lower()).encode('ascii','ignore').decode()).strip('_')
chon=[]
for label,vid in vs:
    if any(w.lower() in label.lower() for w in want): chon.append((label,vid))
if not chon: chon=vs[:4]
for label,vid in chon[:8]:
    try:
        a=tts.infer(txt,voice=vid)
        w=f'{OUT}/{slug(label)}.wav';tts.save(a,w)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-b:a','128k',w[:-4]+'.mp3'],check=True);os.remove(w)
        print('XONG',label,vid)
    except Exception as e: print('LOI',label,vid,repr(e)[:200])
