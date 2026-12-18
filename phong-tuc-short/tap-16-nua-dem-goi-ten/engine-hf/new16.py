

# ===== tập 16: nước hoa đi đêm =====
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

# ---------- nền mới tập 16 (phòng ngủ, ngõ đêm, sân giếng, vườn chuối) ----------
def _floor_dirt(r, y0=1040, col='#5a4a38', edge='#7a6648'):
    f = f'<rect x="-300" y="{y0}" width="1680" height="1100" fill="{col}"/><rect x="-300" y="{y0-6}" width="1680" height="12" fill="{edge}"/>'
    for k in range(40): f += f'<ellipse cx="{r.randint(0,1080)}" cy="{r.randint(y0+30,1900)}" rx="{r.randint(10,34)}" ry="{r.randint(4,12)}" fill="#4a3c2c" opacity=".7"/>'
    return f
def bg_phong(n, v='phan'):
    r = _rd.Random(n * 7 + 5); edge = '#100a06'
    dawn = (v == 'dawn')
    o = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="#1a1410"/>'
    o += f'<rect x="-40" y="330" width="1160" height="720" fill="#5a4636" stroke="{edge}" stroke-width="6"/>' + ''.join(f'<path d="M{-40+k*95} 330 V1050" stroke="#493828" stroke-width="3" opacity=".8"/>' for k in range(13))
    # cửa sổ song gỗ có trăng hoặc bình minh
    sky = 'url(#gDawn)' if dawn else '#1a2250'
    wx, wy, ww, wh = (560, 450, 340, 360) if v in ('cuaso', 'dawn') else (110, 520, 200, 220)
    o += f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="{sky}" stroke="{edge}" stroke-width="9"/>'
    if dawn: o += f'<circle cx="{wx+ww*.5}" cy="{wy+wh*.75}" r="46" fill="#fff0b0"/>'
    else: o += f'<circle cx="{wx+ww*.62}" cy="{wy+wh*.32}" r="{ww*.13:.0f}" fill="#f6f0dc"/>' + ''.join(f'<circle cx="{wx+20+k*(ww-40)/5}" cy="{wy+30+(k*37)%(wh//2)}" r="3" fill="#fff6d8"/>' for k in range(6))
    o += ''.join(f'<rect x="{wx+k*ww/4-5}" y="{wy}" width="10" height="{wh}" fill="#3a2414" stroke="{edge}" stroke-width="3"/>' for k in range(1, 4)) + f'<rect x="{wx-14}" y="{wy+wh}" width="{ww+28}" height="18" fill="#6a4a2a" stroke="{edge}" stroke-width="5"/>'
    if v in ('cuaso', 'dawn'):
        o += f'<polygon points="{wx},{wy+wh+18} {wx+ww},{wy+wh+18} {wx+ww+260},1040 {wx-200},1040" fill="{"#ffd488" if dawn else "#cfd8ff"}" opacity=".13"/>'
        o += f'<rect x="130" y="620" width="250" height="260" rx="10" fill="#6a4426" stroke="{edge}" stroke-width="7"/><rect x="150" y="640" width="210" height="100" fill="#5a381c" stroke="{edge}" stroke-width="4"/><circle cx="255" cy="700" r="12" fill="#c8a050"/>'
        o += f'<ellipse cx="255" cy="590" rx="30" ry="9" fill="#8a5a2a" stroke="{edge}" stroke-width="4"/><path d="M225 590 Q211 548 255 540 Q299 548 285 590Z" fill="#c8a050" stroke="{edge}" stroke-width="4"/><circle id="s{n}_wl" cx="255" cy="560" r="170" fill="url(#gGlow)" opacity=".6"/>'
    else:
        # mùng treo trên phản
        o += f'<path d="M300 380 L780 380 L940 960 L140 960Z" fill="#f4f0e4" opacity=".16" stroke="#e8e0cc" stroke-width="4"/>' + ''.join(f'<path d="M{300+k*120} 380 L{140+k*200} 960" stroke="#e8e0cc" stroke-width="3" opacity=".5"/>' for k in range(5))
        o += f'<circle cx="540" cy="380" r="16" fill="#8a5a2a" stroke="{edge}" stroke-width="4"/><circle id="s{n}_wl" cx="540" cy="520" r="260" fill="url(#gGlow)" opacity=".28"/>'
    o += '</g>'
    near = _floor_dirt(r)
    near += '<path d="M240 1500 Q540 1440 840 1500 Q840 1640 540 1660 Q240 1640 240 1500Z" fill="#c8a868" stroke="#5a3a1a" stroke-width="6"/>'
    return o + f'<g id="s{n}_near">{near}</g>'
