"""TokiFlowTimer kawaii: ảnh vẽ phẳng dễ thương + đồng hồ to chữ tròn dày. Gọi từ render2.py khi config có "renderer": "kw".
Hiệu ứng: tuyết rơi hai lớp, đèn lồng sáng nhấp nhô, cô bé và Shiba thở nhẹ, đồng hồ nhún nhẹ mỗi giây."""
import json, math, os, subprocess, sys, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

CFG = json.load(open(sys.argv[1]))
W, H, FPS = 1920, 1080, 30
D = CFG["duration_sec"]; T0 = CFG["intro_sec"] + CFG["countdown_from"]; T1 = T0 + D
TOTAL = T1 + CFG["outro_sec"]
SC = CFG["scene"]
FONT = "fonts/MochiyPopOne-subset.ttf"
def font(s): return ImageFont.truetype(FONT, s)
def ramp(t, a, b): return min(1.0, max(0.0, (t - a) / (b - a)))
def fade_win(t, a, b, f=0.4): return min(ramp(t, a, a + f), 1 - ramp(t, b - f, b))
def ease_out(x): return 1 - (1 - x) ** 3

BROWN = (122, 74, 66)
CY = SC.get("clock_y", 300)

# ---------------- nền ----------------
src = Image.open(SC["bg"]).convert("RGB")
im = src.resize((W, round(src.height * W / src.width)), Image.LANCZOS)
y0 = (im.height - H) // 2
im = im.crop((0, y0, W, y0 + H))
Y0 = y0
BASE = np.asarray(im, np.float32)
EFF = set(SC.get("effects", ["snow", "lantern", "breath"]))

