"""Trộn âm thanh tập 1: giọng đọc + tiếng động (nhạc nền chỉ khi chọn kiểu), tất cả tự tạo bằng code (không vướng bản quyền).
python xom_no_code/am_thanh.py <giọng.mp3> <ra.wav> [độ dài giây=441] [piano|day|khong]      (tập 1, mốc ghi sẵn)
python xom_no_code/am_thanh.py <giọng.mp3> <ra.wav> <tapN_tieng.json>                          (từ tập 2, mốc do "dung.js <tapN.js> tieng" suy ra từ cảnh)"""
import json, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000
rng = np.random.default_rng(93)
TAP = json.load(open(sys.argv[3])) if len(sys.argv) > 3 and sys.argv[3].endswith('.json') else None
giong, ra, DAI = sys.argv[1], sys.argv[2], TAP['dai'] if TAP else float(sys.argv[3]) if len(sys.argv) > 3 else 441
N = int(DAI * SR)
v = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", giong, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], check=True, capture_output=True).stdout, np.float32)
v = np.pad(v[:N], (0, max(0, N - len(v)))).astype(np.float64)
nen, dong = np.zeros(N), np.zeros(N)
loc = lambda x, a, b=None: sosfilt(butter(2, [a, b] if b else a, "band" if b else "low", fs=SR, output="sos"), x)
db = lambda x: 10 ** (x / 20)


def dat(kenh, t, x, g=1.0):
    i = max(0, int(t * SR)); j = min(N, i + len(x))
    if j > i: kenh[i:j] += g * x[:j - i]