def phan(n, x, y, w):
    return (f'<rect x="{x-w/2}" y="{y-64}" width="{w}" height="86" rx="8" fill="url(#gWood)" stroke="#1a0e08" stroke-width="6"/><rect x="{x-w/2+10}" y="{y-60}" width="{w-20}" height="26" fill="#d8b878" stroke="#8a6a38" stroke-width="3"/>' + ''.join(f'<path d="M{x-w/2+10} {y-52+k*9} H{x+w/2-10}" stroke="#b8985a" stroke-width="2"/>' for k in range(2)) +
            f'<rect x="{x-w/2+26}" y="{y+20}" width="26" height="70" fill="#5a3a1c" stroke="#1a0e08" stroke-width="5"/><rect x="{x+w/2-52}" y="{y+20}" width="26" height="70" fill="#5a3a1c" stroke="#1a0e08" stroke-width="5"/>')
def bg_ngo(n):
    r = _rd.Random(n * 9 + 4); edge = '#0a1210'
    o = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gNight)"/>' + _moon(620, 330, 78) + _stars(n)
    o += '<path d="M-100 700 Q300 640 640 700 T1180 680 L1180 1040 L-100 1040Z" fill="#14223a"/>' + hut(560, 760, .9) + '<rect x="548" y="730" width="12" height="11" fill="#ffd488"/>'
    # tường gạch bên trái, hàng dâm bụt bên phải
    o += f'<rect x="-60" y="540" width="420" height="500" fill="#8a4a38" stroke="{edge}" stroke-width="7"/>' + ''.join(f'<path d="M-60 {580+k*50} H360" stroke="#6a3828" stroke-width="3"/>' for k in range(10)) + ''.join(f'<path d="M{-40+((k*70)%380)} {560+k*50} v-50" stroke="#6a3828" stroke-width="3"/>' for k in range(9))
    o += f'<path d="M-80 540 L380 540 L380 500 L-80 500Z" fill="#4a2a1e" stroke="{edge}" stroke-width="6"/>'
    o += f'<g id="s{n}_ld"><path d="M300 500 V560" stroke="{edge}" stroke-width="4"/><ellipse cx="300" cy="610" rx="30" ry="42" fill="#d8402a" stroke="{edge}" stroke-width="5"/><circle cx="300" cy="610" r="150" fill="url(#gGlow)" opacity=".6"/></g>'
    o += f'<g id="s{n}_hed">' + ''.join(f'<ellipse cx="{760+k*70}" cy="{880+(k%2)*30}" rx="80" ry="90" fill="#1c4a2a" stroke="{edge}" stroke-width="5"/>' for k in range(5)) + ''.join(f'<circle cx="{740+k*60}" cy="{860+(k%3)*40}" r="9" fill="#e03a4a"/>' for k in range(6)) + '</g>'
    o += '</g>'
    near = _floor_dirt(r, 1040, '#4a4636', '#5a5644') + '<polygon points="400,1042 700,1042 1100,2100 -60,2100" fill="#6a6248" opacity=".85"/>' + _fireflies(n, r)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_gieng(n):
    r = _rd.Random(n * 5 + 8); edge = '#0a1210'
    o = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gNight)"/>' + _moon(200, 360, 90) + _stars(n)
    o += '<path d="M-100 760 Q300 700 640 760 T1180 740 L1180 1040 L-100 1040Z" fill="#14223a"/>'
    o += f'<rect x="-40" y="880" width="1160" height="160" fill="#6a5a48" stroke="{edge}" stroke-width="6"/>' + ''.join(f'<path d="M{k*90-40} 880 V1040" stroke="#4a3c2c" stroke-width="3"/>' for k in range(14))
    # giếng cổ bên phải
    o += f'<g id="s{n}_wel"><ellipse cx="820" cy="1010" rx="150" ry="34" fill="#7a7468" stroke="{edge}" stroke-width="6"/><path d="M670 1010 V930 Q820 880 970 930 V1010 Q820 1050 670 1010Z" fill="#9a9488" stroke="{edge}" stroke-width="6"/><ellipse cx="820" cy="930" rx="150" ry="34" fill="#1a2a3a" stroke="{edge}" stroke-width="6"/><path d="M690 930 V640 M950 930 V640 M670 650 H970" stroke="#5a3a1c" stroke-width="18" fill="none" stroke-linecap="round"/><path d="M820 650 V800" stroke="#d8c898" stroke-width="5"/><path d="M790 800 h60 l-8 50 h-44Z" fill="#8a5a2a" stroke="{edge}" stroke-width="5"/></g>'
    # cây khế bên trái + chum nước
    o += f'<g id="s{n}_khe"><path d="M110 1040 Q90 780 130 600" stroke="#4a3220" stroke-width="40" fill="none" stroke-linecap="round"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#1c4a2a" stroke="{edge}" stroke-width="5"/>' for x, y, rx, ry in ((130, 560, 170, 100), (30, 640, 110, 70), (250, 640, 110, 70))) + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="20" fill="#e8c24a" stroke="#6a4a1a" stroke-width="3"/>' for x, y in ((90, 680), (190, 700), (150, 740))) + '</g>'
    o += f'<ellipse cx="420" cy="1000" rx="70" ry="22" fill="#4a2a1a"/><path d="M350 990 Q340 900 380 880 L460 880 Q500 900 490 990Z" fill="#8a5a3a" stroke="{edge}" stroke-width="6"/><ellipse cx="420" cy="880" rx="40" ry="12" fill="#1a1a1a"/>'
    o += '</g>'
    near = _floor_dirt(r, 1040, '#5a4a38', '#7a6648') + ''.join(f'<rect x="{200+k*60}" y="{1080+k*70}" width="{300-k*30}" height="30" fill="#8a7a62" stroke="#4a3c2c" stroke-width="3" opacity=".8"/>' for k in range(6)) + _fireflies(n, r)
    return o + f'<g id="s{n}_near">{near}</g>'
