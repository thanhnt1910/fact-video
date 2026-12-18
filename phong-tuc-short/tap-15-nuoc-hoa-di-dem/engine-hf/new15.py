

# ===== tập 15: nước hoa đi đêm =====
import math as _m
SKIN = '#f0c9a0'
_KS = {'manO': 1.0, 'ba': .94, 'me': 1.0, 'manW': 1.0, 'kid': .78}
def facexy(kind, x, y, s):
    sc = s * .46 * _KS[kind]; b = y + 30
    return dict(sc=sc, ey=b - 366 * sc, ny=b - 350 * sc, my=b - 326 * sc, top=b - 476 * sc, hand=b - 108 * sc)

# ---------- nền ----------
def bg_hien(n):
    r = _rd.Random(n * 17 + 3)
    out = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gNight)"/>'
    out += '<circle cx="860" cy="250" r="190" fill="#f4eed8" opacity=".09"/><circle cx="860" cy="250" r="78" fill="#f6f0dc"/><circle cx="836" cy="232" r="14" fill="#e2dcc4" opacity=".6"/><circle cx="880" cy="270" r="10" fill="#e2dcc4" opacity=".5"/>'
    out += ''.join(f'<circle class="s{n}_star" cx="{(k*173)%1080}" cy="{40+(k*97)%420}" r="{2+k%3}" fill="#fff6d8" opacity=".{4+k%5}"/>' for k in range(36))
    out += '<path d="M-100 560 Q150 470 420 540 T1180 510 L1180 700 L-100 700Z" fill="#14223a"/>'
    for bx, bs in ((40, 1.0), (1040, .9)):
        out += f'<g id="s{n}_bbs{bx}">' + ''.join(f'<path d="M{bx+dx*bs} 700 Q{bx+dx*bs+bend*bs} 520 {bx+dx*bs+bend*2*bs} {320+k*40}" stroke="#0f2a24" stroke-width="{18*bs:.0f}" fill="none" stroke-linecap="round"/>' for k, (dx, bend) in enumerate(((-40, -20), (0, 10), (40, 30), (-14, 40)))) + ''.join(_leaf(bx + bend * 2 * bs + dx * bs, 320 + k * 40, 110 * bs, ang, '#14382c', w=14, drop=12, rib=False) for k, (dx, bend) in enumerate(((-40, -20), (0, 10), (40, 30), (-14, 40))) for ang in (-150, -30, -100)) + '</g>'
    edge = '#120a06'
    out += f'<rect x="-40" y="640" width="1160" height="400" fill="#5a4030" stroke="{edge}" stroke-width="6"/>'
    for k in range(10): out += f'<path d="M{-40+k*120} 640 V1040" stroke="#4a3426" stroke-width="3" opacity=".7"/>'
    out += f'<path d="M-80 640 L120 510 L960 510 L1160 640Z" fill="#241a16" stroke="{edge}" stroke-width="6"/>'
    out += f'<circle id="s{n}_wg0" cx="195" cy="810" r="190" fill="url(#gGlow)" opacity="0"/><rect id="s{n}_wn0" x="120" y="740" width="150" height="150" fill="#ffd488" stroke="{edge}" stroke-width="5" opacity=".08"/><path d="M195 740 v150 M120 815 h150" stroke="{edge}" stroke-width="5"/>'
    out += f'<rect x="700" y="690" width="170" height="350" fill="#3a1e10" stroke="{edge}" stroke-width="6"/><rect id="s{n}_dg" x="712" y="702" width="146" height="338" fill="#ffd488" opacity="0"/><path d="M785 760 v280" stroke="{edge}" stroke-width="4"/><circle cx="762" cy="920" r="8" fill="#ffd24a"/><circle cx="808" cy="920" r="8" fill="#ffd24a"/>'
    out += f'<path d="M540 520 V580" stroke="{edge}" stroke-width="4"/><ellipse cx="540" cy="624" rx="34" ry="44" fill="#8a3a2a" stroke="{edge}" stroke-width="5" opacity=".7"/><rect x="526" y="576" width="28" height="10" fill="#6a4a1a"/>'
    out += ''.join(f'<circle class="s{n}_ffo" cx="{r.randint(60,1020)}" cy="{r.randint(560,980)}" r="5" fill="#d8ff7a" opacity=".6"/>' for _ in range(10))
    out += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="300" fill="#4a3426"/><rect x="-300" y="1032" width="1680" height="14" fill="#6a4a34"/>'
    for k in range(5): near += f'<path d="M-300 {1090+k*58} L1380 {1090+k*58}" stroke="#34241a" stroke-width="4" opacity=".8"/>'
    near += '<rect x="-300" y="1340" width="1680" height="900" fill="#26382c"/><rect x="-300" y="1336" width="1680" height="12" fill="#3a4e3a"/>'
    for i in range(18): near += f'<ellipse cx="{r.randint(20,1060)}" cy="{r.randint(1400,1900)}" rx="{r.randint(9,20)}" ry="{r.randint(5,9)}" fill="#3a4a3a" stroke="#1a2a1e" stroke-width="3"/>'
    return out + f'<g id="s{n}_near">{near}</g>'

