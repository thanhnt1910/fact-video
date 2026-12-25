"""
Nghe thử giọng Gemini TTS: đọc 4 cảnh đầu video Bạch tuộc bằng nhiều giọng.
  python demo_gemini.py "Sulafat,Aoede,Kore"
Kết quả: demo/gemini-<giọng>.mp3
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import audio_fx
import gemini_tts
import make_video as mv

ROOT = Path(__file__).resolve().parent
DEFAULT = ["Sulafat", "Aoede", "Despina", "Leda", "Kore", "Achernar", "Charon", "Sadaltager", "Puck"]
DESC = {"Sulafat": "Nữ - ấm áp", "Aoede": "Nữ - nhẹ nhàng", "Despina": "Nữ - mượt", "Leda": "Nữ - trẻ trung",
        "Kore": "Nữ - chắc giọng", "Achernar": "Nữ - mềm", "Charon": "Nam - truyền đạt",
        "Sadaltager": "Nam - hiểu biết", "Puck": "Nam - sôi nổi"}

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


XOM_NO_STYLE = (
    "Native Vietnamese male narrator, Northern (Hanoi) accent, telling a real-life drama. "
    "LOUD, clear, well-projected voice, close to the microphone, full chest voice. "
    "Crisp articulation: finish every syllable and every tone fully, never mumble, never whisper, never breathy. "
    "Confident, steady storytelling, about 3.7 syllables per second, short clean pauses between sentences. "
    "Keep the volume strong to the very end of each sentence; slightly heavier stress on amounts of money.")


CAM_XUC_STYLE = (
    "Native Vietnamese male storyteller, Northern (Hanoi) accent, performing an intimate real-life drama for listeners who should feel it. "
    "Act the story, do not read it: warm, human, emotionally involved, with real rises and falls in pitch, pace and intensity. "
    "Voice stays clear and strong enough to hear on a phone speaker, every syllable and tone finished, never whispered, never a news-reader. "
    "Vary the pace: hurry slightly when Tung is anxious, slow right down on the painful facts, and leave a true silence before a revelation. "
    "Paragraph 1: tired and tense, the amounts of money land heavily. Paragraph 2: quiet bitterness, the last clause slow and hurt. "
    "Paragraph 3: rising dread, tightening. Paragraph 4: one single word, after a long pause, low, stunned, voice nearly breaking. "
    "Paragraph 5: tender and aching, a son thinking of his mother, a slight catch in the voice on the proud words.")


def xom_no(voices, cam_xuc=False):
    """Nghe thử giọng kênh Xóm Nợ: python demo_gemini.py "xom-no:Iapetus,Alnilam" -> demo/xom_no/<giọng>.mp3
    Không ghi demo/list.txt nên workflow không gửi Telegram."""
    out = ROOT / "demo" / "xom_no" / ("cam_xuc" if cam_xuc else "")
    out.mkdir(parents=True, exist_ok=True)
    text = (out / "loi-doc.txt").read_text(encoding="utf-8").strip()
    ok = 0
    for v in voices:
        print(f"\n== {v} ==", flush=True)
        try:
            wav = gemini_tts.synth(text, CAM_XUC_STYLE if cam_xuc else XOM_NO_STYLE, v)
        except Exception as e:
            print(f"LỖI {v}: {e}", flush=True)
            continue
        raw = out / f"{v.lower()}.wav"
        raw.write_bytes(wav)
        # rõ chữ: cắt ù trầm, nâng nhẹ dải 3 kHz, nén vừa, độ to chuẩn mạng xã hội
        mv.run_ffmpeg(["-i", str(raw), "-af",
                       "highpass=f=75,equalizer=f=3000:t=q:w=1.1:g=2.5,"
                       + ("acompressor=threshold=-18dB:ratio=1.8:attack=12:release=180,loudnorm=I=-14:TP=-1.5:LRA=14" if cam_xuc else
                          "acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=7"),
                       "-ar", "44100", "-b:a", "160k", str(out / f"{v.lower()}.mp3")])
        raw.unlink()
        ok += 1
        print(f"OK {v}", flush=True)
    if not ok:
        sys.exit(1)


def xom_no_tap(spec):
    """Đọc trọn một tập, mỗi mục "### " một lần gọi: "xom-no-tap:<kịch bản .md>|<giọng>|<thư mục ra>|<mục đọc lại: 03,07>"
    Chỉ dẫn cảm xúc: dao_dien.json ở thư mục cha của <thư mục ra>. Mục đã có file thì bỏ qua (chạy lại để đọc tiếp phần thiếu)."""
    # hết lượt mọi khóa: chỉ chờ một nhịp hơn 1 phút (phòng giới hạn theo phút) rồi dừng
    os.environ["GEMINI_DUNG_KHI_HET"] = "1"
    gemini_tts.MAX_WAIT = 100
    md, voice, out, redo = (spec.split("|") + [""] * 3)[:4]
    out = ROOT / out
    out.mkdir(parents=True, exist_ok=True)
    dd = json.loads((out.parent / "dao_dien.json").read_text(encoding="utf-8"))
    muc = []
    for ln in (ROOT / md).read_text(encoding="utf-8").split("\n"):
        if ln.startswith("### "):
            muc.append([ln[4:].split()[0], []])
        elif ln.startswith("## ") and muc:
            muc.append(["", []])
        elif ln.startswith(">") and ln[1:].strip() and muc:
            muc[-1][1].append(ln[1:].strip())
    muc = [m for m in muc if m[1]]
    lai = {x.strip() for x in redo.split(",") if x.strip()}
    thieu = []
    for i, (so, doan) in enumerate(muc, 1):
        k = f"{i:02d}"
        f = out / f"{k}.mp3"
        if (lai and k not in lai) or (not lai and f.exists()):
            continue
        try:
            wav = gemini_tts.synth("\n\n".join(doan), dd["chung"] + " This section: " + dd[so], voice)
        except Exception as e:
            print(f"LỖI mục {k}: {e}", flush=True)
            thieu.append(k)
            if any(c in str(e) for c in ("429", "hết lượt", "RESOURCE_EXHAUSTED")):
                print("HẾT LƯỢT GEMINI: dừng, đợi reset rồi đọc tiếp phần thiếu", flush=True)
                thieu += [f"{j:02d}" for j in range(i + 1, len(muc) + 1)
                          if (f"{j:02d}" in lai if lai else not (out / f"{j:02d}.mp3").exists())]
                break
            continue
        w = out / f"{k}.wav"
        w.write_bytes(wav)
        mv.run_ffmpeg(["-i", str(w), "-ac", "1", "-b:a", "192k", str(f)])
        w.unlink()
        print(f"OK mục {k} ({so})", flush=True)
    print("CÒN THIẾU:", ",".join(thieu) or "không", flush=True)
    if thieu:
        sys.exit(1)


def main():
    if len(sys.argv) > 1 and sys.argv[1].startswith("xom-no-tap:"):
        for tap in sys.argv[1][11:].split(";"):                          # nhiều tập cách nhau dấu ;
            xom_no_tap(tap)
        return
    if len(sys.argv) > 1 and sys.argv[1].startswith("xom-no-cx:"):   # bản kể có cảm xúc
        return xom_no([v.strip() for v in sys.argv[1][10:].split(",") if v.strip()], cam_xuc=True)
    if len(sys.argv) > 1 and sys.argv[1].startswith("xom-no:"):
        return xom_no([v.strip() for v in sys.argv[1][7:].split(",") if v.strip()])
    voices = [v.strip() for v in (sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].strip()
                                  else ",".join(DEFAULT)).split(",") if v.strip()]
    script = json.loads((ROOT / "kich-ban-cu" / "DV1.json").read_text(encoding="utf-8"))
    scenes = script["scenes"][:4]
    out = ROOT / "demo"
    out.mkdir(exist_ok=True)
    work = ROOT / "output" / "_gemini"
    work.mkdir(parents=True, exist_ok=True)
    pron = script.get("pronounce", {})

    # Gửi cả đoạn trong 1 lần gọi (ít tốn lượt), lời dặn tổng hợp theo từng cảnh
    parts, hints_all = [], []
    for s in scenes:
        t, hints = gemini_tts.clean_text(s["voice"], pron)
        parts.append(t)
        hints_all += hints
    text = "\n\n".join(parts)
    style = (gemini_tts.BASE_STYLE + " Structure: 1) hook — " + gemini_tts.SCENE_STYLE["hook"] +
             " 2) " + gemini_tts.SCENE_STYLE["compare"] + " 3-4) " + gemini_tts.SCENE_STYLE["explain"] +
             " Leave a short beat between paragraphs.")
    if hints_all:
        style += " Specific emphasis: " + "; ".join(hints_all[:6]) + "."
    print("STYLE:", style, "\nTEXT:", text, flush=True)

    done = []
    for v in voices:
        print(f"\n== {v} ==", flush=True)
        try:
            wav = gemini_tts.synth(text, style, v)
        except Exception as e:
            print(f"LỖI {v}: {e}", flush=True)
            continue
        raw = work / f"{v}.wav"
        raw.write_bytes(wav)
        mp3 = out / f"gemini-{v.lower()}.mp3"
        mv.run_ffmpeg(["-i", str(raw), "-af", f"{audio_fx.VOICE_CHAIN},loudnorm=I=-14:TP=-1.5:LRA=11",
                       "-ar", "44100", "-b:a", "128k", str(mp3)])
        done.append(f"Gemini {v} ({DESC.get(v, '')})|{mp3.name}")
        print(f"OK {v}", flush=True)
    (out / "list.txt").write_text("".join(x + "\n" for x in done), encoding="utf-8")
    if not done:
        sys.exit(1)


if __name__ == "__main__":
    main()
