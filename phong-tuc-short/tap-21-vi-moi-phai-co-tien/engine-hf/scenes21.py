# ===== cảnh tập 9: huýt sáo ban đêm =====
def bg_vill(n):
    out = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gNight)"/>'
    out += '<circle cx="800" cy="330" r="200" fill="#f4eed8" opacity=".1"/><circle cx="800" cy="330" r="86" fill="#f6f0dc"/><circle cx="776" cy="312" r="16" fill="#e2dcc4" opacity=".6"/>'
    out += ''.join(f'<circle class="s{n}_star" cx="{(k*173)%1080}" cy="{40+(k*97)%560}" r="{2+k%3}" fill="#fff6d8" opacity=".{4+k%5}"/>' for k in range(40))
    out += '<path d="M-100 1000 Q150 880 420 960 T1180 930 L1180 1060 L-100 1060Z" fill="#16243a"/>'
    out += '<path d="M-100 1020 Q250 940 560 1010 T1180 990 L1180 1060 L-100 1060Z" fill="#1c2e3e"/></g>'
    near = '<rect x="-300" y="1036" width="1680" height="1100" fill="#14221e"/><rect x="-300" y="1036" width="1680" height="14" fill="#2a3e34"/>'
    for k in range(9): near += f'<path d="M-300 {1100+k*110} L1380 {1100+k*110}" stroke="#1e3228" stroke-width="4" opacity=".7"/>'
    return out + f'<g id="s{n}_near">{near}</g>'
def bg_inn(n):
    out = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="#2a2036"/>'
    for x in range(-60, 1200, 120): out += f'<path d="M{x} -300 V1040" stroke="#3a2c48" stroke-width="5"/>'
    out += '<rect x="120" y="380" width="200" height="260" fill="#16244a" stroke="#6a4a2a" stroke-width="12"/><circle cx="240" cy="470" r="46" fill="#f4eed8" opacity=".85"/><path d="M220 380 V640 M120 510 H320" stroke="#6a4a2a" stroke-width="8"/>'
    out += '<polygon points="120,640 320,640 640,1040 240,1040" fill="#bcd0f0" opacity=".08"/></g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#1a1220"/><rect x="-300" y="1030" width="1680" height="14" fill="#5a3c24"/>'
    for k in range(8): near += f'<path d="M-300 {1090+k*120} L1380 {1090+k*120}" stroke="#2a1c30" stroke-width="3" opacity=".7"/>'
    return out + f'<g id="s{n}_near">{near}</g>'
BGS_NEW = {'vill': bg_vill, 'inn': bg_inn}

def house(n, x, y, s, k, lit=False):
    o = f'<polygon points="{x-170*s},{y-220*s} {x},{y-340*s} {x+170*s},{y-220*s}" fill="#4a3624" stroke="#1a0e08" stroke-width="5"/>'
    o += f'<rect x="{x-130*s}" y="{y-220*s}" width="{260*s}" height="{220*s}" fill="#7a6048" stroke="#1a0e08" stroke-width="5"/>'
    for j in range(5): o += f'<path d="M{x-130*s+j*65*s} {y-220*s} V{y}" stroke="#5a4430" stroke-width="3" opacity=".7"/>'
    o += f'<rect x="{x-92*s}" y="{y-190*s}" width="{54*s}" height="{190*s}" fill="#2a1a10" stroke="#1a0e08" stroke-width="4"/>'
    o += f'<circle id="s{n}_wg{k}" cx="{x+60*s}" cy="{y-140*s}" r="{110*s}" fill="url(#gGlow)" opacity="{.9 if lit else 0}"/>'
    o += f'<rect id="s{n}_wn{k}" x="{x+30*s}" y="{y-170*s}" width="{62*s}" height="{58*s}" fill="#ffd488" stroke="#1a0e08" stroke-width="4" opacity="{.95 if lit else .1}"/>'
    return o
def light(n, k, t): js(f"tl.to('#s{n}_wn{k}',{{opacity:.95,duration:.15}},{t:.2f});tl.to('#s{n}_wg{k}',{{opacity:.9,duration:.25}},{t:.2f});")
def rings(n, x, y, a, d, col='#bfe0ff', cnt=3, cls='rg', R=120, sw=8):
    c = ''.join(f'<circle class="s{n}_{cls}" cx="{x}" cy="{y}" r="{R}" fill="none" stroke="{col}" stroke-width="{sw}" opacity="0"/>' for _ in range(cnt))
    js(f"tl.fromTo('.s{n}_{cls}',{{scale:.15,opacity:.9,svgOrigin:'{x} {y}'}},{{scale:3.2,opacity:0,duration:1.3,stagger:.38,repeat:{max(0, int(d / 1.5))},ease:'power1.out'}},{a:.2f});")
    return c
def snake(n, x, y, s=1.0, tag='sn'):
    b = 'M0 0 q40 -70 80 0 t80 0 t80 0 t80 0'
    return (f'<g id="s{n}_{tag}"><g transform="translate({x},{y}) scale({s})"><path d="{b}" fill="none" stroke="#2f5a22" stroke-width="34" stroke-linecap="round"/><path d="{b}" fill="none" stroke="#6aa84a" stroke-width="22" stroke-linecap="round"/>'
            '<path d="M0 0 q40 -70 80 0 t80 0 t80 0 t80 0" fill="none" stroke="#d8d060" stroke-width="5" stroke-dasharray="6 22" stroke-linecap="round" opacity=".7"/>'
            '<ellipse cx="338" cy="2" rx="34" ry="24" fill="#6aa84a" stroke="#2f5a22" stroke-width="5"/><circle cx="346" cy="-6" r="6" fill="#fff"/><circle cx="348" cy="-6" r="3" fill="#111"/><path d="M370 4 l30 -4 m-30 4 l28 10" stroke="#d63a2a" stroke-width="4" stroke-linecap="round"/></g></g>')
def thief(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-46 0 Q-52 -90 -36 -150 L36 -150 Q52 -90 46 0Z" fill="#14141e" stroke="#7a7aa0" stroke-width="4"/>'
            '<circle cx="0" cy="-186" r="38" fill="#14141e" stroke="#7a7aa0" stroke-width="4"/><rect x="-26" y="-196" width="52" height="16" rx="8" fill="#e8e0c0"/><circle cx="-10" cy="-188" r="4" fill="#111"/><circle cx="10" cy="-188" r="4" fill="#111"/>'
            '<path d="M-46 -140 Q-76 -100 -60 -60 M46 -140 Q76 -100 60 -60" stroke="#14141e" stroke-width="16" fill="none" stroke-linecap="round"/></g>')
def bed(n, x, y, k, startle=None):
    o = f'<rect x="{x-190}" y="{y-60}" width="380" height="60" rx="10" fill="#6a3a1c" stroke="#1a0e08" stroke-width="5"/><rect x="{x-180}" y="{y}" width="14" height="40" fill="#4a2a14"/><rect x="{x+166}" y="{y}" width="14" height="40" fill="#4a2a14"/>'
    hd = f'<g id="s{n}_sl{k}"><circle cx="{x-120}" cy="{y-100}" r="38" fill="#e0b88c" stroke="#1a0e08" stroke-width="4"/><path d="M{x-158} {y-108} Q{x-156} {y-148} {x-120} {y-148} Q{x-84} {y-148} {x-82} {y-108} Q{x-100} {y-126} {x-120} {y-124} Q{x-140} {y-126} {x-158} {y-108}Z" fill="#1c1410"/>'
    hd += f'<path d="M{x-136} {y-100} q8 6 16 0 M{x-112} {y-100} q8 6 16 0" stroke="#2a1a10" stroke-width="3" fill="none" stroke-linecap="round" id="s{n}_cl{k}"/></g>'
    o += hd + f'<rect x="{x-80}" y="{y-96}" width="262" height="58" rx="14" fill="#3a6a9a" stroke="#1a2a4a" stroke-width="5"/><path d="M{x-80} {y-72} H{x+182}" stroke="#fff" stroke-width="3" opacity=".4"/>'
    if startle is not None:
        js(f"tl.to('#s{n}_sl{k}',{{y:-46,rotation:-10,svgOrigin:'{x-120} {y-60}',duration:.25,ease:'back.out(2)'}},{startle:.2f});")
        o += f'<g id="s{n}_ex{k}" opacity="0">{txt(x-120, y-190, "!", 110, "#ff8a5a")}</g>'
        js(f"tl.fromTo('#s{n}_ex{k}',{{opacity:0,y:20}},{{opacity:1,y:0,duration:.25}},{startle:.2f});")
    return o
