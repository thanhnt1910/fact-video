

# ===== tập 17: nước hoa đi đêm =====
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

# ---------- nền mới tập 17 (sân phơi chiều, sân đêm, sân nắng, hiên nhà) ----------
def _sky(n, v):
    if v == 'day': c = ('#7fcdf2', '#d8f2ff')
    elif v == 'dusk': c = ('#5a3a6a', '#f4a85a')
    else: c = ('#0e1630', '#243a6a')
    return f'<defs><linearGradient id="sk{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c[0]}"/><stop offset="1" stop-color="{c[1]}"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="2600" fill="url(#sk{n})"/>'
def _areca(x, top, base, s=1.0, col='#2a6a3a'):
    o = f'<path d="M{x} {base} Q{x-14*s} {(top+base)/2} {x} {top}" stroke="#8a7a52" stroke-width="{22*s:.0f}" fill="none" stroke-linecap="round"/>'
    for a in (-80, -40, 0, 40, 80):
        o += f'<g transform="translate({x},{top}) rotate({a})"><path d="M0 0 Q{70*s} {-30*s} {150*s} {30*s}" stroke="#143a20" stroke-width="5" fill="none"/><path d="M0 0 Q{70*s} {-30*s} {150*s} {30*s} Q{70*s} {-6*s} 0 0Z" fill="{col}" stroke="#143a20" stroke-width="4"/></g>'
    return o
def _fence(y0, y1, col='#b89a5a', edge='#4a3a1a'):
    return ''.join(f'<path d="M{-30+k*46} {y1} V{y0+(k%3)*10} l9 -14 l9 14 V{y1}Z" fill="{col}" stroke="{edge}" stroke-width="3"/>' for k in range(26)) + f'<rect x="-40" y="{y0+60}" width="1200" height="12" fill="#7a5a2a" stroke="{edge}" stroke-width="3"/>'
def _poles(n, y_line=560):
    return (f'<g id="s{n}_pol"><path d="M60 1040 V{y_line-60}" stroke="#a88a3a" stroke-width="26" stroke-linecap="round"/><path d="M1020 1040 V{y_line-60}" stroke="#a88a3a" stroke-width="26" stroke-linecap="round"/>'
            f'<path d="M70 {y_line} Q540 {y_line+40} 1010 {y_line}" stroke="#d8c898" stroke-width="6" fill="none"/></g>')
