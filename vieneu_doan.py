"""Đọc TỪNG ĐOẠN bằng VieNeu-TTS cho một kịch bản. Cấu hình: ke-hoach/thu-giong-hai/vieneu_doan.txt
  dòng 1: mã kịch bản (vd bi1), dòng 2: tên giọng (vd Hải Đăng), dòng 3: tên thư mục kết quả (vd hai_dang)
  dòng 4 (tùy chọn): hệ số tốc độ, vd 0.92 = chậm đi 8% giữ nguyên cao độ (ffmpeg atempo, chỉ nên từ 0.85 đến 1.0)
Kết quả: assets/thu_giong_hai/<thư mục>/<n>.mp3 và thoi_luong.json."""
import json, subprocess, time
from pathlib import Path
from vieneu import Vieneu
L = [x.strip() for x in Path("ke-hoach/thu-giong-hai/vieneu_doan.txt").read_text(encoding="utf-8").splitlines() if x.strip()]
ma, voice, folder = L[0], L[1], L[2]
toc = float(L[3]) if len(L) > 3 else 1.0
J = json.load(open(f"ke-hoach/thu-giong-hai/{ma}_full.json", encoding="utf-8")); J = J if isinstance(J, list) else J["doan"]
out = Path("assets/thu_giong_hai") / folder; out.mkdir(parents=True, exist_ok=True)
tts = Vieneu(); dur = {}; log = []
for b in J:
    t0 = time.time(); n = b["n"]
    try:
        a = tts.infer(b.get("tts", b["text"]), voice=voice)
        w = out / f"{n}.wav"; tts.save(a, str(w))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(w)] + (["-filter:a", f"atempo={toc}"] if toc != 1.0 else []) + ["-ar", "44100", "-b:a", "160k", str(w.with_suffix(".mp3"))], check=True); w.unlink()
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(out / f"{n}.mp3")], capture_output=True, text=True).stdout)
        dur[str(n)] = round(d, 2); log.append(f"{n}: OK {time.time()-t0:.0f}s {d:.1f}s")
    except Exception as e:
        log.append(f"{n}: LỖI {e!r}"[:300])
(out / "thoi_luong.json").write_text(json.dumps(dur)); Path("logs").mkdir(exist_ok=True); Path("logs/vieneu_doan.txt").write_text("\n".join(log) + "\n", encoding="utf-8"); print("\n".join(log))