def fearbox(n, x, y, num, s=1.0, tag='bx'):
    return (f'<g id="s{n}_{tag}{num}" transform="translate({x},{y}) scale({s})"><rect x="-100" y="-100" width="200" height="200" rx="16" fill="#b82a1e" stroke="#ffd24a" stroke-width="7"/>'
            '<rect x="-14" y="-100" width="28" height="200" fill="#ffd24a"/><rect x="-100" y="-14" width="200" height="28" fill="#ffd24a"/>'
            '<path d="M0 -100 Q-50 -170 -70 -120 Q-30 -100 0 -100 Q30 -100 70 -120 Q50 -170 0 -100Z" fill="#ffd24a" stroke="#8a5a14" stroke-width="4"/>'
            f'<circle cx="0" cy="0" r="46" fill="#fff3d6" stroke="#8a5a14" stroke-width="5"/><text x="0" y="28" text-anchor="middle" font-size="76" font-weight="900" fill="#b82a1e" font-family="Noto Sans,sans-serif">{num}</text></g>')
def badge(n, num, y=330):
    return G(n, 'bd', f'<circle cx="540" cy="{y}" r="110" fill="url(#gGold)" stroke="#fff3c4" stroke-width="9"/>' + txt(540, y + 48, str(num), 150, '#8a1c10'))
def mouthsign(n, x, y, r=130):
    return (f'<g id="s{n}_ms"><circle cx="{x}" cy="{y}" r="{r}" fill="#fff3d6" stroke="#d63a2a" stroke-width="18"/><ellipse cx="{x}" cy="{y+6}" rx="52" ry="24" fill="#d8504a" stroke="#6a1a10" stroke-width="5"/><ellipse cx="{x}" cy="{y+6}" rx="10" ry="8" fill="#4a0e0a"/>'
            f'<path d="M{x+60} {y-40} q24 -18 24 -44 M{x+80} {y-20} q34 -22 36 -60" stroke="#4a4a6a" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<path d="M{x-r*.7} {y-r*.7} L{x+r*.7} {y+r*.7}" stroke="#d63a2a" stroke-width="18" stroke-linecap="round"/></g>')
