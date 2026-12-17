#!/usr/bin/env python3
# Nền âm thanh + tiếng động theo cảnh cho tập 9 (không có tiếng đàn gảy).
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
def whistle(d=.7, f0=1900, f1=2700):
    n = int(SR * d); tt = np.arange(n) / SR
    f = f0 + (f1 - f0) * np.sin(np.pi * tt / d) ** 1.5 + 40 * np.sin(2 * np.pi * 9 * tt)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) + .15 * np.sin(2 * ph)) * np.sin(np.pi * tt / d) ** .6 * (1 + .03 * lp(rng.standard_normal(n), .3))
def hiss(d=1.0):
    n = int(SR * d); y = (lp(rng.standard_normal(n), .6) - lp(rng.standard_normal(n), .2)) * np.sin(np.pi * np.arange(n) / n); return y / np.abs(y).max()
def pop_(d=.12):
    t = np.arange(int(SR * d)) / SR; return np.sin(2 * np.pi * (500 + 900 * np.exp(-t * 30)) * t) * np.exp(-t * 30)
cricket = lambda t0, d, g: [put(sf, np.sin(2 * np.pi * 4300 * np.arange(int(SR * .05)) / SR) * np.hanning(int(SR * .05)), t0 + k * .12, g) for k in range(int(d / .12)) if (k % 6) < 3]
for r, a, d, name in T['plan']:
    if name in ('s_vill_night', 's_ghosts_night', 's_quiet_far', 's_ask_house'): cricket(a, d, .035)
    if name == 's_whistle_wave': put(sf, whistle(.8), a + .3, .55)
    if name == 's_call_in': put(sf, whistle(.7), a + .3, .45); put(sf, whoosh(.8), a + d * .45, .3)
    if name == 's_snake_come': put(sf, whistle(.6), a + .3, .4); put(sf, hiss(1.2), a + d * .4, .3)
    if name in ('s_fear2', 's_low_roof'): put(sf, hiss(1.2), a + .5, .32)
    if name == 's_windows_light':
        for k in range(3): put(sf, pop_(), a + .5 + k * d * .22, .35)
    if name == 's_alert':
        for k in range(3): put(sf, pop_(), a + .3 + k * .35, .35)
    if name == 's_final_wave': put(sf, whistle(.8, 2100, 2900), a + .2, .5)
    if name == 's_four_boxes':
        for k in range(4): put(sf, thud(90, .25), a + .4 + k * d * .17, .35)
    if name in ('s_fear1', 's_fear2', 's_fear3', 's_fear4'): put(sf, thud(60, .5), a + .1, .5); put(sf, whoosh(.5), a + .1, .25)
    if name == 's_fear4': put(sf, thud(50, .6), a + d * .35, .6)
    if name == 's_signal': put(sf, whistle(.5, 2000, 2600), a + .3, .4); put(sf, whistle(.5, 2300, 2900), a + 1.8, .4)
    if name == 's_no_phone': put(sf, whistle(.6), a + .5, .4)
    if name in ('s_wall_cross',): put(sf, whistle(.6), a + .2, .4); put(sf, knock(.1), a + .8, .3); put(sf, knock(.1), a + 1.5, .3)
    if name in ('s_ghosts_night', 's_sick', 's_ghost_warn'): put(sf, whoosh(1.4), a + .3, .16)
    if name == 's_couplet': crackle(sf, a, d, .05)
    if name == 's_scale':
        for k in range(3): put(sf, knock(.12), a + .6 + k * d * .22, .25)
    if name == 's_q_shiver': put(sf, whistle(.5, 2200, 2700), a + .1, .35)
    if name == 's_end_comment': put(sf, clink(1400, .5), a + .4, .3)
mix = bed * 1.0 + sf * duck * .8 + sf * (1 - duck) * .0
mix = bed + sf * (.5 + .5 * duck)
pk = np.abs(mix).max(); mix = mix / max(1, pk / .6)
wavfile.write(os.path.join(HERE, 'assets/bed.wav'), SR, (mix * 32767).astype(np.int16))
print('ok bed', round(TOTAL, 1), 's rms', round(float(np.sqrt((mix ** 2).mean())), 4))
