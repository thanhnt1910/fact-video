# ---------- đồ vật tập 25 ----------
def tho(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="10" cy="-50" rx="62" ry="46" fill="#f4f0ea" stroke="#6a5a4a" stroke-width="6"/><circle cx="-48" cy="-84" r="36" fill="#f4f0ea" stroke="#6a5a4a" stroke-width="6"/>'
            '<ellipse cx="-58" cy="-150" rx="12" ry="42" fill="#f4f0ea" stroke="#6a5a4a" stroke-width="6"/><ellipse cx="-30" cy="-150" rx="12" ry="42" fill="#f4f0ea" stroke="#6a5a4a" stroke-width="6"/><circle cx="-60" cy="-90" r="5" fill="#2a1a1a"/><circle cx="-62" cy="-78" r="6" fill="#ff8a9a"/><circle cx="72" cy="-56" r="14" fill="#ffffff" stroke="#6a5a4a" stroke-width="5"/></g>')
def meo(x, y, s=1.0, col='#e89a3a'):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="10" cy="-50" rx="66" ry="42" fill="{col}" stroke="#6a3a10" stroke-width="6"/><circle cx="-50" cy="-84" r="38" fill="{col}" stroke="#6a3a10" stroke-width="6"/>'
            f'<path d="M-82 -108 l4 -40 l30 28Z M-46 -122 l24 -34 l14 44Z" fill="{col}" stroke="#6a3a10" stroke-width="6" stroke-linejoin="round"/><circle cx="-64" cy="-88" r="6" fill="#2a1a1a"/><circle cx="-40" cy="-88" r="6" fill="#2a1a1a"/><path d="M-60 -70 q8 8 16 0" stroke="#6a3a10" stroke-width="4" fill="none"/>'
            f'<path d="M-100 -76 h30 M-100 -66 h28 M-14 -76 h30" stroke="#6a3a10" stroke-width="3"/><path d="M72 -56 q56 -10 40 -90" class="tail" stroke="{col}" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M-20 -100 v-26 M0 -92 v-28 M20 -80 v-26" stroke="#b86a1a" stroke-width="7" opacity=".7"/></g>')
def trau(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="-90" rx="100" ry="60" fill="#5a5a66" stroke="#222230" stroke-width="7"/><rect x="-70" y="-50" width="22" height="50" rx="6" fill="#4a4a56" stroke="#222230" stroke-width="5"/><rect x="40" y="-50" width="22" height="50" rx="6" fill="#4a4a56" stroke="#222230" stroke-width="5"/>'
            '<ellipse cx="-100" cy="-110" rx="46" ry="38" fill="#6a6a76" stroke="#222230" stroke-width="7"/><path d="M-130 -136 q-50 -30 -20 -70 M-70 -140 q40 -40 10 -66" stroke="#e8dcc0" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="-112" cy="-116" r="6" fill="#ffffff"/><circle cx="-124" cy="-96" r="5" fill="#222230"/><path d="M100 -100 q40 20 24 70" class="tail" stroke="#4a4a56" stroke-width="12" fill="none" stroke-linecap="round"/></g>')
def chuot(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="-26" rx="40" ry="24" fill="#9a9aa6" stroke="#3a3a46" stroke-width="5"/><circle cx="-38" cy="-30" r="20" fill="#9a9aa6" stroke="#3a3a46" stroke-width="5"/><circle cx="-34" cy="-52" r="12" fill="#ffb0b8" stroke="#3a3a46" stroke-width="4"/><circle cx="-46" cy="-34" r="4" fill="#111"/>'
            '<path d="M40 -26 q40 10 50 -20" stroke="#ff9aa8" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
def bo_lua(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})">' + ''.join(f'<path d="M{dx} 0 q{q} -80 {q*2} -150" stroke="#d8a020" stroke-width="9" fill="none" stroke-linecap="round"/><ellipse cx="{dx+q*2}" cy="-158" rx="9" ry="22" fill="#e8b830" transform="rotate({q} {dx+q*2} -158)"/>' for dx, q in ((-30, -20), (-14, -8), (0, 0), (14, 8), (30, 20))) + '<path d="M-40 -50 H40" stroke="#8a5a2a" stroke-width="10" stroke-linecap="round"/></g>'
def tranh(x, y, s=1.0, kind='tho', w=420, h=520):
    inner = {'tho': tho(0, 110, 1.3), 'meo': meo(0, 110, 1.3) + bo_lua(120, 150, .7), 'trau': trau(0, 140, 1.3)}.get(kind, '')
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="10" fill="#fffaf0" stroke="#6a4a2a" stroke-width="12"/><rect x="{-w/2+24}" y="{-h/2+24}" width="{w-48}" height="{h-48}" fill="#f8e8c8" stroke="#c8a070" stroke-width="4"/>'
            f'<g transform="translate(0,-10)">{inner}</g></g>')
def dau_do(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-80 -60 L80 60 M80 -60 L-80 60" stroke="#e03a2a" stroke-width="26" stroke-linecap="round"/><circle r="100" fill="none" stroke="#e03a2a" stroke-width="16"/></g>'
def ngoi_sao(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -80 L24 -26 L82 -22 L38 18 L52 76 L0 44 L-52 76 L-38 18 L-82 -22 L-24 -26Z" fill="#ffd24a" stroke="#b8860a" stroke-width="8" stroke-linejoin="round"/></g>'
def vong12(x, y, s=1.0, hi=(3, 1)):
    d = ''
    import math
    for i in range(12):
        a = math.radians(i * 30 - 90)
        cx, cy = 190 * math.cos(a), 190 * math.sin(a)
        col = '#e03a2a' if i in hi else '#ffd24a'
        d += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="34" fill="{col}" stroke="#6a3a0a" stroke-width="6"/>'
    return f'<g transform="translate({x},{y}) scale({s})"><circle r="190" fill="none" stroke="#6a3a0a" stroke-width="8" opacity=".6"/><g class="vg">{d}</g></g>'
def dong_ho(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><circle r="90" fill="#fffaf0" stroke="#6a3a0a" stroke-width="10"/><path d="M0 0 V-60" stroke="#222" stroke-width="9" stroke-linecap="round"/><path d="M0 0 L40 20" stroke="#222" stroke-width="9" stroke-linecap="round"/></g>'
def tail_anim(n, key, a, d, per=.5):
    js(f"tl.fromTo('#s{n}_{key} .tail',{{rotation:-14,transformOrigin:'0% 100%'}},{{rotation:14,transformOrigin:'0% 100%',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a:.2f});")
def spin(n, key, a, d, deg=40):
    js(f"tl.fromTo('#s{n}_{key} .vg',{{rotation:0,svgOrigin:'0 0'}},{{rotation:{deg},svgOrigin:'0 0',duration:{d},ease:'none'}},{a:.2f});")
