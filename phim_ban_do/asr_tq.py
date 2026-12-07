import json,sys,glob,os
from faster_whisper import WhisperModel
m=WhisperModel("medium",device="cpu",compute_type="int8")
for f in sorted(glob.glob("assets/asr_tq/*.mp3")):
    seg,_=m.transcribe(f,language="vi",vad_filter=False,word_timestamps=True,condition_on_previous_text=False)
    out=[(round(w.start,2),round(w.end,2),w.word.strip()) for s in seg for w in s.words]
    json.dump(out,open(f[:-4]+".json","w"),ensure_ascii=False)
    print(f,len(out),flush=True)
