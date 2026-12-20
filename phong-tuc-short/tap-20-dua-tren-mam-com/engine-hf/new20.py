

# ===== tập 20: nước hoa đi đêm =====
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

# ---------- nền mới tập 20 (gian nhà tối ăn cơm, gian nhà sáng, bàn thờ, ngõ đêm) ----------
def _altar_small(x, y, n, glow=True):
    o = f'<rect x="{x-170}" y="{y}" width="340" height="24" fill="#5a3418" stroke="#1a0a04" stroke-width="6"/><path d="M{x-130} {y+24} v60 M{x+130} {y+24} v60" stroke="#3a1c0a" stroke-width="10"/>'
    o += f'<path d="M{x-60} {y} v-30 q60 -30 120 0 v30Z" fill="#c8462a" stroke="#1a0a04" stroke-width="6"/><rect x="{x-14}" y="{y-80}" width="28" height="52" rx="6" fill="#d8a83a" stroke="#1a0a04" stroke-width="5"/>'
    o += f'<path d="M{x-120} {y-2} h40 v-40 h-40Z" fill="#fff0c0" stroke="#7a5a2a" stroke-width="4"/><path d="M{x+80} {y-2} h40 v-40 h-40Z" fill="#fff0c0" stroke="#7a5a2a" stroke-width="4"/>'
    if glow: o += f'<circle cx="{x}" cy="{y-40}" r="110" fill="url(#gGlow)" class="s{n}_fl" opacity=".6"/>'
    o += f'<g class="s{n}_st"><path d="M{x} {y-84} q-22 -36 0 -72 t0 -72" stroke="#f0e8d8" stroke-width="9" fill="none" stroke-linecap="round" opacity=".6"/></g>'
    return o
