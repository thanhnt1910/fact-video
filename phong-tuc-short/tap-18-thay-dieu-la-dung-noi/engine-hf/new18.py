

# ===== tập 18: nước hoa đi đêm =====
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

# ---------- nền mới tập 15 (không dùng lại nền tập trước) ----------
def _stars(n, cnt=34, ymax=480):
    return ''.join(f'<circle class="s{n}_star" cx="{(k*173)%1080}" cy="{40+(k*97)%ymax}" r="{2+k%3}" fill="#fff6d8" opacity=".{4+k%5}"/>' for k in range(cnt))
def _moon(x, y, r=84):
    return f'<circle cx="{x}" cy="{y}" r="{r*2.3:.0f}" fill="#f4eed8" opacity=".09"/><circle cx="{x}" cy="{y}" r="{r}" fill="#f6f0dc"/><circle cx="{x-24}" cy="{y-18}" r="14" fill="#e2dcc4" opacity=".6"/><circle cx="{x+22}" cy="{y+20}" r="10" fill="#e2dcc4" opacity=".5"/>'
def _fireflies(n, r, y0=1060, y1=1700, k=12):
    return ''.join(f'<circle class="s{n}_ffo" cx="{r.randint(60,1020)}" cy="{r.randint(y0,y1)}" r="5" fill="#d8ff7a" opacity=".6"/>' for _ in range(k))

# ---------- nền mới tập 18 (rừng chiều, rừng sương, bìa rừng, biển, bờ biển) ----------
def _pine(x, base, h, s=1.0, col='#1c4a2e', edge='#0a1a10'):
    o = f'<rect x="{x-9*s}" y="{base-h*.22}" width="{18*s}" height="{h*.22}" fill="#4a3220"/>'
    for k in range(4):
        w = (130 - k * 26) * s; y = base - h * .18 - k * h * .21
        o += f'<polygon points="{x-w},{y} {x},{y-h*.36} {x+w},{y}" fill="{col}" stroke="{edge}" stroke-width="4" stroke-linejoin="round"/>'
    return o
def _fogband(y, op=.35, col='#dfe8f0'):
    return f'<path d="M-200 {y} q120 -50 240 0 t240 0 t240 0 t240 0 t240 0 t240 0 V{y+150} H-200Z" fill="{col}" opacity="{op}"/>'