def slash(n, x, y, r, tag='sl'): return G(n, tag, f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#d63a2a" stroke-width="26"/><path d="M{x-r*.7} {y-r*.7} L{x+r*.7} {y+r*.7}" stroke="#d63a2a" stroke-width="26" stroke-linecap="round"/>')

def plaque(n, x, y, text, s=1.0, tag='pq', w=300, h=130, size=68):
    return G(n, tag, f'<g transform="translate({x},{y}) scale({s})"><path d="M-60 -{h/2} L-40 -{h/2+60} M60 -{h/2} L40 -{h/2+60}" stroke="#5a3a1c" stroke-width="6" fill="none"/>'
             f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="16" fill="url(#gWood)" stroke="#2a1008" stroke-width="7"/><rect x="{-w/2+10}" y="{-h/2+10}" width="{w-20}" height="{h-20}" rx="10" fill="none" stroke="#e8c88a" stroke-width="3" opacity=".6"/>'
             f'<text x="0" y="{size*.34:.0f}" text-anchor="middle" font-size="{size}" font-weight="900" fill="#fff3d6" stroke="#2a1008" stroke-width="{max(3,size//14)}" paint-order="stroke" font-family="Noto Sans,sans-serif">{text}</text></g>')

def baby(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="40" rx="88" ry="110" fill="#f6ecc8" stroke="#a8683a" stroke-width="5"/>'
            '<path d="M-80 20 Q0 70 80 20 M-84 70 Q0 120 84 70" stroke="#d8c898" stroke-width="5" fill="none"/>'
            '<circle cx="0" cy="-70" r="62" fill="#f8d4b8" stroke="#a8683a" stroke-width="5"/><path d="M-26 -78 q10 8 20 0 M6 -78 q10 8 20 0" stroke="#3a2a22" stroke-width="5" fill="none" stroke-linecap="round"/>'
            '<circle cx="-34" cy="-52" r="12" fill="#f4a8a0" opacity=".7"/><circle cx="34" cy="-52" r="12" fill="#f4a8a0" opacity=".7"/><path d="M-10 -44 q10 10 20 0" stroke="#c0493a" stroke-width="4" fill="none" stroke-linecap="round"/>'
            '<path d="M-14 -130 q14 -26 28 0" stroke="#3a2a22" stroke-width="5" fill="none" stroke-linecap="round"/></g>')
def burst(x, y, r, n, tag, cols=('#ffd24a','#ff6a4a','#fff3c4')):
    import math
    o=''
    for k in range(n):
        a=2*math.pi*k/n; o+=f'<path d="M{x+math.cos(a)*r*.35:.0f} {y+math.sin(a)*r*.35:.0f} L{x+math.cos(a)*r:.0f} {y+math.sin(a)*r:.0f}" stroke="{cols[k%3]}" stroke-width="10" stroke-linecap="round"/>'
    return o


# ===== cảnh tập 13: mâm ngũ quả =====
def fruit(k, x, y, s=1.0):
    S = '#3a2410'
    if k == 'chuoi':
        o = ''.join(f'<path d="M-86 {-i*20+14} Q-10 {70-i*20} 92 {-26-i*20} Q10 {26-i*20} -86 {-i*20+14}Z" fill="#f4d03a" stroke="{S}" stroke-width="6" stroke-linejoin="round"/><circle cx="92" cy="{-26-i*20}" r="6" fill="#6a4a10"/>' for i in range(3))
        o += f'<path d="M-96 18 q-14 -10 -6 -30 l22 8z" fill="#7a8a3a" stroke="{S}" stroke-width="5"/>'
    elif k == 'buoi':
        o = f'<circle r="62" fill="#e6cf4a" stroke="{S}" stroke-width="6"/><path d="M-36 -34 Q-6 -52 26 -40" stroke="#fff3b0" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M0 -62 q4 -22 20 -26 q-2 18 -20 26z" fill="#5a9a3a" stroke="{S}" stroke-width="4"/>'
    elif k == 'mangcau':
        o = f'<circle r="46" fill="#a8c860" stroke="{S}" stroke-width="6"/>' + ''.join(f'<path d="M{-26+(j%3)*26} {-20+(j//3)*24} q10 -10 20 0" stroke="#5a7a2a" stroke-width="4" fill="none"/>' for j in range(9))
    elif k == 'dua':
        o = f'<ellipse rx="42" ry="48" fill="#8aa04a" stroke="{S}" stroke-width="6"/><path d="M-20 -30 Q-4 -46 18 -34" stroke="#c8d88a" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M-10 -48 l-8 -16 M0 -50 l0 -20 M10 -48 l8 -16" stroke="#5a7a2a" stroke-width="5" stroke-linecap="round"/>'
    elif k == 'dudu':
        o = f'<ellipse rx="36" ry="58" fill="#f2a23a" stroke="{S}" stroke-width="6"/><path d="M-14 -34 Q-2 -50 14 -38" stroke="#ffe0a0" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M0 -58 v-14" stroke="#5a7a2a" stroke-width="7" stroke-linecap="round"/>'
    elif k == 'xoai':
        o = f'<g transform="rotate(-24)"><ellipse rx="52" ry="36" fill="#f4b83a" stroke="{S}" stroke-width="6"/><ellipse cx="18" cy="8" rx="26" ry="18" fill="#f08a5a" opacity=".55"/></g><path d="M-18 -40 q10 -20 30 -16 q-6 18 -30 16z" fill="#5a9a3a" stroke="{S}" stroke-width="4"/>'
    elif k == 'sung':
        o = f'<ellipse rx="26" ry="30" fill="#b04a6a" stroke="{S}" stroke-width="5"/><path d="M-8 -30 q8 -14 16 0" stroke="#5a7a2a" stroke-width="5" fill="none"/><circle cx="-8" cy="-6" r="5" fill="#e8a0b0" opacity=".6"/>'
    elif k == 'cam':
        o = f'<circle r="42" fill="#f08a28" stroke="{S}" stroke-width="6"/><path d="M0 -42 q8 -16 22 -16 q-4 14 -22 16z" fill="#5a9a3a" stroke="{S}" stroke-width="4"/>'
    elif k == 'quyt':
        o = f'<circle r="34" fill="#f4a030" stroke="{S}" stroke-width="6"/><path d="M0 -34 q8 -14 20 -14 q-4 12 -20 14z" fill="#5a9a3a" stroke="{S}" stroke-width="4"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{o}</g>'
def table(x=540, y=940, w=400):
    return (f'<rect x="{x-w/2}" y="{y}" width="{w}" height="28" rx="6" fill="url(#gWood)" stroke="#2a1008" stroke-width="6"/><rect x="{x-w/2+24}" y="{y+28}" width="22" height="{1040-y-28}" fill="#6a4020" stroke="#2a1008" stroke-width="5"/><rect x="{x+w/2-46}" y="{y+28}" width="22" height="{1040-y-28}" fill="#6a4020" stroke="#2a1008" stroke-width="5"/>'
            f'<ellipse cx="{x}" cy="{y-4}" rx="{w*.47:.0f}" ry="24" fill="#f0dcb0" stroke="#7a5a2a" stroke-width="6"/>')
def pl_fruits(n, tag, x, y, kinds, s=1.0):
    return G(n, tag, ''.join(fruit(k, x + dx * s, y + dy * s, sc * s) for k, dx, dy, sc in kinds))
SOUTH5 = [('dudu', 0, -60, .9), ('mangcau', -110, -20, .9), ('sung', -50, -36, .9), ('dua', 55, -26, .9), ('xoai', 120, -14, .9)]
NORTH = [('chuoi', 0, 6, 1.0), ('buoi', 0, -60, .9)]

def peeled(f): return f

# ===== bản dựng lại: người đi, mang quả, đặt lên mâm đúng lúc lời kể =====
def bag(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-60 0 Q-70 -90 -34 -120 L34 -120 Q70 -90 60 0Z" fill="#b8905a" stroke="#3a2410" stroke-width="6" stroke-linejoin="round"/>'
            '<path d="M-34 -120 Q0 -92 34 -120" fill="#8a6a3a" stroke="#3a2410" stroke-width="5"/><path d="M-30 -112 Q0 -140 30 -112" stroke="#d8b878" stroke-width="6" fill="none"/></g>')
def carry(n, tag, a, t, dx, dur):   # quả đi cùng người
    js(f"tl.from('#s{n}_{tag}',{{x:{dx},duration:{dur},ease:'none'}},{a+t:.2f});")
def moveto(n, tag, a, t, dx, dy, dur=.6, rot=0):
    js(f"tl.to('#s{n}_{tag}',{{x:{dx},y:{dy},rotation:{rot},svgOrigin:'540 900',duration:{dur},ease:'power2.inOut'}},{a+t:.2f});")
def flyfrom(n, tag, a, t, fx, fy, dur=.7):
    js(f"tl.from('#s{n}_{tag}',{{x:{fx},y:{fy},opacity:0,duration:{dur},ease:'power2.out'}},{a+t:.2f});")
def appear(n, tag, a, t):
    js(f"tl.set('#s{n}_{tag}',{{opacity:0}},{a:.2f});tl.set('#s{n}_{tag}',{{opacity:1}},{a+t:.2f});")

# ===== ngoại cảnh sân vườn (thay bg_yard) =====
import random as _rd
_E = '#2f4a2a'
def _leaf(x, y, L, ang, col, w=None, drop=None, rib=True):
    w = w if w is not None else L * .2; drop = drop if drop is not None else L * .12
    o = f'<g transform="translate({x},{y}) rotate({ang})"><path d="M0 0 Q{L*.35:.0f} {-w:.0f} {L:.0f} {drop:.0f} Q{L*.4:.0f} {w*.8:.0f} 0 0Z" fill="{col}" stroke="{_E}" stroke-width="5" stroke-linejoin="round"/>'
    if rib: o += f'<path d="M0 0 Q{L*.5:.0f} {drop*.2:.0f} {L*.94:.0f} {drop*.92:.0f}" stroke="{_E}" stroke-width="3" fill="none" opacity=".6"/>'
    return o + '</g>'
def banana_tree(n, tag, x, top, s=1.0):
    o = f'<rect x="{x-24*s}" y="{top}" width="{48*s}" height="{1040-top}" rx="14" fill="#a9c27a" stroke="{_E}" stroke-width="5"/>'
    for k in range(5): o += f'<path d="M{x-24*s} {top+60+k*50} q{24*s} 10 {48*s} 0" stroke="{_E}" stroke-width="3" fill="none" opacity=".5"/>'
    cols = ['#5c9a48', '#6eaa52', '#4f8a42']
    lv = ''.join(_leaf(x, top, 300 * s, a, cols[i % 3], drop=34 * s) for i, a in enumerate([-172, -140, -108, -72, -38, -6]))
    return f'<g id="s{n}_{tag}">{o}<g id="s{n}_{tag}L">{lv}</g></g>'
def palm(n, tag, x, top, s=1.0):
    o = f'<path d="M{x+40} 1040 Q{x-30} 800 {x} {top} L{x+34} {top} Q{x+10} 800 {x+96} 1040Z" fill="#a98a5a" stroke="{_E}" stroke-width="5"/>'
    for k in range(9): o += f'<path d="M{x+4+k*0} {top+70+k*80} q30 12 52 0" stroke="{_E}" stroke-width="3" fill="none" opacity=".45"/>'
    lv = ''.join(_leaf(x + 16, top, 270 * s, a, '#3f7a3a', w=34 * s, drop=60 * s) for a in (-176, -150, -122, -92, -62, -32, -6, 22))
    nuts = ''.join(f'<circle cx="{x+16+dx}" cy="{top+22+dy}" r="20" fill="#8a6a30" stroke="{_E}" stroke-width="4"/>' for dx, dy in ((-20, 8), (16, 14), (0, 36)))
    return f'<g id="s{n}_{tag}">{o}{nuts}<g id="s{n}_{tag}L">{lv}</g></g>'
def bamboo(n, tag, x, top):
    o = ''
    for i, (dx, tp) in enumerate(((0, top), (46, top + 90), (-44, top + 150))):
        bx = x + dx
        o += f'<rect x="{bx-13}" y="{tp}" width="26" height="{1040-tp}" fill="#9cba5c" stroke="{_E}" stroke-width="4"/>'
        for k in range(tp + 60, 1030, 90): o += f'<path d="M{bx-13} {k} h26" stroke="{_E}" stroke-width="4"/>'
        for k in range(3): o += _leaf(bx, tp + 30 + k * 60, 120, [-60, 20, -150][k % 3], '#6aa04a', w=14, drop=20, rib=False)
    return f'<g id="s{n}_{tag}">{o}</g>'
def bush(x, y, r):
    return f'<ellipse cx="{x}" cy="{y}" rx="{r*1.5}" ry="{r}" fill="#5c9a48" stroke="{_E}" stroke-width="5"/><ellipse cx="{x-r*.5}" cy="{y-r*.3}" rx="{r*.7}" ry="{r*.45}" fill="#74b05a" opacity=".8"/>'
def lantern(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -60 V0" stroke="#2a1008" stroke-width="4"/><ellipse cx="0" cy="40" rx="34" ry="42" fill="#d63a2a" stroke="#2a1008" stroke-width="5"/>'
            '<path d="M-14 0 Q-20 40 -14 80 M14 0 Q20 40 14 80" stroke="#8a1a10" stroke-width="4" fill="none"/><rect x="-14" y="-4" width="28" height="10" fill="#f2c864" stroke="#2a1008" stroke-width="3"/><rect x="-14" y="76" width="28" height="10" fill="#f2c864" stroke="#2a1008" stroke-width="3"/><path d="M0 86 v30" stroke="#f2c864" stroke-width="5"/></g>')
def chicken(n, tag, x, y, s=1.0, col='#c9873a'):
    return (f'<g id="s{n}_{tag}"><g transform="translate({x},{y}) scale({s})"><g id="s{n}_{tag}b"><ellipse cx="0" cy="0" rx="46" ry="34" fill="{col}" stroke="#3a2410" stroke-width="5"/>'
            f'<path d="M-46 -6 q-30 -30 -14 -50 q22 14 30 42Z" fill="#8a5a24" stroke="#3a2410" stroke-width="4"/><ellipse cx="6" cy="6" rx="24" ry="16" fill="#e8b868" opacity=".7"/>'
            '<circle cx="46" cy="-30" r="20" fill="#f0c070" stroke="#3a2410" stroke-width="5"/><path d="M60 -32 l22 6 l-22 8Z" fill="#f2a020" stroke="#3a2410" stroke-width="4"/>'
            '<path d="M38 -50 q6 -16 14 -2 q6 -14 12 2Z" fill="#d63a2a" stroke="#3a2410" stroke-width="3"/><circle cx="52" cy="-34" r="4" fill="#2a1008"/></g>'
            '<path d="M-10 32 v28 M16 32 v28" stroke="#d08a20" stroke-width="6" stroke-linecap="round"/></g></g>')
def pot_quat(x, y, s=1.0):
    o = f'<path d="M-60 0 L60 0 L48 90 L-48 90Z" fill="#b8553a" stroke="#3a1a10" stroke-width="5"/><rect x="-66" y="-12" width="132" height="22" rx="6" fill="#c8654a" stroke="#3a1a10" stroke-width="5"/>'
    o += '<circle cx="0" cy="-90" r="96" fill="#4f8a42" stroke="#2f4a2a" stroke-width="5"/>'
    for i in range(14):
        a = i * 2.4; o += f'<circle cx="{70*__import__("math").cos(a)*(.4+i%3*.25):.0f}" cy="{-90+70*__import__("math").sin(a)*(.4+i%3*.25):.0f}" r="13" fill="#f2a020" stroke="#3a2410" stroke-width="3"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{o}</g>'
def pot_dao(x, y, s=1.0):
    o = f'<path d="M-52 0 L52 0 L42 80 L-42 80Z" fill="#8a5a3a" stroke="#3a1a10" stroke-width="5"/><path d="M0 0 Q-20 -90 -90 -150 M0 0 Q10 -120 20 -210 M0 0 Q30 -80 100 -130" stroke="#5a3420" stroke-width="10" fill="none" stroke-linecap="round"/>'
    for i, (fx, fy) in enumerate(((-90, -150), (-60, -120), (-40, -90), (20, -210), (10, -170), (24, -130), (100, -130), (70, -100), (50, -70), (-70, -160), (40, -190))):
        o += f'<circle cx="{fx}" cy="{fy}" r="18" fill="#f6a8c0" stroke="#a83a5a" stroke-width="3"/><circle cx="{fx}" cy="{fy}" r="5" fill="#f2c840"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{o}</g>'

def bg_garden(n):
    r = _rd.Random(n * 13 + 5)
    out = f'<g id="s{n}_far"><rect x="-300" y="-300" width="1680" height="2600" fill="url(#gDawn)"/>'
    out += '<circle cx="860" cy="380" r="200" fill="url(#gSun)" opacity=".7"/><circle cx="860" cy="380" r="70" fill="#fffbe6"/>' + cloud(240, 420, 1.0) + cloud(700, 520, .7)
    out += bamboo(n, 'bb', 60, 430) + palm(n, 'pm', 880, 480, 1.0)
    edge = '#1a0e08'
    out += f'<rect x="-40" y="700" width="1160" height="340" fill="#d9b98a" stroke="{edge}" stroke-width="6"/><path d="M-80 700 L120 600 L960 600 L1160 700Z" fill="#7a3a24" stroke="{edge}" stroke-width="6"/>'
    for k in range(14): out += f'<path d="M{-40+k*88} 612 L{-60+k*88} 696" stroke="{edge}" stroke-width="3" opacity=".4"/>'
    for x in (150, 780): out += f'<rect x="{x}" y="760" width="150" height="150" fill="#4a2a18" opacity=".85" stroke="{edge}" stroke-width="5"/><path d="M{x+75} 760 v150 M{x} 835 h150" stroke="{edge}" stroke-width="4"/>'
    out += f'<rect x="450" y="710" width="180" height="330" fill="#3a1e10" stroke="{edge}" stroke-width="6"/><path d="M540 780 v260" stroke="{edge}" stroke-width="4"/><circle cx="520" cy="920" r="8" fill="#ffd24a"/><circle cx="560" cy="920" r="8" fill="#ffd24a"/>'
    out += f'<g id="s{n}_ln1">{lantern(330, 700, .8)}</g><g id="s{n}_ln2">{lantern(750, 700, .8)}</g>'
    out += bush(250, 1010, 50) + bush(120, 1020, 44) + bush(840, 1012, 50) + bush(960, 1022, 44)
    out += banana_tree(n, 'bt1', 70, 720) + banana_tree(n, 'bt2', 1010, 760, .9)
    out += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#c9a574"/><rect x="-300" y="1040" width="1680" height="22" fill="#7cae52" stroke="#4a7a36" stroke-width="4"/>'
    for k in range(9): near += f'<path d="M-300 {1110+k*110} L1380 {1110+k*110}" stroke="#9a7a50" stroke-width="4" opacity=".5"/>'
    for x in range(-200, 1300, 200): near += f'<path d="M{x} 1060 L{x-50} 2100" stroke="#9a7a50" stroke-width="4" opacity=".35"/>'
    for i in range(26):
        px, py = r.randint(20, 1060), r.randint(1100, 1900)
        near += f'<ellipse cx="{px}" cy="{py}" rx="{r.randint(9,20)}" ry="{r.randint(5,9)}" fill="{r.choice(["#b89864","#a8885a","#d8bc88"])}" stroke="#8a6a40" stroke-width="3"/>'
    for i in range(14):
        gx, gy = r.randint(20, 1060), r.randint(1100, 1880)
        near += f'<path d="M{gx} {gy} q-6 -26 -14 -34 M{gx} {gy} q2 -30 4 -42 M{gx} {gy} q8 -22 18 -30" stroke="#5a9a3a" stroke-width="5" fill="none" stroke-linecap="round"/>'
    near += f'<g id="s{n}_pt1">{pot_quat(140, 1760, 1.0)}</g><g id="s{n}_pt2">{pot_dao(940, 1790, 1.0)}</g>'
    near += chicken(n, 'ck1', 160, 1470, .9) + chicken(n, 'ck2', 700, 1590, .7, '#e8d8a8')
    near += ''.join(f'<ellipse class="s{n}_pet" cx="{r.randint(30,1050)}" cy="{r.randint(-100,200)}" rx="11" ry="7" fill="{r.choice(["#f6a8c0","#f2c840","#f8d0dc"])}" stroke="#a83a5a" stroke-width="2" opacity=".9"/>' for _ in range(16))
    return out + f'<g id="s{n}_near">{near}</g>'
BGS_GARDEN = bg_garden

def garden_anim(n, a, d):
    js(f"['bt1L','bt2L','pmL'].forEach(function(t,i){{if(document.getElementById('s{n}_'+t))tl.fromTo('#s{n}_'+t,{{rotation:-1.6}},{{rotation:1.8,svgOrigin:(t=='pmL'?'896 480':(t=='bt1L'?'70 720':'1010 760')),duration:1.4+i*.3,yoyo:true,repeat:{max(1,int(d/1.4))+1},ease:'sine.inOut'}},{a:.2f});}});")
    js(f"tl.fromTo('#s{n}_ln1',{{rotation:-4}},{{rotation:4,svgOrigin:'330 640',duration:1.1,yoyo:true,repeat:{max(1,int(d/1.1))+1},ease:'sine.inOut'}},{a:.2f});tl.fromTo('#s{n}_ln2',{{rotation:4}},{{rotation:-4,svgOrigin:'750 640',duration:1.2,yoyo:true,repeat:{max(1,int(d/1.2))+1},ease:'sine.inOut'}},{a:.2f});")
    dirn = 1 if n % 2 else -1
    js(f"tl.fromTo('#s{n}_ck1',{{x:{-80 if dirn>0 else 300}}},{{x:{420 if dirn>0 else -150},duration:{d+.4:.2f},ease:'none'}},{a:.2f});tl.fromTo('#s{n}_ck1b',{{y:0}},{{y:-8,duration:.28,yoyo:true,repeat:{int((d+.4)/.28)+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"tl.fromTo('#s{n}_ck2',{{x:{300 if dirn>0 else -120}}},{{x:{-200 if dirn>0 else 350},duration:{d+.4:.2f},ease:'none'}},{a:.2f});tl.fromTo('#s{n}_ck2b',{{y:0}},{{y:-6,duration:.22,yoyo:true,repeat:{int((d+.4)/.22)+1},ease:'sine.inOut'}},{a:.2f});")
    js(f"tl.fromTo('.s{n}_pet',{{y:0,x:0}},{{y:1900,x:'+=60',duration:{d+.4:.2f},ease:'none',stagger:.12}},{a:.2f});")



# ===== tập 21: ví mới phải có tiền =====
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


# ---------- nền mới tập 21 (phòng khách Tết, đường phố ban ngày, phòng ấm, sân nhà có cây mai) ----------
def _mai(x, y, n, r, s=1.0):
    o = f'<g transform="translate({x},{y}) scale({s})"><path d="M0 0 C-10 -120 30 -220 -30 -340 M-6 -150 C-80 -190 -120 -260 -150 -300 M10 -220 C70 -260 100 -330 150 -360" stroke="#5a3418" stroke-width="14" fill="none" stroke-linecap="round"/>'
    for _ in range(26):
        px, py = r.randint(-170, 170), r.randint(-380, -150)
        o += f'<g><circle cx="{px}" cy="{py}" r="17" fill="#ffd21e" stroke="#b07a0a" stroke-width="4"/><circle cx="{px}" cy="{py}" r="6" fill="#e07a1a"/></g>'
    return o + '</g>'
def bg_tet21(n):
    r = _rd.Random(n * 13 + 2)
    o = f'<g id="s{n}_far"><defs><linearGradient id="tt{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c8402c"/><stop offset="1" stop-color="#8a2418"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="1340" fill="url(#tt{n})"/>'
    o += ''.join(f'<path d="M{x} 60 q40 40 80 0" stroke="#e8b83a" stroke-width="5" fill="none" opacity=".5"/>' for x in range(-20, 1100, 80))
    o += '<rect x="-300" y="40" width="1680" height="30" fill="#5a1a10" stroke="#2a0a06" stroke-width="5"/>'
    for x in (70, 1010):
        o += f'<g class="s{n}_sw" data-x="{x}"><path d="M{x} 70 V150" stroke="#2a1608" stroke-width="6"/><ellipse cx="{x}" cy="230" rx="62" ry="82" fill="#f03a2a" stroke="#6a0a08" stroke-width="7"/><rect x="{x-30}" y="150" width="60" height="16" fill="#e8b83a" stroke="#6a3a08" stroke-width="4"/><path d="M{x-24} 312 v50 M{x} 312 v60 M{x+24} 312 v50" stroke="#e8b83a" stroke-width="8"/></g>'
    for x in (250, 830):
        o += f'<rect x="{x-52}" y="300" width="104" height="420" rx="6" fill="#d8a02a" stroke="#6a3a08" stroke-width="7"/><path d="M{x-30} 350 h60 M{x-30} 430 h60 M{x-30} 510 h60 M{x-30} 590 h60" stroke="#8a2418" stroke-width="12" opacity=".7"/>'
    o += '<rect x="400" y="300" width="280" height="300" rx="10" fill="#f6e2b4" stroke="#4a2a10" stroke-width="10"/><path d="M440 380 h200 M440 450 h200 M440 520 h200" stroke="#c8402a" stroke-width="12" opacity=".6"/>'
    o += f'<circle cx="540" cy="450" r="260" fill="url(#gGlow)" class="s{n}_fl" opacity=".35"/>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#5a2c18"/><rect x="-300" y="1034" width="1680" height="14" fill="#1a0a04"/>'
    near += ''.join(f'<path d="M-300 {1040+k*70} H1380" stroke="#2a1008" stroke-width="4" opacity=".5"/>' for k in range(16))
    near += '<rect x="90" y="1360" width="900" height="400" rx="26" fill="#d8402a" stroke="#6a0a08" stroke-width="9"/><rect x="150" y="1420" width="780" height="280" rx="16" fill="none" stroke="#e8b83a" stroke-width="8"/>'
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,6)}" fill="#ffd27a" opacity=".5"/>' for _ in range(14)) + '</g>'
    near += _mai(900, 1300, n, r, 1.1)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_duong21(n):
    r = _rd.Random(n * 3 + 5)
    o = f'<g id="s{n}_far"><defs><linearGradient id="dn{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5ab4f0"/><stop offset="1" stop-color="#d8f0fa"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="1340" fill="url(#dn{n})"/><circle cx="880" cy="250" r="90" fill="#fff6a0" stroke="#f0c020" stroke-width="8"/><circle cx="880" cy="250" r="200" fill="url(#gGlow)" opacity=".5"/>'
    o += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="130" ry="44" fill="#fff" opacity=".85"/><ellipse cx="{x+70}" cy="{y-22}" rx="90" ry="40" fill="#fff" opacity=".85"/>' for x, y in ((200, 220), (640, 420)))
    cols = ['#e8a86a', '#8ac0a0', '#f0d080', '#d88a8a', '#a0b8e0']
    x = -40
    while x < 1100:
        w = r.randint(150, 230); h = r.randint(260, 420); c = r.choice(cols)
        o += f'<rect x="{x}" y="{1040-h}" width="{w}" height="{h}" fill="{c}" stroke="#4a3a2a" stroke-width="6"/><path d="M{x-14} {1040-h} L{x+w/2} {1040-h-70} L{x+w+14} {1040-h}Z" fill="#a8402a" stroke="#4a1a0a" stroke-width="6" stroke-linejoin="round"/><rect x="{x+w/2-26}" y="{1040-h+60}" width="52" height="64" fill="#7ac0f0" stroke="#4a3a2a" stroke-width="5"/>'
        x += w + 10
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#8a8a92"/><rect x="-300" y="1034" width="1680" height="26" fill="#c8c8cc" stroke="#4a4a50" stroke-width="5"/>'
    near += '<rect x="-300" y="1380" width="1680" height="520" fill="#4a4a54"/>' + ''.join(f'<rect x="{x}" y="1630" width="120" height="16" rx="6" fill="#f4f0e0"/>' for x in range(-40, 1100, 220))
    near += ''.join(f'<path d="M{k} 1060 v300" stroke="#5a5a62" stroke-width="3" opacity=".5"/>' for k in range(0, 1080, 160))
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,5)}" fill="#fff" opacity=".4"/>' for _ in range(10)) + '</g>'
    for x, y in ((120, 1040), (980, 1040)):
        near += f'<g transform="translate({x},{y})"><path d="M0 0 V-300" stroke="#5a3a1a" stroke-width="22" stroke-linecap="round"/><circle cx="0" cy="-340" r="95" fill="#5ab04a" stroke="#1a5a1a" stroke-width="7"/><circle cx="-70" cy="-290" r="62" fill="#4a9a3a" stroke="#1a5a1a" stroke-width="6"/><circle cx="68" cy="-286" r="62" fill="#6ac05a" stroke="#1a5a1a" stroke-width="6"/></g>'
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_phong21(n):
    r = _rd.Random(n * 17 + 3)
    o = f'<g id="s{n}_far"><defs><linearGradient id="pf{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d4e6c0"/><stop offset="1" stop-color="#a8c690"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="1340" fill="url(#pf{n})"/>'
    o += ''.join(f'<rect x="{x}" y="0" width="60" height="1040" fill="#b8d0a0" opacity=".35"/>' for x in range(-20, 1100, 120))
    # kệ sách
    o += '<rect x="40" y="360" width="400" height="22" fill="#6a4020" stroke="#2a1608" stroke-width="6"/><rect x="40" y="650" width="400" height="22" fill="#6a4020" stroke="#2a1608" stroke-width="6"/>'
    bc = ['#c8402a', '#2a6ac0', '#e8b83a', '#4a9a4a', '#8a4aa8', '#e87a2a']
    for row, y0 in ((0, 360), (1, 650)):
        x = 60
        while x < 410:
            w = r.randint(28, 46); h = r.randint(150, 250); o += f'<rect x="{x}" y="{y0-h}" width="{w}" height="{h}" fill="{r.choice(bc)}" stroke="#2a1608" stroke-width="5"/>'; x += w + 4
    # đồng hồ treo tường
    o += f'<g transform="translate(930,170) scale(.6)"><circle r="130" fill="#fff6e0" stroke="#6a3a10" stroke-width="14"/><circle r="130" fill="url(#gGlow)" opacity=".25"/><path d="M0 0 V-84" stroke="#2a1608" stroke-width="12" stroke-linecap="round"/><path d="M0 0 L58 22" stroke="#2a1608" stroke-width="10" stroke-linecap="round"/><circle r="12" fill="#c8402a"/><g class="s{n}_sw" data-x="930"><path d="M-30 150 v60" stroke="#6a3a10" stroke-width="8"/><circle cx="-30" cy="220" r="26" fill="#d8aa4a" stroke="#6a3a10" stroke-width="6"/></g></g>'
    # cửa sổ có rèm
    o += '<rect x="560" y="520" width="360" height="360" fill="#9ad0f4" stroke="#6a3a10" stroke-width="12"/><path d="M740 520 V880 M560 700 H920" stroke="#6a3a10" stroke-width="9"/><path d="M540 500 q60 160 20 400 H640 q-20 -240 40 -400Z" fill="#e87a6a" stroke="#8a2a1a" stroke-width="6"/><path d="M940 500 q-60 160 -20 400 H840 q20 -240 -40 -400Z" fill="#e87a6a" stroke="#8a2a1a" stroke-width="6"/>'
    o += f'<polygon class="s{n}_ml" points="560,880 920,880 1100,1040 420,1040" fill="#fffbe0" opacity=".16"/>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#b8884a"/><rect x="-300" y="1034" width="1680" height="14" fill="#3a2008"/>'
    near += ''.join(f'<path d="M-300 {1040+k*72} H1380" stroke="#5a3a18" stroke-width="4" opacity=".45"/>' for k in range(16))
    near += '<rect x="170" y="1420" width="740" height="340" rx="30" fill="#2a8a8a" stroke="#0a3a3a" stroke-width="9"/><rect x="230" y="1470" width="620" height="240" rx="18" fill="none" stroke="#f4e8c0" stroke-width="8"/>'
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,6)}" fill="#fff6c0" opacity=".5"/>' for _ in range(12)) + '</g>'
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_san21(n):
    r = _rd.Random(n * 19 + 7)
    o = f'<g id="s{n}_far"><defs><linearGradient id="sn{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8ad0f0"/><stop offset="1" stop-color="#f6f0d0"/></linearGradient></defs><rect x="-300" y="-300" width="1680" height="1340" fill="url(#sn{n})"/><circle cx="170" cy="230" r="80" fill="#fff6a0" stroke="#f0c020" stroke-width="7"/><circle cx="170" cy="230" r="190" fill="url(#gGlow)" opacity=".5"/>'
    o += '<rect x="-300" y="640" width="1680" height="400" fill="#d89a6a" stroke="#5a2a14" stroke-width="7"/>'
    o += ''.join(f'<path d="M-300 {y} H1380" stroke="#7a3a1e" stroke-width="4" opacity=".6"/>' for y in range(690, 1040, 50))
    o += ''.join(f'<path d="M{x} {y} v50" stroke="#7a3a1e" stroke-width="4" opacity=".6"/>' for y in range(640, 1000, 100) for x in range(-100 + (50 if (y // 100) % 2 else 0), 1200, 100))
    o += '<path d="M-300 640 q200 -60 400 0 t400 0 t400 0 t400 0" fill="#e0b080" stroke="#5a2a14" stroke-width="7"/>'
    o += _mai(780, 1020, n, r, 1.25)
    o += f'<g class="s{n}_sw" data-x="200"><path d="M200 0 V140" stroke="#2a1608" stroke-width="6"/><ellipse cx="200" cy="210" rx="56" ry="74" fill="#f03a2a" stroke="#6a0a08" stroke-width="7"/><path d="M174 284 v40 M200 284 v50 M226 284 v40" stroke="#e8b83a" stroke-width="7"/></g>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#c8b890"/><rect x="-300" y="1034" width="1680" height="14" fill="#5a3a18"/>'
    near += ''.join(f'<path d="M-300 {1040+k*90} H1380" stroke="#8a7a50" stroke-width="4" opacity=".6"/>' for k in range(13))
    near += ''.join(f'<path d="M{(x+(60 if k%2 else 0))%1200-60} {1040+k*90} v90" stroke="#8a7a50" stroke-width="4" opacity=".6"/>' for k in range(13) for x in range(0, 1200, 120))
    near += ''.join(f'<circle cx="{r.randint(40,1040)}" cy="{r.randint(1090,1850)}" r="{r.randint(6,12)}" fill="#ffd21e" opacity=".8"/>' for _ in range(10))
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,6)}" fill="#fff" opacity=".5"/>' for _ in range(10)) + '</g>'
    return o + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'tet21': bg_tet21, 'duong21': bg_duong21, 'phong21': bg_phong21, 'san21': bg_san21})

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

