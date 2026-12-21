# ---------- đồ vật tập 23 ----------
def coinfall(n, key, x, y, k=6, spread=110):
    cs = ''.join(f'<g class="s{n}_{key}c"><g transform="translate({x + (i - (k - 1) / 2) * spread / max(1, k - 1) * 2:.0f},{y + (i % 3) * 18})">{xu(0, 0, .55)}</g></g>' for i in range(k))
    return G(n, key, cs)
def coin_anim(n, key, a, d, drop=330, per=1.3):
    js(f"tl.fromTo('.s{n}_{key}c',{{y:0,opacity:1}},{{y:{drop},opacity:0,duration:{per},repeat:{max(1, int(d / per))},stagger:.22,ease:'power1.in'}},{a + .3:.2f});")
def nha_ic(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-170 0 L0 -150 L170 0Z" fill="#b8402a" stroke="#4a1208" stroke-width="9" stroke-linejoin="round"/>'
            '<rect x="-136" y="0" width="272" height="190" fill="#f6e6c0" stroke="#5a3a1a" stroke-width="9"/><rect x="-36" y="70" width="72" height="120" rx="8" fill="#7a4a24" stroke="#3a1c0a" stroke-width="7"/>'
            '<rect x="-112" y="34" width="56" height="56" fill="#9ad0f0" stroke="#5a3a1a" stroke-width="6"/><rect x="56" y="34" width="56" height="56" fill="#9ad0f0" stroke="#5a3a1a" stroke-width="6"/></g>')
def tuithung(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-80 -40 Q-130 60 -90 140 Q0 175 90 140 Q130 60 80 -40Z" fill="#c8964a" stroke="#5a3a10" stroke-width="9"/>'
            '<path d="M-60 -40 Q0 -90 60 -40 Q0 -20 -60 -40Z" fill="#a8762a" stroke="#5a3a10" stroke-width="8"/><path d="M-30 -46 q30 -50 60 0" stroke="#5a3a10" stroke-width="8" fill="none"/>'
            '<ellipse cx="10" cy="130" rx="26" ry="18" fill="#2a1408"/></g>')
def ban_bat(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-110 0 H110 M-80 0 L-96 150 M80 0 L96 150" stroke="#5a2e14" stroke-width="12" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="0" cy="0" rx="130" ry="26" fill="#a8662a" stroke="#4a2008" stroke-width="8"/>'
            '<path d="M-62 -66 Q-60 -6 0 -2 Q60 -6 62 -66Z" fill="#f6f0e0" stroke="#5a3a1a" stroke-width="7"/><ellipse cx="0" cy="-66" rx="62" ry="14" fill="#e8b860" stroke="#5a3a1a" stroke-width="6"/></g>')
def sup_drops(n, key, x, y):
    return G(n, key, ''.join(f'<ellipse class="s{n}_{key}d" cx="{x + dx}" cy="{y}" rx="8" ry="12" fill="#e8b860" stroke="#5a3a1a" stroke-width="3"/>' for dx in (-60, 0, 60)))
def drops_anim(n, key, a, d, drop=60, per=.5):
    js(f"tl.fromTo('.s{n}_{key}d',{{y:0,opacity:1}},{{y:{drop},opacity:0,duration:{per},repeat:{max(1, int(d / per))},stagger:.12,ease:'power1.in'}},{a + .3:.2f});")
def thit(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-46 -8 Q-50 -44 -6 -44 Q50 -46 52 -6 Q50 34 4 38 Q-44 36 -46 -8Z" fill="#c8643a" stroke="#5a2410" stroke-width="7"/>'
            '<path d="M-24 -20 q20 -14 40 0 M-18 6 q26 10 48 -6" stroke="#f4b890" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
def dua_pair(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-90 -8 L90 -2" stroke="#5a2e14" stroke-width="12" stroke-linecap="round"/><path d="M-90 12 L90 8" stroke="#7a3e1c" stroke-width="12" stroke-linecap="round"/></g>')
def giot(x, y, s=1.0):
    return f'<path d="M{x} {y-30*s} Q{x+24*s} {y} {x} {y+22*s} Q{x-24*s} {y} {x} {y-30*s}Z" fill="#9ad8ff" stroke="#2a6a9a" stroke-width="5"/>'
def sweat(n, key, x, y, k=3):
    return G(n, key, ''.join(f'<g class="s{n}_{key}d">{giot(x + (i - 1) * 46, y + (i % 2) * 24, 1.0)}</g>' for i in range(k)))
def rungline(x, y, s=1.0, flip=1):
    return f'<g transform="translate({x},{y}) scale({s*flip},{s})"><path d="M0 0 q-26 20 0 40 M16 -10 q-30 30 0 60 M34 -20 q-34 40 0 80" stroke="#ffd24a" stroke-width="9" fill="none" stroke-linecap="round"/></g>'
def crack(x, y, s=1.0):
    return f'<path d="M{x} {y-70*s} L{x-14*s} {y-30*s} L{x+16*s} {y-6*s} L{x-12*s} {y+28*s} L{x+8*s} {y+60*s}" stroke="#2a1008" stroke-width="{9*s:.0f}" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
def shaky(n, key, a, d, amp=7, per=.07):
    js(f"tl.fromTo('#s{n}_{key}',{{x:-{amp}}},{{x:{amp},duration:{per},yoyo:true,repeat:{max(1, int(d / per))},ease:'none'}},{a:.2f});")

def plaque(n, x, y, text, s=1.0, tag='pq', w=300, h=130, size=68):
    return G(n, tag, txt(x, y, text, min(size, 52), '#fff3d6'))

def stool(x, s=1.0):
    y = 1040 - 54 * s
    return (f'<g><path d="M{x-70*s} {y+16*s} L{x-88*s} 1040 M{x+70*s} {y+16*s} L{x+88*s} 1040" stroke="#4a2410" stroke-width="{13*s:.0f}" stroke-linecap="round"/>'
            f'<rect x="{x-100*s}" y="{y}" width="{200*s}" height="{24*s}" rx="{10*s}" fill="#b8763a" stroke="#4a2410" stroke-width="{7*s:.0f}"/></g>')