def bg_rung18(n, v='c'):
    r = _rd.Random(n * 17 + 2); edge = '#0a1a10'
    if v == 'c': top, bot, hill, tc = '#f08a4a', '#ffe0a0', '#3a4a3a', '#1c4a2e'
    else: top, bot, hill, tc = '#1a2440', '#5a6a8a', '#26324a', '#142a2a'
    o = f'<g id="s{n}_far"><defs><linearGradient id="rg{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="2600" fill="url(#rg{n})"/>'
    if v == 'c': o += '<circle cx="300" cy="700" r="110" fill="#fff0b0" opacity=".9"/><circle cx="300" cy="700" r="280" fill="url(#gGlow)" opacity=".5"/>'
    else: o += _stars(n) + '<path d="M-100 780 L180 420 L360 640 L560 360 L780 650 L960 470 L1180 780Z" fill="#202c44" stroke="#0e1626" stroke-width="5"/><path d="M180 420 L130 500 L200 480 L240 520Z M560 360 L500 450 L570 430 L620 480Z" fill="#8a98b8" opacity=".6"/>'
    o += f'<path d="M-100 860 Q250 760 560 840 T1180 800 V1040 H-100Z" fill="{hill}"/>'
    o += f'<g id="s{n}_fogf">' + _fogband(800, .3) + '</g>'
    o += f'<g id="s{n}_tr">' + ''.join(_pine(x, 1040, h, s, tc if k % 2 else '#245a38') for k, (x, h, s) in enumerate(((40, 520, 1.0), (240, 640, 1.2), (560, 480, .9), (860, 600, 1.1), (1040, 520, 1.0)))) + '</g>'
    o += '</g>'
    near = f'<rect x="-300" y="1040" width="1680" height="1100" fill="{"#4a3a24" if v == "c" else "#2a2e26"}"/><rect x="-300" y="1034" width="1680" height="12" fill="#2a3a1a"/>'
    near += f'<polygon points="440,1042 680,1042 1000,2100 80,2100" fill="{"#7a6444" if v == "c" else "#4a4a3a"}" opacity=".9"/>'
    near += ''.join(f'<ellipse cx="{r.randint(0,1080)}" cy="{r.randint(1090,1900)}" rx="{r.randint(14,40)}" ry="{r.randint(5,13)}" fill="#c8883a" opacity=".5"/>' for _ in range(16)) if v == 'c' else ''
    near += ''.join(f'<path d="M{r.randint(0,1080)} {r.randint(1090,1900)} l7 -26 l7 26" stroke="#3a6a2a" stroke-width="4" fill="none"/>' for _ in range(22))
    near += f'<g id="s{n}_fogn">' + _fogband(1180, .28) + _fogband(1420, .22) + '</g>'
    if v == 's': near += _fireflies(n, r)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_bia(n):
    r = _rd.Random(n * 5 + 1); edge = '#0a1a10'
    o = f'<g id="s{n}_far"><defs><linearGradient id="bg{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a8ad0"/><stop offset="1" stop-color="#ffe6b0"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="2600" fill="url(#bg{n})"/>'
    o += '<circle cx="760" cy="640" r="100" fill="#fff0b0"/><circle cx="760" cy="640" r="260" fill="url(#gGlow)" opacity=".5"/>' + ''.join(f'<g class="s{n}_cl"><ellipse cx="{cx}" cy="{cy}" rx="150" ry="40" fill="#fff" opacity=".85"/><ellipse cx="{cx+60}" cy="{cy-24}" rx="90" ry="36" fill="#fff" opacity=".85"/></g>' for cx, cy in ((220, 300), (700, 220)))
    o += '<path d="M-100 800 Q300 720 640 800 T1180 770 V1040 H-100Z" fill="#7ab45a"/>' + f'<g id="s{n}_tr">' + ''.join(_pine(x, 1040, h, s, '#1c5a30') for x, h, s in ((60, 560, 1.1), (200, 460, .9), (330, 520, 1.0))) + '</g>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#8aae5a"/><rect x="-300" y="1034" width="1680" height="12" fill="#4a7a2a"/>' + ''.join(f'<path d="M{r.randint(0,1080)} {r.randint(1090,1900)} l7 -28 l7 28 M{r.randint(0,1080)} {r.randint(1090,1900)} l-7 -24 l-7 24" stroke="#3a7a2a" stroke-width="4" fill="none"/>' for _ in range(30))
    near += '<polygon points="420,1042 680,1042 900,2100 140,2100" fill="#c8a868" opacity=".85"/>'
    return o + f'<g id="s{n}_near">{near}</g>'
def _wave(y, col, op, n, k):
    return f'<path class="s{n}_wv" d="M-300 {y} q75 -34 150 0 t150 0 t150 0 t150 0 t150 0 t150 0 t150 0 t150 0 t150 0 t150 0 V{y+260} H-300Z" fill="{col}" opacity="{op}"/>'
