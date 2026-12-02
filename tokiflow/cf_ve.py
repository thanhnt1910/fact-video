"""TokiFlowTimer: vẽ nền anime bằng Cloudflare Workers AI (FLUX.2 klein), nhiều hạt giống mỗi prompt.
Dùng secrets CF_ACCOUNT_ID[_2,_3] / CF_API_TOKEN[_2,_3]. Ảnh ra tokiflow/out/<tên>_s<seed>.png"""
import base64, json, os, sys, time, uuid, urllib.request, urllib.error
from pathlib import Path

RUNS = [("@cf/black-forest-labs/flux-2-klein-9b", "k9", [111])]
OUT = Path("tokiflow/out"); OUT.mkdir(parents=True, exist_ok=True)
ACC = [(os.environ.get("CF_ACCOUNT_ID" + s, "").strip(), os.environ.get("CF_API_TOKEN" + s, "").strip()) for s in ("", "_2", "_3")]
ACC = [a for a in ACC if a[0] and a[1]]
log = []
def p(m): print(m); log.append(m)

def call(acc, tok, prompt, seed, w, h, MODEL, ref=None):
    fields = {"prompt": prompt[:2000], "width": str(w), "height": str(h), "seed": str(seed)}
    bnd = uuid.uuid4().hex
    body = b"".join(f'--{bnd}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k, v in fields.items())
    if ref:
        body += f'--{bnd}\r\nContent-Disposition: form-data; name="input_image_0"; filename="ref.jpg"\r\nContent-Type: image/jpeg\r\n\r\n'.encode() + Path(ref).read_bytes() + b"\r\n"
    body += f"--{bnd}--\r\n".encode()
    req = urllib.request.Request(f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/{MODEL}", data=body, method="POST",
                                 headers={"Authorization": f"Bearer {tok}", "Content-Type": f"multipart/form-data; boundary={bnd}"})
    with urllib.request.urlopen(req, timeout=300) as r:
        raw, ct = r.read(), r.headers.get("Content-Type", "")
    if ct.startswith("image/"): return raw
    res = json.loads(raw.decode()); img = (res.get("result") or {}).get("image")
    if not img: raise RuntimeError(json.dumps(res)[:300])
    return base64.b64decode(img)

prompts = json.load(open("tokiflow/prompts.json"))
p(f"{len(ACC)} tài khoản Cloudflare")
ai = 0
JOBS = [(m, tag, name, prompt, seed) for m, tag, seeds in RUNS for name, prompt in prompts.items() for seed in seeds]
for MODEL, tag, name, prompt, seed in JOBS:
    if True:
        done = False
        for size in ((1920, 1088), (1344, 768)):
            while ai < len(ACC) and not done:
                try:
                    data = call(*ACC[ai], prompt, seed, *size, MODEL, "tokiflow/refs/girl_style.jpg" if name.endswith("_ref") else None)
                    f = OUT / f"{name}_{tag}_s{seed}.png"; f.write_bytes(data)
                    p(f"✅ {f} {size} {len(data)//1024} KB (tài khoản {ai+1})"); done = True
                except urllib.error.HTTPError as e:
                    msg = e.read().decode("utf-8", "replace")[:300]
                    if "neurons" in msg or "4006" in msg:
                        p(f"⛔ tài khoản {ai+1} hết lượt"); ai += 1; continue
                    p(f"❌ {tag} {name} s{seed} {size}: HTTP {e.code} {msg[:200]}"); break
                except Exception as e:
                    p(f"❌ {tag} {name} s{seed} {size}: {e}"); break
            if done or ai >= len(ACC): break
Path("tokiflow/out/log.txt").write_text("\n".join(log) + "\n", encoding="utf-8")