def bg_san17(n, v='dusk'):
    r = _rd.Random(n * 11 + 3); edge = '#1a1208'
    o = f'<g id="s{n}_far">' + _sky(n, v)
    if v == 'night': o += _moon(800, 240, 80) + _stars(n)
    elif v == 'dusk': o += '<circle cx="860" cy="640" r="100" fill="#ffd488" opacity=".95"/>' + '<circle cx="860" cy="640" r="260" fill="url(#gGlow)" opacity=".55"/>'
    else: o += '<circle cx="860" cy="260" r="110" fill="#fff1a0" stroke="#f0b830" stroke-width="8"/><circle cx="860" cy="260" r="260" fill="url(#gGlow)" opacity=".5"/>' + ''.join(f'<g class="s{n}_cl"><ellipse cx="{cx}" cy="{cy}" rx="150" ry="44" fill="#fff" opacity=".95"/><ellipse cx="{cx+60}" cy="{cy-26}" rx="100" ry="40" fill="#fff" opacity=".95"/></g>' for cx, cy in ((200, 330), (560, 190)))
    hill = {'day': '#7ab45a', 'dusk': '#3a3050', 'night': '#101c30'}[v]
    o += f'<path d="M-100 760 Q300 680 640 760 T1180 730 L1180 1040 L-100 1040Z" fill="{hill}"/>' + hut(250, 800, .8)
    if v == 'night': o += '<rect x="240" y="775" width="12" height="11" fill="#ffd488"/>'
    gr = {'day': '#8a6a3a', 'dusk': '#5a4636', 'night': '#3a3226'}[v]
    o += _fence(790, 1040, '#b89a5a' if v != 'night' else '#6a5a3a')
    o += f'<g id="s{n}_arc">' + _areca(900, 480, 1000, 1.1) + _areca(1010, 560, 1010, .9) + '</g>'
    o += _poles(n) + '</g>'
    near = f'<rect x="-300" y="1040" width="1680" height="1100" fill="{gr}"/><rect x="-300" y="1034" width="1680" height="12" fill="#6a5a3a"/>'
    for k in range(34): near += f'<ellipse cx="{r.randint(0,1080)}" cy="{r.randint(1080,1900)}" rx="{r.randint(10,34)}" ry="{r.randint(4,12)}" fill="#00000022"/>'
    near += ''.join(f'<path d="M{r.randint(0,1080)} {r.randint(1080,1900)} l6 -22 l6 22" stroke="#4a8a3a" stroke-width="4" fill="none"/>' for _ in range(24))
    if v == 'night': near += _fireflies(n, r) + '<rect x="-300" y="1040" width="1680" height="1100" fill="#0a1020" opacity=".25"/>'
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_hien17(n, night=False):
    r = _rd.Random(n * 13 + 9); edge = '#1a0e06'
    wall = '#c8a878' if not night else '#8a7452'
    o = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="#2a1a10"/>'
    o += f'<rect x="-40" y="420" width="1160" height="620" fill="{wall}" stroke="{edge}" stroke-width="6"/>' + ''.join(f'<path d="M{-40+k*60} 420 V1040" stroke="#00000018" stroke-width="3"/>' for k in range(20)) + ''.join(f'<path d="M-40 {470+k*70} H1120" stroke="#00000018" stroke-width="3"/>' for k in range(9))
    o += f'<rect x="700" y="560" width="250" height="480" rx="8" fill="#5a3a1c" stroke="{edge}" stroke-width="7"/><path d="M825 560 V1040" stroke="{edge}" stroke-width="5"/><circle cx="800" cy="820" r="9" fill="#d8b058"/><circle cx="850" cy="820" r="9" fill="#d8b058"/>'
    o += f'<rect x="120" y="560" width="240" height="220" fill="{"#1a2250" if night else "#9ad8f0"}" stroke="{edge}" stroke-width="8"/>' + ''.join(f'<rect x="{120+k*60-4}" y="560" width="8" height="220" fill="#4a2a14"/>' for k in range(1, 4))
    # mái ngói
    o += f'<path d="M-60 460 L-60 250 L1140 250 L1140 460 Q540 520 -60 460Z" fill="#8a4a2a" stroke="{edge}" stroke-width="7"/>' + ''.join(f'<path d="M{-60+k*52} 250 V470" stroke="#6a3418" stroke-width="4"/>' for k in range(24)) + ''.join(f'<path d="M-60 {300+k*45} H1140" stroke="#6a3418" stroke-width="3"/>' for k in range(4))
    o += f'<rect x="20" y="440" width="34" height="620" fill="#5a3a1c" stroke="{edge}" stroke-width="6"/><rect x="1026" y="440" width="34" height="620" fill="#5a3a1c" stroke="{edge}" stroke-width="6"/>'
    o += f'<g id="s{n}_ld"><path d="M540 470 V540" stroke="{edge}" stroke-width="4"/><ellipse cx="540" cy="590" rx="32" ry="46" fill="#d8402a" stroke="{edge}" stroke-width="5"/><circle cx="540" cy="590" r="170" fill="url(#gGlow)" opacity="{".65" if night else ".25"}"/></g>'
    o += f'<g id="s{n}_lin"><path d="M54 640 Q540 690 1026 640" stroke="#d8c898" stroke-width="6" fill="none"/></g></g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#7a5a3a"/>' + ''.join(f'<path d="M-300 {1040+k*110} H1380" stroke="#5a3c20" stroke-width="5"/>' for k in range(9)) + ''.join(f'<path d="M{(k*170)%1080} {1040+(k%9)*110} v110" stroke="#5a3c20" stroke-width="4"/>' for k in range(18))
    near += '<rect x="-300" y="1034" width="1680" height="14" fill="#3a2410"/>'
    if night: near += '<rect x="-300" y="1040" width="1680" height="1100" fill="#0a1020" opacity=".3"/>' + _fireflies(n, r)
    return o + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'san_d': lambda n: bg_san17(n, 'dusk'), 'san_n': lambda n: bg_san17(n, 'night'), 'san_y': lambda n: bg_san17(n, 'day'), 'hien_y': lambda n: bg_hien17(n, False), 'hien_n': lambda n: bg_hien17(n, True)})
