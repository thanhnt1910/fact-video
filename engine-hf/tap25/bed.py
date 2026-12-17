#!/usr/bin/env python3
# Nền âm thanh + tiếng động theo cảnh cho tập 25 (không có tiếng đàn gảy).
import json, subprocess, sys, os
import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter
HERE = os.path.dirname(os.path.abspath(__file__))
SR = 44100
T = json.load(open(os.path.join(HERE, 'timing.json')))
TOTAL, LEAD = T['total'], T['lead']
N = int(SR * TOTAL)
rng = np.random.default_rng(11)
lp = lambda x, a: lfilter([a], [1, -(1 - a)], x)
voice_mp3 = os.path.join(HERE, 'assets/voice.mp3')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', voice_mp3, '-ac', '1', '-ar', str(SR), '/tmp/hf/_v.wav'], check=True)
_, v = wavfile.read('/tmp/hf/_v.wav'); v = v.astype(float) / 32768
voice = np.zeros(N); a0 = int(LEAD * SR); k = min(len(v), N - a0); voice[a0:a0 + k] = v[:k]
env = lp(np.abs(voice), .0008); env = env / max(1e-6, np.percentile(env, 95)); duck = 1 - .6 * np.clip(env * 1.6, 0, 1)

def put(buf, y, t0, g=1.0):
    i = int(t0 * SR)
    if i < 0 or i >= N: return
    n = min(len(y), N - i); buf[i:i + n] += g * y[:n]
def fade(n, a=.01, r=.08):
    x = np.ones(n); na = max(1, int(a * SR)); nr = max(1, int(r * SR)); x[:na] = np.linspace(0, 1, na); x[-nr:] = np.linspace(1, 0, nr); return x
def noise(d, a=.2): return lp(rng.standard_normal(int(SR * d)), a)
def thud(f=70, d=.35):
    t = np.arange(int(SR * d)) / SR; return np.sin(2 * np.pi * (f + 60 * np.exp(-t * 30)) * t) * np.exp(-t * 12)
def knock(d=.12):
    t = np.arange(int(SR * d)) / SR; return (np.sin(2 * np.pi * 190 * t) + .5 * np.sin(2 * np.pi * 380 * t)) * np.exp(-t * 40)
def clink(f=2300, d=.5):
    t = np.arange(int(SR * d)) / SR; return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.76 * t)) * np.exp(-t * 9)
def whoosh(d=.5):
    n = int(SR * d); y = (lp(rng.standard_normal(n), .25) - lp(rng.standard_normal(n), .03)) * np.sin(np.pi * np.arange(n) / n) ** 2; return y / np.abs(y).max()
def crackle(buf, t0, d, g):
    for _ in range(int(d * 9)):
        tt = t0 + rng.uniform(0, d); n = int(SR * rng.uniform(.004, .02))
        put(buf, rng.standard_normal(n) * np.exp(-np.arange(n) / n * 6), tt, g * rng.uniform(.3, 1))

t = np.arange(N) / SR
bed = np.zeros(N)
# nền: hai nốt trầm kéo dài rất nhỏ + gió
pad = (np.sin(2 * np.pi * 110 * t) * (.6 + .4 * np.sin(2 * np.pi * .07 * t)) + .6 * np.sin(2 * np.pi * 164.8 * t + 1) * (.6 + .4 * np.sin(2 * np.pi * .05 * t + 2)) + .3 * np.sin(2 * np.pi * 220 * t) * (.5 + .5 * np.sin(2 * np.pi * .03 * t)))
bed += .018 * pad
w = lp(rng.standard_normal(N), .012); w /= np.abs(w).max(); bed += .05 * w * (.6 + .4 * np.sin(2 * np.pi * .09 * t))
bed *= np.minimum(1, np.minimum(t / 1.5, (TOTAL - t) / 3))
bed *= duck
sf = np.zeros(N)
water = lp(rng.standard_normal(N), .08)
for r, a, d, name in T['plan']:
    b = a + d
    if name in ('s_aerial', 's_figure_field', 's_old_field', 's_end_comment'):
        pass  # gió đã có ở nền
    elif name == 's_plot_gold':
        put(sf, knock(), a + 1.45, .5); put(sf, knock(.1), a + 1.62, .25)
    elif name == 's_plot_to_altar':
        put(sf, whoosh(.6), a + d * .4, .22)
    elif name in ('s_altar_unlit', 's_ghost_beside', 's_ghost_shoulder', 's_bowl_drop', 's_ghost_shield', 's_incense_first', 's_old_altar', 's_two_arrows', 's_feast_to_stick', 's_three_altars', 's_nhang_light', 's_plot_sign_lamp'):
        crackle(sf, a, d, .05)
        if name == 's_bowl_drop':
            put(sf, clink(900, .6), a + 1.05, .35); put(sf, clink(1300, .5), a + 1.2, .2)
        if name == 's_nhang_light':
            put(sf, whoosh(.35), a + 1.15, .25)
        if name == 's_two_arrows':
            put(sf, whoosh(.5), a + .4, .25); put(sf, whoosh(.5), a + .65, .25)
    elif name == 's_four_events':
        for kk in range(4): put(sf, knock(), a + .2 + kk * (d - .6) / 4, .3)
    elif name == 's_smoke_to_plot':
        put(sf, whoosh(.9), a + .3, .25); put(sf, knock(), a + 2.2, .3)
    elif name == 's_ground_open':
        n = int(SR * d); y = lp(rng.standard_normal(n), .02) * fade(n, .3, .4); put(sf, y / np.abs(y).max(), a, .5)
    elif name == 's_dig':
        n = int(SR * d); y = lp(rng.standard_normal(n), .03) * fade(n, .2, .4); put(sf, y / np.abs(y).max(), a, .4); put(sf, thud(55, .5), a + d * .55, .5)
    elif name == 's_boat_count':
        for kk in range(14): put(sf, clink(1800 + 90 * (kk % 5), .25), a + .3 + kk * d * .7 / 14, .12)
    elif name == 's_boat_river':
        n = int(SR * d); y = water[:n] * fade(n, .4, .4); put(sf, y / np.abs(y).max(), a, .35)
    elif name == 's_items_glow':
        for kk in range(12): put(sf, clink(1500 + 140 * (kk % 6), .7), a + .2 + kk * d * .6 / 12, .1)
    elif name == 's_boat_to_seal':
        put(sf, whoosh(.5), a + 1.45, .3); put(sf, thud(60, .6), a + 1.85, .85); put(sf, knock(.2), a + 1.85, .5)
    elif name == 's_north_book':
        put(sf, whoosh(.6), a + .2, .25); put(sf, thud(80, .3), a + 1.65, .4)
    elif name == 's_house_q':
        for kk in range(3): put(sf, knock(), a + .3 + kk * .5, .2)
        put(sf, clink(1600, .6), a + d * .5, .2)
    elif name == 's_end_comment':
        put(sf, clink(1400, .5), a + .4, .3)
mix = bed * 1.0 + sf * duck * .8 + sf * (1 - duck) * .0
mix = bed + sf * (.5 + .5 * duck)
pk = np.abs(mix).max(); mix = mix / max(1, pk / .6)
wavfile.write(os.path.join(HERE, 'assets/bed.wav'), SR, (mix * 32767).astype(np.int16))
print('ok bed', round(TOTAL, 1), 's rms', round(float(np.sqrt((mix ** 2).mean())), 4))