def _banana(x, y, s, col='#2a7a3a'):
    o = f'<path d="M{x} {y} V{y-300*s}" stroke="#5a7a3a" stroke-width="{34*s:.0f}" stroke-linecap="round"/>'
    for ang in (-70, -35, 0, 35, 70):
        o += f'<g transform="translate({x},{y-300*s}) rotate({ang-90+(-8 if ang<0 else 8)})"><ellipse cx="{120*s}" cy="0" rx="{150*s}" ry="{40*s}" fill="{col}" stroke="#0e2a1a" stroke-width="5"/><path d="M0 0 H{260*s}" stroke="#0e2a1a" stroke-width="3" opacity=".6"/></g>'
    return o
def bg_vuon(n):
    r = _rd.Random(n * 3 + 7); edge = '#0a1210'
    o = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gNight)"/>' + _moon(760, 300, 80) + _stars(n)
    o += '<path d="M-100 780 Q300 700 640 780 T1180 760 L1180 1040 L-100 1040Z" fill="#12243a"/>' + hut(90, 880, .8) + '<rect x="80" y="855" width="14" height="12" fill="#ffd488"/>'
    o += f'<g id="s{n}_bn">' + _banana(60, 1040, 1.5, '#1e5a30') + _banana(300, 1040, 1.1, '#256a38') + _banana(900, 1040, 1.2, '#256a38') + _banana(1060, 1040, 1.6, '#1e5a30') + '</g>'
    o += '</g>'
    near = _floor_dirt(r, 1040, '#3a3a2c', '#4a4a38') + '<polygon points="420,1042 680,1042 1060,2100 20,2100" fill="#5a5642" opacity=".85"/>' + _fireflies(n, r) + _banana(-20, 1500, 1.9, '#1a4a28') + _banana(1100, 1560, 2.0, '#1a4a28')
    return o + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'phan': lambda n: bg_phong(n, 'phan'), 'cuaso': lambda n: bg_phong(n, 'cuaso'), 'dawn_r': lambda n: bg_phong(n, 'dawn'), 'ngo': bg_ngo, 'gieng': bg_gieng, 'vuon': bg_vuon})
