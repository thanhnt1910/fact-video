"""TokiFlowTimer demo v2: user's anime background + rain on glass, sakura petals, lamp glow, glowing timer."""
import json, math, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

CFG = json.load(open(sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].endswith(".json") else "demo.json"))
if CFG.get("renderer") == "kw":                      # kiểu kawaii: bộ dựng riêng
    import runpy; runpy.run_path("render_kw.py", run_name="__main__"); sys.exit()
W, H, FPS = 1920, 1080, 30
D = CFG["duration_sec"]; T0 = CFG["intro_sec"] + CFG["countdown_from"]; T1 = T0 + D
TOTAL = T1 + CFG["outro_sec"]
import os
FONT_LOCAL = "fonts/NotoSansJP-{}-subset.otf"          # subset of Noto Sans CJK JP (SIL OFL)
FONT_SYS = "/usr/share/fonts/opentype/noto/NotoSansCJK-{}.ttc"
def font(w, s):
    if os.path.exists(FONT_LOCAL.format(w)): return ImageFont.truetype(FONT_LOCAL.format(w), s)
    return ImageFont.truetype(FONT_SYS.format(w), s, index=0)
def ramp(t, a, b): return min(1.0, max(0.0, (t - a) / (b - a)))
def fade_win(t, a, b, f=0.4): return min(ramp(t, a, a + f), 1 - ramp(t, b - f, b))
def ease_out(x): return 1 - (1 - x) ** 3
rng = np.random.default_rng(5)

# ---------------- scene (from config; defaults = rainy-night room of the 60-min video) ----
SC = {"bg": "bg_src.png", "mask": "win_mask.png", "effect": "rain", "rain_hue": True,
      "petals": True, "lamp": [272, 519], "lamp_r": 380, "dark": 0.38}
SC.update(CFG.get("scene", {}))

# ---------------- background + baked loop (effect + lamp breathing, seamless) ----
src = Image.open(SC["bg"]).convert("RGB")
S = W / src.width
bg = src.resize((W, round(src.height * S)), Image.LANCZOS)
bg = bg.crop((0, (bg.height - H) // 2, W, (bg.height - H) // 2 + H)) if bg.height >= H else bg.resize((W, H), Image.LANCZOS)
bgf = np.asarray(bg, np.float32)
WIN = Image.open(SC["mask"]).convert("L")
m = np.asarray(WIN, np.float32) / 255
if SC["effect"] == "rain" and SC.get("rain_hue"):          # rain only over the blue glass
    r, g, b = bgf[..., 0], bgf[..., 1], bgf[..., 2]
    m = m * ((b > r + 25) & (b > g + 15)).astype(np.float32)
mask = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)), np.float32)[..., None] / 255
ys_, xs_ = np.nonzero(m > 0.5)
MY0, MY1 = (int(ys_.min()), int(ys_.max())) if len(ys_) else (0, H)
MX0, MX1 = (int(xs_.min()), int(xs_.max())) if len(xs_) else (0, W)

yy, xx = np.mgrid[0:H, 0:W]
if SC.get("lamp"):
    dist = np.sqrt((xx - SC["lamp"][0]) ** 2 + (yy - SC["lamp"][1]) ** 2)
    glow = (np.clip(1 - dist / SC["lamp_r"], 0, 1) ** 2)[..., None] * np.array([255, 180, 100], np.float32)
else:
    glow = np.zeros((H, W, 1), np.float32)
DC = SC.get("dark_c", [960, 520, 760, 330])
cv = np.clip(1 - np.sqrt(((xx - DC[0]) / DC[2]) ** 2 + ((yy - DC[1]) / DC[3]) ** 2), 0, 1) ** 1.5
base = bgf * (1 - SC["dark"] * cv[..., None])       # soft darkening behind the clock

if SC["effect"] == "rain":
    LOOP = 120; n = 650
    xs = rng.uniform(0, W + 100, n); ys = rng.uniform(0, H, n)
    ks = rng.integers(2, 5, n)                     # whole wraps per loop -> seamless
    ln = rng.uniform(16, 40, n); al = rng.integers(40, 100, n)
