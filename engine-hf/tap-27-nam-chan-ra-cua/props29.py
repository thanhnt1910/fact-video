SKIN = '#f6cfa6'
def phan(x, y, w=640):
    return (f'<g transform="translate({x},{y})"><rect x="{-w/2}" y="-110" width="{w}" height="30" rx="8" fill="#a8743c" stroke="#4a2c10" stroke-width="7"/><rect x="{-w/2+20}" y="-80" width="26" height="80" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/><rect x="{w/2-46}" y="-80" width="26" height="80" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/>'
            f'<rect x="{-w/2+6}" y="-128" width="{w-12}" height="20" rx="8" fill="#e8d08a" stroke="#8a6a24" stroke-width="5"/></g>')
def be_nam(x, y, s=1.0, bad=False):
    """Bé nằm ngửa trên phản, đầu bên trái, chân bên phải (hướng cửa). y = mặt phản."""
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="-250" cy="-148" rx="78" ry="30" fill="#fff3d6" stroke="#8a6a3a" stroke-width="5"/>'
            f'<circle cx="-246" cy="-190" r="52" fill="{SKIN}" stroke="#5a3a1c" stroke-width="6"/><path d="M-298 -196 Q-290 -250 -246 -246 Q-200 -250 -194 -196 Q-220 -222 -246 -214 Q-276 -222 -298 -196Z" fill="#2a1a10"/><circle cx="-292" cy="-238" r="24" fill="#2a1a10"/><circle cx="-200" cy="-238" r="24" fill="#2a1a10"/><circle cx="-292" cy="-222" r="7" fill="#d8382a"/><circle cx="-200" cy="-222" r="7" fill="#d8382a"/>'
            + ('<path d="M-272 -192 l16 8 M-236 -184 l16 -8" stroke="#2a1a10" stroke-width="5" stroke-linecap="round"/>' if bad else '<path d="M-272 -190 q10 10 20 0 M-240 -190 q10 10 20 0" fill="none" stroke="#2a1a10" stroke-width="5" stroke-linecap="round"/>')
            + '<ellipse cx="-266" cy="-172" rx="9" ry="6" fill="#ff9a8a" opacity=".7"/><ellipse cx="-222" cy="-172" rx="9" ry="6" fill="#ff9a8a" opacity=".7"/>'
            '<path d="M-246 -166 q6 5 12 0" fill="none" stroke="#7a3a2a" stroke-width="4" stroke-linecap="round"/>'
            '<path d="M-190 -140 Q-190 -200 -120 -200 L150 -190 Q200 -190 200 -140 L200 -128 L-190 -128Z" fill="#4a8ad8" stroke="#1a3a6a" stroke-width="6" stroke-linejoin="round"/><path d="M-100 -192 q8 30 0 62 M0 -194 q8 30 0 66 M100 -192 q8 30 0 64" stroke="#9ac4f4" stroke-width="5" fill="none"/>'
            f'<g transform="translate(222,-188) rotate(-12)"><ellipse rx="26" ry="46" fill="{SKIN}" stroke="#5a3a1c" stroke-width="6"/>' + ''.join(f'<circle cx="{dx}" cy="{-44-dy}" r="8" fill="{SKIN}" stroke="#5a3a1c" stroke-width="4"/>' for dx, dy in ((-16, 0), (-6, 6), (6, 6), (16, 0))) + '</g>'
            f'<g transform="translate(262,-168) rotate(8)"><ellipse rx="24" ry="42" fill="{SKIN}" stroke="#5a3a1c" stroke-width="6"/>' + ''.join(f'<circle cx="{dx}" cy="{-40-dy}" r="8" fill="{SKIN}" stroke="#5a3a1c" stroke-width="4"/>' for dx, dy in ((-14, 0), (-5, 6), (6, 6), (15, 0))) + '</g></g>')