def bg_dong(n, mood='night'):
    r = _rd.Random(n * 7 + 3)
    cfg = {'night': ('url(#gNight)', '#16243a', '#1c2e3e', '#1d3328', '#2f4a3a', '#46473c', '#12202a'),
           'day': (f'url(#gDay{n})', '#7fa86a', '#8fb878', '#8fb858', '#5d8a3e', '#d2b27c', '#4a7a3a'),
           'dawn': ('url(#gDawn)', '#6a8a5a', '#7a9a62', '#a9bf6a', '#6a8a3a', '#cfae7a', '#4a6a3a')}[mood]
    sky, h1, h2, gro, edge, path, tree = cfg
    out = f'<g id="s{n}_far"><defs><linearGradient id="gDay{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7ec0ee"/><stop offset=".6" stop-color="#bfe2f4"/><stop offset="1" stop-color="#e8f4e0"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="2600" fill="{sky}"/>'
    if mood == 'night':
        out += '<circle cx="800" cy="330" r="200" fill="#f4eed8" opacity=".1"/><circle cx="800" cy="330" r="86" fill="#f6f0dc"/><circle cx="776" cy="312" r="16" fill="#e2dcc4" opacity=".6"/>'
        out += ''.join(f'<circle class="s{n}_star" cx="{(k*173)%1080}" cy="{40+(k*97)%560}" r="{2+k%3}" fill="#fff6d8" opacity=".{4+k%5}"/>' for k in range(40))
    elif mood == 'day':
        out += '<circle cx="840" cy="330" r="190" fill="url(#gSun)" opacity=".7"/><circle cx="840" cy="330" r="70" fill="#fffbe6"/>'
        out += '<circle cx="230" cy="380" r="46" fill="#f4f0e0" opacity=".7"/><circle cx="250" cy="370" r="40" fill="#bfe2f4" opacity=".95"/>' + cloud(450, 260, .8, .5)
    else:
        out += '<circle cx="860" cy="430" r="200" fill="url(#gSun)" opacity=".7"/><circle cx="860" cy="430" r="70" fill="#fffbe6"/>' + cloud(240, 360, 1.0)
    out += f'<path d="M-100 1000 Q150 880 420 960 T1180 930 L1180 1060 L-100 1060Z" fill="{h1}"/><path d="M-100 1020 Q250 940 560 1010 T1180 990 L1180 1060 L-100 1060Z" fill="{h2}"/>'
    for x in (80, 300, 700, 960): out += f'<ellipse cx="{x}" cy="{960+(x%3)*14}" rx="90" ry="64" fill="{tree}" opacity=".9"/>'
    if mood == 'night': out += '<g opacity=".7">' + hut(210, 1020, 1.2) + hut(640, 1018, 1.0) + '</g><rect x="196" y="990" width="16" height="14" fill="#ffd488"/><rect x="632" y="992" width="14" height="12" fill="#ffd488"/>'
    out += '</g>'
    near = f'<rect x="-300" y="1040" width="1680" height="1100" fill="{gro}"/><rect x="-300" y="1040" width="1680" height="14" fill="{edge}"/>'
    near += f'<polygon points="340,1042 740,1042 1180,2100 -100,2100" fill="{path}" opacity=".85"/>'
    for k in range(7): near += f'<path d="M-300 {1110+k*130} L1380 {1110+k*130}" stroke="{edge}" stroke-width="4" opacity=".35"/>'
    for i in range(16):
        gx, gy = r.randint(20, 1060), r.randint(1100, 1900)
        near += f'<path d="M{gx} {gy} q-6 -26 -14 -34 M{gx} {gy} q2 -30 4 -42 M{gx} {gy} q8 -22 18 -30" stroke="{tree}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    for i in range(14): near += f'<ellipse cx="{r.randint(20,1060)}" cy="{r.randint(1100,1900)}" rx="{r.randint(8,18)}" ry="{r.randint(4,8)}" fill="{path}" stroke="{edge}" stroke-width="2"/>'
    if mood == 'night': near += ''.join(f'<circle class="s{n}_ff s{n}_ffo" cx="{r.randint(60,1020)}" cy="{r.randint(1100,1700)}" r="5" fill="#d8ff7a" opacity=".6"/>' for _ in range(12))
    return out + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'hien': bg_hien, 'dong_n': lambda n: bg_dong(n, 'night'), 'dong_d': lambda n: bg_dong(n, 'day'), 'dong_m': lambda n: bg_dong(n, 'dawn')})

def night_anim(n, a, d, bgk):
    js(f"tl.fromTo('.s{n}_ffo',{{opacity:.1}},{{opacity:.95,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},stagger:.17,ease:'sine.inOut'}},{a:.2f});")
    js(f"tl.to('.s{n}_ffo',{{x:'+=36',y:'-=26',duration:1.7,yoyo:true,repeat:{max(1,int(d/1.7))+1},stagger:.2,ease:'sine.inOut'}},{a:.2f});")
    for bx in (40, 1040):
        js(f"if(document.getElementById('s{n}_bbs{bx}'))tl.fromTo('#s{n}_bbs{bx}',{{rotation:-1.2}},{{rotation:1.4,svgOrigin:'{bx} 700',duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut'}},{a:.2f});")

