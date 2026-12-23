"""
Nghe thử giọng Gemini TTS: đọc 4 cảnh đầu video Bạch tuộc bằng nhiều giọng.
  python demo_gemini.py "Sulafat,Aoede,Kore"
Kết quả: demo/gemini-<giọng>.mp3
"""
import json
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


def xom_no(voices):
    """Nghe thử giọng kênh Xóm Nợ: python demo_gemini.py "xom-no:Iapetus,Alnilam" -> demo/xom_no/<giọng>.mp3
    Không ghi demo/list.txt nên workflow không gửi Telegram."""
    out = ROOT / "demo" / "xom_no"
    out.mkdir(parents=True, exist_ok=True)
    text = (out / "loi-doc.txt").read_text(encoding="utf-8").strip()
    ok = 0
    for v in voices:
        print(f"\n== {v} ==", flush=True)
        try:
            wav = gemini_tts.synth(text, XOM_NO_STYLE, v)
        except Exception as e:
            print(f"LỖI {v}: {e}", flush=True)
            continue
        raw = out / f"{v.lower()}.wav"
        raw.write_bytes(wav)
        # rõ chữ: cắt ù trầm, nâng nhẹ dải 3 kHz, nén vừa, độ to chuẩn mạng xã hội
        mv.run_ffmpeg(["-i", str(raw), "-af",
                       "highpass=f=75,equalizer=f=3000:t=q:w=1.1:g=2.5,"
                       "acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,"
                       "loudnorm=I=-14:TP=-1.5:LRA=7",
                       "-ar", "44100", "-b:a", "160k", str(out / f"{v.lower()}.mp3")])
        raw.unlink()
        ok += 1
        print(f"OK {v}", flush=True)
    if not ok:
        sys.exit(1)


def main():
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