def bg_nha20(n, v='t'):
    r = _rd.Random(n * 11 + 4)
    if v == 't': top, bot, fl = '#6a4228', '#3a2418', '#3a2a1e'
    else: top, bot, fl = '#f4dcae', '#d6b078', '#a8723e'
    o = f'<g id="s{n}_far"><defs><linearGradient id="nw{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="1340" fill="url(#nw{n})"/>'
    o += ''.join(f'<rect x="-300" y="{y}" width="1680" height="5" fill="#1a0e06" opacity=".25"/>' for y in range(60, 1040, 110))
    o += '<rect x="-300" y="60" width="1680" height="46" fill="#4a2a12" stroke="#1a0a04" stroke-width="6"/>'
    o += _altar_small(220, 520, n, v == 't')
    if v == 't':
        o += '<rect x="700" y="330" width="250" height="300" rx="10" fill="#1a2650" stroke="#2a1608" stroke-width="12"/><path d="M825 330 V630 M700 480 H950" stroke="#2a1608" stroke-width="9"/><circle cx="880" cy="420" r="36" fill="#fff6c0"/>'
        o += f'<g class="s{n}_sw" data-x="540"><path d="M540 106 V250" stroke="#2a1608" stroke-width="6"/><path d="M500 250 H580 L598 306 Q540 346 482 306Z" fill="#d8aa4a" stroke="#2a1608" stroke-width="6" stroke-linejoin="round"/><circle cx="540" cy="296" r="190" fill="url(#gGlow)" class="s{n}_fl" opacity=".75"/><path d="M540 262 q-16 -26 0 -52 q16 26 0 52" fill="#ffe27a"/></g>'
    else:
        o += '<rect x="660" y="260" width="340" height="780" fill="#7ac0f0" stroke="#4a2a10" stroke-width="14"/><rect x="660" y="700" width="340" height="340" fill="#7ab45a"/><path d="M660 700 q85 -60 170 0 t170 0" fill="#5a9a3a"/><path d="M830 260 V1040" stroke="#4a2a10" stroke-width="10"/><circle cx="900" cy="380" r="46" fill="#fff6c0"/>'
        o += f'<polygon class="s{n}_ml" points="660,1040 1000,1040 1180,1040 760,420" fill="#fffbe0" opacity=".16"/>'
        o += f'<g class="s{n}_sw" data-x="120"><path d="M120 106 V150" stroke="#2a1608" stroke-width="6"/><path d="M90 150 h60 l-9 56 h-42Z" fill="#e8402a" stroke="#4a0a08" stroke-width="6" stroke-linejoin="round"/></g>'
    o += '</g>'
    near = f'<rect x="-300" y="1040" width="1680" height="1100" fill="{fl}"/><rect x="-300" y="1034" width="1680" height="14" fill="#1a0a04"/>'
    near += ''.join(f'<path d="M-300 {1040+k*70} H1380" stroke="#1a0a04" stroke-width="4" opacity=".4"/>' for k in range(16))
    near += '<ellipse cx="540" cy="1560" rx="420" ry="110" fill="#c8a860" stroke="#5a3a10" stroke-width="7"/><ellipse cx="540" cy="1560" rx="320" ry="80" fill="none" stroke="#a02a1a" stroke-width="9"/><ellipse cx="540" cy="1560" rx="220" ry="52" fill="none" stroke="#2a6a3a" stroke-width="8"/><ellipse cx="540" cy="1560" rx="120" ry="26" fill="none" stroke="#a02a1a" stroke-width="7"/>'
    near += dog(180, 1330, .9) if 'dog' in globals() else ''
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,6)}" fill="#ffe8a0" opacity=".45"/>' for _ in range(14)) + '</g>'
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_bantho20(n):
    r = _rd.Random(n * 7 + 1)
    o = f'<g id="s{n}_far"><defs><linearGradient id="bt{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a2a1e"/><stop offset="1" stop-color="#4a1410"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="1340" fill="url(#bt{n})"/>'
    o += ''.join(f'<circle cx="{x}" cy="{y}" r="16" fill="none" stroke="#d8a83a" stroke-width="4" opacity=".45"/>' for x in range(60, 1080, 120) for y in range(150, 1000, 150))
    o += ''
    o += f'<g class="s{n}_sw" data-x="90"><path d="M90 0 V160" stroke="#2a1608" stroke-width="6"/><ellipse cx="90" cy="230" rx="56" ry="76" fill="#e03a2a" stroke="#6a0a08" stroke-width="7"/><path d="M60 306 v40 M90 306 v50 M120 306 v40" stroke="#d8a83a" stroke-width="7"/></g>'
    o += f'<g class="s{n}_sw" data-x="990"><path d="M990 0 V160" stroke="#2a1608" stroke-width="6"/><ellipse cx="990" cy="230" rx="56" ry="76" fill="#e03a2a" stroke="#6a0a08" stroke-width="7"/><path d="M960 306 v40 M990 306 v50 M1020 306 v40" stroke="#d8a83a" stroke-width="7"/></g>'
    # bàn thờ
    o += '<rect x="90" y="820" width="900" height="40" rx="8" fill="#5a2a12" stroke="#1a0a04" stroke-width="8"/><rect x="130" y="860" width="820" height="180" fill="#7a1a14" stroke="#1a0a04" stroke-width="8"/><path d="M160 880 H920 M160 1000 H920" stroke="#d8a83a" stroke-width="6"/>' + txt(540, 965, 'NHỚ ƠN TỔ TIÊN', 54, '#e8b83a')
    o += '<g transform="translate(540,820)"><path d="M-80 0 q10 -60 80 -64 q70 4 80 64Z" fill="#c8883a" stroke="#1a0a04" stroke-width="7"/><rect x="-50" y="-100" width="100" height="40" rx="12" fill="#c8883a" stroke="#1a0a04" stroke-width="6"/></g>'
    for x in (220, 860):
        o += f'<g transform="translate({x},820)"><rect x="-22" y="-110" width="44" height="110" fill="#fff0c0" stroke="#7a5a2a" stroke-width="5"/><circle cx="0" cy="-160" r="80" fill="url(#gGlow)" class="s{n}_fl" opacity=".8"/><path d="M0 -112 q-14 -24 0 -48 q14 24 0 48" fill="#ffd24a"/></g>'
    o += f'<g class="s{n}_st"><path d="M540 700 q-24 -40 0 -80 t0 -80 t0 -80" stroke="#f4ecdc" stroke-width="10" fill="none" stroke-linecap="round" opacity=".6"/></g>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#3a1c10"/><rect x="-300" y="1034" width="1680" height="14" fill="#1a0a04"/>'
    near += ''.join(f'<path d="M-300 {1040+k*80} H1380" stroke="#1a0a04" stroke-width="4" opacity=".5"/>' for k in range(14))
    near += ''.join(f'<path d="M{r.randint(0,1080)} {r.randint(1100,1900)} q16 -10 30 0" stroke="#d8a83a" stroke-width="3" fill="none" opacity=".5"/>' for _ in range(20))
    near += '<ellipse cx="540" cy="1500" rx="360" ry="90" fill="#8a1a14" stroke="#d8a83a" stroke-width="7"/><ellipse cx="540" cy="1500" rx="250" ry="58" fill="none" stroke="#d8a83a" stroke-width="5"/>'
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,6)}" fill="#ffd27a" opacity=".5"/>' for _ in range(14)) + '</g>'
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_ngo20(n):
    r = _rd.Random(n * 5 + 9)
    o = f'<g id="s{n}_far"><defs><linearGradient id="ng{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e1430"/><stop offset="1" stop-color="#3a4678"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="1340" fill="url(#ng{n})"/>' + _stars(n) + _moon(780, 300, 100)
    # tường hai bên
    o += '<polygon points="-100,500 300,640 300,1040 -100,1040" fill="#5a4a46" stroke="#1a1018" stroke-width="6"/><polygon points="1180,500 780,640 780,1040 1180,1040" fill="#5a4a46" stroke="#1a1018" stroke-width="6"/>'
    o += '<path d="M-100 500 L300 640 M1180 500 L780 640" stroke="#2a1a18" stroke-width="30"/><path d="M-100 470 L300 610 L300 650 L-100 540Z M1180 470 L780 610 L780 650 L1180 540Z" fill="#8a3a2a" stroke="#1a1018" stroke-width="6"/>'
    o += ''.join(f'<path d="M{x} 700 h60 M{x+30} 700 v80" stroke="#3a2a28" stroke-width="4" opacity=".6"/>' for x in (20, 120, 220, 830, 930, 1030))
    # nhà cuối ngõ có cửa sổ sáng
    o += '<rect x="350" y="680" width="380" height="360" fill="#4a3a38" stroke="#1a1018" stroke-width="6"/><path d="M330 690 L540 560 L750 690Z" fill="#7a2e22" stroke="#1a1018" stroke-width="6" stroke-linejoin="round"/>'
    o += f'<rect x="470" y="780" width="140" height="130" fill="#ffd27a" stroke="#2a1608" stroke-width="8" class="s{n}_fl"/><path d="M540 780 V910 M470 845 H610" stroke="#2a1608" stroke-width="6"/><circle cx="540" cy="850" r="200" fill="url(#gGlow)" class="s{n}_fl" opacity=".5"/>'
    o += f'<g class="s{n}_sw" data-x="250"><path d="M250 520 V600" stroke="#2a1608" stroke-width="5"/><ellipse cx="250" cy="640" rx="34" ry="46" fill="#e8402a" stroke="#4a0a08" stroke-width="6"/></g><g class="s{n}_sw" data-x="830"><path d="M830 520 V600" stroke="#2a1608" stroke-width="5"/><ellipse cx="830" cy="640" rx="34" ry="46" fill="#e8402a" stroke="#4a0a08" stroke-width="6"/></g>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#3e3a46"/><rect x="-300" y="1034" width="1680" height="14" fill="#14101a"/>'
    near += '<polygon points="440,1040 640,1040 1020,2100 60,2100" fill="#5e586a" opacity=".9"/>' + ''.join(f'<path d="M{440-k*0} {1040+k*110} H{640+k*0}" stroke="none"/>' for k in range(1))
    near += ''.join(f'<ellipse cx="{r.randint(100,980)}" cy="{r.randint(1150,1900)}" rx="{r.randint(30,70)}" ry="{r.randint(8,16)}" fill="#7a86b8" opacity=".35"/>' for _ in range(6))
    near += ''.join(f'<path d="M{r.randint(0,1080)} {r.randint(1090,1900)} l7 -26 l7 26" stroke="#3a5a3a" stroke-width="4" fill="none"/>' for _ in range(24))
    near += _fireflies(n, r)
    return o + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'nha_t': lambda n: bg_nha20(n, 't'), 'nha_n': lambda n: bg_nha20(n, 'n'), 'ban_tho': bg_bantho20, 'ngo_dem': bg_ngo20})