def _boat(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-160 0 Q-120 70 0 70 Q120 70 160 0Z" fill="#8a5a2a" stroke="#2a1608" stroke-width="7"/><path d="M0 0 V-230" stroke="#4a2a14" stroke-width="10"/><path d="M0 -230 L120 -40 H0Z" fill="#e8d8a8" stroke="#2a1608" stroke-width="6" stroke-linejoin="round"/></g>'
def bg_bien18(n):
    edge = '#0a1a24'
    o = f'<g id="s{n}_far"><defs><linearGradient id="bn{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2a5a"/><stop offset="1" stop-color="#4a7aa8"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="2600" fill="url(#bn{n})"/>' + _moon(780, 300, 90) + _stars(n)
    o += '<path d="M-100 760 L120 640 L300 700 L420 660 L600 760Z" fill="#14243a"/>'
    o += f'<rect x="-300" y="760" width="1680" height="300" fill="#2a5a8a"/>' + _wave(790, '#3a6a9a', .8, n, 0) + _wave(850, '#2a5a8a', .8, n, 1) + _wave(930, '#1a4a7a', .9, n, 2)
    o += f'<g id="s{n}_bt">' + _boat(540, 820, .7) + '</g><path d="M600 770 l40 -20 l50 20 l60 -26 l60 26" stroke="#f0f0ff" stroke-width="5" fill="none" opacity=".6"/>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#8a5a2a"/>' + ''.join(f'<path d="M-300 {1040+k*100} H1380" stroke="#5a3a18" stroke-width="5"/>' for k in range(11)) + ''.join(f'<path d="M{(k*190)%1080} {1040+(k%10)*100} v100" stroke="#5a3a18" stroke-width="4"/>' for k in range(16))
    near += '<rect x="-300" y="1030" width="1680" height="20" fill="#4a2a10"/><rect x="-30" y="860" width="40" height="190" fill="#6a4220" stroke="#2a1608" stroke-width="5"/><rect x="1070" y="860" width="40" height="190" fill="#6a4220" stroke="#2a1608" stroke-width="5"/>'
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_bo18(n):
    r = _rd.Random(n * 7 + 6)
    o = f'<g id="s{n}_far"><defs><linearGradient id="bo{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9a5a"/><stop offset="1" stop-color="#ffe9b8"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="2600" fill="url(#bo{n})"/>'
    o += '<circle cx="540" cy="700" r="120" fill="#fff0b0"/><circle cx="540" cy="700" r="300" fill="url(#gGlow)" opacity=".55"/>'
    o += '<rect x="-300" y="760" width="1680" height="290" fill="#3a8ab0"/>' + _wave(780, '#5aa8c8', .85, n, 0) + _wave(850, '#3a8ab0', .85, n, 1) + _wave(930, '#2a7a9e', .9, n, 2)
    o += f'<g id="s{n}_bt">' + _boat(540, 930, .7) + '</g>'
    o += f'<g id="s{n}_tr">' + ''.join(f'<path d="M{x} 1040 Q{x-10} 800 {x+6} 560" stroke="#5a4028" stroke-width="22" fill="none" stroke-linecap="round"/>' + ''.join(f'<path d="M{x+6} 560 q{dx} {dy} {dx*2} {dy+90}" stroke="#2a6a3a" stroke-width="7" fill="none" stroke-linecap="round"/>' for dx, dy in ((-70, -20), (-40, -50), (40, -50), (70, -20), (0, -60))) for x in (90, 1000)) + '</g>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#e8d098"/><rect x="-300" y="1034" width="1680" height="14" fill="#c8a868"/>' + ''.join(f'<ellipse cx="{r.randint(0,1080)}" cy="{r.randint(1090,1900)}" rx="{r.randint(14,40)}" ry="{r.randint(4,10)}" fill="#c8a868" opacity=".7"/>' for _ in range(24)) + ''.join(f'<path d="M{r.randint(0,1080)} {r.randint(1090,1900)} q10 -16 20 0 q-10 6 -20 0Z" fill="#f4e8d0" stroke="#b89a68" stroke-width="2"/>' for _ in range(10))
    return o + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'rung_c': lambda n: bg_rung18(n, 'c'), 'rung_s': lambda n: bg_rung18(n, 's'), 'bia': bg_bia, 'bien': bg_bien18, 'bo': bg_bo18})
def bg_anim18(n, a, d, k):
    L = lambda s: js(s)
    js(f"tl.fromTo('.s{n}_ffo',{{opacity:.1}},{{opacity:.95,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},stagger:.17,ease:'sine.inOut'}},{a:.2f});tl.to('.s{n}_ffo',{{x:'+=36',y:'-=26',duration:1.7,yoyo:true,repeat:{max(1,int(d/1.7))+1},stagger:.2,ease:'sine.inOut'}},{a:.2f});")
    js(f"['fogf','fogn'].forEach(function(q,i){{var e=document.getElementById('s{n}_'+q);if(e)tl.fromTo(e,{{x:-70+i*40}},{{x:70-i*40,duration:{max(d,3):.2f},ease:'sine.inOut'}},{a:.2f});}});if(document.getElementById('s{n}_tr'))tl.fromTo('#s{n}_tr',{{rotation:-.7}},{{rotation:.7,svgOrigin:'540 1040',duration:2.4,yoyo:true,repeat:{max(1,int(d/2.4))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_wv')){{tl.fromTo('.s{n}_wv',{{x:0}},{{x:-150,duration:2.0,ease:'none',repeat:{max(1,int(d/2.0))+1}}},{a:.2f});}}if(document.getElementById('s{n}_bt'))tl.fromTo('#s{n}_bt',{{y:-8,rotation:-1.2}},{{y:8,rotation:1.2,svgOrigin:'540 900',duration:1.6,yoyo:true,repeat:{max(1,int(d/1.6))+1},ease:'sine.inOut'}},{a:.2f});tl.fromTo('.s{n}_cl',{{x:-30}},{{x:40,duration:{max(d,3):.2f},ease:'none'}},{a:.2f});")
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