# ---------- đồ vật ----------
def tre_back(n, tag, x, y, s=1.0):
    o = ''
    cs = [(-150, -1, 520), (-100, -.6, 640), (-50, -.3, 700), (0, 0, 740), (50, .3, 690), (100, .6, 620), (150, 1, 500), (-20, -.15, 600), (25, .2, 560)]
    for i, (dx, bend, h) in enumerate(cs):
        h *= s; bx = x + dx * s; cx = bx + bend * 30 * s; cy = y - h * .6; tx = bx + bend * 90 * s; ty = y - h
        o += f'<path d="M{bx} {y} Q{cx} {cy} {tx} {ty}" stroke="#2f4a2a" stroke-width="{22*s:.0f}" fill="none" stroke-linecap="round"/><path d="M{bx} {y} Q{cx} {cy} {tx} {ty}" stroke="#8a9a42" stroke-width="{15*s:.0f}" fill="none" stroke-linecap="round"/>'
        for t in (.25, .45, .65, .85):
            px = (1 - t) ** 2 * bx + 2 * t * (1 - t) * cx + t * t * tx; py = (1 - t) ** 2 * y + 2 * t * (1 - t) * cy + t * t * ty
            o += f'<path d="M{px-9*s:.0f} {py:.0f} h{18*s:.0f}" stroke="#3a4a1a" stroke-width="4"/><path d="M{px+8*s:.0f} {py:.0f} l{16*s:.0f} {-8*s:.0f} l{-8*s:.0f} {16*s:.0f}Z" fill="#6a4a1a" stroke="#2f2a10" stroke-width="2"/>'
        for ang in (-150, -100, -40, -70):
            o += _leaf(tx, ty, 130 * s, ang + bend * 10, '#5f9a44', w=16 * s, drop=12 * s, rib=False)
    return G(n, tag, o)
def tre_front(n, tag, x, y, s=1.0):
    o = f'<ellipse cx="{x}" cy="{y+30}" rx="{270*s}" ry="{120*s}" fill="#3f6a34" stroke="{_E}" stroke-width="5"/><ellipse cx="{x-60*s}" cy="{y}" rx="{150*s}" ry="{70*s}" fill="#5c9a48" opacity=".8"/>'
    for k, ang in enumerate((-176, -150, -125, -100, -75, -50, -26, -4)):
        o += _leaf(x - 230 * s + k * 66 * s, y + 10, 150 * s, ang, ['#4f8a42', '#5f9a44', '#3f7a3a'][k % 3], w=18 * s, drop=14 * s, rib=False)
    for k in range(7): o += f'<path d="M{x-210*s+k*70*s:.0f} {y+30} l{12*s:.0f} {-30*s:.0f} l{12*s:.0f} {30*s:.0f}Z" fill="#6a4a1a" stroke="#2f2a10" stroke-width="2"/>'
    return G(n, tag, o)
def torch(n, tag, x, y, s=1.0):
    o = f'<path d="M{x} {y} L{x+10*s} {y-170*s}" stroke="#6a4020" stroke-width="{12*s:.0f}" stroke-linecap="round"/><circle cx="{x+12*s}" cy="{y-210*s}" r="{120*s}" fill="url(#gGlow)" opacity=".8"/>'
    o += f'<g id="s{n}_{tag}f"><path d="M{x+10*s} {y-160*s} Q{x-18*s} {y-210*s} {x+10*s} {y-270*s} Q{x+42*s} {y-210*s} {x+10*s} {y-160*s}Z" fill="#ff8a2a" stroke="#8a2a10" stroke-width="3"/><path d="M{x+10*s} {y-170*s} Q{x-4*s} {y-205*s} {x+10*s} {y-235*s} Q{x+24*s} {y-205*s} {x+10*s} {y-170*s}Z" fill="#ffd45a"/></g>'
    return G(n, tag, o)
def flick(n, tag, a, d):
    js(f"tl.fromTo('#s{n}_{tag}f',{{scaleY:.92,scaleX:1.05,transformOrigin:'50% 100%'}},{{scaleY:1.12,scaleX:.94,transformOrigin:'50% 100%',duration:.18,yoyo:true,repeat:{int(d/.18)+1}}},{a:.2f});")
def bench(n, x, y, w):
    return (f'<rect x="{x-w/2}" y="{y-58}" width="{w}" height="70" rx="10" fill="url(#gWood)" stroke="#1a0e08" stroke-width="6"/><path d="M{x-w/2+14} {y-34} H{x+w/2-14}" stroke="#e8c88a" stroke-width="3" opacity=".4"/>'
            f'<rect x="{x-w/2+24}" y="{y+10}" width="22" height="80" fill="#5a3a1c" stroke="#1a0e08" stroke-width="5"/><rect x="{x+w/2-46}" y="{y+10}" width="22" height="80" fill="#5a3a1c" stroke="#1a0e08" stroke-width="5"/>')