def bg_anim2(n, a, d, k):
    js(f"tl.fromTo('.s{n}_ffo',{{opacity:.1}},{{opacity:.95,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},stagger:.17,ease:'sine.inOut'}},{a:.2f});tl.to('.s{n}_ffo',{{x:'+=36',y:'-=26',duration:1.7,yoyo:true,repeat:{max(1,int(d/1.7))+1},stagger:.2,ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.getElementById('s{n}_wl'))tl.fromTo('#s{n}_wl',{{opacity:.45}},{{opacity:.8,duration:.35,yoyo:true,repeat:{max(1,int(d/.35))+1},ease:'sine.inOut'}},{a:.2f});if(document.getElementById('s{n}_ld'))tl.fromTo('#s{n}_ld',{{rotation:-3}},{{rotation:3,svgOrigin:'300 500',duration:1.6,yoyo:true,repeat:{max(1,int(d/1.6))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.getElementById('s{n}_bn'))tl.fromTo('#s{n}_bn',{{rotation:-.8}},{{rotation:.8,svgOrigin:'540 1040',duration:2.4,yoyo:true,repeat:{max(1,int(d/2.4))+1},ease:'sine.inOut'}},{a:.2f});if(document.getElementById('s{n}_hed'))tl.fromTo('#s{n}_hed',{{x:-4}},{{x:5,duration:1.8,yoyo:true,repeat:{max(1,int(d/1.8))+1},ease:'sine.inOut'}},{a:.2f});if(document.getElementById('s{n}_khe'))tl.fromTo('#s{n}_khe',{{rotation:-.8}},{{rotation:.8,svgOrigin:'110 1040',duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut'}},{a:.2f});")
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