def vien(n, a=.8, b=.8):                                                    # mờ vào, mờ ra
    e = np.ones(n); a, b = min(int(a * SR), n // 2), min(int(b * SR), n // 2)
    e[:a] = np.linspace(0, 1, a); e[n - b:] = np.linspace(1, 0, b); return e


def chuan(x): return x / (np.sqrt((x ** 2).mean()) + 1e-9)


def nen_doan(a, b, tao, g, m=.8):
    n = int((b - a) * SR); dat(nen, a, chuan(tao(n)) * vien(n, m, m), db(g))


def de(n):
    t = np.arange(n) / SR; x = np.zeros(n)
    for f, r, p in ((4300, 2.1, 0), (4720, 1.6, .4), (3900, 2.7, .7)):
        x += np.sin(2 * np.pi * f * t) * (((t * r + p) % 1) < .42) * (.5 + .5 * np.sin(2 * np.pi * 31 * t))
    return loc(x, 2500, 6500) + .25 * loc(rng.standard_normal(n), 120, 500)
def pho(n): return loc(np.cumsum(rng.standard_normal(n)) * .002, 60, 400) * 3 + .3 * loc(rng.standard_normal(n), 300, 1600)
def ve(n):
    t = np.arange(n) / SR; return loc(rng.standard_normal(n), 3600, 6200) * (.6 + .4 * np.sin(2 * np.pi * .35 * t)) * (.7 + .3 * np.sin(2 * np.pi * 90 * t))
def mua(n): return loc(rng.standard_normal(n), 500, 7000) + .5 * loc(rng.standard_normal(n), 100, 600)
def may_no(f):
    def h(n):
        t = np.arange(n) / SR; ff = f * (1 + .04 * np.sin(2 * np.pi * .31 * t)); ph = np.cumsum(ff) / SR
        return loc(np.sign(np.sin(2 * np.pi * ph)) * .5 + np.sin(4 * np.pi * ph) + .3 * rng.standard_normal(n), 40, 700)
    return h
def may_khau(n):
    t = np.arange(n) / SR; return loc(rng.standard_normal(n), 900, 3500) * np.exp(-((t * 14) % 1) * 7) * ((t % 2.6) < 1.9) + .25 * loc(rng.standard_normal(n), 90, 300)
def chim(n):
    x = np.zeros(n)
    for _ in range(int(n / SR * 1.6)):
        i = rng.integers(0, max(1, n - SR // 2)); f = rng.uniform(2400, 3800)
        for k in range(rng.integers(2, 5)):
            m = int(.09 * SR); tt = np.arange(m) / SR; q = i + k * int(.13 * SR)
            if q + m < n: x[q:q + m] += np.sin(2 * np.pi * (f + 5000 * tt * (1 if k % 2 else -1)) * tt) * np.hanning(m)
    return x + .05 * loc(rng.standard_normal(n), 200, 900)


NEN1 = ((0, 38, de, -45), (169, 208, de, -46), (226, 231, de, -47), (240, 247, de, -47), (252, 260, de, -47), (304, 320, de, -47), (371.8, 377.2, de, -45), (384, 396, de, -49), (403, 404.8, de, -46), (416, 419, de, -47), (427.9, 431.5, de, -48),
                   (38, 44.4, chim, -44), (44.4, 59.4, pho, -40), (44.4, 48.2, may_no(62), -42), (52.2, 59.4, may_no(58), -42), (62, 67.1, may_khau, -41), (147.8, 154.8, may_khau, -45), (86.2, 87.9, may_no(66), -40), (86.2, 102.3, pho, -42), (89.3, 100.4, ve, -46),
                   (130.5, 135, pho, -41), (132.6, 135, may_no(70), -41), (140.8, 147, pho, -43), (326.2, 332.2, may_no(48), -42), (335.6, 341.5, may_no(74), -39), (335.6, 341.5, pho, -41), (349.1, 354, mua, -34), (354, 357.8, pho, -44), (366, 371.8, may_no(56), -43), (404.8, 410.5, chim, -42))
if TAP:                                                                      # mốc suy ra từ cảnh
    LOAI = {'de': de, 'pho': pho, 've': ve, 'mua': mua, 'chim': chim, 'may_khau': may_khau}
    NEN1 = [(a, b, may_no(float(h[2:])) if h.startswith('xe') else LOAI[h], g) for a, b, h, g in TAP['nen']]
for a, b, h, g in NEN1:
    nen_doan(a, b, h, g, min(.8, (b - a) / 4))


def chuong(f, d=.9): t = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * 2.01 * f * t)) * np.exp(-t * 6) * np.minimum(1, t * 400)
def ting(t, g=-25): dat(dong, t, chuong(1175), db(g)); dat(dong, t + .11, chuong(1568), db(g))
def rung(t, k=2):
    for i in range(k):
        n = int(.42 * SR); tt = np.arange(n) / SR; dat(dong, t + i * .6, loc(np.sign(np.sin(2 * np.pi * 155 * tt)) + .3 * rng.standard_normal(n), 100, 900) * vien(n, .02, .05), db(-27))
def cham(t, g=-22): n = int(.05 * SR); tt = np.arange(n) / SR; dat(dong, t, (np.sin(2 * np.pi * 900 * tt) + .6 * rng.standard_normal(n)) * np.exp(-tt * 130), db(g))
def tram(t, g=-15, f=46): n = int(2.6 * SR); tt = np.arange(n) / SR; dat(dong, t, np.sin(2 * np.pi * (f * tt + 14 * (1 - np.exp(-tt * 9)) / 9)) * np.exp(-tt * 1.9) * np.minimum(1, tt * 120), db(g))
def vut(t, g=-28): n = int(.6 * SR); tt = np.linspace(0, 1, n); dat(dong, t, loc(rng.standard_normal(n), 500, 4000) * np.sin(np.pi * tt) ** 2, db(g))
def bup(t, f=620, g=-26): n = int(.12 * SR); tt = np.arange(n) / SR; dat(dong, t, np.sin(2 * np.pi * (f * tt + 1800 * tt ** 2)) * np.exp(-tt * 28), db(g))


def coi(t, g=-17): n = int(1.3 * SR); tt = np.arange(n) / SR; dat(dong, t, loc(sum(np.sign(np.sin(2 * np.pi * f * tt)) for f in (277, 349, 415)), 200, 1500) * vien(n, .03, .25) * .5, db(g))
def go_cua(t, k=3):
    for i in range(k): n = int(.18 * SR); tt = np.arange(n) / SR; dat(dong, t + i * .34, (np.sin(2 * np.pi * 120 * tt) + .5 * loc(rng.standard_normal(n), 200, 1200)) * np.exp(-tt * 34), db(-15))
def chuong_dt(t, k=2):
    for i in range(k): n = int(.9 * SR); tt = np.arange(n) / SR; dat(dong, t + i * 1.5, (np.sin(2 * np.pi * 620 * tt) + np.sin(2 * np.pi * 780 * tt)) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 18 * tt))) * vien(n, .01, .08), db(-31))
def tut(t, k=3):
    for i in range(k): n = int(.5 * SR); tt = np.arange(n) / SR; dat(dong, t + i * 1.0, np.sin(2 * np.pi * 425 * tt) * vien(n, .01, .02), db(-30))
def tim_dap(t, k=5):
    for i in range(k):
        for q, f, h in ((0, 52, -16), (.26, 47, -19)): n = int(.3 * SR); tt = np.arange(n) / SR; dat(dong, t + i * .8 + q, np.sin(2 * np.pi * f * tt) * np.exp(-tt * 16), db(h))