def bg_anim20(n, a, d, k):
    js(f"if(document.querySelector('.s{n}_sw'))tl.fromTo('.s{n}_sw',{{rotation:-2.4}},{{rotation:2.4,svgOrigin:function(i,t){{return t.getAttribute('data-x')+' 100';}},duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut',stagger:.3}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_fl'))tl.fromTo('.s{n}_fl',{{opacity:.5}},{{opacity:1,duration:.35,yoyo:true,repeat:{max(1,int(d/.35))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_st'))tl.fromTo('.s{n}_st',{{y:0,opacity:.9}},{{y:-50,opacity:.1,duration:1.8,repeat:{max(1,int(d/1.8))+1},ease:'power1.out'}},{a:.2f});")
    js(f"if(document.querySelector('.s{n}_ml'))tl.fromTo('.s{n}_ml',{{opacity:.08}},{{opacity:.22,duration:2.2,yoyo:true,repeat:{max(1,int(d/2.2))+1},ease:'sine.inOut'}},{a:.2f});if(document.querySelector('.s{n}_mt'))tl.fromTo('.s{n}_mt',{{y:0}},{{y:-60,duration:3,yoyo:true,repeat:{max(1,int(d/3))+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"tl.fromTo('.s{n}_ffo',{{opacity:.1}},{{opacity:.95,duration:.9,yoyo:true,repeat:{max(1,int(d/.9))+1},stagger:.17,ease:'sine.inOut'}},{a:.2f});tl.to('.s{n}_ffo',{{x:'+=36',y:'-=26',duration:1.7,yoyo:true,repeat:{max(1,int(d/1.7))+1},stagger:.2,ease:'sine.inOut'}},{a:.2f});")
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

# ---------- đồ vật và cảnh tập 20 ----------
def bubble(n, x, y, w, h, text, sz=56, col='#6a3a1a', key='bb', tail='l'):
    t = f'<path d="M{x-w/2+60} {y+h/2-6} l-30 60 l80 -56Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8" stroke-linejoin="round"/>' if tail == 'l' else f'<path d="M{x+w/2-60} {y+h/2-6} l30 60 l-80 -56Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8" stroke-linejoin="round"/>'
    return G(n, key, f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="36" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8"/>' + t + txt(x, y + sz * .34, text, sz, col))
def bat(x, y, s=1.0, rice=True):
    o = f'<g transform="translate({x},{y}) scale({s})"><path d="M-90 -70 H90 Q84 0 0 0 Q-84 0 -90 -70Z" fill="#f8f2e0" stroke="#1a3a6a" stroke-width="7" stroke-linejoin="round"/><path d="M-80 -48 H80" stroke="#2a6ac0" stroke-width="7"/>'
    if rice: o += '<path d="M-84 -70 Q-70 -130 0 -140 Q70 -130 84 -70Z" fill="#fffbe8" stroke="#7a6a3a" stroke-width="5" stroke-linejoin="round"/>'
    return o + '</g>'
def dua(x, y, s=1.0, rot=0, h=260):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-14 0 L-8 {-h} M14 0 L8 {-h}" stroke="#8a4a1a" stroke-width="12" stroke-linecap="round"/><path d="M-14 0 L-8 {-h} M14 0 L8 {-h}" stroke="#d89a4a" stroke-width="5" stroke-linecap="round"/></g>'
def bat_dua(x, y, s=1.0, mode='cam', idp=''):
    idl = f' id="{idp}"' if idp else ''
    if mode == 'cam': chop = dua(0, -110, 1.0, 0, 210)
    elif mode == 'ngang': chop = '<path d="M-150 -146 L150 -158 M-150 -128 L150 -140" stroke="#8a4a1a" stroke-width="12" stroke-linecap="round"/><path d="M-150 -146 L150 -158 M-150 -128 L150 -140" stroke="#d89a4a" stroke-width="5" stroke-linecap="round"/>'
    else: chop = dua(30, -110, 1.0, 24, 200)
    return f'<g transform="translate({x},{y}) scale({s})"><g{idl}>{bat(0, 0, 1.0)}{chop}</g></g>'
def ban_an(x=540, y=1040, w=860):
    top = y - 130
    o = f'<g><rect x="{x-w/2}" y="{top}" width="{w}" height="130" fill="#f4e4c0" stroke="#4a2a10" stroke-width="7"/><rect x="{x-w/2}" y="{top+78}" width="{w}" height="20" fill="#c8402a"/>'
    o += f'<rect x="{x-w/2-24}" y="{top-30}" width="{w+48}" height="34" rx="8" fill="#8a5a2a" stroke="#3a1c0a" stroke-width="7"/>'
    o += bat(x - w * .3, top - 28, .62, True) + bat(x + w * .3, top - 28, .62, True)
    o += f'<g transform="translate({x},{top-30})"><ellipse cx="0" cy="0" rx="90" ry="20" fill="#f8f2e0" stroke="#1a3a6a" stroke-width="6"/><ellipse cx="0" cy="-8" rx="62" ry="12" fill="#b8602a"/><ellipse cx="-30" cy="-16" rx="22" ry="9" fill="#6a9a3a"/></g></g>'
    return o
def incense_stick(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-10 0 v-200 M10 0 v-210 M0 0 v-190" stroke="#8a3a1a" stroke-width="7" stroke-linecap="round"/><circle cx="-10" cy="-202" r="7" fill="#ff5a2a"/><circle cx="10" cy="-212" r="7" fill="#ff5a2a"/><circle cx="0" cy="-192" r="7" fill="#ff5a2a"/><path d="M0 -216 q-22 -40 0 -80 t0 -80" stroke="#f0e8d8" stroke-width="8" fill="none" stroke-linecap="round" opacity=".6"/></g>'
def tick(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><circle r="90" fill="#4ac05a" stroke="#0a3a10" stroke-width="9"/><path d="M-44 4 L-12 38 L48 -34" stroke="#fff" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
def thit(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-40 0 Q-50 -34 -10 -40 Q46 -46 50 -8 Q46 26 -10 26 Q-34 26 -40 0Z" fill="#b8602a" stroke="#4a2008" stroke-width="6"/><path d="M-20 -14 q20 -10 40 0" stroke="#e8a86a" stroke-width="6" fill="none"/></g>'
def hat(x, y, s=1.0, rot=0, col='#fffbe8'):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-48 0 C-30 -22 30 -22 48 -2 C30 20 -30 20 -48 0Z" fill="{col}" stroke="#7a6a3a" stroke-width="4" stroke-linejoin="round"/></g>'
def bulb(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle r="150" fill="url(#gGlow)" opacity=".8"/><path d="M0 -70 Q-56 -70 -56 -14 Q-56 18 -26 40 V62 H26 V40 Q56 18 56 -14 Q56 -70 0 -70Z" fill="#fff0a0" stroke="#7a5a0a" stroke-width="7" stroke-linejoin="round"/>'
            '<rect x="-26" y="62" width="52" height="30" rx="8" fill="#9a9a9a" stroke="#3a3a3a" stroke-width="6"/></g>')
def soundlines(x, y, s=1.0, col='#ffd24a'):
    return f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{col}" stroke-width="10" stroke-linecap="round"><path d="M-60 -40 q-26 40 0 80"/><path d="M-110 -70 q-44 70 0 140"/><path d="M60 -40 q26 40 0 80"/><path d="M110 -70 q44 70 0 140"/></g>'

@shot(0)
def s_cam_dua(n, a, d):
    c = U('manO', 110, 1040, 1.45) + U('kid', 380, 1040, 1.8) + U('ba', 960, 1040, 1.45) + G(n, 'bn', ban_an(540, 1040, 1040)) + G(n, 'bd', bat_dua(690, 740, 1.1, 'cam')) + title(n, 'CẮM ĐŨA VÀO BÁT CƠM', '#ffd24a', 300, 74)
    js(f"tl.from('#s{n}_bd',{{y:-160,opacity:0,duration:.5,ease:'bounce.out'}},{a+.5:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_t'
@shot(1)
def s_ba_rut(n, a, d):
    c = U('manO', 110, 1040, 1.45) + U('kid', 380, 1040, 1.8) + U('ba', 960, 1040, 1.45) + G(n, 'bn', ban_an(540, 1040, 1040)) + G(n, 'bd', bat_dua(690, 740, 1.1, 'cam', f's{n}_dd')) + G(n, 'ex', txt(480, 620, '!', 200, '#ff5a4a')) + title(n, 'BÀ VỘI RÚT ĐŨA RA', '#ff5a4a', 300, 80)
    js(f"tl.to('#s{n}_dd',{{y:-240,opacity:0,duration:.6,ease:'power2.in'}},{a+1.0:.2f});"); pop(n, 'ex', a + .5, .3, 20); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_t'
@shot(2)
def s_khe_bao(n, a, d):
    c = U('ba', 300, 1040, 1.6) + U('kid', 800, 1040, 1.8) + G(n, 'bd', bat_dua(540, 780, 1.0, 'cam')) + G(n, 'xm', xmark(540, 640, 130)) + bubble(n, 380, 500, 700, 140, 'Đừng cắm đũa thế, con!', 46, '#6a3a1a', 'bb') + title(n, 'ĐỪNG CẮM ĐŨA NHƯ THẾ', '#ff5a4a', 300, 70)
    pop(n, 'bb', a + .5, .4, 30); pop(n, 'xm', a + 1.1, .3, 0); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_t'
@shot(3)
def s_be_hoi(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 800, 1040, 1.5) + G(n, 'q', txt(300, 590, '?', 230, '#ffd24a')) + title(n, 'SAO LẠI KHÔNG ĐƯỢC?', '#ffd24a', 300, 80)
    pop(n, 'q', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_t'
@shot(4)
def s_cung_nguoi(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'bd', bat_dua(540, 790, 1.1, 'cam')) + G(n, 'hn', incense_stick(330, 760, .8) + incense_stick(750, 760, .8)) + title(n, 'CƠM CÚNG NGƯỜI ĐÃ KHUẤT', '#ffd24a', 300, 54)
    pop(n, 'bd', a + .6, .5, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'ban_tho'
@shot(5)
def s_phan_dang(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'bd', bat_dua(540, 800, 1.2, 'cam')) + G(n, 'hr', heart(540, 560, .7)) + title(n, 'PHẦN DÂNG, LÒNG THƯƠNG NHỚ', '#ffd24a', 300, 54)
    js(f"tl.fromTo('#s{n}_hr',{{scale:.9,transformOrigin:'540 560'}},{{scale:1.12,transformOrigin:'540 560',duration:.7,yoyo:true,repeat:{max(1,int(d/.7))},ease:'sine.inOut'}},{a+.5:.2f});"); pop(n, 'hr', a + .5, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'ban_tho'
@shot(6)
def s_nhu_thap_huong(n, a, d):
    c = U('ba', 110, 1040, 1.45) + U('kid', 400, 1040, 1.7) + U('manO', 960, 1040, 1.45) + G(n, 'bn', ban_an(540, 1040, 1040)) + G(n, 'bd', bat_dua(690, 740, 1.1, 'cam')) + G(n, 'hn', incense_stick(850, 740, .7)) + title(n, 'NHƯ THẮP HƯƠNG GIỮA MÂM', '#ffd24a', 300, 64)
    pop(n, 'hn', a + 1.0, .5, -30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_t'
@shot(7)
def s_cham_coi(n, a, d):
    c = U('ba', 260, 1040, 1.5) + U('kid', 820, 1040, 1.7) + plaque(n, 540, 520, 'KHÔNG ĐÚNG LÚC, ĐÚNG CHỖ', 1.0, 'pl', 980, 140, 50) + G(n, 'wp', wisp(540, 760, 1.1)) + title(n, 'CHẠM CÕI NGƯỜI ĐÃ KHUẤT', '#cfe0ff', 300, 58)
    js(f"tl.fromTo('#s{n}_wp',{{y:0,opacity:.9}},{{y:-40,opacity:.4,duration:1.4,yoyo:true,repeat:{max(1,int(d/1.4))},ease:'sine.inOut'}},{a+.5:.2f});"); pop(n, 'pl', a + .8, .5, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_t'
@shot(8)
def s_ngoi_chung(n, a, d):
    c = U('manO', 130, 1040, 1.45) + U('kid', 480, 1040, 1.8) + G(n, 'bn', ban_an(400, 1040, 760)) + G(n, 'gh', ghost(900, 880, 1.4)) + title(n, 'THỨ LẠ NGỒI CHUNG MÂM', '#cfe0ff', 300, 66)
    js(f"tl.fromTo('#s{n}_gh',{{opacity:0,x:80}},{{opacity:.95,x:0,duration:.9,ease:'power1.out'}},{a+.6:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_t'
@shot(9)
def s_go_bat(n, a, d):
    c = U('kid', 250, 1040, 1.8) + U('ba', 850, 1040, 1.5) + G(n, 'bd', bat_dua(540, 820, 1.2, 'go', f's{n}_go')) + G(n, 'sl', soundlines(540, 580, 1.0)) + title(n, 'GÕ ĐŨA VÀO BÁT?', '#ffd24a', 300, 84)
    js(f"tl.fromTo('#s{n}_go',{{rotation:-6,svgOrigin:'0 0'}},{{rotation:6,svgOrigin:'0 0',duration:.2,yoyo:true,repeat:{max(1,int(d/.2))}}},{a+.6:.2f});tl.fromTo('#s{n}_sl',{{opacity:0}},{{opacity:1,duration:.2,yoyo:true,repeat:{max(1,int(d/.4))}}},{a+.6:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_t'
@shot(10)
def s_vong_hon(n, a, d):
    c = U('ba', 110, 1040, 1.4) + U('kid', 970, 1040, 1.6) + G(n, 'g1', ghost(400, 900, 1.2)) + G(n, 'g2', ghost(690, 880, 1.0)) + G(n, 'sl', soundlines(540, 620, .9)) + title(n, 'GÕ BÁT, GỌI VONG VỀ', '#cfe0ff', 300, 70)
    js(f"tl.fromTo('#s{n}_g1',{{x:-200,opacity:0}},{{x:0,opacity:.9,duration:1.4,ease:'power1.out'}},{a+.8:.2f});tl.fromTo('#s{n}_g2',{{x:200,opacity:0}},{{x:0,opacity:.9,duration:1.4,ease:'power1.out'}},{a+1.0:.2f});tl.fromTo('#s{n}_sl',{{opacity:0}},{{opacity:1,duration:.25,yoyo:true,repeat:{max(1,int(d/.5))}}},{a+.4:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'ngo_dem'
@shot(11)
def s_xin_an(n, a, d):
    c = U('manW', 250, 1040, 1.6) + U('ba', 840, 1040, 1.5) + G(n, 'bd', bat_dua(490, 900, .8, 'go', f's{n}_go')) + plaque(n, 540, 500, 'GÕ BÁT NHƯ XIN ĂN', 1.0, 'pl', 900, 130, 56) + title(n, 'KIÊNG GÕ BÁT', '#ff5a4a', 300, 100)
    js(f"tl.fromTo('#s{n}_go',{{rotation:-8,svgOrigin:'0 0'}},{{rotation:8,svgOrigin:'0 0',duration:.2,yoyo:true,repeat:{max(1,int(d/.2))}}},{a+.4:.2f});"); pop(n, 'pl', a + 1.0, .5, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_t'
@shot(12)
def s_doi_thuong(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'bl', bulb(540, 620, 1.1)) + title(n, 'CÒN MỘT LẼ ĐỜI THƯỜNG', '#a6502a', 300, 68)
    pop(n, 'bl', a + .9, .5, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_n'
@shot(13)
def s_dua_do(n, a, d):
    c = U('kid', 230, 1040, 1.7) + U('me', 850, 1040, 1.5) + G(n, 'bd', bat_dua(540, 960, 1.4, 'cam', f's{n}_dd')) + G(n, 'gr', ''.join(hat(480 + k * 40, 800, .9, k * 30) for k in range(5))) + title(n, 'ĐŨA ĐỨNG THẲNG DỄ ĐỔ', '#a6502a', 300, 68)
    js(f"tl.to('#s{n}_dd',{{rotation:22,svgOrigin:'0 0',duration:.9,ease:'power2.in'}},{a+.8:.2f});tl.fromTo('#s{n}_gr',{{y:0,opacity:0}},{{y:160,opacity:1,duration:.7,stagger:.1,ease:'power1.in'}},{a+1.4:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_n'
@shot(14)
def s_on_ao(n, a, d):
    c = U('manO', 200, 1040, 1.45) + U('me', 880, 1040, 1.5) + G(n, 'sl', soundlines(540, 700, 1.3)) + G(n, 'bd', bat_dua(540, 960, 1.0, 'go', f's{n}_go')) + title(n, 'CẢ MÂM KHÓ CHỊU', '#a6502a', 300, 96)
    js(f"tl.fromTo('#s{n}_go',{{rotation:-6,svgOrigin:'0 0'}},{{rotation:6,svgOrigin:'0 0',duration:.2,yoyo:true,repeat:{max(1,int(d/.2))}}},{a+.4:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_n'
@shot(15)
def s_quay_quan(n, a, d):
    c = U('manO', 150, 1040, 1.4) + U('ba', 390, 1040, 1.4) + U('me', 690, 1040, 1.4) + U('kid', 930, 1040, 1.6) + G(n, 'hr', heart(540, 600, 1.0)) + title(n, 'QUÂY QUẦN, CÓ LỄ ĐỘ', '#a6502a', 300, 72)
    js(f"tl.fromTo('#s{n}_hr',{{scale:.9,transformOrigin:'540 600'}},{{scale:1.12,transformOrigin:'540 600',duration:.7,yoyo:true,repeat:{max(1,int(d/.7))},ease:'sine.inOut'}},{a+.5:.2f});"); pop(n, 'hr', a + .5, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_n'
@shot(16)
def s_giu_nep(n, a, d):
    c = U('manO', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'sd', shield(540, 640, 1.2)) + title(n, 'GIỮ NẾP, TRỌNG BỮA ĂN', '#a6502a', 300, 68)
    pop(n, 'sd', a + d * .3, .5, 40); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_n'
@shot(17)
def s_dat_dua(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 850, 1040, 1.7) + G(n, 'bd', bat_dua(560, 900, 1.5, 'ngang')) + G(n, 'tk', tick(560, 560, .9)) + title(n, 'ĐẶT ĐŨA NGAY NGẮN', '#4ac05a', 300, 80)
    pop(n, 'tk', a + 1.0, .4, 30); pop(n, 'bd', a + .4, .5, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_t'
@shot(18)
def s_be_moi(n, a, d):
    c = U('ba', 130, 1040, 1.45) + U('kid', 600, 1040, 1.8) + G(n, 'bn', ban_an(560, 1040, 800)) + bubble(n, 560, 520, 760, 140, 'Mời bà ăn cơm ạ!', 54, '#6a3a1a', 'bb', 'r') + title(n, 'MỜI BÀ ĂN CƠM', '#ffd24a', 300, 92)
    pop(n, 'bb', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_t'
@shot(19)
def s_ong_gap(n, a, d):
    c = U('manO', 200, 1040, 1.5) + U('kid', 860, 1040, 1.8) + G(n, 'bn', ban_an(540, 1040, 900)) + G(n, 'th', thit(260, 800, 1.2)) + title(n, 'ĂN ĐI CON, CƠM NÓNG MỚI NGON', '#ffd24a', 300, 48)
    js(f"tl.to('#s{n}_th',{{x:520,y:-60,duration:1.4,ease:'power1.inOut'}},{a+.9:.2f});tl.to('#s{n}_th',{{y:30,duration:.4,ease:'power1.in'}},{a+2.3:.2f});"); pop(n, 'th', a + .4, .3, 20); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_t'
@shot(20)
def s_ca_nha_cuoi(n, a, d):
    c = U('manO', 150, 1040, 1.35) + U('ba', 390, 1040, 1.35) + U('me', 690, 1040, 1.35) + U('kid', 930, 1040, 1.55) + G(n, 'hr', heart(540, 600, 1.0)) + title(n, 'CƠM LẠI RỘN RÀNG', '#ffd24a', 300, 84)
    js(f"tl.fromTo('#s{n}_hr',{{scale:.9,transformOrigin:'540 600'}},{{scale:1.12,transformOrigin:'540 600',duration:.6,yoyo:true,repeat:{max(1,int(d/.6))},ease:'sine.inOut'}},{a+.4:.2f});"); pop(n, 'hr', a + .4, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_t'
@shot(21)
def s_kinh_can(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'bd', bat_dua(540, 800, 1.1, 'cam')) + G(n, 'sd', heart(850, 600, .6)) + title(n, 'KÍNH CẨN, GIỮ NẾP ĂN', '#ffd24a', 300, 72)
    pop(n, 'sd', a + d * .3, .5, 40); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'ban_tho'
@shot(22)
def s_que_ban(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + plaque(n, 540, 470, 'NHÀ BẠN DẶN GÌ TRÊN MÂM CƠM?', 1.0, 'pq', 960, 140, 42) + G(n, 'q', txt(540, 720, '?', 170, '#ffd24a'))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'q', a + d * .5, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_n'
@shot(23)
def s_binh_luan(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 800, 1040, 1.5) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 530, 'BÌNH LUẬN', 120, '#c0301a'))
    pop(n, 'cm', a + .2, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'nha_n'

_names = ['s_cam_dua','s_ba_rut','s_khe_bao','s_be_hoi','s_cung_nguoi','s_phan_dang','s_nhu_thap_huong','s_cham_coi','s_ngoi_chung','s_go_bat','s_vong_hon','s_xin_an','s_doi_thuong','s_dua_do','s_on_ao','s_quay_quan','s_giu_nep','s_dat_dua','s_be_moi','s_ong_gap','s_ca_nha_cuoi','s_kinh_can','s_que_ban','s_binh_luan']
PLAN = [(i, 1.0, f, 0) for i, f in enumerate(_names)]
