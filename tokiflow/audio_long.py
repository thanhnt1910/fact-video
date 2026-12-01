"""Long-timer audio: seamless lofi loop (circular build + circular reverb) + start/end SFX, assembled by ffmpeg."""
import json, subprocess, sys, wave
import numpy as np

SR = 48000
CFG = json.load(open(sys.argv[1]))
D = CFG["duration_sec"]; T0 = CFG["intro_sec"] + CFG["countdown_from"]; T1 = T0 + D
TOTAL = T1 + CFG["outro_sec"]
rng = np.random.default_rng(CFG.get("music_seed", 11))
def db(x): return 10 ** (x / 20)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)

def write(name, x):
    x = np.atleast_2d(x.T).T if x.ndim == 1 else x
    if x.ndim == 1 or x.shape[1] == 1: x = np.repeat(x.reshape(-1, 1), 2, 1)
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    with wave.open(name, "wb") as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes(pcm.tobytes())

# ---------------- seamless music loop ---------------------------------------
BPM = 72; beat = 60 / BPM; bar = beat * 4
BARS = 64                                  # 64 bars = 213.3 s, then repeats
L = int(round(BARS * bar * SR))
out = np.zeros((L, 2))
def add(sig, at, pan=0.0, gain=1.0):
    i = int(round(at * SR)) % L
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    st = np.stack([sig * l * gain, sig * r * gain], 1)
    n1 = min(len(sig), L - i)                    # wrap around: seamless loop
    out[i:i + n1] += st[:n1]
    if n1 < len(sig): out[:len(sig) - n1] += st[n1:]
def epiano(f, dur, vel):
    n = int(dur * SR); t = np.arange(n) / SR
    s = (np.sin(2*np.pi*f*t)*np.exp(-t/2.2) + 0.28*np.sin(2*np.pi*2*f*t)*np.exp(-t/0.9)
         + 0.07*np.sin(2*np.pi*3*f*t)*np.exp(-t/0.4) + 0.05*np.sin(2*np.pi*7.1*f*t)*np.exp(-t/0.08))
    s *= np.minimum(1, t/0.006) * (1 + 0.12*np.sin(2*np.pi*4.2*t)) * np.minimum(1, (dur - t)/0.3)
    return s * vel