@shot(0)
def s_goi_ngoai(n, a, d):
    c = G(n, 'ar', arcs(420, 760, -1, 3, '#ffd24a', 1.3)) + silh(640, 900, .8) + G(n, 'bb', '<rect x="140" y="440" width="560" height="150" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8"/>' + txt(420, 540, 'BÉ ƠI…', 84, '#6a3a1a')) + title(n, 'AI GỌI GIỮA ĐÊM?', '#ff5a4a', 300, 80)
    pop(n, 'ar', a + .5, .4, 0); pop(n, 'bb', a + .9, .4, 30); pop(n, 'pq', a + .4, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'ngo'
@shot(1)
def s_suyt(n, a, d):
    c = phan_bd(n) + U('ba', 330, 1040, 1.5) + U('kid', 750, 1040, 1.7) + phan(n, 540, 1040, 880) + G(n, 'fg', finger('ba', 330, 1040, 1.5)) + shush(n, 540, 560)
    pop(n, 'fg', a + .6, .3, 0); pop(n, 'sh', a + .8, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'phan'
def phan_bd(n): return ''
@shot(2)
def s_dung_da(n, a, d):
    c = U('ba', 330, 1040, 1.5) + U('kid', 750, 1040, 1.7) + phan(n, 540, 1040, 880) + G(n, 'da', txt(540, 640, 'DẠ?', 200, '#ffd24a')) + G(n, 'xx', xmark(540, 590, 190)) + title(n, 'ĐỪNG VỘI DẠ', '#ff5a4a', 300, 96)
    pop(n, 'pq', a + .4, .4, 30); pop(n, 'da', a + d * .35, .4, 40); pop(n, 'xx', a + d * .6, .3, 0); cam(n, a, d, 'in', '540 800'); return c, 'phan'
@shot(3)
def s_thi_tham(n, a, d):
    c = U('ba', 760, 1040, 1.5) + U('kid', 380, 1040, 1.7) + title(n, 'BÉ THÌ THẦM HỎI', '#ffd24a', 300, 80) + G(n, 'q', txt(380, 620, '…', 150, '#fff3d6')) + oillamp(n, 560, 960, 1.0)
    appear(n, 'fl', a, 0); js(f"tl.set('#s{n}_gl',{{opacity:.9}},{a:.2f});"); pop(n, 'pq', a + .4, .4, 30); pop(n, 'q', a + .8, .4, 20); cam(n, a, d, 'in', '540 800'); return c, 'cuaso'
@shot(4)
def s_sao_khong(n, a, d):
    c = U('ba', 760, 1040, 1.5) + U('kid', 380, 1040, 1.8) + G(n, 'q', txt(380, 600, '?', 230, '#ffd24a')) + title(n, 'SAO KHÔNG ĐƯỢC THƯA?', '#ffd24a', 300, 64)
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'q', a + d * .35, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'cuaso'
@shot(5)
def s_hai_coi(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'am', '<circle cx="330" cy="560" r="130" fill="#3a2a6a" stroke="#1a0a3a" stroke-width="8" opacity=".92"/>' + txt(330, 575, 'CÕI ÂM', 44, '#e8e0ff')) + G(n, 'duong', '<circle cx="750" cy="560" r="130" fill="#f0b84a" stroke="#6a3a0a" stroke-width="8" opacity=".92"/>' + txt(750, 575, 'CÕI DƯƠNG', 36, '#fff3d6')) + title(n, 'ĐÊM, HAI CÕI GẦN NHAU', '#ffd24a', 300, 64)
    js(f"tl.from('#s{n}_am',{{x:-200,opacity:0,duration:.8,ease:'power2.out'}},{a+.4:.2f});tl.from('#s{n}_duong',{{x:200,opacity:0,duration:.8,ease:'power2.out'}},{a+.4:.2f});tl.to('#s{n}_am',{{x:90,duration:{d*.5:.2f},ease:'none'}},{a+1.4:.2f});tl.to('#s{n}_duong',{{x:-90,duration:{d*.5:.2f},ease:'none'}},{a+1.4:.2f});")
    pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'cuaso'
@shot(6)
def s_chua_chac(n, a, d):
    c = U('kid', 300, 1040, 1.7) + G(n, 'ar', arcs(640, 760, 1, 3, '#ffd24a', 1.2)) + G(n, 'q', txt(800, 640, '?', 230, '#ff5a4a')) + title(n, 'CHƯA CHẮC LÀ NGƯỜI', '#ff5a4a', 300, 74)
    pop(n, 'ar', a + .4, .4, 0); pop(n, 'q', a + d * .45, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'ngo'
@shot(7)
def s_hai_lua(n, a, d):
    c = U('kid', 540, 1040, 2.0) + G(n, 'f1', flame(465, 870, .8)) + G(n, 'f2', flame(615, 870, .8)) + U('ba', 170, 1040, 1.5) + title(n, 'HAI NGỌN LỬA TRÊN VAI', '#a6e04a', 300, 64)
    pop(n, 'f1', a + .6, .4, 20); pop(n, 'f2', a + .8, .4, 20); pop(n, 'pq', a + .3, .4, 30); js(f"tl.to('#s{n}_f1,#s{n}_f2',{{scaleY:1.12,duration:.2,yoyo:true,repeat:{int(d/.2)},transformOrigin:'50% 100%',stagger:.07}},{a+1:.2f});"); cam(n, a, d, 'in', '540 800'); return c, 'phan'
@shot(8)
def s_thoi_tat(n, a, d):
    c = U('kid', 540, 1040, 2.0) + G(n, 'f1', flame(465, 870, .8)) + G(n, 'f2', flame(615, 870, .8)) + G(n, 'gio', '<path d="M980 800 q-160 -30 -300 0 M1000 860 q-180 -30 -340 0 M980 920 q-150 -30 -280 0" stroke="#cfe0ff" stroke-width="10" fill="none" stroke-linecap="round"/>') + title(n, 'BỊ THỔI TẮT', '#ff5a4a', 300, 96)
    pop(n, 'gio', a + .3, .5, 0); js(f"tl.to('#s{n}_f1,#s{n}_f2',{{opacity:0,scale:.2,transformOrigin:'50% 100%',duration:.5,stagger:.2}},{a+d*.55:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'phan'
@shot(9)
def s_dung_ngoanh(n, a, d):
    c = U('ba', 330, 1040, 1.5) + U('kid', 700, 1040, 1.7) + G(n, 'ar', '<path d="M980 760 q-110 -80 -230 -20" stroke="#ff5a4a" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M780 700 l-50 40 l60 20" stroke="#ff5a4a" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>') + title(n, 'ĐỪNG THƯA, ĐỪNG NGOẢNH', '#ffd24a', 300, 60)
    pop(n, 'ar', a + d * .4, .4, 0); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'vuon'
@shot(10)
def s_gan_xa(n, a, d):
    c = G(n, 'ar', arcs(360, 760, -1, 3, '#ffd24a', 1.3)) + silh(300, 900, .9) + title(n, 'LÚC GẦN, LÚC XA', '#ffd24a', 300, 84)
    js(f"tl.to('#s{n}_ar',{{x:-160,scale:.7,opacity:.6,duration:{d*.8:.2f},yoyo:true,repeat:1,transformOrigin:'300 760'}},{a+.4:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'ngo'
@shot(11)
def s_le_doi(n, a, d):
    c = U('ba', 300, 1040, 1.5) + U('kid', 760, 1040, 1.7) + title(n, 'CÒN MỘT LẼ ĐỜI THƯỜNG', '#ffd24a', 300, 62)
    pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'cuaso'
@shot(12)
def s_khong_thay(n, a, d):
    c = U('kid', 300, 1040, 1.7) + U('ba', 760, 1040, 1.5) + G(n, 'q', txt(560, 780, '?', 260, '#ff5a4a')) + title(n, 'KHÔNG THẤY AI GỌI', '#ff5a4a', 300, 80)
    pop(n, 'q', a + d * .35, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'cuaso'
@shot(13)
def s_chay_ra(n, a, d):
    c = U('kid', 200, 1040, 1.7) + G(n, 'ex', txt(560, 680, '!', 240, '#ff5a4a')) + title(n, 'CHẠY RA LÀ NGUY', '#ff5a4a', 300, 84)
    pop(n, 'ex', a + d * .6, .3, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'gieng'
@shot(14)
def s_giat_minh(n, a, d):
    c = U('kid', 540, 1040, 2.0) + phan(n, 540, 1040, 760) + G(n, 'ht', heart(540, 560, 1.3)) + G(n, 'ar', arcs(840, 800, -1, 3, '#ffd24a', 1.0)) + title(n, 'GIẬT MÌNH, TIM ĐẬP LOẠN', '#ff5a4a', 300, 62)
    js(f"tl.fromTo('#s{n}_ht',{{scale:1,transformOrigin:'540 560'}},{{scale:1.18,transformOrigin:'540 560',duration:.28,yoyo:true,repeat:{int(d/.28)}}},{a+.4:.2f});"); pop(n, 'ar', a + .3, .3, 0); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'phan'
@shot(15)
def s_hon_bay(n, a, d):
    c = U('kid', 400, 1040, 1.9) + G(n, 'w1', wisp(420, 760, 1.2)) + G(n, 'w2', wisp(500, 760, .9)) + title(n, 'HỒN BAY PHÁCH LẠC', '#ffd24a', 300, 72)
    js(f"tl.fromTo('#s{n}_w1',{{y:0,opacity:0}},{{y:-200,opacity:.9,duration:{d*.8:.2f},ease:'power1.out'}},{a+.4:.2f});tl.fromTo('#s{n}_w2',{{y:0,opacity:0}},{{y:-260,x:140,opacity:.9,duration:{d*.8:.2f},ease:'power1.out'}},{a+.7:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'cuaso'
@shot(16)
def s_reo_ten(n, a, d):
    c = G(n, 'ey', eyes(210, 790) + eyes(900, 830)) + U('manW', 330, 1040, 1.7) + U('manO', 780, 1040, 1.5) + G(n, 'ee', txt(260, 640, 'Ê…!', 110, '#ffd24a')) + title(n, 'ĐI ĐÊM, ĐỪNG RÉO TÊN', '#ff5a4a', 300, 68)
    pop(n, 'ee', a + .6, .3, 30); pop(n, 'ey', a + d * .6, .3, 0); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'vuon'
@shot(17)
def s_di_sat(n, a, d):
    c = G(n, 'lamp', oillamp(n, 560, 780, 1.3)) + U('manW', 420, 1040, 1.7) + U('manO', 700, 1040, 1.5) + title(n, 'ĐI SÁT NHAU, GỌI KHẼ', '#a6e04a', 300, 66)
    appear(n, 'fl', a, 0); js(f"tl.set('#s{n}_gl',{{opacity:.9}},{a:.2f});"); slide(n, 'lamp', a, .3, 120, d * .8); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'vuon'
@shot(18)
def s_doi_sang(n, a, d):
    c = U('ba', 300, 1040, 1.5) + U('kid', 760, 1040, 1.7) + title(n, 'ĐỢI SÁNG RA RỒI NÓI', '#a6e04a', 300, 70)
    pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'dawn_r'
@shot(19)
def s_nho_dan(n, a, d):
    c = G(n, 'ar', arcs(480, 760, -1, 3, '#ffd24a', 1.3)) + silh(640, 900, .8) + title(n, 'TIẾNG GỌI NHỎ DẦN', '#ffd24a', 300, 80)
    js(f"tl.to('#s{n}_ar',{{opacity:0,scale:.5,transformOrigin:'400 760',duration:{d*.8:.2f}}},{a+.3:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'ngo'
@shot(20)
def s_nep_ba(n, a, d):
    c = U('ba', 540, 1040, 1.6) + U('kid', 250, 1040, 1.7) + phan(n, 540, 1040, 880) + G(n, 'zz', txt(300, 640, 'Z', 110, '#cfe0ff') + txt(380, 560, 'z', 80, '#cfe0ff') + txt(440, 490, 'z', 56, '#cfe0ff')) + title(n, 'HẾT SỢ, BUỒN NGỦ', '#a6e04a', 300, 80)
    js(f"tl.fromTo('#s{n}_zz',{{y:30,opacity:0}},{{y:-40,opacity:1,duration:1.4,yoyo:true,repeat:{max(1,int(d/1.4))}}},{a+.8:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'phan'
@shot(21)
def s_giu_minh(n, a, d):
    c = U('ba', 300, 1040, 1.5) + U('kid', 780, 1040, 1.7) + G(n, 'sd', shield(540, 700, 1.3)) + title(n, 'VỪA SỢ, VỪA GIỮ MÌNH', '#ffd24a', 300, 66)
    pop(n, 'sd', a + d * .3, .5, 40); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'cuaso'
@shot(22)
def s_que_ban(n, a, d):
    c = U('kid', 540, 1040, 2.0) + U('ba', 130, 1040, 1.3) + plaque(n, 540, 470, 'ÔNG BÀ DẶN GÌ KHI NGHE GỌI TÊN?', 1.0, 'pq', 1020, 140, 42) + G(n, 'q', txt(880, 760, '?', 220, '#ffd24a'))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'q', a + d * .5, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'gieng'
@shot(23)
def s_binh_luan(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 620, 1040, 1.5) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 520, 'BÌNH LUẬN', 100, '#c0301a') + '<circle cx="380" cy="425" r="9" fill="#6a4a2a"/><circle cx="420" cy="425" r="9" fill="#6a4a2a"/><circle cx="460" cy="425" r="9" fill="#6a4a2a"/>')
    pop(n, 'cm', a + .2, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'gieng'

_names = ['s_goi_ngoai','s_suyt','s_dung_da','s_thi_tham','s_sao_khong','s_hai_coi','s_chua_chac','s_hai_lua','s_thoi_tat','s_dung_ngoanh','s_gan_xa','s_le_doi','s_khong_thay','s_chay_ra','s_giat_minh','s_hon_bay','s_reo_ten','s_di_sat','s_doi_sang','s_nho_dan','s_nep_ba','s_giu_minh','s_que_ban','s_binh_luan']
PLAN = [(i, 1.0, f, 0) for i, f in enumerate(_names)]