def bg_anim17(n, a, d, k):
    js(f"tl.fromTo('.s{n}_ffo',{{opacity:.1}},{{opacity:.95,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},stagger:.17,ease:'sine.inOut'}},{a:.2f});tl.to('.s{n}_ffo',{{x:'+=36',y:'-=26',duration:1.7,yoyo:true,repeat:{max(1,int(d/1.7))+1},stagger:.2,ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.getElementById('s{n}_arc'))tl.fromTo('#s{n}_arc',{{rotation:-1.2}},{{rotation:1.2,svgOrigin:'950 1000',duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut'}},{a:.2f});if(document.getElementById('s{n}_ld'))tl.fromTo('#s{n}_ld',{{rotation:-3}},{{rotation:3,svgOrigin:'540 470',duration:1.6,yoyo:true,repeat:{max(1,int(d/1.6))+1},ease:'sine.inOut'}},{a:.2f});tl.fromTo('.s{n}_cl',{{x:-30}},{{x:40,duration:{max(d,3):.2f},ease:'none'}},{a:.2f});")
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

# ---------- đồ vật và cảnh tập 17 ----------
def shirt(x, y, s=1.0, col='#e8503a', hang=True):
    o = f'<g transform="translate({x},{y}) scale({s})">'
    if hang: o += '<path d="M0 -4 L0 -26 Q16 -34 18 -48" stroke="#5a3a1c" stroke-width="5" fill="none"/><path d="M-40 14 L0 -8 L40 14" stroke="#7a5a2a" stroke-width="6" fill="none" stroke-linejoin="round"/>'
    o += f'<path d="M-30 -4 L-86 22 L-66 70 L-42 58 L-42 170 L42 170 L42 58 L66 70 L86 22 L30 -4 Q0 22 -30 -4Z" fill="{col}" stroke="#4a1208" stroke-width="6" stroke-linejoin="round"/><path d="M-30 -4 Q0 22 30 -4" stroke="#4a1208" stroke-width="5" fill="none"/><circle cx="0" cy="44" r="5" fill="#fff3d0"/><circle cx="0" cy="84" r="5" fill="#fff3d0"/></g>'
    return o
def drops(x, y, k=5, s=1.0):
    return ''.join(f'<path d="M{x+i*34*s-70*s} {y+(i%2)*26*s} q-12 22 0 34 q12 -12 0 -34Z" fill="#9ad8ff" stroke="#2a6a9a" stroke-width="3"/>' for i in range(k))
def bug(x, y, kind=0, s=1.0):
    c = ['#2a2a2a', '#8a3a1a', '#7a9a2a', '#6a6a8a'][kind % 4]
    return f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="14" ry="10" fill="{c}" stroke="#000" stroke-width="3"/><path d="M-6 -8 l-8 -14 M6 -8 l8 -14 M-10 6 l-12 10 M10 6 l12 10" stroke="#000" stroke-width="3"/></g>'
