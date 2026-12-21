# ---------- đồ vật tập 27 ----------
def keo(x, y, s=1.0, rot=0, open_=True):
    a = 18 if open_ else 2
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><g transform="rotate({-a})"><path d="M0 0 L150 -10 L0 -24Z" fill="#c8ccd8" stroke="#3a3a4a" stroke-width="5" stroke-linejoin="round"/><ellipse cx="-34" cy="12" rx="26" ry="20" fill="none" stroke="#c8301a" stroke-width="11"/></g>'
            f'<g transform="rotate({a})"><path d="M0 0 L150 10 L0 24Z" fill="#dfe2ec" stroke="#3a3a4a" stroke-width="5" stroke-linejoin="round"/><ellipse cx="-34" cy="-12" rx="26" ry="20" fill="none" stroke="#c8301a" stroke-width="11"/></g><circle r="9" fill="#444"/></g>')
def ao_khau(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-80 -60 L-40 -90 H40 L80 -60 L110 -10 L70 10 L60 -20 V60 H-60 V-20 L-70 10 L-110 -10Z" fill="#e0485a" stroke="#6a1a2a" stroke-width="6" stroke-linejoin="round"/><path d="M-30 -20 H30 M-30 10 H30" stroke="#ffd2d8" stroke-width="5" stroke-dasharray="10 8"/></g>'
def ban_go(x, y, s=1.0, w=360):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="{-w/2}" y="-150" width="{w}" height="26" rx="8" fill="#9a6a3a" stroke="#4a2c10" stroke-width="7"/><rect x="{-w/2+20}" y="-124" width="26" height="124" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/><rect x="{w/2-46}" y="-124" width="26" height="124" fill="#7a4a24" stroke="#4a2c10" stroke-width="5"/></g>'
def ro_khau(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-100 -20 Q0 50 100 -20 L80 -70 H-80Z" fill="#c8964a" stroke="#6a4a1a" stroke-width="6"/><path d="M-90 -36 H90 M-82 -54 H82" stroke="#8a6a2a" stroke-width="4"/>'
            '<circle cx="-34" cy="-84" r="20" fill="#4a8ad8" stroke="#1a3a6a" stroke-width="5"/><circle cx="14" cy="-88" r="20" fill="#e8c848" stroke="#7a6a10" stroke-width="5"/><circle cx="56" cy="-80" r="18" fill="#d8506a" stroke="#6a1a2a" stroke-width="5"/><path d="M80 -70 L110 -130" stroke="#aaa" stroke-width="5"/></g>')
def tia_set(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-220 0 H-30" stroke="#3a6ad8" stroke-width="18" stroke-linecap="round"/><path d="M-50 -34 L0 0 L-50 34Z" fill="#3a6ad8"/><path d="M220 0 H30" stroke="#e03a2a" stroke-width="18" stroke-linecap="round"/><path d="M50 -34 L0 0 L50 34Z" fill="#e03a2a"/>'
            '<path d="M-10 -90 L24 -20 L-14 -12 L16 80" stroke="#ffd24a" stroke-width="14" fill="none" stroke-linejoin="round" stroke-linecap="round"/></g>')
def hop_qua(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="-110" width="180" height="110" rx="8" fill="#e0485a" stroke="#6a1a2a" stroke-width="7"/><rect x="-100" y="-140" width="200" height="40" rx="8" fill="#c8301a" stroke="#6a1a2a" stroke-width="7"/><path d="M0 -140 V0" stroke="#ffd24a" stroke-width="16"/><path d="M0 -140 q-50 -50 -40 -10 M0 -140 q50 -50 40 -10" fill="none" stroke="#ffd24a" stroke-width="10" stroke-linecap="round"/></g>'
def tay_cua(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="60" ry="40" fill="#f2c8a0" stroke="#8a5a3a" stroke-width="6"/><path d="M-20 -10 L26 20" stroke="#e03a2a" stroke-width="9" stroke-linecap="round"/><path d="M30 -30 l24 -26 M44 -12 l34 -6" stroke="#e03a2a" stroke-width="8" stroke-linecap="round"/></g>'