def oillamp(n, x, y, s=1.0):
    o = f'<circle id="s{n}_gl" cx="{x}" cy="{y-60*s}" r="{300*s}" fill="url(#gGlow)" opacity="0"/>'
    o += f'<ellipse cx="{x}" cy="{y}" rx="{34*s}" ry="{10*s}" fill="#8a5a2a" stroke="#2a1008" stroke-width="4"/><path d="M{x-30*s} {y} Q{x-44*s} {y-44*s} {x} {y-48*s} Q{x+44*s} {y-44*s} {x+30*s} {y}Z" fill="#c8a050" stroke="#2a1008" stroke-width="4"/>'
    o += f'<path d="M{x-16*s} {y-46*s} Q{x-24*s} {y-100*s} {x} {y-120*s} Q{x+24*s} {y-100*s} {x+16*s} {y-46*s}Z" fill="#fff3d0" opacity=".35" stroke="#2a1008" stroke-width="4"/>'
    o += f'<g id="s{n}_fl" opacity="0"><path d="M{x} {y-50*s} Q{x-12*s} {y-76*s} {x} {y-104*s} Q{x+12*s} {y-76*s} {x} {y-50*s}Z" fill="#ff9a2a" stroke="#8a2a10" stroke-width="2"/><path d="M{x} {y-52*s} Q{x-6*s} {y-70*s} {x} {y-86*s} Q{x+6*s} {y-70*s} {x} {y-52*s}Z" fill="#ffe27a"/></g>'
    return o
def bottle(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-22 -90 L-22 -40 Q-52 -20 -52 40 L-52 80 Q-52 96 -36 96 L36 96 Q52 96 52 80 L52 40 Q52 -20 22 -40 L22 -90Z" fill="#8ac0a0" stroke="#1a2a20" stroke-width="6" stroke-linejoin="round"/>'
            '<rect x="-24" y="-108" width="48" height="22" rx="6" fill="#c8a040" stroke="#1a2a20" stroke-width="5"/><rect x="-40" y="10" width="80" height="50" fill="#f4eed8" stroke="#1a2a20" stroke-width="4"/></g>')
def phone(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-38" y="-70" width="76" height="130" rx="12" fill="#1a1e2a" stroke="#0a0c12" stroke-width="5"/><rect x="-30" y="-58" width="60" height="100" rx="6" fill="#7ad0f0"/>'
            '<path d="M-30 -20 Q-10 -30 4 -12 T30 -14" stroke="#fff" stroke-width="3" fill="none" opacity=".8"/><path d="M0 -4 q-14 -22 0 -34 q14 12 0 34Z" fill="#e0453a" stroke="#6a1a10" stroke-width="3"/><circle cx="0" cy="-26" r="5" fill="#fff"/></g>')
def flashlight(n, tag, x, y, s=1.0):
    return G(n, tag, f'<g transform="translate({x},{y}) scale({s})"><rect x="-14" y="-62" width="28" height="86" rx="8" fill="#c04a3a" stroke="#2a1008" stroke-width="5"/><path d="M-22 -62 L22 -62 L30 -86 L-30 -86Z" fill="#9aa0a8" stroke="#2a1008" stroke-width="5" stroke-linejoin="round"/><ellipse cx="0" cy="-86" rx="30" ry="9" fill="#fff3b0" stroke="#2a1008" stroke-width="4"/></g>')
def gps(n, tag, x, y, s=1.0):
    o = f'<rect x="{x-24*s}" y="{y-16*s}" width="{48*s}" height="{32*s}" rx="6" fill="#2a3a4a" stroke="#0a1018" stroke-width="4"/><circle cx="{x-10*s}" cy="{y}" r="{5*s}" fill="#5af08a"/><path d="M{x+10*s} {y-16*s} V{y-44*s}" stroke="#0a1018" stroke-width="5"/>'
    o += f'<path d="M{x-14*s} {y-62*s} q{14*s} {-14*s} {28*s} 0 M{x-26*s} {y-76*s} q{26*s} {-24*s} {52*s} 0" stroke="#7ad0f0" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return G(n, tag, o)
def satellite(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s}) rotate(-20)"><rect x="-26" y="-20" width="52" height="40" rx="6" fill="#c8ccd4" stroke="#2a2e3a" stroke-width="5"/><rect x="-110" y="-16" width="76" height="32" fill="#2a5aa0" stroke="#2a2e3a" stroke-width="4"/><rect x="34" y="-16" width="76" height="32" fill="#2a5aa0" stroke="#2a2e3a" stroke-width="4"/>'
            '<path d="M-72 -16 V16 M-50 -16 V16 M50 -16 V16 M72 -16 V16" stroke="#8ab0e0" stroke-width="3"/><circle cx="0" cy="0" r="8" fill="#e0453a"/></g>')
def stopsign(n, x, y, r=150, tag='st'):
    pts = ' '.join(f'{x+r*_m.cos(_m.radians(22.5+45*k)):.0f},{y+r*_m.sin(_m.radians(22.5+45*k)):.0f}' for k in range(8))
    return G(n, tag, f'<polygon points="{pts}" fill="#d63a2a" stroke="#fff3d6" stroke-width="10"/>' + txt(x, y + 30, 'DỪNG', 84, '#fff3d6'))
