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
BPM = CFG.get('bpm', 72); beat = 60 / BPM; bar = beat * 4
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
def bass_soft(f, dur):            # bass tròn, ấm: sóng sin + họa âm bậc 2 để loa nhỏ vẫn nghe được
    n = int(dur * SR); t = np.arange(n) / SR
    return (np.sin(2*np.pi*f*t) + 0.38*np.sin(2*np.pi*2*f*t) + 0.08*np.sin(2*np.pi*3*f*t)) * np.minimum(1, t/0.03) * np.exp(-t/1.1) * np.minimum(1, (dur - t)/0.25)
def pad(notes, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(np.sin(2*np.pi*hz(m+12)*t + k) for k, m in enumerate(notes)) / len(notes)
    return s * np.minimum(1, t/1.2) * np.minimum(1, (dur - t)/1.2)


STYLE = CFG.get("bgm_style", "lofi")
def piano(f, dur, vel):          # soft felt-piano: few partials, quick-ish decay, gentle attack
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(a * np.sin(2*np.pi*f*k*(1 + 0.0004*k*k)*t) * np.exp(-t / (tau)) for k, a, tau in [(1,1,2.4),(2,0.32,1.2),(3,0.12,0.7),(4,0.05,0.4)])
    s *= np.minimum(1, t/0.010) * np.minimum(1, (dur - t)/0.25)
    return s * vel
def pluck(f, d=1.8, damp=0.9955):   # Karplus-Strong string (koto-like)
    n = int(d * SR); N = int(SR / f); buf = rng.uniform(-1, 1, N)
    buf = np.convolve(buf, np.ones(5) / 5, "same"); o = np.zeros(n)
    for i in range(n):
        j = i % N; o[i] = buf[j]; buf[j] = damp * 0.5 * (buf[j] + buf[(j + 1) % N])
    return o * np.minimum(1, np.arange(n) / (0.004 * SR)) * np.minimum(1, (d - np.arange(n) / SR) / 0.3)
if STYLE == "wafu_piano":
    PA = [([50,57,61,66,69],38), ([59,62,66,69,73],35), ([55,59,62,66,71],43), ([57,62,64,67,69],45)]
    PB = [([55,59,62,66,71],43), ([54,57,62,66,69],42), ([52,55,59,62,67],40), ([57,62,64,67,69],45)]
    yo = [74, 76, 79, 81, 83, 86, 88]            # D E G A B (yo scale), upper octave
    last = 3; ARP = [0, 2, 1, 3, 2, 4, 3, 1]
    for b in range(BARS):
        notes, root = (PA, PB)[(b // 16) % 2][b % 4]; t0 = b * bar
        add(bass(hz(root), beat * 3.0), t0, gain=0.34)
        if CFG.get("bass_extra"):                 # thỉnh thoảng thêm bass nhẹ (khoảng 4 ô nhịp một lần)
            g_ = CFG.get("bass_extra_gain", 0.30)
            if b % 4 == 2: add(bass_soft(hz(root + 12), beat * 1.6), t0 + 2 * beat, gain=g_)
            if b % 8 == 7: add(bass_soft(hz(root + 7 + 12), beat * 1.2), t0 + 3.5 * beat, gain=g_ * 0.8)
        add(pad(notes, bar + 1.2), t0 - 0.6, gain=0.22)
        for k, ix in enumerate(ARP):
            if b % 8 == 7 and k >= 4: continue       # breathe at the end of each 8 bars
            add(piano(hz(notes[ix]), beat * 1.8, 0.30 + 0.06 * rng.random()), t0 + k * beat * 0.5 + rng.normal(0, 0.008), pan=-0.25 + 0.1 * ix)
        if b % 16 >= 2:
            for bt in (0.0, 1.5, 3.0):
                if rng.random() < 0.4:
                    last = int(np.clip(last + rng.choice([-2, -1, 1, 2]), 0, len(yo) - 1))
                    add(pluck(hz(yo[last] - 12), 2.0), t0 + bt * beat, pan=0.3, gain=0.55)
elif STYLE == "summer_acoustic":
    # guitar gảy ngón + glockenspiel, giọng Sol trưởng, sáng và nhẹ (khác hẳn wafu_piano)
    def guitar(f, d=1.6):
        n = int(d * SR); N = int(SR / f); buf = rng.uniform(-1, 1, N)
        buf = np.convolve(buf, np.ones(9) / 9, "same"); o = np.zeros(n)
        for i in range(n):
            j = i % N; o[i] = buf[j]; buf[j] = 0.989 * 0.5 * (buf[j] + buf[(j + 1) % N])
        t_ = np.arange(n) / SR
        return o * np.minimum(1, t_ / 0.003) * np.minimum(1, (d - t_) / 0.25)
    def glock(f, d=2.2):
        n = int(d * SR); t_ = np.arange(n) / SR
        s_ = np.sin(2*np.pi*f*t_)*np.exp(-t_/1.3) + 0.30*np.sin(2*np.pi*f*2.76*t_)*np.exp(-t_/0.5) + 0.10*np.sin(2*np.pi*f*5.4*t_)*np.exp(-t_/0.2)
        return s_ * np.minimum(1, t_ / 0.002) * np.minimum(1, (d - t_) / 0.3)
    CH_A = [(43, [55, 59, 62, 66]), (50, [57, 62, 66, 69]), (52, [55, 59, 64, 67]), (48, [55, 60, 64, 67])]   # G D Em C
    CH_B = [(48, [55, 60, 64, 67]), (43, [55, 59, 62, 66]), (45, [57, 60, 64, 69]), (50, [57, 62, 66, 69])]   # C G Am D
    gs = [79, 81, 83, 86, 88, 91]                                   # G A B D E G (cao)
    last = 2; PICK = [0, 2, 1, 3, 2, 3, 1, 2]
    for b in range(BARS):
        root, notes = (CH_A, CH_B)[(b // 16) % 2][b % 4]; t0 = b * bar
        add(bass_soft(hz(root), beat * 1.8), t0, gain=0.30)
        add(bass_soft(hz(root + 7), beat * 1.4), t0 + 2 * beat, gain=0.18)
        add(pad([n_ - 12 for n_ in notes], bar + 1.0), t0 - 0.5, gain=0.12)
        for k, ix in enumerate(PICK):
            if b % 8 == 7 and k >= 5: continue
            add(guitar(hz(notes[ix]), beat * 1.6), t0 + k * beat * 0.5 + rng.normal(0, 0.006), pan=-0.35 + 0.18 * ix, gain=0.50 + 0.06 * rng.random())
        if b % 16 >= 2:
            for bt in (0.0, 1.5, 2.5, 3.0):
                if rng.random() < 0.34:
                    last = int(np.clip(last + rng.choice([-2, -1, 1, 2]), 0, len(gs) - 1))
                    add(glock(hz(gs[last] - 12)), t0 + bt * beat, pan=0.35, gain=0.16)
else:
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
tone_shape = 1 / (1 + (f / (2600 if STYLE == 'summer_acoustic' else 5000)) ** 2) * (1 - 1 / (1 + (f / 35) ** 4))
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
mix = mix / np.sqrt(np.mean(mix ** 2)) * db(-22 + CFG.get("music_gain_db", 0))
write("music_loop.wav", mix)

# ---------------- SFX -------------------------------------------------------
def tone(dur, partials, attack=0.003):
    n = int(dur * SR); t = np.arange(n) / SR
    return sum(a * np.sin(2*np.pi*fr*ratio*t) * np.minimum(1, t/attack) * np.exp(-t/tau) for ratio, a, tau, fr in partials)
def pi_():   # soft round "pi": lower pitch, slow attack, almost pure sine (no click / no sharp highs)
    d = 0.22; n = int(d * SR)
    return tone(d, [(1,1,0.09,784.0),(2,0.04,0.05,784.0)], 0.014) * np.minimum(1, (d - np.arange(n)/SR)/0.06)
def pon():   # soft "poon": 880 Hz, gentle attack, few harmonics
    return tone(2.2, [(1,1,0.75,880.0),(2,0.10,0.4,880.0),(3,0.02,0.2,880.0)], 0.025)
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
KAL = [392.0, 329.6, 261.6]
for k in range(CFG["countdown_from"]):
    i = int((CFG["intro_sec"] + k) * SR)
    if CFG.get("countdown_sfx") == "kalimba":
        f0 = KAL[k % 3]; s = tone(1.3, [(1,1,0.45,f0),(5.4,0.06,0.05,f0),(2,0.08,0.2,f0)], 0.004) * db(-19)
    else:
        s = pi_() * db(-19)
    start[i:i+len(s)] += s
if CFG.get("start_pon", True):
    i = int(T0 * SR); s = pon() * db(-17); start[i:i+len(s)] += s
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