elif SC["effect"] in ("mist", "snowroom"):
    LOOP = 1; n = 0
    def _tile_noise(gw, gh, seed):
        r = np.random.default_rng(seed).random((gh, gw))
        big = np.tile(r, (1, 3))                              # wrap horizontally
        im = Image.fromarray((big * 255).astype(np.uint8)).resize((W * 3, H), Image.BICUBIC)
        return np.asarray(im.filter(ImageFilter.GaussianBlur(18)), np.float32)[:, W:2 * W] / 255
    fog = 0.55 * _tile_noise(12, 7, 1) + 0.3 * _tile_noise(24, 14, 2) + 0.15 * _tile_noise(48, 27, 3)
    fog = np.clip((fog - 0.35) / 0.4, 0, 1)
    band = np.exp(-((np.arange(H) - SC.get("mist_y", 500)) / SC.get("mist_h", 85)) ** 2)[:, None]
    FOG = (fog * band * SC.get("mist_a", 0.5) + 0.04)[..., None] * mask    # alpha, inside window only
    FOGC = np.array(SC.get("fog_c", [238, 240, 236]), np.float32)
    if SC.get("life"):
        # second, low ground fog over the rice field (moves the other way)
        fog2 = 0.6 * _tile_noise(10, 6, 7) + 0.4 * _tile_noise(22, 12, 8)
        fog2 = np.clip((fog2 - 0.38) / 0.4, 0, 1)
        band2 = np.exp(-((np.arange(H) - SC.get("fog2_y", 640)) / SC.get("fog2_h", 90)) ** 2)[:, None]
        FOG2 = (fog2 * band2 * SC.get("fog2_a", 0.4))[..., None] * mask
        # drifting light cloud patches in the sky
        cl = 0.6 * _tile_noise(6, 3, 21) + 0.4 * _tile_noise(14, 6, 22)
        cl = np.clip((cl - 0.45) / 0.3, 0, 1)
        bandc = np.clip(1 - np.abs(np.arange(H) - 150) / 150, 0, 1)[:, None]
        CLOUD = (cl * bandc * SC.get("cloud_a", 0.4))[..., None] * mask
        CLOUDC = np.array([255, 244, 232], np.float32)
else:                                              # snow
    LOOP = 240; n = 420
    span = MY1 - MY0 + 40
    xs = rng.uniform(MX0 - 40, MX1 + 40, n); ys = rng.uniform(0, span, n)
    ks = rng.choice([1, 1, 1, 2], n)
    sz = np.where(ks == 2, rng.uniform(2.2, 3.6, n), rng.uniform(1.2, 2.4, n))
    al = rng.integers(150, 240, n); amp = rng.uniform(4, 14, n)
    mm = rng.integers(1, 3, n); ph = rng.uniform(0, 2 * np.pi, n)
print("baking loop…", file=sys.stderr)
LOOPF = []
for f in range(LOOP):
    lay = Image.new("L", (W, H), 0); d = ImageDraw.Draw(lay)
    for i in range(n):
        if SC["effect"] == "rain":
            y = (ys[i] + ks[i] * (H + 60) * f / LOOP) % (H + 60) - 50
            x = xs[i] - (y + 50) * 0.05
            d.line([(x, y), (x - ln[i] * 0.05, y + ln[i])], fill=int(al[i]), width=2)
        else:
            y = MY0 - 20 + (ys[i] + ks[i] * span * f / LOOP) % span
            x = xs[i] + amp[i] * math.sin(2 * math.pi * mm[i] * f / LOOP + ph[i])
            d.ellipse([x - sz[i], y - sz[i], x + sz[i], y + sz[i]], fill=int(al[i]))
    if SC["effect"] == "snow":
        lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    fx = np.asarray(lay, np.float32)[..., None] / 255 * mask
    k = 0.11 + 0.035 * math.sin(2 * math.pi * f / LOOP) + 0.01 * math.sin(2 * math.pi * f * 7 / LOOP)
    col = np.array([200, 215, 255] if SC["effect"] == "rain" else [245, 248, 255], np.float32)
    fr = base + fx * (col - base) * 0.9 + glow * k
    LOOPF.append(Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)))

