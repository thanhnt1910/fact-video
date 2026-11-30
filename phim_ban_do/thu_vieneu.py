# Thử VieNeu v3 Turbo: clone giọng Charon của video từ đoạn mẫu 8 s, vài mức temperature; thêm giọng có sẵn Thiền Tâm Đức
import json,subprocess,os,numpy as np
from vieneu import Vieneu
OUT='assets/thu_giong_hai/vieneu';os.makedirs(OUT,exist_ok=True)
tts=Vieneu()
d=json.load(open('ke-hoach/thu-giong-hai/tm29_full.json'))
txt=' '.join(x['text'] for x in d[:4])
def luu(a,ten):
    w=f'{OUT}/{ten}.wav';tts.save(a,w)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-b:a','128k',f'{OUT}/{ten}.mp3'],check=True);os.remove(w);print('XONG',ten)
emb=tts.encode_reference(f'{OUT}/ref_charon.wav');print('EMB',np.array(emb).shape)
for t in (0.4,0.8):
    try: luu(tts.infer(txt,voice=emb,temperature=t),f'clone_charon_t{int(t*10):02d}')
    except Exception as e: print('LOI clone',t,repr(e)[:300])
for label,vid in tts.list_preset_voices():
    if 'Thiền Tâm Đức' in label or 'Thiên Tâm Đức' in label:
        try: luu(tts.infer(txt,voice=vid),'thien_tam_duc')
        except Exception as e: print('LOI',label,repr(e)[:300])
