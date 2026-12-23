"""
Tạo file nghe thử giọng đọc (chỉ có giọng, không hình) cho nhiều giọng VieNeu.

  python demo_voices.py "Ngọc Linh,Thục Đoan,Thiện Minh"   # danh sách giọng
  python demo_voices.py                                    # dùng danh sách mặc định

Kết quả: demo/<tên-giọng>.mp3 (đã có nhấn nhá + xử lý giọng như video thật).
"""
import json
import sys
import time
from pathlib import Path

import audio_fx
import make_video as mv

ROOT = Path(__file__).resolve().parent
DEFAULT = ["Ngọc Linh", "Thục Đoan", "Quỳnh Anh", "Mỹ Duyên", "Kim Thanh", "Trúc Ly",
           "Ngọc Huyền", "Đoan Trang", "Thiện Minh", "Thanh Bình", "Thái Sơn"]
DEMO_SCRIPT = "kich-ban-cu/DV1.json"
DEMO_SCENES = 4  # ~20–25 giây

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def slug(name):
    import unicodedata
    s = unicodedata.normalize("NFD", name).encode("ascii", "ignore").decode().replace("Đ", "D").replace("đ", "d")
    return "".join(c if c.isalnum() else "-" for c in s).strip("-").lower() or "giong"


def xom_no(names):
    """Nghe thử giọng nam VieNeu cho kênh Xóm Nợ: python demo_voices.py "xom-no:" -> demo/xom_no/vieneu-<giọng>.mp3"""
    import subprocess
    py = next((p for p in (ROOT / ".venv-tts/bin/python", ROOT / ".venv-tts/Scripts/python.exe") if p.exists()), sys.executable)
    subprocess.run([str(py), str(ROOT / "vieneu_tts.py"), "--xom-no", names], check=True)
    jobs = json.loads((ROOT / "output" / "_xom_no" / "jobs.json").read_text(encoding="utf-8"))
    for job in jobs:
        args = []
        for f in job["files"]:
            args += ["-i", f]
        n = len(job["files"])
        chain = "".join(f"[{i}:a]aresample=44100,aformat=channel_layouts=mono,apad=pad_dur=0.45[a{i}];" for i in range(n))
        chain += "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1," \
            "highpass=f=75,equalizer=f=3000:t=q:w=1.1:g=2.5," \
            "acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=7[o]"
        mv.run_ffmpeg(args + ["-filter_complex", chain, "-map", "[o]", "-ar", "44100", "-b:a", "160k",
                              str(ROOT / "demo" / "xom_no" / f"vieneu-{slug(job['name'])}.mp3")])
        print("OK", job["name"], flush=True)
    if not jobs:
        sys.exit(1)


def xom_no_tap(spec):
    """Đọc trọn một tập Xóm Nợ: "xom-no-tap:<kịch bản .md>|<giọng>|<thư mục ra>|<đoạn đọc lại>" -> <thư mục ra>/NNN.mp3 (tốc độ gốc)"""
    import subprocess
    md, voice, out, redo = (spec.split("|") + ["", "", ""])[:4]
    out = ROOT / out
    out.mkdir(parents=True, exist_ok=True)
    work = ROOT / "output" / "_xom_no_tap"
    py = next((p for p in (ROOT / ".venv-tts/bin/python", ROOT / ".venv-tts/Scripts/python.exe") if p.exists()), sys.executable)
    subprocess.run([str(py), str(ROOT / "vieneu_tts.py"), "--tap", str(ROOT / md), voice, str(work), redo], check=True)
    for w in sorted(work.glob("*.wav")):
        mv.run_ffmpeg(["-i", str(w), "-ac", "1", "-b:a", "192k", str(out / f"{w.stem}.mp3")])


def main():
    if len(sys.argv) > 1 and sys.argv[1].startswith("xom-no-tap:"):
        return xom_no_tap(sys.argv[1][11:])
    if len(sys.argv) > 1 and sys.argv[1].startswith("xom-no:"):
        return xom_no(sys.argv[1][7:])
    voices = [v.strip() for v in (sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].strip() else ",".join(DEFAULT)).split(",") if v.strip()]
    script = json.loads((ROOT / DEMO_SCRIPT).read_text(encoding="utf-8"))
    script["scenes"] = script["scenes"][:DEMO_SCENES]
    out_dir = ROOT / "demo"
    out_dir.mkdir(exist_ok=True)
    done = []
    for v in voices:
        t = time.time()
        cfg = mv.load_config()
        cfg["vieneu"]["voice"] = v
        cfg["vieneu"]["ref_audio"] = ""
        work = ROOT / "output" / "_demo" / slug(v)
        work.mkdir(parents=True, exist_ok=True)
        print(f"\n== {v} ==", flush=True)
        try:
            scenes = mv.voices_vieneu(script, cfg, work)
        except Exception as e:
            print(f"LỖI {v}: {e}", flush=True)
            continue
        audio = mv.array.array("h")
        for samples, _ in scenes:
            audio.extend(samples)
            audio.extend(mv.silence(0.45))
        raw = work / "demo.wav"
        mv.write_wav(raw, audio)
        mp3 = out_dir / f"{slug(v)}.mp3"
        mv.run_ffmpeg(["-i", str(raw), "-af", f"{audio_fx.VOICE_CHAIN},loudnorm=I=-14:TP=-1.5:LRA=11",
                       "-ar", "44100", "-b:a", "128k", str(mp3)])
        done.append(f"{v}|{mp3.name}")
        print(f"OK {v} -> {mp3.name} ({time.time() - t:.0f}s)", flush=True)
    (ROOT / "demo" / "list.txt").write_text("\n".join(done) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