def khep_cua(t): n = int(.5 * SR); tt = np.arange(n) / SR; dat(dong, t, loc(rng.standard_normal(n), 60, 700) * np.exp(-tt * 18), db(-19)); cham(t + .16, -24)
def sot_giay(t): n = int(.5 * SR); tt = np.linspace(0, 1, n); dat(dong, t, loc(rng.standard_normal(n), 1800, 7000) * np.sin(np.pi * tt) ** 2 * (.6 + .4 * np.sin(60 * tt)), db(-32))

def giot(t, g=-19): n = int(.22 * SR); tt = np.arange(n) / SR; dat(dong, t, (np.sin(2 * np.pi * (760 * tt + 2600 * tt ** 2)) * np.exp(-tt * 20) + .35 * np.sin(2 * np.pi * 1900 * tt) * np.exp(-tt * 70)), db(g))


if TAP:
    DONG = dict(giot=giot, ting=ting, rung=rung, cham=cham, tram=tram, vut=vut, bup=bup, coi=coi, go_cua=go_cua, chuong_dt=chuong_dt, tut=tut, tim_dap=tim_dap, khep_cua=khep_cua, sot_giay=sot_giay)
    for ten, t0, *th in TAP["dong"]: DONG[ten](t0, *th)
else:
    ting(14.3); tram(19.8, -19); rung(242.0); ting(243.2, -24); rung(377.0); rung(390.95, 1); ting(401.62, -30); tram(401.7, -12); tram(432.3, -13, 40)
    for x in (6.7, 8.6, 110.2, 249.9, 274.0, 284.7, 287.9, 291.8, 359.4, 363.5): bup(x, 420, -27)
    for x in (183.0, 183.6, 184.2, 184.7, 190.4, 191.6, 192.8, 193.8, 216.3, 264.2, 265.3, 266.2, 267.8, 308.8, 312.0, 312.9, 378.4, 381.4, 424.8, 425.7): bup(x)
    for x in (147.05, 211.0, 213.2, 215.6, 231.0, 432.25): cham(x)
    for i in range(18): cham(35.0 + i * .072, -36)
    for i in range(10): cham(213.7 + i * .143, -34)
    for x in (210.5, 212.6): cham(x, -20); cham(x + .07, -22)
    vut(420.6); vut(301.9, -30); tram(302.0, -22, 60); vut(237.4, -30)
    for i in range(6): t0 = 89.6 + i * 1.05; n = int(.3 * SR); tt = np.arange(n) / SR; dat(dong, t0 + .12, loc(rng.standard_normal(n), 80, 900) * np.exp(-tt * 9) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 24 * tt))), db(-24))
    for i in range(4): cham(253 + i * 1.6, -40)

# nhạc nền theo cảm xúc từng cảnh. KIEU: piano | day (dây trầm) | khong (mặc định, chỉ giọng và tiếng động)
KIEU = sys.argv[4] if len(sys.argv) > 4 else "khong"      # chủ kênh chốt: không nhạc nền
NOT = lambda m: 440 * 2 ** ((m - 69) / 12)
CAM_XUC = [(0, 38, "buon"), (38, 86.2, "am"), (89.3, 112, "lo"), (112.3, 140.8, "buon"), (140.8, 178, "buon"), (178, 208, "lo"), (208.2, 240, "cang"), (247, 271.5, "lo"), (271.5, 304, "cang"), (304, 326, "buon"),
           (326.2, 335.6, "am"), (335.6, 371.8, "lo"), (371.8, 384, "buon"), (384, 401.4, "cang"), (404.8, 419.2, "buon"), (419.2, 432.2, "cang"), (433.2, DAI, "buon")]
HOP = {"am": [(48, 55, 64, 67, 71), (45, 52, 60, 64, 67), (41, 48, 57, 60, 64), (43, 50, 59, 62, 67)], "buon": [(45, 52, 60, 64, 71), (41, 48, 57, 60, 67), (38, 45, 53, 57, 64), (40, 47, 55, 59, 66)],
       "lo": [(45, 52, 57, 60, 64), (44, 52, 56, 59, 64)], "cang": [(33, 45, 52, 53, 64), (33, 45, 51, 52, 63)]}
n_v = int(3.2 * SR); vang = rng.standard_normal(n_v) * np.exp(-np.arange(n_v) / SR * 2.0); vang = loc(vang, 200, 3800); vang /= np.sqrt((vang ** 2).sum())


