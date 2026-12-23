"""Dựng video Xóm Nợ từ tranh + giọng (không AI trả phí).
  python xom_no_dung.py <cảnh.json> <ra.mp4>          dựng
  python xom_no_dung.py <cảnh.json> still 3,8.5,18    xuất khung kiểm tra (cạnh file cảnh ra)
cảnh.json: {"giong","het","canh":[{"t","anh","kieu"}],"phu_de":[[t0,t1,chữ]],"the":[{...}]}"""
import json, subprocess, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import motion

ROOT = Path(__file__).resolve().parent
W, H, FPS = 1920, 1080, 30
F = ROOT / "assets" / "fonts"
VANG, KEM, DO = (255, 196, 84), (246, 240, 228), (232, 92, 74)
TAN = 0.6            # giây tan mờ giữa hai cảnh


def font(size, ten="BeVietnamPro-ExtraBoldItalic.ttf"):
    return ImageFont.truetype(str(F / ten), size)


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


class Canh:
    def __init__(self, p, cat=None):
        im = cv2.imread(str(ROOT / p))
        if cat:      # [x, y, rộng] theo tỉ lệ ảnh: chỉ lấy một phần (bỏ góc lỗi)
            hh, ww = im.shape[:2]
            x, y, r = int(cat[0] * ww), int(cat[1] * hh), cat[2]
            im = im[y:y + int(hh * r), x:x + int(ww * r)].copy()
        h, w = im.shape[:2]
        k = max(W / w, H / h)
        im = cv2.resize(im, (round(w * k), round(h * k)), interpolation=cv2.INTER_LANCZOS4)
        y, x = (im.shape[0] - H) // 2, (im.shape[1] - W) // 2
        self.im = im[y:y + H, x:x + W]
        d = motion.depth_map(ROOT / p) if not cat else None
        if cat:
            tam = ROOT / "output" / "_xom_no_cat.png"
            tam.parent.mkdir(exist_ok=True)
            cv2.imwrite(str(tam), self.im)
            d = motion.depth_map(tam)
        self.d = None
        if d:
            q = cv2.resize(cv2.imread(str(d), 0), (im.shape[1], im.shape[0]))[y:y + H, x:x + W]
            self.d = q.astype(np.float32) / 255
        self.xs, self.ys = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))

    def khung(self, p, kieu):
        e = float(0.5 - 0.5 * np.cos(np.pi * min(1, max(0, p))))
        z = 1.05 + 0.05 * (e if kieu != 2 else 1 - e)
        xs, ys = (self.xs - W / 2) / z + W / 2, (self.ys - H / 2) / z + H / 2
        if self.d is not None:
            dd = cv2.remap(self.d, xs.astype(np.float32), ys.astype(np.float32), cv2.INTER_LINEAR)
            xs, ys = motion.parallax_maps(xs, ys, dd, W, H, motion.camera(kieu, p, 0.8))
        return cv2.remap(self.im, xs.astype(np.float32), ys.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def lop_phu_de(text):
    im = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(im)
    size = 54
    while d.textlength(text, font=font(size)) > W - 320:
        size -= 2
    f = font(size)
    d.text((W / 2, H - 92), text, font=f, fill=KEM, anchor="mm", stroke_width=5, stroke_fill=(8, 12, 24))
    return im


def lop_tien(x):
    """Thẻ số tiền: nhãn nhỏ + số lớn, vạch màu bên trái."""
    im = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(im)
    c = DO if x.get("mau") == "do" else VANG
    f1, f2 = font(34), font(78)
    w = max(d.textlength(x["nhan"], font=f1), d.textlength(x["so"], font=f2))
    X, Y = x.get("x", 110), x.get("y", 110)
    d.rounded_rectangle((X, Y, X + w + 84, Y + 178), 14, fill=(8, 13, 28, 215))
    d.rectangle((X, Y + 14, X + 9, Y + 164), fill=c)
    d.text((X + 40, Y + 24), x["nhan"], font=f1, fill=KEM)
    d.text((X + 40, Y + 68), x["so"], font=f2, fill=c)
    return im


def lop_ten(x):
    """Bảng tên series, chữ sáng như biển đèn."""
    f1, f2 = font(230), font(50)
    glow = Image.new("RGBA", (W, H))
    ImageDraw.Draw(glow).text((W / 2, x.get("y", 380)), x["ten"], font=f1, fill=VANG + (210,), anchor="mm")
    g = cv2.GaussianBlur(np.array(glow), (0, 0), 26)
    im = Image.fromarray(g)
    d = ImageDraw.Draw(im)
    d.text((W / 2, x.get("y", 380)), x["ten"], font=f1, fill=(255, 232, 180), anchor="mm", stroke_width=6, stroke_fill=(70, 34, 8))
    if x.get("phu"):
        d.text((W / 2, x.get("y", 380) + 165), x["phu"], font=f2, fill=KEM, anchor="mm", stroke_width=4, stroke_fill=(8, 12, 24))
    return im


def dat(fr, lop, a, dy=0):
    """Chồng lớp RGBA (đã cắt sẵn vùng có chữ) lên khung BGR."""
    if a <= 0:
        return
    (x0, y0, x1, y1), rgb, al = lop
    y0b, y1b = y0 + dy, y1 + dy
    if y0b < 0 or y1b > H:
        return
    r = fr[y0b:y1b, x0:x1].astype(np.float32)
    k = al * a
    fr[y0b:y1b, x0:x1] = (r * (1 - k) + rgb * k).astype(np.uint8)


def cat(im):
    b = im.getchannel("A").getbbox()
    assert b[0] >= 60 and b[2] <= W - 60, f"chữ sát mép khung: {b}"
    a = np.array(im.crop(b)).astype(np.float32)
    return b, a[..., 2::-1].copy(), a[..., 3:] / 255


def am_nen(dur, cu, sr=48000):
    """Âm nền tự tạo (không bản quyền): tiếng dế đêm + tiếng đệm trầm; tiếng ngân ở mốc hiện tên."""
    n = int(dur * sr)
    t = np.arange(n) / sr
    rng = np.random.default_rng(7)
    out = np.zeros(n)
    for f0, r, ph in ((4150, 2.1, 0), (4620, 1.7, .4), (3820, 2.6, .8)):
        nhip = (np.sin(2 * np.pi * (r * t + ph)) > .25) * (0.5 + 0.5 * np.sin(2 * np.pi * 38 * t))
        nhip = np.convolve(nhip, np.ones(240) / 240, "same")
        out += .010 * nhip * np.sin(2 * np.pi * f0 * t) * (.6 + .4 * np.sin(2 * np.pi * .07 * t + ph * 9))
    for f0, a in ((55, .05), (82.4, .035), (110, .028), (130.8, .022), (164.8, .014)):
        out += a * np.sin(2 * np.pi * f0 * t + rng.random() * 6) * (.7 + .3 * np.sin(2 * np.pi * .05 * t + f0))
    for c in cu:
        s = t - c
        env = np.where(s > 0, np.exp(-np.clip(s, 0, None) / 1.3) * np.clip(s / .015, 0, 1), 0)
        for f0, a in ((110, .20), (220, .10), (329.6, .07), (440, .05)):
            out += a * env * np.sin(2 * np.pi * f0 * np.clip(s, 0, None))
    fade = np.clip(t / 1.2, 0, 1) * np.clip((dur - t) / 1.5, 0, 1)
    return (np.clip(out * fade, -1, 1) * 32767).astype("<i2").tobytes()


def main():
    cfg = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    dur, C = cfg["het"], cfg["canh"]
    anh = {c["anh"]: None for c in C}
    for c in C:
        anh[c["anh"]] = Canh(c["anh"], c.get("cat"))
    PD = [(a, b, cat(lop_phu_de(s))) for a, b, s in cfg["phu_de"]]
    THE = [(x, cat(lop_ten(x) if "ten" in x else lop_tien(x))) for x in cfg["the"]]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    toi = 1 - .38 * np.clip(((xx / W - .5) ** 2 * 1.5 + (yy / H - .5) ** 2 * 1.9) * 1.9, 0, 1)      # tối góc
    toi *= 1 - .45 * np.clip((yy / H - .80) / .20, 0, 1)                                              # nền tối cho phụ đề
    toi = cv2.merge([toi] * 3).astype(np.float32)

    def ve(t):
        i = max(k for k, c in enumerate(C) if c["t"] <= t + 1e-6)

        def cc(k):
            t0, t1 = C[k]["t"], (C[k + 1]["t"] if k + 1 < len(C) else dur)
            return anh[C[k]["anh"]].khung((t - t0) / max(.1, t1 + TAN - t0), C[k].get("kieu", 0))
        fr = cc(i)
        a = ease((t - C[i]["t"]) / TAN)
        if i and a < 1:
            fr = cv2.addWeighted(cc(i - 1), 1 - a, fr, a, 0)
        fr = cv2.multiply(fr, toi, dtype=cv2.CV_8U)
        for x, l in THE:
            k = ease((t - x["t0"]) / .35) * ease((x["t1"] - t) / .35)
            dat(fr, l, k, int(18 * (1 - ease((t - x["t0"]) / .35))))
        for t0, t1, l in PD:
            if t0 <= t < t1:
                dat(fr, l, 1)
        den = ease(t / .7) * ease((dur - t) / 1.0)
        return fr if den >= 1 else (fr * den).astype(np.uint8)

    if sys.argv[2] == "still":
        for s in sys.argv[3].split(","):
            cv2.imwrite(str(Path(sys.argv[1]).with_name(f"khung_{float(s):05.1f}.jpg")), ve(float(s)), [1, 92])
        return
    ra = Path(sys.argv[2])
    tam = ra.with_suffix(".nen.raw")
    tam.write_bytes(am_nen(dur, [x["t0"] for x in cfg["the"] if "ten" in x]))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", str(ROOT / cfg["giong"]), "-f", "s16le", "-ar", "48000", "-ac", "1", "-i", str(tam),
                          "-filter_complex", f"[1:a]atrim=0:{cfg['het_giong']},apad=whole_dur={dur}[v];[v][2:a]amix=2:duration=first:normalize=0,"
                          "loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[a]",
                          "-map", "0:v", "-map", "[a]", "-t", str(dur), "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(ra)], stdin=subprocess.PIPE)
    for n in range(int(dur * FPS)):
        p.stdin.write(ve(n / FPS).tobytes())
    p.stdin.close()
    assert p.wait() == 0
    tam.unlink()
    print(ra, dur, "giây")


if __name__ == "__main__":
    main()