# ---------- cảnh tập 21 ----------
def _beat(n, key, a, org, d, lo=.9, hi=1.12, per=.7):
    js(f"tl.fromTo('#s{n}_{key}',{{scale:{lo},transformOrigin:'{org}'}},{{scale:{hi},transformOrigin:'{org}',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.5:.2f});")
def _fin(n, a, d): cam(n, a, d, 'in', '540 800')
@shot(0)
def s_tang_vi(n, a, d):
    c = U('manO', 150, 1040, 1.5) + U('kid', 800, 1040, 1.8) + G(n, 'vi', vi(420, 620, 1.0, 'shut')) + title(n, 'VÍ MỚI ĐẦU NĂM', '#ffd24a', 300, 84)
    js(f"tl.fromTo('#s{n}_vi',{{x:-200,y:40,opacity:0}},{{x:0,y:0,opacity:1,duration:.7,ease:'power2.out'}},{a+.5:.2f});tl.to('#s{n}_vi',{{x:170,y:-30,duration:1.0,ease:'power1.inOut'}},{a+2.0:.2f});"); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tet21'
@shot(1)
def s_vi_trong(n, a, d):
    c = U('kid', 210, 1040, 1.9) + U('manO', 900, 1040, 1.45) + G(n, 'vi', vi(590, 640, 1.15, 'empty')) + G(n, 'q', txt(800, 520, '?', 190, '#ffd24a')) + title(n, 'VÍ TRỐNG KHÔNG', '#ffd24a', 300, 90)
    pop(n, 'vi', a + .4, .5, 40); pop(n, 'q', a + 1.6, .4, 20); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tet21'