# quầng sáng mờ phía sau đồng hồ (làm sẵn vào nền)
G = Image.new("L", (W, H), 0)
ImageDraw.Draw(G).ellipse((W // 2 - 520, CY - 215, W // 2 + 520, CY + 245), fill=int(255 * 0.47))
G = np.asarray(G.filter(ImageFilter.GaussianBlur(60)), np.float32)[..., None] / 255
BASE = BASE * (1 - G) + np.array([255, 240, 245], np.float32) * G

# đèn lồng: mặt nạ vùng cam sáng (loại trừ chú Shiba), quầng sáng thêm vào
r_, g_, b_ = BASE[..., 0], BASE[..., 1], BASE[..., 2]
warm = ((r_ > 215) & (r_ - b_ > 70) & (g_ > 140) & (g_ < 225)).astype(np.float32)
DOG = SC.get("dog", [985, 880, 1175, 1065])
warm[DOG[1]:DOG[3], DOG[0]:DOG[2]] = 0
warm[:330] = 0
wm = Image.fromarray((warm * 255).astype(np.uint8))
WARM_CORE = np.asarray(wm.filter(ImageFilter.GaussianBlur(1.2)), np.float32)[..., None] / 255
WARM_HALO = np.asarray(wm.filter(ImageFilter.GaussianBlur(14)), np.float32)[..., None] / 255
WCOL = np.array([255, 205, 130], np.float32)
XPH = (np.arange(W, dtype=np.float32)[None, :, None]) / 170.0

# vùng "thở": (hộp x0,y0,x1,y1, biên độ, chu kỳ, pha)
BREATH = [(SC.get("girl", [1170, 725, 1320, 1060]), 0.008, 4.6, 0.0)] + ([(DOG, 0.010, 3.2, 1.3)] if "dog" in SC else [])
def _feather(w, h, f=14):
    fy = np.clip(np.minimum(np.arange(h), np.arange(h)[::-1]) / f, 0, 1)[:, None]
    fx = np.clip(np.minimum(np.arange(w), np.arange(w)[::-1]) / f, 0, 1)[None, :]
    return (fy * fx)[..., None].astype(np.float32)
FEATH = [_feather(b[0][2] - b[0][0], b[0][3] - b[0][1]) for b in BREATH]

# ---- hiệu ứng cho cảnh ga tàu quê ----
_r, _g, _b = BASE[..., 0], BASE[..., 1], BASE[..., 2]
_yy = np.arange(H)[:, None]
GRASS = ((_g > _b + 60) & (_r > 150) & (_g > 170) & (_yy > 740) & (_yy < 1010)).astype(np.float32)
LEAFM = ((_g > _r + 8) & (_g > _b + 70) & (_yy < 340) & (np.arange(W)[None, :] < 600)).astype(np.float32)
PAVE = ((np.max(BASE, axis=2) - np.min(BASE, axis=2) < 38) & (_r > 150) & (_yy > 880) & (np.arange(W)[None, :] > 860)).astype(np.float32)
GRASS_F = np.asarray(Image.fromarray((GRASS * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)), np.float32)[..., None] / 255
LEAF_F = np.asarray(Image.fromarray((LEAFM * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0)), np.float32)[..., None] / 255
PAVE_F = np.asarray(Image.fromarray((PAVE * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4)), np.float32)[..., None] / 255
SKYM = (((_b > _g + 20) & (_b > 200)) | (np.minimum(np.minimum(_r, _g), _b) > 215)) & (_yy < 330)
SKY_F = np.asarray(Image.fromarray((SKYM * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2)), np.float32)[..., None] / 255
_cols = np.arange(W)[None, :]
_rows = np.arange(H)[:, None]

def _cloud_sprite(w, h, seed):
    rr = np.random.default_rng(seed)
    S = 3
    im_ = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im_)
    base_y = int(h * 0.72) * S
    n = 6
    for k in range(n):
        cx = int((0.15 + 0.7 * k / (n - 1)) * w * S); r = int(rr.uniform(0.22, 0.34) * h * S * (1.25 if 1 <= k <= n - 2 else 0.9))
        d.ellipse([cx - r, base_y - r * 1.3, cx + r, base_y + r * 0.7], fill=(250, 252, 255, 255))
    d.rectangle([0, base_y + int(0.2 * h * S), w * S, h * S], fill=(0, 0, 0, 0))
    a_ = np.asarray(im_, np.float32)
    ys_ = np.arange(h * S)[:, None] / (h * S)
    shade = np.clip((ys_ - 0.55) / 0.35, 0, 1)[..., None] * np.array([40, 30, 14], np.float32)   # bóng xanh nhạt phía dưới
    a_[..., :3] = a_[..., :3] - shade
    out_ = Image.fromarray(np.clip(a_, 0, 255).astype(np.uint8)).resize((w, h), Image.LANCZOS)
    al = out_.getchannel("A").point(lambda v: int(v * 0.9))
    out_.putalpha(al)
    return out_.filter(ImageFilter.GaussianBlur(0.8))
CLOUDS = [dict(sp=_cloud_sprite(w, h, sd), x0=x0, y=y, v=v) for (w, h, sd, x0, y, v) in
          [(340, 110, 1, 200, 70, 6.5), (260, 90, 2, 1150, 190, 5.0), (420, 120, 3, 1700, 40, 7.5), (300, 95, 4, 700, 15, 5.8)]]
LEAVES = [dict(x0=170, y0=220, T=21.0, off=0.0, sz=16), dict(x0=330, y0=250, T=27.0, off=9.0, sz=13), dict(x0=80, y0=300, T=24.0, off=15.0, sz=14)]
BIRD_T, BIRD_DUR = 83.0, 26.0

# tuyết
rng = np.random.default_rng(7)
LAYERS = [dict(n=170, v=26, sz=(1.2, 2.2), al=(120, 190), sw=(3, 9), f=(0.12, 0.35)),
          dict(n=60, v=62, sz=(3.0, 5.0), al=(200, 245), sw=(8, 22), f=(0.15, 0.4))]
for L in LAYERS:
    n = L["n"]
    L.update(x=rng.uniform(0, W + 100, n), y=rng.uniform(0, H + 40, n), sz_=rng.uniform(*L["sz"], n),
             al_=rng.integers(*L["al"], n), sw_=rng.uniform(*L["sw"], n), f_=rng.uniform(*L["f"], n), ph=rng.uniform(0, 6.28, n))

def background(t):
    out = BASE.copy()
    if "clouds" in EFF:                         # mây phẳng trôi chậm, vẽ trước (dưới đồng hồ, dưới cây)
        cl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for C in CLOUDS:
            x = (C["x0"] + C["v"] * t) % (W + 600) - 400
            cl.alpha_composite(C["sp"], (int(x), int(C["y"] + 6 * math.sin(2 * math.pi * t / 40.0 + C["x0"]))))
        ca = np.asarray(cl, np.float32); al = ca[..., 3:4] / 255 * SKY_F
        out = out * (1 - al) + ca[..., :3] * al
    if "grass" in EFF:                          # lúa đung đưa
        amp = np.clip((_rows - 740) / 260.0, 0.3, 1.0) * SC.get("grass_amp", 5.0)
        dx = amp * np.sin(2 * np.pi * (_rows / 90.0 - t / 4.5 + _cols / 700.0)) + 0.4 * amp * np.sin(2 * np.pi * (_rows / 37.0 - t / 2.7))
        cc = np.clip(_cols + np.round(dx).astype(int), 0, W - 1)
        warped = BASE[_rows, cc]
        out = out * (1 - GRASS_F) + warped * GRASS_F
    if "leaves" in EFF:                         # tán lá lay nhẹ
        dx = 2.4 * np.sin(2 * np.pi * (t / 5.5 + _rows / 160.0)) + 0.9 * np.sin(2 * np.pi * (t / 2.9 + _cols / 120.0))
        cc = np.clip(_cols + np.round(dx).astype(int), 0, W - 1)
        warped = BASE[_rows, cc]
        out = out * (1 - LEAF_F) + warped * LEAF_F
    if "dapple" in EFF:                         # đốm nắng trên sân ga lung linh
        wv = 6.0 * np.sin(2 * math.pi * (t / 11.0 + _cols / 260.0 - _rows / 190.0))[..., None] + 3.0 * math.sin(2 * math.pi * t / 7.0)
        out = out + wv * PAVE_F
    for (bx, amp, per, ph), fe in zip(BREATH, FEATH):
        x0, y0_, x1, y1 = bx; w, h = x1 - x0, y1 - y0_
        a = amp * (1 + math.sin(2 * math.pi * t / per + ph)) / 2
        nh, nw = int(round(h * (1 + a))), int(round(w * (1 + a * 0.35)))
        reg0 = out[y0_:y1, x0:x1]
        sc = np.asarray(Image.fromarray(np.clip(reg0, 0, 255).astype(np.uint8)).resize((nw, nh), Image.BILINEAR), np.float32)
        sc = sc[nh - h:, (nw - w) // 2:(nw - w) // 2 + w]
        out[y0_:y1, x0:x1] = reg0 * (1 - fe) + sc * fe
    if "lantern" in EFF:
        k = 0.10 + 0.07 * np.sin(2 * math.pi * t / 5.5 + XPH)
        out += (WARM_HALO * 0.55 + WARM_CORE * 0.35) * k * (WCOL - out) * 0.9
    if "snow" in EFF:
        lay = Image.new("L", (W, H), 0); d = ImageDraw.Draw(lay)
        for L in LAYERS:
            yy = (L["y"] + L["v"] * t) % (H + 40) - 20
            xx = (L["x"] - 10.0 * t + L["sw_"] * np.sin(2 * np.pi * L["f_"] * t + L["ph"])) % (W + 100) - 50
            for x, y, r, al in zip(xx, yy, L["sz_"], L["al_"]):
                d.ellipse([x - r, y - r, x + r, y + r], fill=int(al))
        lay = lay.filter(ImageFilter.GaussianBlur(0.7))
        fx = np.asarray(lay, np.float32)[..., None] / 255
        out = out + fx * (np.array([252, 253, 255], np.float32) - out) * 0.95
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    if "leaves" in EFF or "birds" in EFF:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        if "leaves" in EFF:                     # vài chiếc lá rơi
            for Lf in LEAVES:
                p = ((t + Lf["off"]) % Lf["T"]) / Lf["T"]
                x = Lf["x0"] + 520 * p + 40 * math.sin(2 * math.pi * p * 3)
                y = Lf["y0"] + 760 * p
                if y > 1000: continue
                ang = 2 * math.pi * p * 2.2; sz = Lf["sz"]; al = int(255 * min(1, p * 8) * min(1, (1 - p) * 8))
                pts = []
                for u in np.linspace(0, 2 * math.pi, 14, endpoint=False):
                    rx, ry = sz * math.cos(u), sz * 0.45 * math.sin(u)
                    pts.append((x + rx * math.cos(ang) - ry * math.sin(ang), y + rx * math.sin(ang) + ry * math.cos(ang)))
                d.polygon(pts, fill=(178, 208, 72, al), outline=(110, 140, 50, al))
        if "birds" in EFF:                      # hai chú chim nhỏ bay ngang trời xa
            tt = t % BIRD_T
            if tt < BIRD_DUR:
                p = tt / BIRD_DUR
                for k, (dx_, dy_) in enumerate([(0, 0), (70, 22)]):
                    x = W + 60 - (W + 160) * p + dx_; y = 58 + 14 * math.sin(2 * math.pi * p * 2 + k) + dy_
                    fl = 7 * math.sin(2 * math.pi * (t * 1.6 + k * 0.3)); sz = 16
                    d.line([(x - sz, y - 6 + fl), (x, y), (x + sz, y - 6 + fl)], fill=(70, 84, 106, 210), width=3, joint="curve")
        img.alpha_composite(ov)
    return img

# ---------------- chữ ----------------
def glyph(s, fnt, fill, stroke, sw, shadow=True):
    l, t, r, b = fnt.getbbox(s, stroke_width=sw); pad = 24
    im_ = Image.new("RGBA", (r - l + pad * 2, b - t + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im_)
    if shadow: d.text((pad - l + 4, pad - t + 9), s, font=fnt, fill=BROWN + (95,), stroke_width=sw, stroke_fill=BROWN + (95,))
    d.text((pad - l, pad - t), s, font=fnt, fill=fill + (255,), stroke_width=sw, stroke_fill=stroke + (255,))
    return im_

def put(c, im_, cx, cy, alpha=1.0, scale=1.0):
    if alpha <= 0.003: return
    if scale != 1.0: im_ = im_.resize((max(1, int(im_.width * scale)), max(1, int(im_.height * scale))), Image.LANCZOS)
    if alpha < 1:
        im_ = im_.copy(); im_.putalpha(im_.getchannel("A").point(lambda v: int(v * alpha)))
    c.alpha_composite(im_, (int(cx - im_.width / 2), int(cy - im_.height / 2)))

F_DIG = font(250)
HURRY = (190, 84, 98)
DIG = {k: {ch: glyph(ch, F_DIG, (255, 255, 255), st, 14) for ch in "0123456789:"} for k, st in (("n", BROWN), ("h", HURRY))}
CELL = max(DIG["n"][c].width for c in "0123456789") - 48
COLON = DIG["n"][":"].width - 40

@functools.lru_cache(maxsize=4)
def clock(sec, hurry):
    s = f"{sec // 60:02d}:{sec % 60:02d}"; g = DIG["h" if hurry else "n"]
    im_ = Image.new("RGBA", (CELL * 4 + COLON + 80, g["0"].height), (0, 0, 0, 0)); x = 40
    for ch in s:
        cw = COLON if ch == ":" else CELL; gi = g[ch]
        im_.alpha_composite(gi, (int(x + cw / 2 - gi.width / 2), 0)); x += cw
    return im_

LABEL = glyph(CFG["label"], font(52), (255, 255, 255), BROWN, 6, shadow=False)
INTRO = glyph(CFG["intro_text"], font(78), (255, 255, 255), BROWN, 8)
CDN = {k: glyph(str(k), font(340), (255, 255, 255), BROWN, 16) for k in (1, 2, 3)}
END = glyph(CFG["end_text"], font(210), (255, 255, 255), BROWN, 14)
ENDSUB = glyph(CFG["end_sub"], font(60), (255, 255, 255), BROWN, 7)
WARN = glyph(CFG["warnings"][0]["text"], font(48), (255, 255, 255), BROWN, 6, shadow=False)
LOGO = glyph("トキフロータイマー", font(40), (255, 255, 255), BROWN, 5, shadow=False)
ICON = Image.open("logo_icon.png").convert("RGBA").resize((120, 120), Image.LANCZOS)

def put_logo(c):                      # logo góc trên bên phải, mờ, không chữ
    put(c, ICON, W - 44 - 60, 34 + 60, 0.55)

BAR_W = 380
def bar(c, frac, a, cy):
    ov = Image.new("RGBA", (1000, 60), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    x0, x1, y = 500 - BAR_W, 500 + BAR_W, 30
    d.rounded_rectangle([x0, y - 13, x1, y + 13], 13, fill=(255, 255, 255, int(205 * a)), outline=BROWN + (int(255 * a),), width=5)
    if frac > 0:
        xe = max(x0 + 26, x0 + (x1 - x0) * frac)
        d.rounded_rectangle([x0, y - 13, xe, y + 13], 13, fill=(255, 170, 185, int(255 * a)), outline=BROWN + (int(255 * a),), width=5)
    c.alpha_composite(ov, (460, cy - 30))

def frame(i):
    t = i / FPS
    c = background(t)
    put_logo(c)
    put(c, INTRO, 960, CY, fade_win(t, 0.4, CFG["intro_sec"], 0.5))
    for k, num in enumerate((3, 2, 1)):
        a0 = CFG["intro_sec"] + k
        if a0 <= t < a0 + 1:
            p = t - a0
            put(c, CDN[num], 960, CY, 1 - ramp(p, 0.6, 0.98), 1.2 - 0.2 * ease_out(min(1, p / 0.35)))
    pa = ramp(t, T0 - 0.25, T0 + 0.25)
    if pa > 0:
        if t < T1 + 0.7:
            rem = max(0, math.ceil(D - (t - T0) - 1e-9)) if t >= T0 else D
            a = pa * (1 - ramp(t, T1 + 0.4, T1 + 0.7))
            ph = (t - T0) % 1.0 if t >= T0 else 1.0
            pop = 1.0 + 0.035 * math.sin(math.pi * ramp(ph, 0, 0.22)) * (1 - ramp(ph, 0.22, 0.3)) if ph < 0.3 else 1.0
            ck = clock(rem, rem <= CFG["tick_last_sec"])
            put(c, ck, 960, CY, a, pop)
            put(c, LABEL, 960, CY - 155 - 40, a)
            bar(c, min(1, max(0, (t - T0) / D)), a, CY + 175)
        else:
            a = ramp(t, T1 + 0.7, T1 + 1.1)
            put(c, END, 960, CY, a, 1.08 - 0.08 * ease_out(min(1, (t - T1 - 0.7) / 0.5)))
            put(c, ENDSUB, 960, CY + 190, ramp(t, T1 + 1.1, T1 + 1.6))
    WR = CFG["warnings"][0]["remaining"]; wa = fade_win(t, T1 - WR, T1 - WR + 4.0, 0.4)
    if wa > 0:
        ov = Image.new("RGBA", c.size, (0, 0, 0, 0)); hw = WARN.width / 2 - 30
        ImageDraw.Draw(ov).rounded_rectangle([960 - hw - 28, CY + 215, 960 + hw + 28, CY + 285], 35, fill=(255, 200, 210, int(225 * wa)), outline=BROWN + (int(255 * wa),), width=5)
        c.alpha_composite(ov); put(c, WARN, 960, CY + 250, wa)
    out = c.convert("RGB")
    fade = min(ramp(t, 0, 0.8), 1 - ramp(t, TOTAL - 1.5, TOTAL))
    return out if fade >= 1 else Image.blend(Image.new("RGB", out.size), out, fade)

if __name__ == "__main__":
    if "--preview" in sys.argv:
        for ts in [1.5, 3.25, 20.4, 37.0, 63.2, 69.0]:
            frame(int(ts * FPS)).save(f"/tmp/kw_{ts:05.1f}.png")
        sys.exit()
    nfr = int(round(TOTAL * FPS))
    a0, a1, outname = 0, nfr, "kw_tmp.mp4"
    if "--part" in sys.argv:
        k, K = map(int, sys.argv[sys.argv.index("--part") + 1].split("/"))
        per = (nfr + K - 1) // K; a0, a1 = k * per, min(nfr, (k + 1) * per)
        outname = sys.argv[sys.argv.index("--out") + 1]
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                          "-pix_fmt", "yuv420p", outname], stdin=subprocess.PIPE)
    for i in range(a0, a1):
        p.stdin.write(frame(i).tobytes())
        if i % 3000 == 0: print(f"{i}/{a1}", file=sys.stderr, flush=True)
    p.stdin.close(); sys.exit(p.wait())