def fist(x, y, s=1.0):
    o = f'<g transform="translate({x},{y}) scale({s})"><rect x="-100" y="-60" width="200" height="150" rx="46" fill="{SKIN}" stroke="#3a1a0c" stroke-width="7"/>'
    o += ''.join(f'<rect x="{-100+i*50}" y="-96" width="48" height="76" rx="22" fill="{SKIN}" stroke="#3a1a0c" stroke-width="6"/>' for i in range(4))
    o += '<rect x="-64" y="-6" width="128" height="46" rx="23" fill="#ffd24a" opacity=".55" stroke="#c0801a" stroke-width="5" stroke-dasharray="10 8"/>'
    o += '<path d="M120 20 H72" stroke="#d63a2a" stroke-width="10" stroke-linecap="round"/><path d="M92 -2 L70 20 L92 42" stroke="#d63a2a" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
    return o
def cloud_g(x, y, sc=1.0, op=.96):
    return f'<g opacity="{op}" fill="#8a94a8" stroke="#5a6478" stroke-width="4"><ellipse cx="{x}" cy="{y}" rx="{150*sc}" ry="{40*sc}"/><ellipse cx="{x-70*sc}" cy="{y-26*sc}" rx="{80*sc}" ry="{34*sc}"/><ellipse cx="{x+50*sc}" cy="{y-34*sc}" rx="{96*sc}" ry="{40*sc}"/></g>'
def bubble(n, tag, x, y, rx, ry, tx, ty):
    return G(n, tag, f'<path d="M{x-40} {y+ry-20} L{tx} {ty} L{x+50} {y+ry-30}Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="7" stroke-linejoin="round"/><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8"/><ellipse cx="{x}" cy="{y}" rx="{rx-16}" ry="{ry-16}" fill="#e8f0e0" opacity=".6"/>')
def lit(n, x=540, y=900, r=560, op=.5): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#gGlow)" opacity="{op}"/>'
def slide(n, tag, a, t, dx, dur): js(f"tl.to('#s{n}_{tag}',{{x:{dx},duration:{dur:.2f},ease:'none'}},{a+t:.2f});")
def drawline(n, tag, a, t, dur): js(f"tl.fromTo('#s{n}_{tag}',{{strokeDashoffset:100}},{{strokeDashoffset:0,duration:{dur:.2f},ease:'none'}},{a+t:.2f});")
def pline(n, tag, d_attr, col='#ffd24a', w=10):
    return f'<path id="s{n}_{tag}" d="{d_attr}" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'

# ---------- cảnh tập 15 ----------
def title(n, text, col='#a6e04a', y=330, size=84, tag='pq'):
    return G(n, tag, txt(540, y, text, size, col))
def curls(x, y, col='#ff9ac0', k=3, dx=70):
    return ''.join(f'<path d="M{x+i*dx} {y} q-24 -34 0 -64 t0 -64" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round" opacity=".85"/>' for i in range(k))
def ghost(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-60 0 Q-70 -120 0 -130 Q70 -120 60 0 L40 -16 L20 0 L0 -16 L-20 0 L-40 -16Z" fill="#f4f4ff" stroke="#3a3a5a" stroke-width="6" stroke-linejoin="round"/>'
            '<ellipse cx="-22" cy="-82" rx="8" ry="12" fill="#2a2a4a"/><ellipse cx="22" cy="-82" rx="8" ry="12" fill="#2a2a4a"/><ellipse cx="0" cy="-52" rx="9" ry="12" fill="#2a2a4a"/></g>')
def dog(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="-60" rx="80" ry="46" fill="#c8964a" stroke="#3a1a0c" stroke-width="6"/>'
            '<path d="M70 -70 q40 -50 52 -70" stroke="#3a1a0c" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M70 -70 q40 -50 52 -70" stroke="#c8964a" stroke-width="12" fill="none" stroke-linecap="round"/>'
            '<circle cx="-84" cy="-92" r="40" fill="#d6a45a" stroke="#3a1a0c" stroke-width="6"/><path d="M-110 -122 l-12 -34 l34 18Z M-70 -126 l22 -30 l8 36Z" fill="#8a5a2a" stroke="#3a1a0c" stroke-width="5" stroke-linejoin="round"/>'
            '<ellipse cx="-110" cy="-84" rx="16" ry="12" fill="#3a1a0c"/><circle cx="-92" cy="-102" r="6" fill="#2a1008"/><path d="M-120 -66 q14 24 28 0Z" fill="#e8706a" stroke="#3a1a0c" stroke-width="3"/>'
            '<rect x="-52" y="-24" width="20" height="26" fill="#b8863a" stroke="#3a1a0c" stroke-width="5"/><rect x="34" y="-24" width="20" height="26" fill="#b8863a" stroke="#3a1a0c" stroke-width="5"/></g>')
def eyes(x, y):
    return f'<ellipse cx="{x-22}" cy="{y}" rx="10" ry="14" fill="#ffe27a"/><ellipse cx="{x+22}" cy="{y}" rx="10" ry="14" fill="#ffe27a"/>'
def incense(x, y, s=1.0):
    st = ''.join(f'<path d="M{x+i*30*s} {y} v{-200*s}" stroke="#a8641e" stroke-width="{7*s}" stroke-linecap="round"/><circle cx="{x+i*30*s}" cy="{y-200*s}" r="{7*s}" fill="#ff5a2a"/><path d="M{x+i*30*s} {y-210*s} q-26 -40 0 -80 t0 -80" stroke="#e8e8e8" stroke-width="7" fill="none" opacity=".7" stroke-linecap="round"/>' for i in (-1, 0, 1))
    return st + f'<ellipse cx="{x}" cy="{y+6}" rx="{70*s}" ry="{16*s}" fill="#8a5a2a" stroke="#2a1008" stroke-width="5"/>'