def bass(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    return (np.sin(2*np.pi*f*t) + 0.15*np.sin(2*np.pi*2*f*t)) * np.minimum(1, t/0.02) * np.exp(-t/1.6) * np.minimum(1, (dur - t)/0.2)
def pad(notes, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(np.sin(2*np.pi*hz(m+12)*t + k) for k, m in enumerate(notes)) / len(notes)
    return s * np.minimum(1, t/1.2) * np.minimum(1, (dur - t)/1.2)

# two progressions alternate every 16 bars for variety
PROGS = [[([53,57,60,64,67],41), ([52,55,59,62,67],40), ([50,53,57,60,64],38), ([48,52,55,59,62],36)],
         [([50,53,57,60,64],38), ([46,50,53,57,60],34), ([48,52,55,59,64],36), ([53,57,60,64,69],41)]]
penta = [65, 67, 69, 72, 74, 77, 79]
last = 3
for b in range(BARS):
    notes, root = PROGS[(b // 16) % 2][b % 4]
    t0 = b * bar
    for k, m in enumerate(notes):
        add(epiano(hz(m), bar * 0.95, 0.5), t0 + k * 0.03, pan=-0.3 + 0.15 * k)
    for k, m in enumerate(notes[1:4]):
        add(epiano(hz(m), beat * 1.4, 0.22), t0 + 2.5 * beat + k * 0.02, pan=0.2)
    add(bass(hz(root), beat * 2.2), t0, gain=0.3)
    add(bass(hz(root + 7), beat * 1.2), t0 + 2.5 * beat, gain=0.15)
    add(pad(notes, bar + 1.0), t0 - 0.5, gain=0.18)
    if b % 16 >= 2:                         # melody rests 2 bars every 16
        for bt in (0.0, 1.5, 3.0):
            if rng.random() < 0.5:
                last = int(np.clip(last + rng.choice([-2, -1, 1, 2]), 0, len(penta) - 1))
                add(epiano(hz(penta[last]), beat * 2.5, 0.32), t0 + bt * beat, pan=0.35)

f = np.fft.rfftfreq(L, 1 / SR)
tone_shape = 1 / (1 + (f / 5000) ** 2) * (1 - 1 / (1 + (f / 35) ** 4))
wet = np.zeros_like(out)
for ch in range(2):                          # circular reverb (FFT length = loop length)
    n = int(2.6 * SR); t = np.arange(n) / SR
    ir = rng.standard_normal(n) * np.exp(-t / 0.9)
    fi = np.fft.rfftfreq(n, 1 / SR)
    ir = np.fft.irfft(np.fft.rfft(ir) / (1 + (fi / 3000) ** 2), n); ir /= np.sqrt(np.sum(ir ** 2))
    irf = np.fft.rfft(ir, L)
    X = np.fft.rfft(out[:, ch])
    wet[:, ch] = np.fft.irfft(X * irf, L)
mix = out + 0.35 * wet
for ch in range(2):
    mix[:, ch] = np.fft.irfft(np.fft.rfft(mix[:, ch]) * tone_shape, L)
mix = mix / np.sqrt(np.mean(mix ** 2)) * db(-22)
write("music_loop.wav", mix)

# ---------------- SFX -------------------------------------------------------
def tone(dur, partials, attack=0.003):
    n = int(dur * SR); t = np.arange(n) / SR
    return sum(a * np.sin(2*np.pi*fr*ratio*t) * np.minimum(1, t/attack) * np.exp(-t/tau) for ratio, a, tau, fr in partials)
def pi_():
    n = int(0.16 * SR); return tone(0.16, [(1,1,0.05,1046.5),(2,0.15,0.03,1046.5)]) * np.minimum(1, (0.16 - np.arange(n)/SR)/0.02)
def pon(): return tone(1.8, [(1,1,0.55,1568),(2,0.35,0.3,1568),(3,0.12,0.2,1568)])
def bell(fr, dur):
    s = tone(dur, [(1,1,1.6,fr),(2.0,0.45,1.0,fr),(3.01,0.25,0.6,fr),(4.2,0.15,0.35,fr),(5.43,0.08,0.25,fr)], 0.002)
    k = int(0.015*SR); s[:k] += rng.standard_normal(k) * np.exp(-np.arange(k)/(0.004*SR)) * 0.15
    return s
def chime():
    E5, C5, D5, G4 = 659.25, 523.25, 587.33, 392.0
    seq = [E5, C5, D5, G4, G4, D5, E5, C5]; step = 0.78
    o = np.zeros(int((step*8 + 0.6 + 3.5) * SR))
    for k, fr in enumerate(seq):
        s = bell(fr, 3.5 if k == 7 else 2.6); i = int((k*step + (0.6 if k >= 4 else 0)) * SR); o[i:i+len(s)] += s
    return o
start = np.zeros(int((T0 + 2) * SR))
for k in range(CFG["countdown_from"]):
    i = int((CFG["intro_sec"] + k) * SR); s = pi_() * db(-14); start[i:i+len(s)] += s
i = int(T0 * SR); s = pon() * db(-11); start[i:i+len(s)] += s
write("sfx_start.wav", start)
write("sfx_end.wav", chime() * db(-11))

# ---------------- assemble with ffmpeg --------------------------------------
duck = db(-9)
vol = f"if(lt(t,{T1-0.4}),1,if(lt(t,{T1+0.2}),1-(1-{duck:.4f})*(t-{T1-0.4})/0.6,{duck:.4f}))"
fc = (f"[0:a]atrim=0:{TOTAL},asetpts=N/SR/TB,afade=t=in:st=0:d=3,volume='{vol}':eval=frame,"
      f"afade=t=out:st={TOTAL-2}:d=2[m];"
      f"[2:a]adelay={int((T1+0.35)*1000)}|{int((T1+0.35)*1000)}[e];"
      f"[m][1:a][e]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.85[a]")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", "music_loop.wav",
                "-i", "sfx_start.wav", "-i", "sfx_end.wav", "-filter_complex", fc, "-map", "[a]",
                "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), sys.argv[2]], check=True)
print("ok", TOTAL)