# ---------- đồ vật và cảnh tập 16 ----------
def arcs(x, y, d=1, k=3, col='#ffd24a', s=1.0):
    return ''.join(f'<path d="M{x+d*i*46*s} {y-(40+i*22)*s} q{d*34*s} {(40+i*22)*s} 0 {(80+i*44)*s}" stroke="{col}" stroke-width="{9*s:.0f}" fill="none" stroke-linecap="round" opacity="{1-i*.2:.2f}"/>' for i in range(k))
def flame(x, y, s=1.0):
    return f'<g><path d="M{x} {y} Q{x-34*s} {y-40*s} {x} {y-110*s} Q{x+34*s} {y-40*s} {x} {y}Z" fill="#ff9a2a" stroke="#8a2a10" stroke-width="4"/><path d="M{x} {y-6*s} Q{x-16*s} {y-34*s} {x} {y-64*s} Q{x+16*s} {y-34*s} {x} {y-6*s}Z" fill="#ffe27a"/><circle cx="{x}" cy="{y-40*s}" r="{70*s}" fill="url(#gGlow)" opacity=".7"/></g>'
def heart(x, y, s=1.0):
    return f'<path d="M{x} {y+60*s} C{x-110*s} {y-10*s} {x-60*s} {y-90*s} {x} {y-30*s} C{x+60*s} {y-90*s} {x+110*s} {y-10*s} {x} {y+60*s}Z" fill="#e03a4a" stroke="#5a0a14" stroke-width="7" stroke-linejoin="round"/>'
def wisp(x, y, s=1.0):
    return f'<path d="M{x} {y} q{-30*s} {-40*s} 0 {-80*s} t0 {-80*s}" stroke="#e8f0ff" stroke-width="{16*s:.0f}" fill="none" stroke-linecap="round" opacity=".85"/><circle cx="{x}" cy="{y-170*s}" r="{22*s}" fill="#e8f0ff" opacity=".9"/>'