def phim(m, luc=.6, d=5.0):                                                 # một phím piano nỉ, gõ nhẹ
    f = NOT(m); n = int(d * SR); tt = np.arange(n) / SR; y = np.zeros(n)
    for h in range(1, 9):
        fh = f * h * np.sqrt(1 + .0004 * h * h)
        if fh > 6000: break
        y += np.sin(2 * np.pi * fh * tt + h) * h ** (-1.9 + .5 * luc) * (.7 * np.exp(-tt * (1.1 + .45 * h + f / 700)) + .3 * np.exp(-tt * (.35 + .12 * h)))
    go = loc(rng.standard_normal(n), 150, 900) * np.exp(-tt * 90) * .05
    return (y + go) * np.minimum(1, tt / .006) * vien(n, .001, .6) * luc


def day(m, d):                                                              # một bè dây trầm, vào ra rất chậm
    f = NOT(m); n = int(d * SR); tt = np.arange(n) / SR; y = np.zeros(n)
    for k, c in enumerate((-.004, -.0015, .002, .0045)):
        ph = np.cumsum(f * (1 + c + .0016 * np.sin(2 * np.pi * (4.3 + .3 * k) * tt + k))) / SR
        y += sum(np.sin(2 * np.pi * h * ph + k * h) / h ** 1.35 for h in range(1, 7))
    return loc(y, 1500) * vien(n, 2.2, 2.6) / 4


nhac = np.zeros(N)
for a, b, cx in ([] if TAP or KIEU == 'khong' else CAM_XUC):
    H, kenh = HOP[cx], np.zeros(N); O = {"am": 5.2, "buon": 6.4, "lo": 6.4, "cang": 7.0}[cx]; t, k = a + .3, 0
    while t < b - 1.5:
        h = H[k % len(H)]; d = min(O + 2.4, b - t + 1.5)
        if KIEU == "piano" and cx != "cang":
            dat(kenh, t, phim(h[0], .55), 1.1); dat(kenh, t + .02, phim(h[1], .4), .8)
            mau = [(.9, 2), (1.8, 3), (2.7, 4), (3.9, 3)] if cx == "am" else [(1.3, 2), (2.6, 4), (4.3, 3)] if cx == "buon" else [(2.1, 3), (3.4, 2)]
            for q, (dt, i) in enumerate(mau):
                if t + dt < b - .8 and not (k % 4 == 3 and q == len(mau) - 1): dat(kenh, t + dt + rng.uniform(-.03, .03), phim(h[i] + (12 if cx != "lo" and q == 1 and k % 2 else 0), rng.uniform(.34, .5)), .9)
            dat(kenh, t, day(h[0], d), .10)
        elif KIEU == "day" or (KIEU == "piano" and cx == "cang"):
            for i, g_ in ((0, .9), (1, .7), (2, .45), (3, .35)): dat(kenh, t, day(h[i], d), g_ * .4)
        if KIEU != "khong" and cx == "cang":                                # nhịp tim
            for q in np.arange(0, O, 1.75):
                if t + q < b - .6: dat(kenh, t + q, np.sin(2 * np.pi * 52 * np.arange(int(.3 * SR)) / SR) * np.exp(-np.arange(int(.3 * SR)) / SR * 16), .9); dat(kenh, t + q + .3, np.sin(2 * np.pi * 47 * np.arange(int(.3 * SR)) / SR) * np.exp(-np.arange(int(.3 * SR)) / SR * 18), .6)
        t += O; k += 1
    if np.any(kenh):
        i0, i1 = int(a * SR), min(N, int((b + 3) * SR)); s = kenh[i0:i1]; s = s + .8 * fftconvolve(s, vang)[:len(s)]
        nhac[i0:i1] += chuan(s) * vien(len(s), .8, 3.0) * db({"am": -34, "buon": -33.5, "lo": -36, "cang": -34}[cx])
nhac *= vien(N, .5, 2)
tt = np.arange(N) / SR
# giọng cất lên thì nền tự nhỏ lại 6 dB
k = SR // 50; bao = np.sqrt((v[:N // k * k].reshape(-1, k) ** 2).mean(1)); bao = np.convolve(np.minimum(1, bao / .03), np.ones(20) / 20, "same")
ha = np.interp(np.arange(N), np.arange(len(bao)) * k, 1 - .45 * bao)
y = v + (nhac + nen) * ha + dong * np.sqrt(ha)
y = np.tanh(y * 1.02 / .9) * .9 if np.abs(y).max() > .9 else y
print("đỉnh", round(20 * np.log10(np.abs(y).max()), 1), "| nền so với giọng (dB):", round(20 * np.log10(np.sqrt((((nhac + nen) * ha + dong) ** 2).mean()) / np.sqrt((v ** 2).mean())), 1))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000", "-ac", "2", ra], input=y.astype("<f4").tobytes(), check=True)
