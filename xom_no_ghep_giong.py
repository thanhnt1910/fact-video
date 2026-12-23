"""Ghép giọng một tập Xóm Nợ: python xom_no_ghep_giong.py <kịch bản .md> <thư mục đoạn NNN.mp3> <ra.mp3> [tốc độ=0.9]
Cân từng đoạn về cùng độ to, đổi tốc độ, chèn chỗ nghỉ; ghi mốc từng đoạn vào <ra>.json (dùng để dựng hình)."""
import json, subprocess, sys, wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
SR = 48000


def doan(md):
    out, muc = [], ""
    for ln in Path(md).read_text(encoding="utf-8").split("\n"):
        if ln.startswith("### "):
            muc = ln[4:]
        elif ln.startswith(">") and ln[1:].strip():
            out.append((muc, ln[1:].strip()))
    return out


def main():
    md, d, ra = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
    v = float(sys.argv[4]) if len(sys.argv) > 4 else 0.9
    P = doan(md)

    def pcm(i):
        af = (f"silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
              f"atempo={v},highpass=f=75,equalizer=f=3000:t=q:w=1.1:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,"
              f"loudnorm=I=-15:TP=-1.5:LRA=7,aresample={SR}")
        return subprocess.run(["ffmpeg", "-v", "error", "-i", str(d / f"{i:03d}.mp3"), "-af", af, "-ac", "1", "-f", "s16le", "-"],
                              check=True, capture_output=True).stdout
    with ThreadPoolExecutor(4) as ex:
        S = list(ex.map(pcm, range(1, len(P) + 1)))
    buf, moc = bytearray(), []
    for i, (muc, text) in enumerate(P):
        if i:
            nghi = 0.95 if muc != P[i - 1][0] else 0.5
            if len(text.split()) <= 2:      # câu một chữ ("Mẹ."): lặng lâu hơn để nhấn
                nghi = 1.3
            buf += bytes(int(SR * nghi) * 2)
        t0 = len(buf) / 2 / SR
        buf += S[i]
        moc.append({"n": i + 1, "muc": muc, "text": text, "bat_dau": round(t0, 3), "ket_thuc": round(len(buf) / 2 / SR, 3)})
    w = ra.with_suffix(".wav")
    with wave.open(str(w), "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes(bytes(buf))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(w), "-b:a", "160k", str(ra)], check=True)
    w.unlink()
    ra.with_suffix(".json").write_text(json.dumps(moc, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{ra}: {len(buf) / 2 / SR / 60:.2f} phút, {len(P)} đoạn")


if __name__ == "__main__":
    main()
