"""Ghép giọng Gemini đọc theo mục: python xom_no_ghep_muc.py <kịch bản .md> <thư mục NN.mp3> <ra.mp3> [tốc độ=1.1] [lặng tối đa=0.9]
Cân từng mục về cùng độ to (tuyến tính, giữ chỗ to chỗ nhỏ), rút chỗ lặng quá dài, đổi tốc độ giữ nguyên cao độ.
Chỗ lặng trước đoạn chỉ có một, hai chữ ("Mẹ.") được giữ dài. Ghi mốc từng mục vào <ra>.json."""
import json, re, subprocess, sys, wave
from pathlib import Path
import numpy as np
SR = 48000


def doc(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def do_to(f):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(f), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])


def rut(y, toi_da, giu_dai):
    n = SR // 100
    k = len(y) // n
    db = 20 * np.log10(np.sqrt((y[:k * n].reshape(k, n) ** 2).mean(1)) + 1e-7)
    im = db < -44
    doan, i = [], 0
    while i < k:
        j = i
        while j < k and im[j] == im[i]:
            j += 1
        doan.append([i, j, bool(im[i])])
        i = j
    if doan and doan[0][2]:
        doan[0][0] = max(doan[0][0], doan[0][1] - 5)
    if doan and doan[-1][2]:
        doan[-1][1] = min(doan[-1][1], doan[-1][0] + 12)
    # đoạn cuối chỉ một, hai chữ: khoảng lặng ngay trước nó (chỗ lặng >= 0,25 giây cuối cùng ở giữa) phải đủ dài
    dai = next((d for d in reversed(doan[1:-1]) if d[2] and d[1] - d[0] >= 25), None) if giu_dai else None
    out = []
    for d in doan:
        s = y[d[0] * n:d[1] * n]
        if d is dai:
            m = int(1.8 * SR)
            s = np.concatenate([s, np.zeros(max(0, m - len(s)), np.float32)])
        m = int((1.8 if d is dai else toi_da) * SR)
        if d[2] and len(s) > m:
            s = np.concatenate([s[:m // 2], s[-(m - m // 2):]])
        out.append(s)
    return np.concatenate(out)


def main():
    md, d, ra = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
    v = float(sys.argv[4]) if len(sys.argv) > 4 else 1.1
    td = float(sys.argv[5]) if len(sys.argv) > 5 else .9
    M = []
    for ln in Path(md).read_text(encoding="utf-8").split("\n"):
        if ln.startswith("### "):
            M.append([ln[4:].strip(), []])
        elif ln.startswith(">") and ln[1:].strip() and M:
            M[-1][1].append(ln[1:].strip())
    M = [m for m in M if m[1]]
    ys, moc, t = [], [], 0
    lang = json.loads((d / "them_lang.json").read_text()) if (d / "them_lang.json").exists() else {}
    for i, (h, p) in enumerate(M, 1):
        f = d / f"{i:02d}.mp3"
        y = doc(f) * 10 ** ((-19 - do_to(f)) / 20)
        y = rut(y, td * v, len(p[-1].split()) <= 2)
        for cho, them in lang.get(f"{i:02d}", []):   # chỗ cần im lâu hơn: [giây trong mục ở bản đã ghép, số giây thêm]
            k = int(cho * v * SR)
            y = np.concatenate([y[:k], np.zeros(int(them * v * SR), np.float32), y[k:]])
        moc.append({"n": i, "muc": h, "bat_dau": round(t / v, 3), "ket_thuc": round((t + len(y) / SR) / v, 3)})
        g = np.zeros(int(.95 * v * SR), np.float32)
        ys += [y, g]
        t += (len(y) + len(g)) / SR
    y = np.concatenate(ys[:-1])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af",
                    f"atempo={v},highpass=f=70,equalizer=f=3000:t=q:w=1.1:g=2,acompressor=threshold=-20dB:ratio=2:attack=12:release=180:makeup=1.5,"
                    f"loudnorm=I=-15:TP=-1.5:LRA=12,aresample={SR}", "-b:a", "192k", str(ra)], input=y.astype("<f4").tobytes(), check=True)
    ra.with_suffix(".json").write_text(json.dumps(moc, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{ra}: {len(y) / SR / v / 60:.2f} phút, {len(M)} mục")


if __name__ == "__main__":
    main()