def warn(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -130 L120 70 L-120 70Z" fill="#ffd24a" stroke="#3a1a0c" stroke-width="10" stroke-linejoin="round"/><path d="M0 -60 v70" stroke="#3a1a0c" stroke-width="18" stroke-linecap="round"/><circle cx="0" cy="40" r="11" fill="#3a1a0c"/></g>'
def xmark(x, y, r=110, col='#e03a2a'):
    return f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="18"/><path d="M{x-r*.7} {y-r*.7} L{x+r*.7} {y+r*.7}" stroke="{col}" stroke-width="18" stroke-linecap="round"/></g>'

@shot(0)
def s_di_dem(n, a, d):
    c = tre_back(n, 'tb', 900, 1040, .5) + U('manW', 520, 1040, 1.7) + G(n, 'bt', bottle(540, 520, 1.1)) + G(n, 'xx', xmark(540, 520, 150)) + title(n, 'ĐỪNG XỨC NƯỚC HOA', '#ff5a4a', 300, 78)
    pop(n, 'bt', a + d * .4, .4, 30); pop(n, 'xx', a + d * .6, .3, 0); pop(n, 'pq', a + .5, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'dong_n'
@shot(1)
def s_truyen_mieng(n, a, d):
    c = lit(n) + U('manO', 250, 1040, 1.6) + U('ba', 800, 1040, 1.5) + G(n, 'cm', '<rect x="230" y="480" width="620" height="150" rx="40" fill="#4a2a14" stroke="#ffd24a" stroke-width="9"/>' + txt(540, 580, 'TRUYỀN MIỆNG', 78, '#fff3d6')) + title(n, 'KHÔNG SÁCH NÀO GHI', '#ffd24a', 300, 74)
    pop(n, 'cm', a + .4, .4, 30); pop(n, 'pq', a + d * .5, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien'
@shot(2)
def s_chai_toc(n, a, d):
    c = lit(n) + U('kid', 400, 1040, 1.7) + U('me', 760, 1040, 1.6) + G(n, 'bt', bottle(760, 580, .9)) + title(n, 'NHÀ BÁC GIỖ', '#ffd24a', 330, 84)
    pop(n, 'bt', a + d * .55, .4, 30); pop(n, 'pq', a + .5, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien'
@shot(3)
def s_ba_xua(n, a, d):
    c = lit(n) + U('ba', 300, 1040, 1.5) + U('kid', 560, 1040, 1.7) + U('me', 850, 1040, 1.6) + G(n, 'xx', xmark(850, 660, 80)) + title(n, 'BÀ XUA TAY', '#ff5a4a', 330, 92)
    pop(n, 'xx', a + d * .35, .3, 0); pop(n, 'pq', a + .4, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien'
@shot(4)
def s_be_hoi(n, a, d):
    c = lit(n) + U('ba', 330, 1040, 1.5) + U('kid', 740, 1040, 1.8) + bench(n, 540, 1040, 760) + G(n, 'q', txt(780, 560, '?', 220, '#ffd24a')) + title(n, 'SAO LẠI KHÔNG ĐƯỢC?', '#ffd24a', 330, 76)
    pop(n, 'q', a + d * .35, .4, 30); pop(n, 'pq', a + .5, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien'
@shot(5)
def s_ba_le(n, a, d):
    c = lit(n) + U('ba', 330, 1040, 1.5) + U('kid', 760, 1040, 1.7) + bench(n, 540, 1040, 760) + G(n, 'num', txt(540, 640, '3 LẼ', 180, '#a6e04a')) + title(n, 'BÀ HIỂU THEO', '#ffd24a', 330, 84)
    pop(n, 'pq', a + .4, .4, 30); pop(n, 'num', a + d * .5, .5, 40); cam(n, a, d, 'in', '540 800'); return c, 'hien'
@shot(6)
def s_nhang(n, a, d):
    c = lit(n) + U('ba', 220, 1040, 1.5) + G(n, 'inc', '<circle cx="640" cy="720" r="230" fill="#fff3d6" stroke="#ffd24a" stroke-width="12"/>' + incense(640, 860, 1.0)) + title(n, 'LẼ 1, NHANG LÀ LỜI MỜI', '#a6e04a', 340, 64)
    pop(n, 'inc', a + .5, .5, 30); pop(n, 'pq', a + d * .35, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien'
@shot(7)
def s_thom_moi(n, a, d):
    c = lit(n) + U('ba', 220, 1040, 1.5) + U('kid', 860, 1040, 1.7) + G(n, 'inc', incense(540, 900, 1.2)) + G(n, 'eq', txt(540, 600, 'THƠM = MỜI', 120, '#ffd24a')) + title(n, 'NGƯỜI XƯA NGHĨ VẬY', '#a6e04a', 330, 74)
    pop(n, 'eq', a + d * .35, .5, 40); pop(n, 'pq', a + .4, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien'
@shot(8)
def s_thom_lung(n, a, d):
    c = tre_back(n, 'tb', 900, 1040, .8) + G(n, 'ey', eyes(840, 760)) + U('manW', 380, 1040, 1.7) + G(n, 'cu', curls(470, 760, '#ff9ac0', 3, 70)) + title(n, 'THƠM LỪNG GIỮA ĐÊM', '#ff5a4a', 300, 76)
    pop(n, 'cu', a + .4, .5, 20); pop(n, 'ey', a + d * .6, .3, 0); pop(n, 'pq', a + .6, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'dong_n'
@shot(9)
def s_mui_bay_xa(n, a, d):
    c = U('manW', 200, 1040, 1.5) + G(n, 'cu', curls(700, 600, '#ff9ac0', 5, 120)) + title(n, 'MÙI BAY RẤT XA', '#ffd24a', 300, 84)
    js(f"tl.fromTo('#s{n}_cu',{{x:-250,opacity:0}},{{x:100,opacity:.9,duration:{d*.8:.2f},ease:'none'}},{a+.3:.2f});")
    pop(n, 'pq', a + .5, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'dong_n'
@shot(10)
def s_ai_biet(n, a, d):
    c = U('manW', 200, 1040, 1.5) + G(n, 'cu', curls(560, 600, '#ff9ac0', 4, 110)) + U('manO', 880, 1040, 1.5) + G(n, 'ex', txt(880, 640, '!', 200, '#ff5a4a')) + title(n, 'AI GẦN CŨNG BIẾT', '#ff5a4a', 300, 84)
    pop(n, 'cu', a + .3, .5, 20); pop(n, 'ex', a + d * .55, .3, 30); pop(n, 'pq', a + .5, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'dong_n'
@shot(11)
def s_cho_sua(n, a, d):
    c = tre_back(n, 'tb', 900, 1040, .7) + G(n, 'dg', dog(760, 1020, 1.5)) + G(n, 'ga', txt(800, 640, 'GÂU!', 120, '#ffd24a')) + U('manW', 300, 1040, 1.7) + title(n, 'CHÓ SỦA, BỤI XÀO XẠC', '#ff5a4a', 300, 70)
    js(f"tl.to('#s{n}_dg',{{y:-14,duration:.22,yoyo:true,repeat:{int(d/.22)},ease:'sine.inOut'}},{a+.3:.2f});")
    pop(n, 'ga', a + .5, .3, 30); pop(n, 'pq', a + .4, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'dong_n'
@shot(12)
def s_so_ma(n, a, d):
    c = tre_back(n, 'tb', 800, 1040, 1.0) + G(n, 'gh', ghost(800, 800, 1.7)) + U('manW', 300, 1040, 1.7) + title(n, 'NGƯỜI SỢ THẤY MA', '#ff5a4a', 300, 80)
    pop(n, 'gh', a + d * .4, .5, 30); pop(n, 'pq', a + .4, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'dong_n'
@shot(13)
def s_dau_ve(n, a, d):
    c = U('manW', 400, 1040, 1.8) + G(n, 'bb', '<g transform="translate(0,140)"><ellipse cx="740" cy="540" rx="290" ry="230" fill="#e8ecff" stroke="#3a3a5a" stroke-width="9"/><circle cx="540" cy="760" r="26" fill="#e8ecff" stroke="#3a3a5a" stroke-width="7"/><circle cx="490" cy="830" r="15" fill="#e8ecff" stroke="#3a3a5a" stroke-width="6"/>' + '<path d="M620 560 q-10 -90 40 -100 q70 -10 60 100Z" fill="#2a2a3a"/>' + eyes(670, 520) + '<path d="M800 600 q0 -80 50 -80 q50 0 40 80Z" fill="#2a2a3a"/>' + eyes(845, 570) + '</g>') + title(n, 'TỐI OM, ĐẦU TỰ VẼ HÌNH', '#ffd24a', 300, 62)
    pop(n, 'bb', a + d * .3, .5, 30); pop(n, 'pq', a + .4, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'dong_n'
@shot(14)
def s_meo_hoi(n, a, d):
    c = lit(n) + U('ba', 330, 1040, 1.5) + U('kid', 760, 1040, 1.7) + bench(n, 540, 1040, 760) + G(n, 'st', '<path d="M540 700 q-24 -34 0 -64 t0 -64 M610 720 q-24 -34 0 -64 t0 -64 M680 700 q-24 -34 0 -64 t0 -64" stroke="#9ac040" stroke-width="10" fill="none" stroke-linecap="round" opacity=".85"/>') + title(n, 'MẸO DÙNG THỨ HÔI', '#ffd24a', 330, 80)
    pop(n, 'st', a + d * .35, .4, 20); pop(n, 'pq', a + .4, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien'
@shot(15)
def s_hoi_tranh(n, a, d):
    c = lit(n) + U('ba', 250, 1040, 1.5) + G(n, 'st', '<path d="M540 760 q-24 -34 0 -64 t0 -64 M610 780 q-24 -34 0 -64 t0 -64 M680 760 q-24 -34 0 -64 t0 -64" stroke="#9ac040" stroke-width="10" fill="none" stroke-linecap="round" opacity=".85"/>') + G(n, 'gh', ghost(880, 960, 1.3)) + title(n, 'MÙI HÔI AI CŨNG TRÁNH', '#a6e04a', 330, 68)
    js(f"tl.to('#s{n}_gh',{{x:260,duration:{d*.7:.2f},ease:'power2.in'}},{a+d*.4:.2f});")
    pop(n, 'st', a + .3, .4, 20); pop(n, 'pq', a + .5, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien'
@shot(16)
def s_be_bit_mui(n, a, d):
    c = lit(n) + U('kid', 540, 1040, 2.0) + G(n, 'hd', '<path d="M592 905 L640 842 L556 818" stroke="#3a1a0c" stroke-width="40" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M592 905 L640 842 L556 818" stroke="#ef7d70" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="540" cy="814" rx="28" ry="19" fill="#f0c9a0" stroke="#3a1a0c" stroke-width="5"/><path d="M520 808 q18 -8 36 0" stroke="#3a1a0c" stroke-width="3.5" fill="none" stroke-linecap="round"/>') + U('ba', 140, 1040, 1.3) + G(n, 'st', '<path d="M780 700 q-24 -34 0 -64 t0 -64 M850 720 q-24 -34 0 -64 t0 -64 M920 700 q-24 -34 0 -64 t0 -64" stroke="#9ac040" stroke-width="10" fill="none" stroke-linecap="round" opacity=".85"/>') + title(n, 'BÉ BỊT MŨI, CƯỜI', '#ffd24a', 330, 80)
    appear(n, 'hd', a, .5); pop(n, 'st', a + .3, .4, 20); pop(n, 'pq', a + .4, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien'
@shot(17)
def s_me_cat(n, a, d):
    c = lit(n) + U('me', 360, 1040, 1.6) + table(800, 940, 300) + G(n, 'bt', bottle(360, 780, .9)) + title(n, 'CẤT LỌ NƯỚC HOA', '#a6e04a', 330, 80)
    moveto(n, 'bt', a, d * .35, 440, 150, .8); pop(n, 'pq', a + .4, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien'
@shot(18)
def s_den_ban(n, a, d):
    c = lit(n) + U('ba', 330, 1040, 1.5) + U('kid', 760, 1040, 1.7) + bench(n, 540, 1040, 760) + G(n, 'lamp', oillamp(n, 540, 700, 1.4)) + title(n, 'CÓ ĐÈN, CÓ BẠN', '#a6e04a', 330, 88)
    appear(n, 'fl', a, 0); js(f"tl.set('#s{n}_gl',{{opacity:.9}},{a:.2f});")
    pop(n, 'pq', a + .5, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien'
@shot(19)
def s_di_bo(n, a, d):
    c = G(n, 'lamp', oillamp(n, 500, 800, 1.3)) + U('ba', 330, 1040, 1.5) + U('kid', 560, 1040, 1.7) + U('me', 800, 1040, 1.6) + title(n, 'ĐI CÙNG NHAU', '#a6e04a', 330, 92)
    appear(n, 'fl', a, 0); js(f"tl.set('#s{n}_gl',{{opacity:.9}},{a:.2f});"); slide(n, 'lamp', a, .3, 150, d * .8)
    pop(n, 'pq', a + .5, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'dong_n'
@shot(20)
def s_nhac(n, a, d):
    c = lit(n) + U('ba', 330, 1040, 1.5) + U('kid', 760, 1040, 1.7) + bench(n, 540, 1040, 760) + G(n, 'wn', warn(540, 640, 1.2)) + title(n, 'NHẮC MÌNH CẨN THẬN', '#ffd24a', 330, 74)
    pop(n, 'wn', a + d * .3, .5, 40); pop(n, 'pq', a + .4, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien'
@shot(21)
def s_que_ban(n, a, d):
    c = lit(n) + U('kid', 540, 1040, 2.0) + U('ba', 130, 1040, 1.3) + plaque(n, 540, 470, 'NHÀ BẠN CÓ LỜI DẶN ĐI ĐÊM?', 1.0, 'pq', 1000, 140, 46) + G(n, 'q', txt(880, 760, '?', 220, '#ffd24a'))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'q', a + d * .5, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien'
@shot(22)
def s_binh_luan(n, a, d):
    c = lit(n) + U('kid', 380, 1040, 1.9) + U('ba', 800, 1040, 1.4) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 520, 'BÌNH LUẬN', 100, '#c0301a') + '<circle cx="380" cy="425" r="9" fill="#6a4a2a"/><circle cx="420" cy="425" r="9" fill="#6a4a2a"/><circle cx="460" cy="425" r="9" fill="#6a4a2a"/>')
    pop(n, 'cm', a + .2, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien'

_names = ['s_di_dem','s_truyen_mieng','s_chai_toc','s_ba_xua','s_be_hoi','s_ba_le','s_nhang','s_thom_moi','s_thom_lung','s_mui_bay_xa','s_ai_biet','s_cho_sua','s_so_ma','s_dau_ve','s_meo_hoi','s_hoi_tranh','s_be_bit_mui','s_me_cat','s_den_ban','s_di_bo','s_nhac','s_que_ban','s_binh_luan']
PLAN = [(i, 1.0, f, 0) for i, f in enumerate(_names)]
