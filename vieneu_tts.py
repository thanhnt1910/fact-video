"""
Cầu nối giọng đọc VieNeu-TTS. Chạy bằng Python trong .venv-tts (Python 3.12),
được make_video.py gọi tự động. Có thể chạy tay:

  .venv-tts\\Scripts\\python.exe vieneu_tts.py --list
  .venv-tts\\Scripts\\python.exe vieneu_tts.py --samples          # đọc thử câu mẫu bằng mọi giọng có sẵn
  .venv-tts\\Scripts\\python.exe vieneu_tts.py --samples --ref giong-mau\\giong-cua-toi.wav
  .venv-tts\\Scripts\\python.exe vieneu_tts.py jobs.json           # dùng nội bộ
"""
import json
import os
os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")
import sys
import time
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
SAMPLE = "Năm 1518, cả trăm người… nhảy múa không ngừng nghỉ. Nghe như truyện, nhưng hoàn toàn có thật. Sử thật… lạ hơn cả truyện!"


def _dereference_hf_cache():
    """Linux: huggingface lưu mô hình bằng symlink, onnxruntime mới từ chối đọc dữ liệu ngoài
    qua symlink ('External data path escapes model directory'). Chép file thật thay cho symlink."""
    import shutil
    base = Path(os.environ.get("HF_HOME", Path.home() / ".cache" / "huggingface")) / "hub"
    n = 0
    for p in base.rglob("*"):
        if p.is_symlink() and "snapshots" in p.parts:
            target = p.resolve()
            if target.is_file():
                p.unlink()
                shutil.copy2(target, p)
                n += 1
    print(f"[vieneu] đã chép {n} file mô hình thay cho symlink", flush=True)


def load(mode=None):
    from vieneu import Vieneu
    t = time.time()
    try:
        tts = Vieneu(mode=mode) if mode else Vieneu()
    except Exception as e:
        if "escapes model directory" not in str(e):
            raise
        _dereference_hf_cache()
        tts = Vieneu(mode=mode) if mode else Vieneu()
    print(f"[vieneu] đã nạp mô hình sau {time.time() - t:.0f}s", flush=True)
    return tts


def _parse_voice(v):
    """VieNeu trả về chuỗi dạng '⭐ Hải Đăng — Nam · Bắc · Phong cách tự nhiên' (hoặc tuple/dict)."""
    if isinstance(v, dict):
        name = v.get("name") or v.get("id") or str(v)
        return name, v.get("description", name)
    if isinstance(v, (list, tuple)) and v:
        return str(v[-1]), str(v[0])
    text = str(v).replace("⭐", "").strip()
    name = text.split(" — ")[0].strip()
    return name, text


def preset_list(tts):
    raw = tts.list_preset_voices()
    return [_parse_voice(v) for v in (raw if isinstance(raw, (list, tuple)) else list(raw))]


def preset_names(tts):
    return [n for n, _ in preset_list(tts)]


def synth(tts, text, voice=None, ref=None, out=None):
    kw = {}
    if ref:
        kw["ref_audio"] = str(ref)
    elif voice:
        kw["voice"] = voice
    audio = tts.infer(text, **kw)
    tts.save(audio, str(out))


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    if args[0] == "--list":
        tts = load()
        for name, desc in preset_list(tts):
            print(f"{name}    |    {desc}")
        return
    if args[0] == "--tap":   # --tap <kịch bản .md> <giọng> <thư mục ra> [số đoạn cần đọc lại: 3,7]
        # Lời đọc là các đoạn bắt đầu bằng "> " trong kịch bản; mỗi đoạn văn một lần đọc -> 001.wav, 002.wav…
        md_text = Path(args[1]).read_text(encoding="utf-8")
        paras = [ln[1:].strip() for ln in md_text.split("\n") if ln.startswith(">") and ln[1:].strip()]
        out_dir = Path(args[3])
        out_dir.mkdir(parents=True, exist_ok=True)
        redo = {int(x) for x in (args[4] if len(args) > 4 else "").split(",") if x.strip()}
        tts = load()
        for i, para in enumerate(paras, 1):
            if redo and i not in redo:
                continue
            synth(tts, para, voice=args[2], out=out_dir / f"{i:03d}.wav")
            print(f"[vieneu] đoạn {i}/{len(paras)}", flush=True)
        return
    if args[0] == "--xom-no":   # đọc demo/xom_no/loi-doc.txt bằng mọi giọng nam (hoặc các giọng nêu tên)
        import importlib.metadata as md
        info = md.metadata("vieneu")
        print("[vieneu] phiên bản", info["Version"], "| giấy phép:", info.get("License-Expression") or info.get("License"), flush=True)
        tts = load()
        allv = preset_list(tts)
        for name, desc in allv:
            print(f"[giọng] {name} | {desc}", flush=True)
        want = [x.strip() for x in (args[1] if len(args) > 1 else "").split(",") if x.strip()]

        def is_male(desc):
            tail = desc.split(" — ", 1)[1] if " — " in desc else ""
            return tail.split("·")[0].strip().lower() == "nam"
        names = want or [n for n, d in allv if is_male(d)] or ["Thiện Minh", "Thanh Bình", "Thái Sơn"]
        paras = [x.strip() for x in (ROOT / "demo" / "xom_no" / "loi-doc.txt").read_text(encoding="utf-8").split("\n\n") if x.strip()]
        work = ROOT / "output" / "_xom_no"
        work.mkdir(parents=True, exist_ok=True)
        jobs = []
        for i, n in enumerate(names):
            t = time.time()
            try:
                outs = []
                for j, para in enumerate(paras):
                    out = work / f"{i}_{j}.wav"
                    synth(tts, para, voice=n, out=out)
                    outs.append(str(out))
                jobs.append({"name": n, "files": outs})
                print(f"[vieneu] OK {n} ({time.time() - t:.0f}s)", flush=True)
            except Exception as e:
                print(f"[vieneu] LỖI {n}: {e}", flush=True)
        (work / "jobs.json").write_text(json.dumps(jobs, ensure_ascii=False), encoding="utf-8")
        return
    if args[0] == "--samples":
        ref = args[args.index("--ref") + 1] if "--ref" in args else None
        out_dir = ROOT / "giong-mau" / "nghe-thu"
        out_dir.mkdir(parents=True, exist_ok=True)
        tts = load()
        if ref:
            out = out_dir / ("nhan-ban_" + Path(ref).stem + ".wav")
            synth(tts, SAMPLE, ref=ref, out=out)
            print(f"[vieneu] {out.name}", flush=True)
            return
        for n in preset_names(tts):
            safe = "".join(c if c.isalnum() else "-" for c in n)
            out = out_dir / f"{safe}.wav"
            try:
                synth(tts, SAMPLE, voice=n, out=out)
                print(f"[vieneu] OK {n} -> {out.name}", flush=True)
            except Exception as e:
                print(f"[vieneu] LỖI {n}: {e}", flush=True)
        return

    # jobs.json: {"voice": "...", "ref_audio": "...", "items": [{"text": "...", "out": "..."}]}
    job = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    tts = load(job.get("mode"))
    ref = job.get("ref_audio") or None
    if ref and not Path(ref).is_absolute():
        ref = str(ROOT / ref)
    for i, it in enumerate(job["items"], 1):
        t = time.time()
        synth(tts, it["text"], voice=job.get("voice"), ref=ref, out=it["out"])
        print(f"[vieneu] câu {i}/{len(job['items'])} xong ({time.time() - t:.1f}s)", flush=True)


if __name__ == "__main__":
    main()