@shot(2)
def s_ba_bo(n, a, d):
    c = U('ba', 880, 1040, 1.5) + U('kid', 220, 1040, 1.8) + G(n, 'vi', vi(540, 800, 1.25, 'empty')) + G(n, 'nt', tien(540, 380, 1.0, -8)) + G(n, 'vn', vi(540, 800, 1.25, 'note')) + title(n, 'BÀ BỎ VÀO MỘT TỜ', '#ffd24a', 300, 78)
    js(f"tl.fromTo('#s{n}_nt',{{y:-120,opacity:0}},{{y:0,opacity:1,duration:.5,ease:'power2.out'}},{a+.6:.2f});tl.to('#s{n}_nt',{{y:260,duration:.8,ease:'power2.in'}},{a+1.4:.2f});tl.to('#s{n}_nt',{{opacity:0,duration:.1}},{a+2.2:.2f});tl.fromTo('#s{n}_vn',{{opacity:0}},{{opacity:1,duration:.15}},{a+2.2:.2f});tl.to('#s{n}_vi',{{opacity:0,duration:.1}},{a+2.2:.2f});"); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tet21'
@shot(3)
def s_be_hoi(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 800, 1040, 1.5) + G(n, 'vn', vi(540, 640, 1.0, 'note')) + G(n, 'q', txt(300, 570, '?', 230, '#ffd24a')) + title(n, 'SAO PHẢI BỎ TIỀN?', '#ffd24a', 300, 80)
    pop(n, 'q', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tet21'
@shot(4)
def s_vai_to(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'ts', tien(380, 640, .95, -14) + tien(540, 600, .95, 0) + tien(700, 640, .95, 14)) + title(n, 'VÍ MỚI, ĐỂ SẴN VÀI TỜ', '#ffd24a', 300, 64)
    js(f"tl.from('#s{n}_ts',{{y:-200,opacity:0,duration:.7,ease:'bounce.out'}},{a+.9:.2f});"); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tet21'
@shot(5)
def s_vi_tung(n, a, d):
    c = U('manW', 250, 1040, 1.5) + U('ba', 830, 1040, 1.5) + G(n, 'vi', vi(540, 700, 1.2, 'empty')) + G(n, 'xm', xmark(540, 560, 120)) + title(n, 'VÍ TRỐNG, DỄ TÚNG THIẾU', '#cfe0ff', 300, 62)
    pop(n, 'vi', a + .3, .5, 30); pop(n, 'xm', a + 1.4, .3, 0); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong21'
@shot(6)
def s_tien_goi(n, a, d):
    c = U('ba', 230, 1040, 1.5) + U('kid', 850, 1040, 1.7) + G(n, 'vi', vi(540, 800, 1.3, 'note')) + G(n, 'cn', xu(300, 480, 1.0) + xu(540, 380, 1.0) + xu(780, 480, 1.0) + tien(420, 300, .7, -10) + tien(660, 300, .7, 10)) + title(n, 'TIỀN GỌI TIỀN', '#ffd24a', 300, 92)
    js(f"tl.fromTo('#s{n}_cn',{{y:-260,opacity:0}},{{y:200,opacity:1,duration:1.1,ease:'power1.in'}},{a+.8:.2f});tl.to('#s{n}_cn',{{opacity:0,duration:.2}},{a+1.9:.2f});tl.fromTo('#s{n}_cn',{{y:-260,opacity:0}},{{y:200,opacity:1,duration:1.1,ease:'power1.in'}},{a+2.6:.2f});tl.to('#s{n}_cn',{{opacity:0,duration:.2}},{a+3.7:.2f});"); _beat(n, 'vi', a, '540 800', d, .96, 1.06, .5); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong21'
@shot(7)
def s_von_dau(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'nt', tien(540, 700, 1.7, -4)) + G(n, 'hr', heart(540, 480, .7)) + plaque(n, 540, 920, 'MONG CẢ NĂM ĐỦ ĐẦY', 1.0, 'pl', 900, 120, 52) + title(n, 'GIỮ LÀM VỐN', '#ffd24a', 300, 96)
    pop(n, 'nt', a + .4, .5, 30); pop(n, 'hr', a + 1.4, .4, 30); pop(n, 'pl', a + 2.0, .5, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tet21'
@shot(8)
def s_gat_gu(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 820, 1040, 1.5) + G(n, 'vi', vi(540, 700, 1.0, 'empty')) + G(n, 'q', txt(300, 570, '?', 230, '#ffd24a')) + title(n, 'NẾU CON TIÊU HẾT?', '#ffd24a', 300, 82)
    pop(n, 'vi', a + .5, .4, 30); pop(n, 'q', a + 1.2, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong21'
@shot(9)
def s_chua_lai(n, a, d):
    c = U('manO', 230, 1040, 1.5) + U('kid', 850, 1040, 1.8) + G(n, 'nt', tien(540, 720, 1.6, -3)) + G(n, 'tk', tick(540, 480, .9)) + title(n, 'CHỪA LẠI MỘT TỜ', '#ffd24a', 300, 92)
    pop(n, 'nt', a + .4, .5, 30); pop(n, 'tk', a + 1.6, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'san21'
@shot(10)
def s_vi_rong_duong(n, a, d):
    c = U('manW', 330, 1040, 1.7) + G(n, 'vi', vi(700, 760, 1.2, 'empty')) + G(n, 'q', txt(330, 500, '?', 200, '#ffd24a')) + G(n, 'sw', '<path d="M240 560 q-10 30 0 44 q10 -14 0 -44Z M440 560 q-10 30 0 44 q10 -14 0 -44Z" fill="#7ac0ff" stroke="#1a5a9a" stroke-width="4"/>') + title(n, 'VÍ RỖNG GIỮA ĐƯỜNG', '#a6502a', 300, 74)
    pop(n, 'vi', a + .5, .4, 30); pop(n, 'q', a + 1.0, .4, 30); pop(n, 'sw', a + 1.6, .3, 10); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'duong21'
@shot(11)
def s_long_yen(n, a, d):
    c = U('manO', 200, 1040, 1.45) + U('ba', 880, 1040, 1.5) + G(n, 'vi', vi(540, 760, 1.3, 'note')) + G(n, 'hr', heart(540, 500, .75)) + title(n, 'GIỮ CHO LÒNG YÊN', '#ffd24a', 300, 86)
    _beat(n, 'hr', a, '540 500', d); pop(n, 'vi', a + .4, .5, 30); pop(n, 'hr', a + 1.2, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tet21'
@shot(12)
def s_doi_thuong(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'bl', bulb(540, 620, 1.1)) + title(n, 'CÒN MỘT LẼ ĐỜI THƯỜNG', '#a6502a', 300, 66)
    pop(n, 'bl', a + .9, .5, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong21'
@shot(13)
def s_viec_gap(n, a, d):
    c = U('me', 200, 1040, 1.55) + U('manW', 880, 1040, 1.55) + G(n, 'vi', vi(540, 760, .8, 'note')) + G(n, 'nt', tien(540, 640, .8, -6)) + plaque(n, 540, 470, 'KHÔNG PHẢI CUỐNG CUỒNG ĐI VAY', 1.0, 'pl', 980, 130, 44) + title(n, 'GẶP VIỆC GẤP', '#a6502a', 300, 90)
    js(f"tl.to('#s{n}_nt',{{x:250,y:-30,duration:1.3,ease:'power1.inOut'}},{a+1.2:.2f});"); pop(n, 'vi', a + .4, .4, 30); pop(n, 'pl', a + .9, .5, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'duong21'
@shot(14)
def s_vi_gon(n, a, d):
    c = U('me', 160, 1040, 1.5) + U('kid', 920, 1040, 1.7) + G(n, 'vi', vi(540, 700, 1.3, 'neat')) + G(n, 'tk', tick(540, 480, .8)) + title(n, 'VÍ GỌN, TIỀN NGAY NGẮN', '#4ac05a', 300, 66)
    pop(n, 'vi', a + .4, .5, 30); pop(n, 'tk', a + 1.5, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong21'
@shot(15)
def s_vi_bua(n, a, d):
    c = U('me', 160, 1040, 1.5) + U('kid', 920, 1040, 1.7) + G(n, 'vi', vi(540, 700, 1.3, 'stuffed')) + G(n, 'q', txt(260, 520, '?', 200, '#ffd24a')) + G(n, 'fl', tien(760, 520, .7, 20)) + title(n, 'LỤC MÃI KHÔNG RA', '#a6502a', 300, 86)
    js(f"tl.fromTo('#s{n}_fl',{{x:0,y:0,opacity:1}},{{x:240,y:-300,opacity:0,rotation:40,duration:2.0,ease:'power1.in'}},{a+1.6:.2f});"); pop(n, 'vi', a + .4, .5, 30); pop(n, 'q', a + 1.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong21'
@shot(16)
def s_dan_giu(n, a, d):
    c = U('manO', 230, 1040, 1.5) + U('kid', 850, 1040, 1.8) + G(n, 'cn', xu(440, 780, 1.3) + xu(540, 740, 1.3) + xu(640, 780, 1.3) + xu(540, 690, 1.3)) + G(n, 'hr', heart(540, 470, .6)) + title(n, 'TRÂN TRỌNG ĐỒNG TIỀN', '#ffd24a', 300, 68)
    js(f"tl.from('#s{n}_cn',{{y:-240,opacity:0,duration:.8,stagger:.18,ease:'bounce.out'}},{a+.6:.2f});"); pop(n, 'hr', a + 1.8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'san21'
@shot(17)
def s_ngan_kin(n, a, d):
    c = U('ba', 230, 1040, 1.5) + U('kid', 850, 1040, 1.7) + G(n, 'vi', vi(540, 780, 1.3, 'shut')) + G(n, 'ar', '<path d="M540 520 V620" stroke="#ffd24a" stroke-width="20" stroke-linecap="round"/><path d="M490 580 L540 650 L590 580" stroke="#ffd24a" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/>') + plaque(n, 540, 400, 'CẤT NGĂN KÍN NHẤT', 1.0, 'pl', 860, 120, 54) + title(n, 'ĐỪNG ĐEM TIÊU', '#ff5a4a', 300, 90)
    js(f"tl.fromTo('#s{n}_ar',{{y:-20}},{{y:20,duration:.5,yoyo:true,repeat:{max(1,int(d/.5))},ease:'sine.inOut'}},{a+.8:.2f});"); pop(n, 'vi', a + .4, .5, 30); pop(n, 'ar', a + .9, .3, 10); pop(n, 'pl', a + .6, .5, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong21'
@shot(18)
def s_be_xep(n, a, d):
    c = U('kid', 200, 1040, 1.9) + U('ba', 930, 1040, 1.5) + G(n, 'vi', vi(590, 760, 1.15, 'empty')) + G(n, 'nt', tien(590, 400, 1.0, 0)) + G(n, 'vn', vi(590, 760, 1.15, 'note')) + G(n, 'tk', tick(830, 520, .7)) + title(n, 'XẾP THẬT PHẲNG PHIU', '#4ac05a', 300, 70)
    js(f"tl.fromTo('#s{n}_nt',{{y:-80,opacity:0}},{{y:0,opacity:1,duration:.4,ease:'power2.out'}},{a+.5:.2f});tl.to('#s{n}_nt',{{y:260,duration:.9,ease:'power2.in'}},{a+1.3:.2f});tl.to('#s{n}_nt',{{opacity:0,duration:.1}},{a+2.2:.2f});tl.fromTo('#s{n}_vn',{{opacity:0}},{{opacity:1,duration:.15}},{a+2.2:.2f});tl.to('#s{n}_vi',{{opacity:0,duration:.1}},{a+2.2:.2f});"); pop(n, 'tk', a + 2.6, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong21'
@shot(19)
def s_ong_ngon(n, a, d):
    c = U('manO', 230, 1040, 1.5) + U('kid', 850, 1040, 1.8) + bubble(n, 540, 520, 860, 140, 'Giữ cho kỹ nhé con!', 54, '#6a3a1a', 'bb') + G(n, 'vi', vi(540, 820, 1.0, 'shut')) + title(n, 'VÍ NÀY CỦA CON', '#ffd24a', 300, 88)
    pop(n, 'bb', a + .6, .4, 30); pop(n, 'vi', a + 1.2, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'san21'
@shot(20)
def s_be_om(n, a, d):
    c = U('kid', 250, 1040, 2.0) + U('ba', 940, 1040, 1.4) + G(n, 'vi', vi(640, 760, .85, 'shut')) + G(n, 'hr', heart(640, 560, .6)) + bubble(n, 540, 430, 760, 140, 'Con sẽ giữ ạ!', 56, '#6a3a1a', 'bb', 'l') + title(n, 'CON SẼ GIỮ Ạ', '#ffd24a', 300, 92)
    _beat(n, 'hr', a, '640 560', d); pop(n, 'vi', a + .3, .4, 30); pop(n, 'hr', a + 1.0, .4, 30); pop(n, 'bb', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'san21'
@shot(21)
def s_loc_dau_nam(n, a, d):
    c = U('manO', 150, 1040, 1.35) + U('ba', 390, 1040, 1.35) + U('me', 690, 1040, 1.35) + U('kid', 930, 1040, 1.55) + G(n, 'hr', heart(540, 600, 1.0)) + G(n, 'cn', ''.join(xu(120 + k * 200, 380 + (k % 2) * 60, .8) for k in range(5))) + title(n, 'LỘC ĐẦU NĂM, NẾP DÀNH DỤM', '#ffd24a', 300, 52)
    js(f"tl.fromTo('#s{n}_cn',{{y:-300,opacity:0}},{{y:240,opacity:1,duration:1.6,stagger:.2,ease:'power1.in'}},{a+.8:.2f});"); _beat(n, 'hr', a, '540 600', d, .9, 1.12, .6); pop(n, 'hr', a + .4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tet21'
@shot(22)
def s_que_ban(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + plaque(n, 540, 470, 'NHÀ BẠN DẶN GÌ VỀ TIỀN BẠC?', 1.0, 'pq', 980, 140, 42) + G(n, 'q', txt(540, 720, '?', 170, '#ffd24a'))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'q', a + d * .5, .4, 30); _fin(n, a, d); return c, 'tet21'
@shot(23)
def s_binh_luan(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 800, 1040, 1.5) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 530, 'BÌNH LUẬN', 120, '#c0301a'))
    pop(n, 'cm', a + .2, .4, 30); _fin(n, a, d); return c, 'san21'

_names = ['s_tang_vi','s_vi_trong','s_ba_bo','s_be_hoi','s_vai_to','s_vi_tung','s_tien_goi','s_von_dau','s_gat_gu','s_chua_lai','s_vi_rong_duong','s_long_yen','s_doi_thuong','s_viec_gap','s_vi_gon','s_vi_bua','s_dan_giu','s_ngan_kin','s_be_xep','s_ong_ngon','s_be_om','s_loc_dau_nam','s_que_ban','s_binh_luan']
PLAN = [(i, 1.0, f, 0) for i, f in enumerate(_names)]