def moth(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 0 Q-34 -34 -40 6 Q-30 22 0 4Z" fill="#c8b890" stroke="#4a3a1a" stroke-width="3"/><path d="M0 0 Q34 -34 40 6 Q30 22 0 4Z" fill="#c8b890" stroke="#4a3a1a" stroke-width="3"/></g>'
def mold(x, y, k=6):
    return ''.join(f'<circle cx="{x+((i*47)%110)-55}" cy="{y+((i*31)%120)-20}" r="{9+(i%3)*4}" fill="#4a7a3a" opacity=".85"/>' for i in range(k))
def sun_d(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><circle r="70" fill="#ffd44a" stroke="#c88a10" stroke-width="7"/>' + ''.join(f'<path d="M{(95)*__import__("math").cos(a*.7854):.0f} {(95)*__import__("math").sin(a*.7854):.0f} L{(125)*__import__("math").cos(a*.7854):.0f} {(125)*__import__("math").sin(a*.7854):.0f}" stroke="#ffb020" stroke-width="9" stroke-linecap="round"/>' for a in range(8)) + '</g>'
def moon_d(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><circle r="70" fill="#e8ecff" stroke="#6a72a8" stroke-width="7"/><circle cx="26" cy="-10" r="62" fill="#26305e"/></g>'
def mist(x, y, s=1.0):
    return f'<path d="M{x-200*s} {y} q60 -40 120 0 t120 0 t120 0 t120 0" stroke="#cfe0ff" stroke-width="16" fill="none" stroke-linecap="round" opacity=".55"/><path d="M{x-150*s} {y+44} q60 -40 120 0 t120 0 t120 0" stroke="#cfe0ff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".4"/>'
def sparkle(x, y, s=1.0):
    return ''.join(f'<path d="M{x+dx*s} {y+dy*s-22*s} L{x+dx*s+6*s} {y+dy*s} L{x+dx*s} {y+dy*s+22*s} L{x+dx*s-6*s} {y+dy*s}Z" fill="#fff3a0" stroke="#d8a820" stroke-width="2"/>' for dx, dy in ((0, 0), (70, -50), (-70, -40)))

@shot(0)
def s_xong_giat(n, a, d):
    c = U('me', 250, 1040, 1.5) + G(n, 'sh', shirt(360, 880, .6, hang=False)) + U('kid', 780, 1040, 1.7) + title(n, 'GIẶT XONG, TỐI RỒI', '#ffd24a', 300, 76)
    slide(n, 'sh', a, .5, 150, d * .6); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'san_d'
@shot(1)
def s_giu_tay(n, a, d):
    c = U('me', 420, 1040, 1.5) + U('ba', 750, 1040, 1.5) + G(n, 'sh', shirt(585, 900, .6, hang=False)) + G(n, 'xx', xmark(585, 960, 120)) + title(n, 'ĐỪNG PHƠI QUA ĐÊM', '#ff5a4a', 300, 78)
    pop(n, 'xx', a + d * .45, .3, 0); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'san_d'
@shot(2)
def s_sao_dem(n, a, d):
    c = U('kid', 300, 1040, 1.7) + U('ba', 780, 1040, 1.5) + G(n, 'sun', sun_d(220, 600, .9)) + G(n, 'mo', moon_d(860, 600, .9)) + G(n, 'q', txt(540, 640, '?', 220, '#ffd24a')) + title(n, 'NGÀY ĐƯỢC, ĐÊM SAO KHÔNG?', '#ffd24a', 300, 56)
    pop(n, 'sun', a + .5, .4, 30); pop(n, 'mo', a + .9, .4, 30); pop(n, 'q', a + d * .5, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien_y'
@shot(3)
def s_duong_am(n, a, d):
    c = U('ba', 540, 1040, 1.6) + G(n, 'sun', sun_d(230, 600, 1.0)) + G(n, 'mo', moon_d(850, 600, 1.0)) + title(n, 'NGÀY DƯƠNG, ĐÊM ÂM', '#ffd24a', 300, 80)
    js(f"tl.from('#s{n}_sun',{{x:-300,opacity:0,duration:.7,ease:'power2.out'}},{a+.5:.2f});tl.from('#s{n}_mo',{{x:300,opacity:0,duration:.7,ease:'power2.out'}},{a+1.2:.2f});tl.to('#s{n}_sun',{{y:-40,rotation:20,svgOrigin:'230 600',duration:{d*.4:.2f},ease:'none'}},{a+1.4:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'san_y'
@shot(4)
def s_am_khi(n, a, d):
    c = U('ba', 300, 1040, 1.5) + U('kid', 780, 1040, 1.7) + G(n, 'ms', mist(540, 880, 1.2) + mist(300, 980, .9)) + title(n, 'ÂM KHÍ NGOÀI SÂN', '#a6b8ff', 300, 76)
    js(f"tl.fromTo('#s{n}_ms',{{x:-60,opacity:.3}},{{x:60,opacity:.9,duration:{max(d,2):.2f},ease:'sine.inOut'}},{a+.3:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'san_n'
@shot(5)
def s_khi_lanh(n, a, d):
    c = G(n, 'sh', shirt(540, 520, 1.5)) + G(n, 'ms', mist(540, 900, 1.2)) + G(n, 'bl', '<path d="M360 760 q-40 -60 0 -120 M720 760 q40 -60 0 -120 M540 800 q0 -50 0 -90" stroke="#7ab8ff" stroke-width="12" fill="none" stroke-linecap="round"/>') + U('me', 250, 1040, 1.5) + title(n, 'ÁO NHIỄM KHÍ LẠNH', '#7ab8ff', 300, 78)
    js(f"tl.fromTo('#s{n}_sh',{{rotation:-4,svgOrigin:'540 520'}},{{rotation:4,svgOrigin:'540 520',duration:1.2,yoyo:true,repeat:{max(1,int(d/1.2))+1},ease:'sine.inOut'}},{a+.2:.2f});"); pop(n, 'bl', a + .8, .4, 20); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'san_n'
@shot(6)
def s_met_moi(n, a, d):
    c = U('kid', 540, 1040, 2.0) + G(n, 'zz', txt(780, 700, 'Z', 100, '#cfe0ff') + txt(850, 620, 'z', 70, '#cfe0ff')) + G(n, 'sw', '<path d="M420 760 q-14 24 0 40 q14 -16 0 -40Z" fill="#9ad8ff" stroke="#2a6a9a" stroke-width="3"/><path d="M660 740 q-14 24 0 40 q14 -16 0 -40Z" fill="#9ad8ff" stroke="#2a6a9a" stroke-width="3"/>') + G(n, 'sh', shirt(200, 640, 1.0)) + title(n, 'DỄ MỆT, KHÓ CHỊU', '#ff5a4a', 300, 84)
    pop(n, 'sw', a + .6, .4, 0); pop(n, 'zz', a + 1.0, .4, 20); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien_n'
@shot(7)
def s_hon_ma(n, a, d):
    c = G(n, 'g1', ghost(240, 860, 1.4)) + G(n, 'g2', ghost(840, 800, 1.2)) + G(n, 'sh', shirt(540, 560, 1.2)) + title(n, 'LẠI CÓ CHUYỆN KỂ', '#ffd24a', 300, 80)
    js(f"tl.to('#s{n}_g1',{{x:120,duration:{max(d,2):.2f},ease:'sine.inOut',yoyo:true,repeat:1}},{a+.5:.2f});tl.to('#s{n}_g2',{{x:-120,duration:{max(d,2):.2f},ease:'sine.inOut',yoyo:true,repeat:1}},{a+.5:.2f});"); pop(n, 'g1', a + .4, .5, 40); pop(n, 'g2', a + .8, .5, 40); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'san_n'
@shot(8)
def s_muon_mac(n, a, d):
    c = G(n, 'sh', shirt(540, 560, 1.2)) + G(n, 'g1', ghost(540, 1000, 1.9)) + title(n, 'MƯỢN MẶC THỬ', '#ff5a4a', 300, 92)
    js(f"tl.fromTo('#s{n}_g1',{{y:260,opacity:0}},{{y:0,opacity:1,duration:.8,ease:'power2.out'}},{a+.6:.2f});tl.to('#s{n}_sh',{{y:300,scale:1.05,svgOrigin:'540 560',duration:.8,ease:'power2.inOut'}},{a+d*.5:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'san_n'
@shot(9)
def s_ai_dam(n, a, d):
    c = U('me', 300, 1040, 1.5) + U('kid', 780, 1040, 1.7) + G(n, 'sh', shirt(540, 640, 1.0)) + G(n, 'xx', xmark(540, 760, 130)) + title(n, 'ÁO ĐÃ BỊ MƯỢN', '#ff5a4a', 300, 84)
    pop(n, 'xx', a + d * .4, .3, 0); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien_n'
@shot(10)
def s_rung_minh(n, a, d):
    c = U('ba', 640, 1040, 1.5) + U('kid', 400, 1040, 1.7) + G(n, 'sv', '<path d="M300 760 l-20 14 l20 14 l-20 14 M500 760 l20 14 l-20 14 l20 14" stroke="#9ad8ff" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>') + title(n, 'RÙNG MÌNH, NÉP VÀO BÀ', '#ffd24a', 300, 64)
    js(f"tl.to('#s{n}_sv',{{x:8,duration:.07,yoyo:true,repeat:11}},{a+.5:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien_n'
@shot(11)
def s_le_doi(n, a, d):
    c = U('ba', 300, 1040, 1.5) + U('me', 760, 1040, 1.5) + title(n, 'CÒN MỘT LẼ ĐỜI THƯỜNG', '#ffd24a', 300, 62)
    pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien_y'
@shot(12)
def s_suong(n, a, d):
    c = G(n, 'sh', shirt(540, 520, 1.6)) + G(n, 'dr', drops(540, 760, 6, 1.3)) + title(n, 'SƯƠNG ĐỌNG LÊN ÁO', '#7ab8ff', 300, 80)
    js(f"tl.from('#s{n}_dr path',{{y:-120,opacity:0,duration:.6,stagger:.2,ease:'power1.in'}},{a+.5:.2f});tl.fromTo('#s{n}_sh',{{rotation:-2,svgOrigin:'540 520'}},{{rotation:2,svgOrigin:'540 520',duration:1.4,yoyo:true,repeat:{max(1,int(d/1.4))+1},ease:'sine.inOut'}},{a+.2:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'san_n'
@shot(13)
def s_van_am(n, a, d):
    c = U('kid', 760, 1040, 1.7) + G(n, 'sh', shirt(330, 640, 1.4)) + G(n, 'st', '<ellipse cx="300" cy="860" rx="60" ry="34" fill="#00000030"/><ellipse cx="370" cy="820" rx="40" ry="24" fill="#00000030"/>') + title(n, 'SÁNG RA VẪN ẨM, LOANG', '#ffd24a', 300, 64)
    pop(n, 'st', a + d * .4, .5, 0); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'san_y'
@shot(14)
def s_moc_ngua(n, a, d):
    c = G(n, 'sh', shirt(300, 600, 1.3)) + G(n, 'mo', mold(300, 760, 7)) + G(n, 'cu', curls(420, 760, '#9ac84a', 2, 60)) + U('kid', 760, 1040, 1.8) + title(n, 'MỐC, MÙI CHUA, NGỨA DA', '#ff5a4a', 300, 62)
    pop(n, 'mo', a + .5, .5, 0); pop(n, 'cu', a + 1.0, .4, 20); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien_y'
@shot(15)
def s_con_trung(n, a, d):
    c = G(n, 'sh', shirt(540, 520, 1.7)) + G(n, 'b1', bug(440, 720, 0, 1.6)) + G(n, 'b2', bug(620, 800, 1, 1.6)) + G(n, 'b3', moth(740, 640, 1.6)) + G(n, 'b4', bug(500, 900, 2, 1.7)) + title(n, 'MUỖI, KIẾN, BỌ XÍT', '#ff5a4a', 300, 80)
    js(f"tl.fromTo('#s{n}_b3',{{y:-60,x:-120}},{{y:60,x:80,duration:{max(d,2):.2f},ease:'sine.inOut'}},{a+.3:.2f});tl.fromTo('#s{n}_b1',{{x:-200}},{{x:0,duration:1.0,ease:'none'}},{a+.4:.2f});tl.fromTo('#s{n}_b2',{{x:260}},{{x:0,duration:1.2,ease:'none'}},{a+.6:.2f});tl.fromTo('#s{n}_b4',{{y:300}},{{y:0,duration:1.2,ease:'none'}},{a+.8:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'san_n'
@shot(16)
def s_mui_hoi(n, a, d):
    c = U('me', 640, 1040, 1.5) + G(n, 'sh', shirt(260, 640, 1.2)) + G(n, 'b4', bug(260, 800, 2, 1.6)) + G(n, 'cu', curls(200, 780, '#9ac84a', 3, 60)) + title(n, 'MÙI KHÓ GIẶT SẠCH', '#ff5a4a', 300, 78)
    pop(n, 'cu', a + .6, .4, 20); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'san_n'
@shot(17)
def s_bui_phan(n, a, d):
    c = G(n, 'sh', shirt(540, 540, 1.5)) + G(n, 'du', ''.join(f'<circle cx="{150+i*90}" cy="{700+(i*53)%260}" r="{7+i%3*3}" fill="{"#d8c070" if i%2 else "#a8987a"}"/>' for i in range(10))) + title(n, 'BỤI, PHẤN HOA', '#ffd24a', 300, 90)
    js(f"tl.from('#s{n}_du circle',{{x:-260,opacity:0,duration:.9,stagger:.12,ease:'power1.out'}},{a+.4:.2f});tl.fromTo('#s{n}_sh',{{rotation:-1.5,svgOrigin:'540 540'}},{{rotation:1.5,svgOrigin:'540 540',duration:1.3,yoyo:true,repeat:{max(1,int(d/1.3))+1},ease:'sine.inOut'}},{a+.2:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'san_d'
@shot(18)
def s_ban_ngay(n, a, d):
    c = G(n, 'sh1', shirt(240, 440, 1.1)) + G(n, 'sh2', shirt(540, 450, 1.1, '#3f8f86')) + G(n, 'sh3', shirt(840, 440, 1.1, '#e8c24a')) + U('me', 540, 1040, 1.5) + title(n, 'PHƠI BAN NGÀY, NẮNG GIÓ', '#a6e04a', 300, 62)
    js(f"tl.fromTo('#s{n}_sh1,#s{n}_sh2,#s{n}_sh3',{{rotation:-5,svgOrigin:'540 450'}},{{rotation:5,svgOrigin:'540 450',duration:1.0,yoyo:true,repeat:{max(1,int(d/1.0))+1},ease:'sine.inOut',stagger:.15}},{a+.2:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'san_y'
@shot(19)
def s_duoi_hien(n, a, d):
    c = G(n, 'sh', shirt(540, 640, 1.2)) + U('me', 250, 1040, 1.5) + U('kid', 820, 1040, 1.7) + title(n, 'LỠ GIẶT TỐI, PHƠI DƯỚI HIÊN', '#a6e04a', 300, 58)
    js(f"tl.fromTo('#s{n}_sh',{{rotation:-2,svgOrigin:'540 640'}},{{rotation:2,svgOrigin:'540 640',duration:1.5,yoyo:true,repeat:{max(1,int(d/1.5))+1},ease:'sine.inOut'}},{a+.2:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien_n'
@shot(20)
def s_treo_ao(n, a, d):
    c = U('me', 340, 1040, 1.5) + G(n, 'sh', shirt(540, 640, 1.2)) + U('kid', 780, 1040, 1.7) + G(n, 'zz', txt(850, 600, 'Z', 100, '#cfe0ff') + txt(920, 520, 'z', 70, '#cfe0ff')) + title(n, 'BÉ YÊN TÂM ĐI NGỦ', '#a6e04a', 300, 76)
    appear(n, 'zz', a, d * .5); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien_n'
@shot(21)
def s_giu_ao(n, a, d):
    c = G(n, 'sh', shirt(540, 560, 1.8)) + G(n, 'sp', sparkle(540, 880, 1.6)) + U('ba', 160, 1040, 1.4) + U('me', 920, 1040, 1.4) + title(n, 'KIÊNG KỴ, GIỮ ÁO SẠCH', '#ffd24a', 300, 68)
    pop(n, 'sh', a + .3, .5, 40); pop(n, 'sp', a + .9, .5, 20); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'san_y'
@shot(22)
def s_que_ban(n, a, d):
    c = U('me', 250, 1040, 1.5) + U('ba', 760, 1040, 1.5) + G(n, 'sh', shirt(540, 660, 1.0)) + plaque(n, 540, 470, 'NHÀ BẠN DẶN GÌ KHI PHƠI ĐỒ?', 1.0, 'pq', 1020, 140, 46) + G(n, 'q', txt(900, 760, '?', 220, '#ffd24a'))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'q', a + d * .5, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'hien_y'
@shot(23)
def s_binh_luan(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('me', 800, 1040, 1.5) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 520, 'BÌNH LUẬN', 100, '#c0301a') + '<circle cx="380" cy="425" r="9" fill="#6a4a2a"/><circle cx="420" cy="425" r="9" fill="#6a4a2a"/><circle cx="460" cy="425" r="9" fill="#6a4a2a"/>')
    pop(n, 'cm', a + .2, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'san_y'

_names = ['s_xong_giat','s_giu_tay','s_sao_dem','s_duong_am','s_am_khi','s_khi_lanh','s_met_moi','s_hon_ma','s_muon_mac','s_ai_dam','s_rung_minh','s_le_doi','s_suong','s_van_am','s_moc_ngua','s_con_trung','s_mui_hoi','s_bui_phan','s_ban_ngay','s_duoi_hien','s_treo_ao','s_giu_ao','s_que_ban','s_binh_luan']
PLAN = [(i, 1.0, f, 0) for i, f in enumerate(_names)]
