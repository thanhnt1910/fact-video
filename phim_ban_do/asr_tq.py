import json,sys,glob,os,subprocess
import numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("medium",device="cpu",compute_type="int8")
for f in sorted(glob.glob("assets/asr_tq/*.mp3")):
    if os.path.exists(f[:-4]+".json"):continue
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout,np.int16).astype(np.float32)/32768
    seg,_=m.transcribe(x,language="vi",vad_filter=False,word_timestamps=True,condition_on_previous_text=False)
    out=[(round(w.start,2),round(w.end,2),w.word.strip()) for s in seg for w in s.words]
    json.dump(out,open(f[:-4]+".json","w"),ensure_ascii=False)
    print(f,len(out),flush=True)