def shield(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -120 L100 -80 V10 Q100 90 0 130 Q-100 90 -100 10 V-80Z" fill="#a6e04a" stroke="#2a4a0a" stroke-width="9" stroke-linejoin="round"/><circle cx="0" cy="-10" r="38" fill="#fff3d0" stroke="#2a4a0a" stroke-width="6"/></g>'
def finger(kind, x, y, s):
    f = facexy(kind, x, y, s)
    return f'<rect x="{x-9}" y="{f["my"]-54}" width="18" height="70" rx="9" fill="#f0c9a0" stroke="#3a1a0c" stroke-width="4"/>'
def shush(n, x, y):
    return G(n, 'sh', f'<ellipse cx="{x}" cy="{y}" rx="170" ry="80" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8"/>' + txt(x, y + 28, 'SUỴT', 86, '#c0301a'))
def silh(x, y, s):
    return U('manO', x, y, s, ' style="filter:brightness(.16) saturate(.4)"')

# ---------- đồ vật và cảnh tập 18 ----------
def bubble(n, x, y, w, h, text, sz=56, col='#6a3a1a', key='bb', tail='l'):
    t = f'<path d="M{x-w/2+60} {y+h/2-6} l-30 60 l80 -56Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8" stroke-linejoin="round"/>' if tail == 'l' else f'<path d="M{x+w/2-60} {y+h/2-6} l30 60 l-80 -56Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8" stroke-linejoin="round"/>'
    return G(n, key, f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="36" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8"/>' + t + txt(x, y + sz * .34, text, sz, col))
def stump(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-70 0 Q-60 -80 -46 -150 L-20 -190 L10 -150 L30 -200 L52 -140 Q64 -70 74 0Z" fill="#6a4a2a" stroke="#2a1608" stroke-width="7" stroke-linejoin="round"/><path d="M-30 -60 Q0 -40 30 -66" stroke="#2a1608" stroke-width="4" fill="none"/></g>'
def treeshape(x, y, s=1.0):
    # cây khô có dáng như người đứng
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-14 0 L-14 -150 L-60 -190 M-14 -150 L26 -110 M16 0 V-170" stroke="#2a2218" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="2" cy="-210" r="34" fill="#2a2218"/></g>'
def silh2(x, y, s):
    return U('manO', x, y, s, ' style="filter:brightness(.14) saturate(.3)"')
def path_fork(n):
    return G(n, 'pf', '<path d="M540 1100 L540 860 M540 860 Q420 780 300 700 M540 860 Q660 780 800 700" stroke="#e8d098" stroke-width="22" fill="none" stroke-linecap="round" stroke-dasharray="10 26"/>')

@shot(0)
def s_vao_rung(n, a, d):
    c = U('manO', 520, 1040, 1.5) + U('kid', 780, 1040, 1.7) + U('manW', 260, 1040, 1.6) + title(n, 'VÀO RỪNG NHẶT CỦI', '#ffd24a', 300, 82)
    pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'rung_c'
@shot(1)
def s_bong_ai(n, a, d):
    c = G(n, 'sl', silh2(860, 900, .75)) + U('kid', 360, 1040, 1.8) + U('manO', 170, 1040, 1.3) + bubble(n, 480, 560, 700, 150, 'Ông ơi, có bóng ai!', 54, '#6a3a1a', 'bb') + title(n, 'BÓNG AI ĐỨNG KÌA', '#ff5a4a', 300, 80)
    pop(n, 'sl', a + .4, .6, 0); pop(n, 'bb', a + 1.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'rung_s'
@shot(2)
def s_dung_noi(n, a, d):
    c = U('manO', 330, 1040, 1.5) + U('kid', 700, 1040, 1.7) + G(n, 'xm', '<ellipse cx="700" cy="760" rx="60" ry="34" fill="none"/>' + xmark(700, 820, 110)) + title(n, 'ĐỪNG NÓI RA', '#ff5a4a', 300, 100)
    pop(n, 'xm', a + d * .5, .3, 0); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'rung_s'
@shot(3)
def s_lang_im(n, a, d):
    c = U('manO', 540, 1040, 1.6) + G(n, 'sh', '<g transform="translate(540,620)"><circle r="96" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8"/><path d="M-40 18 H40" stroke="#c0301a" stroke-width="12" stroke-linecap="round"/><circle cx="-30" cy="-24" r="9" fill="#2a1608"/><circle cx="30" cy="-24" r="9" fill="#2a1608"/></g>') + title(n, 'RỪNG, BIỂN, CỨ LẶNG IM', '#ffd24a', 300, 70)
    pop(n, 'sh', a + .8, .4, 40); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bia'
@shot(4)
def s_sao_ong(n, a, d):
    c = U('kid', 330, 1040, 1.8) + U('manO', 760, 1040, 1.5) + G(n, 'q', txt(330, 590, '?', 230, '#ffd24a')) + title(n, 'SAO KHÔNG ĐƯỢC NÓI?', '#ffd24a', 300, 70)
    pop(n, 'q', a + d * .4, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bia'
@shot(5)
def s_nui_rung(n, a, d):
    c = U('manO', 300, 1040, 1.5) + U('kid', 780, 1040, 1.7) + G(n, 'q', txt(540, 640, '?', 260, '#cfe0ff')) + title(n, 'NÚI RỪNG CÒN NHIỀU ĐIỀU LẠ', '#cfe0ff', 300, 58)
    js(f"tl.fromTo('#s{n}_q',{{opacity:.3,scale:.9,transformOrigin:'540 600'}},{{opacity:1,scale:1.1,transformOrigin:'540 600',duration:1.1,yoyo:true,repeat:{max(1,int(d/1.1))+1}}},{a+.4:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'rung_s'
@shot(6)
def s_chua_hieu(n, a, d):
    c = U('manO', 540, 1040, 1.6) + plaque(n, 540, 600, 'CHƯA HIỂU ≠ KHÔNG CÓ', 1.0, 'pl', 980, 150, 58) + title(n, 'KHÔNG BÀN TÁN CHO PHẢI PHÉP', '#a6e04a', 300, 56)
    pop(n, 'pl', a + .5, .5, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'rung_s'
@shot(7)
def s_hon_dut(n, a, d):
    c = G(n, 'g1', ghost(740, 900, 1.5)) + U('kid', 300, 1040, 1.8) + G(n, 'arm', '<path d="M640 720 q-60 -30 -110 10 M530 730 l22 -30 M530 730 l24 18" stroke="#e8f0ff" stroke-width="14" fill="none" stroke-linecap="round"/>') + title(n, 'HỒN LANG THANG DỤ NGƯỜI', '#ffd24a', 300, 60)
    js(f"tl.to('#s{n}_arm',{{x:-18,duration:.45,yoyo:true,repeat:{max(1,int(d/.45))}}},{a+.6:.2f});"); pop(n, 'g1', a + .4, .6, 40); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'rung_s'
@shot(8)
def s_bam_theo(n, a, d):
    c = G(n, 'g1', ghost(150, 900, 1.5)) + U('kid', 700, 1040, 1.8) + bubble(n, 620, 600, 640, 140, 'Có bóng ai kìa!', 52, '#6a3a1a', 'bb', 'r') + title(n, 'NÓI RA, NÓ BÁM THEO', '#ff5a4a', 300, 74)
    js(f"tl.fromTo('#s{n}_g1',{{x:0}},{{x:340,duration:{d*.8:.2f},ease:'power1.inOut'}},{a+.9:.2f});"); pop(n, 'bb', a + .4, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'rung_s'
@shot(9)
def s_tan_di(n, a, d):
    c = G(n, 'g1', ghost(500, 900, 1.5)) + U('manO', 280, 1040, 1.5) + U('kid', 800, 1040, 1.7) + title(n, 'IM LẶNG, NÓ TỰ TAN', '#a6e04a', 300, 78)
    js(f"tl.to('#s{n}_g1',{{opacity:0,y:-120,duration:{d*.7:.2f},ease:'power1.in'}},{a+.6:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'rung_c'
@shot(10)
def s_ra_bien(n, a, d):
    c = U('manW', 280, 1040, 1.6) + U('manO', 720, 1040, 1.5) + G(n, 'ey', '<path d="M880 700 q40 -40 80 0" stroke="#fff" stroke-width="6" fill="none"/>') + title(n, 'RA BIỂN CŨNG THẾ', '#ffd24a', 300, 84)
    pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bien'
@shot(11)
def s_le_that(n, a, d):
    c = U('manO', 300, 1040, 1.5) + U('kid', 780, 1040, 1.7) + title(n, 'CÒN MỘT LẼ RẤT THẬT', '#ffd24a', 300, 70)
    pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bia'
@shot(12)
def s_lan_vao(n, a, d):
    c = U('kid', 540, 1040, 1.9) + G(n, 'ic', '<g transform="translate(180,700)">' + '<path d="M0 0 q40 -40 80 0 t80 0" stroke="#dfe8f0" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M0 40 q40 -40 80 0 t80 0" stroke="#dfe8f0" stroke-width="12" fill="none" stroke-linecap="round"/></g><g transform="translate(800,700)"><path d="M0 0 H130 M20 36 H150 M0 72 H110" stroke="#9ac8ff" stroke-width="10" stroke-linecap="round"/></g><g transform="translate(150,860)"><path d="M0 0 q30 -40 60 0 t60 0 t60 0" stroke="#4a9ae0" stroke-width="12" fill="none" stroke-linecap="round"/></g><g transform="translate(820,880)"><circle r="34" fill="#2a2a3a" stroke="#000" stroke-width="5"/></g>') + title(n, 'SƯƠNG, GIÓ, SÓNG LẪN NHAU', '#cfe0ff', 300, 46)
    js(f"tl.fromTo('#s{n}_ic',{{x:-24}},{{x:24,duration:1.2,yoyo:true,repeat:{max(1,int(d/1.2))+1},ease:'sine.inOut'}},{a+.3:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'rung_s'
@shot(13)
def s_nghe_nham(n, a, d):
    c = G(n, 'ts', treeshape(820, 1000, 1.5)) + U('kid', 330, 1040, 1.8) + G(n, 'q', txt(330, 590, '?', 200, '#ffd24a')) + title(n, 'BÓNG CÂY THÀNH BÓNG NGƯỜI', '#ffd24a', 300, 58)
    pop(n, 'q', a + d * .4, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'rung_s'
@shot(14)
def s_cang_so(n, a, d):
    c = U('kid', 540, 1040, 2.0) + G(n, 'ey', eyes(170, 760) + eyes(900, 800) + eyes(260, 900) + eyes(830, 930)) + title(n, 'CÀNG SỢ, CÀNG THẤY', '#ff5a4a', 300, 72)
    pop(n, 'ey', a + d * .4, .3, 0); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'rung_s'
@shot(15)
def s_mot_ho(n, a, d):
    c = U('manW', 250, 1040, 1.6) + U('manO', 620, 1040, 1.5) + U('kid', 880, 1040, 1.7) + G(n, 'ee', txt(250, 600, 'Ê…!!', 130, '#ff5a4a')) + G(n, 'ex', txt(620, 600, '!', 170, '#ffd24a') + txt(880, 640, '!', 170, '#ffd24a')) + title(n, 'MỘT NGƯỜI HÔ, CẢ ĐOÀN HOẢNG', '#ff5a4a', 300, 56)
    pop(n, 'ee', a + .5, .3, 30); pop(n, 'ex', a + 1.3, .3, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'rung_c'
@shot(16)
def s_lac(n, a, d):
    c = path_fork(n) + U('manW', 540, 1040, 1.6) + G(n, 'xm', xmark(800, 760, 120)) + title(n, 'TÁCH LỐI, LẠC GIỮA RỪNG', '#ff5a4a', 300, 66)
    js(f"tl.to('#s{n}_u0',{{x:200,y:-80,duration:{d*.7:.2f},ease:'none'}},{a+.5:.2f});") if False else None
    pop(n, 'xm', a + d * .6, .3, 0); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'rung_s'
@shot(17)
def s_binh_tinh(n, a, d):
    c = U('manW', 220, 1040, 1.6) + U('manO', 540, 1040, 1.5) + U('kid', 860, 1040, 1.7) + title(n, 'BÌNH TĨNH, ĐI CÙNG, KHÔNG RỜI LỐI', '#a6e04a', 300, 52)
    pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'rung_c'
@shot(18)
def s_keo_tay(n, a, d):
    c = U('manO', 330, 1040, 1.5) + U('manW', 760, 1040, 1.6) + title(n, 'KHẼ KÉO TAY, ĐI TIẾP', '#a6e04a', 300, 78)
    pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'rung_c'
@shot(19)
def s_nam_tay(n, a, d):
    c = U('manO', 380, 1040, 1.5) + U('kid', 700, 1040, 1.7) + title(n, 'KHÔNG NGOÁI LẠI', '#ffd24a', 300, 88)
    pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'rung_c'
@shot(20)
def s_goc_cay(n, a, d):
    c = G(n, 'st', stump(800, 1000, 1.4)) + U('kid', 330, 1040, 1.8) + U('manO', 600, 1040, 1.4) + title(n, 'CHỈ LÀ GỐC CÂY KHÔ', '#a6e04a', 300, 80)
    pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bia'
@shot(21)
def s_kinh_can(n, a, d):
    c = G(n, 'sd', shield(540, 700, 1.3)) + U('manO', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + title(n, 'KÍNH CẨN, GIỮ BÌNH AN', '#ffd24a', 300, 74)
    pop(n, 'sd', a + d * .3, .5, 40); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bia'
@shot(22)
def s_que_ban(n, a, d):
    c = U('manO', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + plaque(n, 540, 470, 'NHÀ BẠN DẶN GÌ KHI ĐI RỪNG, RA BIỂN?', 1.0, 'pq', 1020, 140, 42) + G(n, 'q', txt(540, 720, '?', 170, '#ffd24a'))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'q', a + d * .5, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bo'
@shot(23)
def s_binh_luan(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('manO', 800, 1040, 1.5) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 520, 'BÌNH LUẬN', 100, '#c0301a') + '<circle cx="380" cy="425" r="9" fill="#6a4a2a"/><circle cx="420" cy="425" r="9" fill="#6a4a2a"/><circle cx="460" cy="425" r="9" fill="#6a4a2a"/>')
    pop(n, 'cm', a + .2, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bo'

_names = ['s_vao_rung','s_bong_ai','s_dung_noi','s_lang_im','s_sao_ong','s_nui_rung','s_chua_hieu','s_hon_dut','s_bam_theo','s_tan_di','s_ra_bien','s_le_that','s_lan_vao','s_nghe_nham','s_cang_so','s_mot_ho','s_lac','s_binh_tinh','s_keo_tay','s_nam_tay','s_goc_cay','s_kinh_can','s_que_ban','s_binh_luan']
PLAN = [(i, 1.0, f, 0) for i, f in enumerate(_names)]
