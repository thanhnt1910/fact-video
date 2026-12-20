# ---------- đồ vật tập 21 ----------
def bubble(n, x, y, w, h, text, sz=56, col='#6a3a1a', key='bb', tail='l'):
    t = f'<path d="M{x-w/2+60} {y+h/2-6} l-30 60 l80 -56Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8" stroke-linejoin="round"/>' if tail == 'l' else f'<path d="M{x+w/2-60} {y+h/2-6} l30 60 l-80 -56Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8" stroke-linejoin="round"/>'
    return G(n, key, f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="36" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8"/>' + t + txt(x, y + sz * .34, text, sz, col))
def tick(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><circle r="90" fill="#4ac05a" stroke="#0a3a10" stroke-width="9"/><path d="M-44 4 L-12 38 L48 -34" stroke="#fff" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
def bulb(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle r="150" fill="url(#gGlow)" opacity=".8"/><path d="M0 -70 Q-56 -70 -56 -14 Q-56 18 -26 40 V62 H26 V40 Q56 18 56 -14 Q56 -70 0 -70Z" fill="#fff0a0" stroke="#7a5a0a" stroke-width="7" stroke-linejoin="round"/>'
            '<rect x="-26" y="62" width="52" height="30" rx="8" fill="#9a9a9a" stroke="#3a3a3a" stroke-width="6"/></g>')

def tien(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-96" y="-52" width="192" height="104" rx="10" fill="#7ccd7a" stroke="#1a5a26" stroke-width="7"/><rect x="-80" y="-38" width="160" height="76" rx="6" fill="none" stroke="#2a7a3a" stroke-width="4"/><circle r="24" fill="#b8ecb0" stroke="#2a7a3a" stroke-width="5"/><circle cx="-62" cy="-18" r="9" fill="#2a7a3a"/><circle cx="62" cy="18" r="9" fill="#2a7a3a"/></g>'
def xu(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><circle r="40" fill="#ffd24a" stroke="#8a5a0a" stroke-width="7"/><circle r="26" fill="none" stroke="#c8901a" stroke-width="5"/><path d="M-10 -12 v24 M10 -12 v24" stroke="#c8901a" stroke-width="6" stroke-linecap="round"/></g>'
def giay(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-50 -10 L-30 -48 L10 -36 L48 -50 L56 -4 L38 40 L-6 28 L-44 44Z" fill="#ece6d4" stroke="#7a7060" stroke-width="5" stroke-linejoin="round"/><path d="M-26 -14 L12 -6 M-20 14 L30 8" stroke="#a89c88" stroke-width="4"/></g>'
def vi(x, y, s=1.0, mode='shut', idp=''):
    idl = f' id="{idp}"' if idp else ''
    o = f'<g transform="translate({x},{y}) scale({s})"><g{idl}>'
    if mode == 'shut':
        o += '<rect x="-170" y="-100" width="340" height="200" rx="34" fill="#c8301e" stroke="#5a0e08" stroke-width="8"/><path d="M-170 -50 Q0 10 170 -50" fill="none" stroke="#7a1a10" stroke-width="7"/><circle cx="0" cy="-8" r="26" fill="#ffd24a" stroke="#8a5a0a" stroke-width="6"/><circle cx="0" cy="-8" r="9" fill="#c8901a"/>'
        return o + '</g></g>'
    o += '<rect x="-170" y="-100" width="340" height="200" rx="34" fill="#3a0a06" stroke="#5a0e08" stroke-width="8"/>'
    if mode == 'note': o += tien(0, -92, .78, -4) + tien(-20, -104, .7, 6)
    elif mode == 'neat': o += tien(-70, -100, .62, -3) + tien(10, -110, .62, 2) + tien(86, -100, .62, 5)
    elif mode == 'stuffed': o += giay(-84, -96, 1.0, -12) + giay(0, -116, 1.1, 8) + giay(86, -96, 1.0, 20) + giay(-30, -138, .8, 30)
    o += '<path d="M-170 -34 Q-170 -50 -150 -50 H150 Q170 -50 170 -34 V70 Q170 100 140 100 H-140 Q-170 100 -170 70Z" fill="#c8301e" stroke="#5a0e08" stroke-width="8"/><circle cx="0" cy="-20" r="22" fill="#ffd24a" stroke="#8a5a0a" stroke-width="6"/>'
    if mode == 'empty': o += '<path d="M-110 -80 q40 20 80 0 M40 -80 q40 20 80 0" stroke="#5a1a10" stroke-width="5" fill="none" opacity=".7"/>'
    return o + '</g></g>'