# ---------------- sakura petals (procedural, no repetition needed) ----------
NP = 22
P = dict(x0=rng.uniform(1350, 2050, NP), per=rng.uniform(12, 20, NP), ph=rng.uniform(0, 1, NP),
         drift=rng.uniform(250, 650, NP), sway=rng.uniform(10, 30, NP), sw=rng.uniform(0.4, 0.9, NP),
         size=rng.uniform(5, 9, NP), spin=rng.uniform(0.6, 1.8, NP), a=rng.uniform(170, 235, NP))
def petal(sz):
    im = Image.new("RGBA", (int(sz * 2.4), int(sz * 2.4)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = im.width / 2
    d.ellipse([c - sz, c - sz * 0.55, c + sz, c + sz * 0.55], fill=(255, 190, 220, 255))
    d.ellipse([c - sz * 0.5, c - sz * 0.25, c + sz * 0.3, c + sz * 0.2], fill=(255, 225, 240, 255))
    return im
PET = [petal(s) for s in P["size"]]
def draw_petals(c, t):
    if not SC.get("petals"): return
    lay = Image.new("RGBA", c.size, (0, 0, 0, 0))
    for i in range(NP):
        u = (t / P["per"][i] + P["ph"][i]) % 1.0
        y = -40 + u * (H + 80)
        x = P["x0"][i] - u * P["drift"][i] + P["sway"][i] * math.sin(2 * math.pi * (t * P["sw"][i] + P["ph"][i]))
        ang = (t * P["spin"][i] * 90 + i * 37) % 360
        flat = 0.35 + 0.65 * abs(math.cos(t * P["spin"][i] + i))
        im = PET[i].resize((PET[i].width, max(2, int(PET[i].height * flat)))).rotate(ang, expand=True)
        a = im.getchannel("A").point(lambda v, k=P["a"][i] / 255: int(v * k)); im.putalpha(a)
        lay.alpha_composite(im, (max(0, int(x - im.width / 2)), max(0, int(y - im.height / 2))))
    lay.putalpha(ImageChops.multiply(lay.getchannel("A"), WIN))   # only behind the glass
    c.alpha_composite(lay)

# ---------------- glowing text --------------------------------------------
def glow_text(s, fnt, col=(255, 255, 255), glow=(60, 170, 255), gr=16, gs=1.0):
    l, t, r_, b_ = fnt.getbbox(s); pad = gr * 3
    im = Image.new("RGBA", (r_ - l + pad * 2, b_ - t + pad * 2), (0, 0, 0, 0))
    txt = Image.new("L", im.size, 0); ImageDraw.Draw(txt).text((pad - l, pad - t), s, font=fnt, fill=255)
    if glow:
        gl = txt.filter(ImageFilter.GaussianBlur(gr)).point(lambda v: min(255, int(v * 1.6 * gs)))
        im.paste(Image.new("RGBA", im.size, glow + (255,)), (0, 0), gl)
    sh = txt.filter(ImageFilter.GaussianBlur(5)).point(lambda v: int(v * 0.5))
    im = Image.alpha_composite(im, Image.merge("RGBA", [Image.new("L", im.size, 5)] * 3 + [sh]))
    im.paste(Image.new("RGBA", im.size, col + (255,)), (0, 0), txt)
    return im

def put(c, im, cx, cy, alpha=1.0, scale=1.0):
    if alpha <= 0.003: return
    if scale != 1.0: im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    if alpha < 1:
        im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
    c.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

F_DIG = font("Bold", 270)
HALO = tuple(SC.get("halo", (40, 160, 255))); HALO_GS = SC.get("halo_gs", None)
DIG = {k: {ch: glow_text(ch, F_DIG, col, gl, 18, SC.get("halo_gs", 0.55)) for ch in "0123456789:"}
       for k, col, gl in [("w", tuple(SC.get("digit_col", (226, 232, 245))), tuple(SC.get("halo", (30, 110, 200)))), ("o", tuple(SC.get("digit_col_warm", (240, 222, 204))), tuple(SC.get("halo_warm", (200, 120, 70))))]}
CELL = max(DIG["w"][c].width for c in "0123456789") - 86
COLON = DIG["w"][":"].width - 124
import functools
@functools.lru_cache(maxsize=4)
def clock(sec, warm):
    s = f"{sec // 60:02d}:{sec % 60:02d}"; g = DIG["o" if warm else "w"]
    im = Image.new("RGBA", (CELL * 4 + COLON + 120, g["0"].height), (0, 0, 0, 0)); x = 60
    for ch in s:
        cw = COLON if ch == ":" else CELL; gi = g[ch]
        im.alpha_composite(gi, (int(x + cw / 2 - gi.width / 2), 0)); x += cw
    return im

LABEL = glow_text(CFG["label"], font("Bold", 64), tuple(SC.get("digit_col", (215, 222, 238))), glow=tuple(SC.get("halo", (30, 110, 200))), gr=10, gs=SC.get("label_gs", 0.4))
HL = tuple(SC["halo"]) if "halo" in SC else None
INTRO = glow_text(CFG["intro_text"], font("Bold", 76), glow=HL or (60, 170, 255), gr=12, gs=0.9 if HL else 0.7)
CDN = {k: glow_text(str(k), font("Bold", 340), glow=HL or (60, 170, 255), gr=22) for k in (1, 2, 3)}
END = glow_text(CFG["end_text"], font("Bold", 220), glow=HL or (255, 160, 200), gr=20)
ENDSUB = glow_text(CFG["end_sub"], font("Medium", 56), glow=HL or (255, 160, 200), gr=8, gs=0.9 if HL else 0.5)
LOGO = glow_text("トキフロータイマー", font("Bold", 44), glow=tuple(SC.get("halo", (40, 120, 255))), gr=8, gs=SC.get("label_gs", 0.5))
ICON = Image.open("logo_icon.png").convert("RGBA").resize((150, 150), Image.LANCZOS) if SC.get("logo_icon") else None
LOGO2 = glow_text("TokiFlowTimer", font("Medium", 24), glow=None)
WARN = glow_text(CFG["warnings"][0]["text"], font("Bold", 46), glow=(255, 160, 200), gr=8, gs=0.5)

def label_with_lines(c, cy, a):
    ov = Image.new("RGBA", c.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    hw = LABEL.width / 2 - 20
    for sgn in (-1, 1):
        x0 = 960 + sgn * (hw + 30); x1 = 960 + sgn * (hw + 200)
        d.line([(min(x0, x1), cy), (max(x0, x1), cy)], fill=(230, 240, 255, int(200 * a)), width=3)
    c.alpha_composite(ov); put(c, LABEL, 960, cy, a)

def bar(c, frac, a):
    X0, Y0 = 960 - 500, SC.get("bar_y", 790) - 40                      # local canvas origin
    ov = Image.new("RGBA", (1000, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    hw = SC.get("bar_half", 470); x0, x1, y = 500 - hw, 500 + hw, 40
    d.rounded_rectangle([x0 - 4, y - 14, x1 + 4, y + 14], 14, outline=(150, 210, 255, int(200 * a)), width=3, fill=(10, 20, 60, int(120 * a)))
    if frac > 0:
        xe = max(x0 + 22, x0 + 6 + (x1 - x0 - 12) * frac)
        gl = Image.new("RGBA", ov.size, (0, 0, 0, 0))
        ImageDraw.Draw(gl).rounded_rectangle([x0 + 2, y - 12, xe + 4, y + 12], 12, fill=(40, 180, 255, int(170 * a)))
        ov.alpha_composite(gl.filter(ImageFilter.GaussianBlur(10)))
        d = ImageDraw.Draw(ov)
        d.rounded_rectangle([x0 + 6, y - 8, xe, y + 8], 8, fill=(70, 200, 255, int(255 * a)))
        d.rounded_rectangle([x0 + 10, y - 6, xe - 4, y - 1], 2, fill=(200, 240, 255, int(160 * a)))
    c.alpha_composite(ov, (X0, Y0))

def background(i, t):
    if SC["effect"] == "snowroom":
        return snowroom(t)
    if SC["effect"] != "mist":
        return LOOPF[i % LOOP].convert("RGBA")
    sh = int(t * SC.get("mist_speed", 14)) % W
    y0, y1, x0, x1 = MY0, MY1 + 1, MX0, MX1 + 1
    reg = BASE_NP[y0:y1, x0:x1]
    if SC.get("life"):
        # wind through the rice: rows shift sideways, stronger near the bottom of the field
        gy0 = SC.get("grass_y", 520)
        rows = np.arange(y0, y1)
        amp = np.clip((rows - gy0) / 200.0, 0, 1) * SC.get("grass_amp", 5.0)
        dx = amp * np.sin(2 * np.pi * (rows / 70.0 - t / 5.0)) + 0.5 * amp * np.sin(2 * np.pi * (rows / 33.0 - t / 3.1))
        cols = np.clip(np.arange(x0, x1)[None, :] + np.round(dx)[:, None].astype(int), 0, W - 1)
        warped = BASE_NP[rows[:, None], cols]
        m_ = mask[y0:y1, x0:x1]
        reg = reg * (1 - m_) + warped * m_
        # sun brightness breathing, slowly
        reg = reg * (1 + SC.get("sun_amp", 0.03) * math.sin(2 * math.pi * t / 22.0))
        c1 = np.roll(CLOUD, int(t * SC.get("cloud_speed", 9)) % W, axis=1)[y0:y1, x0:x1]
        reg = reg + c1 * (CLOUDC - reg)
        a2 = np.roll(FOG2, (-int(t * SC.get("fog2_speed", 16))) % W, axis=1)[y0:y1, x0:x1]
        reg = reg + a2 * (FOGC - reg)
    a = np.roll(FOG, sh, axis=1)[y0:y1, x0:x1]
    out = BASE_NP.copy(); out[y0:y1, x0:x1] = reg + a * (FOGC - reg)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")

# ---------------- birds + tea steam (life mode) ----------------------------
def draw_life(c, t):
    if not SC.get("life"): return
    lay = Image.new("RGBA", (W, 360), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)   # sky strip y 0..360
    for k, (per, ph, y0b, sz) in enumerate([] if SC.get("no_birds") else ([(52, 0.10, 150, 15), (52, 0.16, 180, 11), (71, 0.55, 110, 13), (71, 0.60, 140, 10)])):
        u = ((t / per + ph) % 1.0) / 0.42              # visible only for ~42% of the cycle
        if u > 1: continue
        x = MX1 - 20 - u * (MX1 - MX0 - 40)
        y = y0b + 28 * math.sin(2 * math.pi * u * 1.3 + k) + 40 * u
        w = math.sin(t * 6.5 + k * 1.7)                # wing flap
        d.line([(x - sz, y - sz * 0.5 * w - 1), (x, y + 1), (x + sz, y - sz * 0.5 * w - 1)], fill=(72, 82, 96, 190), width=2)
    lay.putalpha(ImageChops.multiply(lay.getchannel("A"), WIN.crop((0, 0, W, 360))))
    c.alpha_composite(lay, (0, 0))
    # steam from the cup (small blurred layer, drawn over the painted steam)
    sx, sy, sw_, sh_ = SC.get("steam", [1405, 706, 60, 150])
    st = Image.new("RGBA", (sw_ * 2, sh_ + 40), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    for k in range(6):
        u = (t / 7.0 + k / 6.0) % 1.0
        x = sw_ + 8 * math.sin(2 * math.pi * (u * 1.4 + k * 0.17)) + 14 * u
        y = sh_ + 20 - u * sh_
        r = 7 + 15 * u
        al = int(SC.get("steam_a", 120) * math.sin(math.pi * min(1, u * 1.15)) ** 1.5)
        sd.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, al))
    st = st.filter(ImageFilter.GaussianBlur(7))
    c.alpha_composite(st, (sx - sw_, sy - sh_ - 20))

BASE_NP = np.asarray(LOOPF[0], np.float32)

# ======================= snowy tatami room ("snowroom") =======================
if SC["effect"] == "snowroom":
    import cv2
    _r = np.random.default_rng(77)
    BX0, BY0, BX1, BY1 = MX0, MY0, MX1 + 1, MY1 + 1; BW, BH = BX1 - BX0, BY1 - BY0
    SNOW = [dict(n=210, v=24, sz=(0.9, 1.7), al=(110, 185), sw=(2, 7), f=(0.15, 0.4)),
            dict(n=75, v=58, sz=(2.2, 3.5), al=(205, 245), sw=(6, 18), f=(0.2, 0.5))]
    for L in SNOW:
        n_ = L["n"]
        L.update(x=_r.uniform(0, BW + 80, n_), y=_r.uniform(0, BH + 30, n_), sz_=_r.uniform(*L["sz"], n_),
                 al_=_r.integers(*L["al"], n_), sw_=_r.uniform(*L["sw"], n_), f_=_r.uniform(*L["f"], n_), ph=_r.uniform(0, 6.28, n_))
    PUFF_PTS = SC.get("puffs", [[1650, 150], [1710, 300], [1625, 420], [1745, 480], [1180, 110], [1330, 240]])
    PUFF_T = SC.get("puff_period", 37.0)
    LANT = SC.get("lantern", [585, 126]); LR = SC.get("lantern_r", 380)
    _d = np.sqrt((xx - LANT[0]) ** 2 + ((yy - LANT[1]) * 1.1) ** 2)
    GL = (np.clip(1 - _d / LR, 0, 1) ** 2)[..., None] * np.array([255, 190, 110], np.float32)
    CAT = SC.get("cat", [1250, 800, 1800, 1045])
    _cw, _ch = CAT[2] - CAT[0], CAT[3] - CAT[1]
    _fy = np.clip(np.minimum(np.arange(_ch), np.arange(_ch)[::-1]) / 14.0, 0, 1)[:, None]
    _fx = np.clip(np.minimum(np.arange(_cw), np.arange(_cw)[::-1]) / 14.0, 0, 1)[None, :]
    CATF = (_fy * _fx)[..., None].astype(np.float32)
    # sway profile for the pine branches in the right pane (and a tiny bit for the tops of centre pines)
    _xs = np.arange(BX0, BX1)[None, :]; _ys = np.arange(BY0, BY1)[:, None]
    SWAY = (np.where(_xs >= 1545, 1.0, 0.0) * np.clip(_ys / 250.0, 0.25, 1) * (_ys < 600)
            + np.where(_xs < 1545, 0.22, 0.0) * (_ys < 250)).astype(np.float32)
    DUST = dict(x=_r.uniform(-1, 1, 26), y=_r.uniform(0, 1, 26), ph=_r.uniform(0, 6.28, 26), sp=_r.uniform(5, 10, 26), sz=_r.uniform(1.3, 2.6, 26))

def snowroom(t):
    out = BASE_NP.copy()
    # cat breathing: region scaled slightly about its bottom centre, feathered back in
    x0, y0, x1, y1 = CAT
    a = 0.0055 + 0.0055 * math.sin(2 * math.pi * t / 4.2)
    reg0 = out[y0:y1, x0:x1]
    nh, nw = int(round(_ch * (1 + a))), int(round(_cw * (1 + a * 0.35)))
    sc = cv2.resize(reg0, (nw, nh), interpolation=cv2.INTER_LINEAR)[nh - _ch:, (nw - _cw) // 2:(nw - _cw) // 2 + _cw]
    out[y0:y1, x0:x1] = reg0 * (1 - CATF) + sc * CATF
    # lantern glow breathing
    k = 0.075 + 0.04 * math.sin(2 * math.pi * t / 9.0) + 0.012 * math.sin(2 * math.pi * t / 2.7 + 1.0)
    out += GL * k
    reg = out[BY0:BY1, BX0:BX1]
    m_ = mask[BY0:BY1, BX0:BX1]
    # branches / pines swaying in the wind
    dx = SWAY * (SC.get("sway", 2.6) * np.sin(2 * np.pi * (t / 7.0 + _ys / 320.0)) + 0.8 * np.sin(2 * np.pi * (t / 3.3 + _ys / 140.0)))
    cols = np.clip(_xs + np.round(dx).astype(int), 0, W - 1)
    warped = BASE_NP[_ys, cols]
    reg = reg * (1 - m_) + warped * m_
    # low mist
    sh = int(t * SC.get("mist_speed", 12)) % W
    af = np.roll(FOG, sh, axis=1)[BY0:BY1, BX0:BX1]
    reg = reg + af * (FOGC - reg)
    # falling snow (two depth layers) + puffs shaken off the branches
    lay = Image.new("L", (BW, BH), 0); d = ImageDraw.Draw(lay)
    for L in SNOW:
        yy_ = (L["y"] + L["v"] * t) % (BH + 30) - 15
        xx_ = (L["x"] - 9.0 * t + L["sw_"] * np.sin(2 * np.pi * L["f_"] * t + L["ph"])) % (BW + 80) - 40
        for x, y, r_, al_ in zip(xx_, yy_, L["sz_"], L["al_"]):
            d.ellipse([x - r_, y - r_, x + r_, y + r_], fill=int(al_))
    pk = int((t - 14.0) // PUFF_T) if t >= 14.0 else -1
    if pk >= 0:
        tau = (t - 14.0) - pk * PUFF_T
        if tau < 3.0:
            pts = [PUFF_PTS[(pk + j) % len(PUFF_PTS)] for j in range(2)]
            pr = np.random.default_rng(1000 + pk)
            fade = 1 - tau / 3.0
            for (px, py) in pts:
                bx, by = px - BX0, py - BY0
                for _ in range(26):
                    vx, vy0, s0 = pr.uniform(-22, 22), pr.uniform(-10, 8), pr.uniform(1.4, 2.8)
                    x = bx + pr.uniform(-18, 18) + vx * tau; y = by + pr.uniform(-8, 8) + vy0 * tau + 0.5 * 48 * tau * tau
                    d.ellipse([x - s0, y - s0, x + s0, y + s0], fill=int(230 * fade))
                pf = Image.new("L", (BW, BH), 0)
                ImageDraw.Draw(pf).ellipse([bx - 14 - 12 * tau, by - 10 - 8 * tau, bx + 14 + 12 * tau, by + 10 + 8 * tau], fill=int(70 * fade))
                lay = ImageChops.lighter(lay, pf.filter(ImageFilter.GaussianBlur(6)))
    lay = lay.filter(ImageFilter.GaussianBlur(0.55))
    fx = np.asarray(lay, np.float32)[..., None] / 255 * m_
    reg = reg + fx * (np.array([246, 249, 255], np.float32) - reg) * 0.95
    out[BY0:BY1, BX0:BX1] = reg
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")

def draw_dust(c, t):
    if SC["effect"] != "snowroom": return
    lay = Image.new("RGBA", (500, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(26):
        u = (DUST["y"][i] - t * DUST["sp"][i] / 420.0) % 1.0
        x = 250 + DUST["x"][i] * 210 + 14 * math.sin(2 * math.pi * (t * 0.11 + DUST["ph"][i]))
        y = 30 + u * 370
        tw = 0.55 + 0.45 * math.sin(2 * math.pi * (t * 0.23 + DUST["ph"][i]))
        edge = math.sin(math.pi * u)
        r_ = DUST["sz"][i]
        d.ellipse([x - r_, y - r_, x + r_, y + r_], fill=(255, 232, 175, int(150 * tw * edge)))
    lay = lay.filter(ImageFilter.GaussianBlur(0.6))
    c.alpha_composite(lay, (LANT[0] - 250 + 10, LANT[1] - 40))

def frame(i):
    t = i / FPS
    c = background(i, t)
    draw_petals(c, t)
    draw_life(c, t)
    draw_dust(c, t)
    if ICON is not None: c.alpha_composite(ICON, (88, 21))
    put(c, LOGO, 270 + LOGO.width / 2 - 24, 96, 0.95)
    put(c, INTRO, 960, 500, fade_win(t, 0.4, CFG["intro_sec"], 0.5))
    for k, num in enumerate((3, 2, 1)):
        a0 = CFG["intro_sec"] + k
        if a0 <= t < a0 + 1:
            p = t - a0
            put(c, CDN[num], 960, 480, 1 - ramp(p, 0.6, 0.98), 1.25 - 0.25 * ease_out(min(1, p / 0.35)))
    ui = Image.new("RGBA", c.size, (0, 0, 0, 0))
    pa = ramp(t, T0 - 0.25, T0 + 0.25)
    if pa > 0:
        if t < T1 + 0.7:
            rem = max(0, math.ceil(D - (t - T0) - 1e-9)) if t >= T0 else D
            a = pa * (1 - ramp(t, T1 + 0.4, T1 + 0.7))
            put(ui, clock(rem, rem <= CFG["tick_last_sec"]), 960, 470, a * 0.92)
            label_with_lines(ui, 665, a)
            bar(ui, min(1, max(0, (t - T0) / D)), a)
        else:
            a = ramp(t, T1 + 0.7, T1 + 1.1)
            put(ui, END, 960, 470, a, 1.08 - 0.08 * ease_out(min(1, (t - T1 - 0.7) / 0.5)))
            put(ui, ENDSUB, 960, 660, ramp(t, T1 + 1.1, T1 + 1.6))
    if SC.get("ui"):
        ux, uy, us = SC["ui"]; bx = (200, 300, 1720, 880)
        cr = ui.crop(bx); cr = cr.resize((int(cr.width * us), int(cr.height * us)), Image.LANCZOS)
        ui = Image.new("RGBA", c.size, (0, 0, 0, 0)); ui.alpha_composite(cr, (int(ux - 760 * us), int(uy - 290 * us)))
    if SC.get("ui_panel"):                       # frosted dark card behind the timer block
        bb = ui.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
        if bb:
            px0, py0, px1, py1 = max(0, bb[0] - 26), max(0, bb[1] - 18), min(W, bb[2] + 26), min(H, bb[3] + 18)
            reg_ = c.crop((px0, py0, px1, py1)).filter(ImageFilter.GaussianBlur(9))
            reg_ = Image.blend(reg_, Image.new("RGBA", reg_.size, (22, 26, 40, 255)), SC.get("panel_a", 0.42))
            mk = Image.new("L", reg_.size, 0); ImageDraw.Draw(mk).rounded_rectangle([0, 0, reg_.width - 1, reg_.height - 1], 26, fill=255)
            pa_ = ramp(t, T0 - 0.25, T0 + 0.25) * (1 - ramp(t, T1 + 0.4, T1 + 0.7)) if t < T1 + 0.7 else 0
            mk = mk.point(lambda v: int(v * pa_))
            c.paste(reg_, (px0, py0), mk)
    c.alpha_composite(ui)
    WR = CFG["warnings"][0]["remaining"]; wa = fade_win(t, T1 - WR, T1 - WR + 4.0, 0.4)
    if wa > 0:
        ov = Image.new("RGBA", c.size, (0, 0, 0, 0)); hw = WARN.width / 2 - 30
        ImageDraw.Draw(ov).rounded_rectangle([960 - hw - 20, 862, 960 + hw + 20, 932], 35, fill=(15, 15, 50, int(170 * wa)), outline=(255, 170, 210, int(200 * wa)), width=2)
        c.alpha_composite(ov); put(c, WARN, 960, 896, wa)
    out = c.convert("RGB")
    fade = min(ramp(t, 0, 0.8), 1 - ramp(t, TOTAL - 1.5, TOTAL))
    return out if fade >= 1 else Image.blend(Image.new("RGB", out.size), out, fade)

if __name__ == "__main__":
    if "--preview" in sys.argv:
        for ts in [1.5, 3.25, 20.4, 37.0, 63.2, 69.0]:
            frame(int(ts * FPS)).save(f"p2_{ts:05.1f}.png")
        sys.exit()
    nfr = int(round(TOTAL * FPS))
    a0, a1, outname = 0, nfr, "v2_tmp.mp4"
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