def zzz(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><text x="0" y="0" font-size="70" font-weight="900" fill="#6a8ad8" stroke="#1a2a6a" stroke-width="3" font-family="Be Vietnam Pro, sans-serif">Z</text><text x="50" y="-60" font-size="54" font-weight="900" fill="#6a8ad8" stroke="#1a2a6a" stroke-width="3" font-family="Be Vietnam Pro, sans-serif">z</text><text x="90" y="-110" font-size="40" font-weight="900" fill="#6a8ad8" stroke="#1a2a6a" stroke-width="3" font-family="Be Vietnam Pro, sans-serif">z</text></g>'
def chan(x, y, s=1.0, cold=False):
    c = '#bcd8f4' if cold else SKIN; st = '#2a4a7a' if cold else '#5a3a1c'
    o = f'<g transform="translate({x},{y}) scale({s})">'
    for dx in (-90, 90):
        o += f'<ellipse cx="{dx}" cy="0" rx="62" ry="110" fill="{c}" stroke="{st}" stroke-width="7"/>' + ''.join(f'<circle cx="{dx+k}" cy="{-118-abs(k)*.18+ (0 if abs(k)<40 else 12)}" r="{17-abs(k)*.08:.0f}" fill="{c}" stroke="{st}" stroke-width="5"/>' for k in (-40, -20, 0, 20, 40))
    if cold: o += ''.join(f'<path d="M{x0} {y0} l14 -20 M{x0+8} {y0-10} l-14 -4" stroke="#4a9ae8" stroke-width="6" stroke-linecap="round"/>' for x0, y0 in ((-150, -150), (150, -150), (-20, -200), (30, -190)))
    return o + '</g>'
def cua_la(x, y, s=1.0, ang=0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -790 L-120 -770 L-120 -20 L0 0Z" fill="#8a5a30" stroke="#3a1c08" stroke-width="8" stroke-linejoin="round"/><circle cx="-100" cy="-400" r="12" fill="#e0b848"/></g>'
def noi_canh(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-70 0 Q-92 -70 -60 -110 L60 -110 Q92 -70 70 0Z" fill="#b87a4a" stroke="#4a2a14" stroke-width="7"/><path d="M-62 -110 H62" stroke="#4a2a14" stroke-width="7"/><path d="M-78 -92 q-40 6 -34 40 M78 -92 q40 6 34 40" fill="none" stroke="#4a2a14" stroke-width="8" stroke-linecap="round"/>'
            '<g class="steam"><path d="M-30 -126 q-22 -40 4 -76 M10 -126 q-22 -50 6 -100 M48 -126 q-18 -34 4 -62" stroke="#fff" stroke-width="10" fill="none" opacity=".8" stroke-linecap="round"/></g></g>')
def ac_mong(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-130 0 Q-170 -10 -150 -50 Q-170 -100 -110 -100 Q-90 -150 -30 -120 Q30 -160 70 -110 Q140 -120 140 -60 Q180 -40 140 0Z" fill="#4a4a6a" stroke="#1a1a2a" stroke-width="7"/>'
            '<path d="M-60 -70 l30 12 M20 -60 l30 -12" stroke="#ff6a5a" stroke-width="8" stroke-linecap="round"/><circle cx="-40" cy="-40" r="9" fill="#ff6a5a"/><circle cx="40" cy="-40" r="9" fill="#ff6a5a"/><path d="M-30 -10 q30 -22 60 0" fill="none" stroke="#ff6a5a" stroke-width="7" stroke-linecap="round"/>'
            '<path d="M40 10 L10 70 L40 60 L16 130" stroke="#ffd24a" stroke-width="14" fill="none" stroke-linejoin="round" stroke-linecap="round"/></g>')
def nha_nho(x, y, s=1.0, col='#f2e2c4'):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-110 -120 L0 -220 L110 -120Z" fill="#c0503a" stroke="#5a1a10" stroke-width="7" stroke-linejoin="round"/><rect x="-90" y="-120" width="180" height="120" fill="{col}" stroke="#5a3a1a" stroke-width="7"/><rect x="-24" y="-90" width="48" height="90" rx="4" fill="#8a5a34" stroke="#3a1c08" stroke-width="5"/></g>'
def quat(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 0 L-70 -120 Q0 -170 70 -120Z" fill="#f0d070" stroke="#8a6a14" stroke-width="6"/><path d="M0 0 L-30 -140 M0 0 L30 -140" stroke="#8a6a14" stroke-width="4"/><rect x="-6" y="0" width="12" height="60" rx="5" fill="#8a5a2a"/></g>'
def rem_cua(x, y, s=1.0, w=1.0):
    return f'<g transform="translate({x},{y}) scale({w*s},{s})"><path d="M-60 -330 q40 160 20 360 h120 q-20 -200 20 -360Z" fill="#e0707a" stroke="#7a2a34" stroke-width="6"/><path d="M-10 -320 V20 M40 -320 V20" stroke="#b04a54" stroke-width="4" opacity=".7"/></g>'
def gio(n, key, x, y, col='#9ad0ff', k=3):
    ps = ''.join(f'<path d="M0 {i*46} q60 -26 120 0 t120 0 t120 0" fill="none" stroke="{col}" stroke-width="9" stroke-linecap="round"/>' for i in range(k))
    return G(n, key, f'<g transform="translate({x},{y})">{ps}</g>')
def gio_go(n, key, a, d, dx=-260):
    js(f"tl.fromTo('#s{n}_{key}',{{x:{-dx*.3},opacity:0}},{{x:{dx*.0},opacity:1,duration:.5,ease:'sine.out'}},{a:.2f});tl.to('#s{n}_{key}',{{x:{dx},duration:{max(d,1):.2f},ease:'none'}},{a+.4:.2f});")
