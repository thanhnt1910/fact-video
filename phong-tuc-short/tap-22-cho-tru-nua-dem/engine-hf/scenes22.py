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



# ===== tập 22: chó tru nửa đêm =====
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


# ---------- nền đêm tập 22 ----------
def _grad(n, k, c1, c2):
    return f'<defs><linearGradient id="{k}{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
def bg_ngu22(n):
    r = _rd.Random(n * 7 + 1)
    o = f'<g id="s{n}_far">' + _grad(n, 'pn', '#262650', '#403a74') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#pn{n})"/>'
    o += ''.join(f'<rect x="{x}" y="0" width="40" height="1040" fill="#34346a" opacity=".5"/>' for x in range(-10, 1100, 90))
    o += '<rect x="580" y="220" width="400" height="460" fill="#16204a" stroke="#6a4a2a" stroke-width="14"/><path d="M780 220 V680 M580 450 H980" stroke="#6a4a2a" stroke-width="10"/>' + _moon(840, 330, 70) + _stars(n, 8, 420)
    o += '<path d="M550 190 q70 200 20 520 H660 q-30 -300 40 -520Z" fill="#7a3a5a" stroke="#2a1030" stroke-width="6"/><path d="M1010 190 q-70 200 -20 520 H900 q30 -300 -40 -520Z" fill="#7a3a5a" stroke="#2a1030" stroke-width="6"/>'
    o += '<rect x="60" y="420" width="300" height="400" fill="#4a3a2a" stroke="#1a1008" stroke-width="8"/><rect x="80" y="440" width="260" height="170" fill="#e8d8b0"/><path d="M110 490 h200 M110 540 h200" stroke="#9a8a6a" stroke-width="10"/>'
    o += f'<circle cx="140" cy="720" r="200" fill="url(#gGlow)" class="s{n}_fl" opacity=".35"/><rect x="110" y="690" width="60" height="110" rx="12" fill="#c8a04a" stroke="#4a2a10" stroke-width="6"/><circle cx="140" cy="690" r="32" fill="#ffe27a" class="s{n}_fl"/>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#3a2a22"/><rect x="-300" y="1034" width="1680" height="14" fill="#140a06"/>' + ''.join(f'<path d="M-300 {1040+k*74} H1380" stroke="#1a0e0a" stroke-width="4" opacity=".6"/>' for k in range(15))
    near += '<ellipse cx="540" cy="1560" rx="440" ry="180" fill="#5a3a7a" stroke="#1a0a2a" stroke-width="9"/><ellipse cx="540" cy="1560" rx="350" ry="130" fill="none" stroke="#c8a0e0" stroke-width="6" opacity=".6"/>'
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,5)}" fill="#cfe0ff" opacity=".4"/>' for _ in range(12)) + '</g>' + _fireflies(n, r, 1060, 1700, 6)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_sandem22(n):
    r = _rd.Random(n * 11 + 4)
    o = f'<g id="s{n}_far">' + _grad(n, 'sd', '#08102a', '#2c3a70') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#sd{n})"/>' + _stars(n, 30, 520) + _moon(820, 230, 84)
    o += '<path d="M-300 760 q300 -60 600 0 t600 0 t600 0 V1040 H-300Z" fill="#101c34"/>'
    # nhà
    o += '<rect x="-30" y="560" width="440" height="480" fill="#3a2e44" stroke="#120a1a" stroke-width="8"/><path d="M-60 560 L190 400 L440 560Z" fill="#2a1e34" stroke="#120a1a" stroke-width="8" stroke-linejoin="round"/>'
    o += f'<rect x="110" y="660" width="130" height="130" fill="#ffd27a" stroke="#120a1a" stroke-width="8" class="s{n}_fl"/><path d="M175 660 V790 M110 725 H240" stroke="#120a1a" stroke-width="6"/><circle cx="175" cy="730" r="240" fill="url(#gGlow)" opacity=".4" class="s{n}_fl"/>'
    # chuối
    o += '<g transform="translate(940,1040)"><path d="M0 0 V-330" stroke="#1a3a2a" stroke-width="24"/><path d="M0 -330 q-130 -20 -190 60 M0 -330 q130 -20 190 60 M0 -330 q-90 -90 -170 -90 M0 -330 q90 -90 170 -90" stroke="#2a6a42" stroke-width="30" fill="none" stroke-linecap="round"/></g>'
    # hàng rào
    o += '<rect x="-300" y="900" width="1680" height="14" fill="#4a3022"/>' + ''.join(f'<rect x="{x}" y="800" width="30" height="240" rx="8" fill="#5a3a28" stroke="#1a0e08" stroke-width="5"/>' for x in range(-20, 1100, 64))
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#16281e"/><rect x="-300" y="1034" width="1680" height="12" fill="#06100a"/>'
    near += ''.join(f'<path d="M{r.randint(-20,1100)} {r.randint(1100,1900)} l-8 -40 M{r.randint(-20,1100)} {r.randint(1100,1900)} l8 -44" stroke="#2a4a34" stroke-width="5"/>' for _ in range(30))
    near += _fireflies(n, r)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_hien22(n):
    r = _rd.Random(n * 5 + 9)
    o = f'<g id="s{n}_far">' + _grad(n, 'hn', '#2a2030', '#4a3040') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#hn{n})"/>'
    o += ''.join(f'<path d="M-300 {y} H1380" stroke="#1a1018" stroke-width="4" opacity=".5"/>' for y in range(60, 1040, 60))
    o += '<rect x="250" y="120" width="580" height="920" rx="10" fill="#5a3418" stroke="#1a0c04" stroke-width="12"/><path d="M540 120 V1040" stroke="#1a0c04" stroke-width="10"/><rect x="290" y="170" width="220" height="360" rx="8" fill="none" stroke="#3a2008" stroke-width="8"/><rect x="570" y="170" width="220" height="360" rx="8" fill="none" stroke="#3a2008" stroke-width="8"/>'
    o += '<rect x="480" y="610" width="40" height="100" rx="8" fill="#c8a04a" stroke="#3a2008" stroke-width="5"/>'
    o += f'<g class="s{n}_sw" data-x="140"><path d="M140 0 V120" stroke="#1a0c04" stroke-width="6"/><ellipse cx="140" cy="210" rx="56" ry="76" fill="#f0902a" stroke="#4a1a08" stroke-width="7"/><circle cx="140" cy="210" r="210" fill="url(#gGlow)" class="s{n}_fl" opacity=".5"/></g>'
    o += f'<g class="s{n}_sw" data-x="940"><path d="M940 0 V120" stroke="#1a0c04" stroke-width="6"/><ellipse cx="940" cy="210" rx="56" ry="76" fill="#f0902a" stroke="#4a1a08" stroke-width="7"/><circle cx="940" cy="210" r="210" fill="url(#gGlow)" class="s{n}_fl" opacity=".5"/></g>'
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#6a5a52"/><rect x="-300" y="1034" width="1680" height="30" fill="#8a7a72" stroke="#2a1e1a" stroke-width="5"/>'
    near += ''.join(f'<path d="M-300 {1090+k*100} H1380" stroke="#3a2e2a" stroke-width="4" opacity=".6"/>' for k in range(10)) + ''.join(f'<path d="M{x} {1090+k*100} v100" stroke="#3a2e2a" stroke-width="4" opacity=".6"/>' for k in range(10) for x in range(40 + (60 if k % 2 else 0), 1100, 120))
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,5)}" fill="#ffd27a" opacity=".4"/>' for _ in range(10)) + '</g>' + _fireflies(n, r, 1060, 1700, 6)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_rao22(n):
    r = _rd.Random(n * 3 + 8)
    o = f'<g id="s{n}_far">' + _grad(n, 'rn', '#0a0e26', '#30406e') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#rn{n})"/>' + _stars(n, 24, 440) + _moon(260, 220, 74)
    o += '<path d="M-300 700 q300 -80 600 0 t600 0 t600 0 V1040 H-300Z" fill="#0c1a30"/>'
    o += '<g transform="translate(900,1040)"><path d="M0 0 V-560" stroke="#2a2a34" stroke-width="18"/><path d="M0 -560 q-60 0 -80 30" stroke="#2a2a34" stroke-width="14" fill="none"/><circle cx="-84" cy="-520" r="30" fill="#ffd27a"/><circle cx="-84" cy="-520" r="230" fill="url(#gGlow)" class="' + f's{n}_fl' + '" opacity=".5"/></g>'
    o += '<rect x="-300" y="860" width="1680" height="12" fill="#3a2a20"/><rect x="-300" y="940" width="1680" height="12" fill="#3a2a20"/>' + ''.join(f'<path d="M{x} 780 V1040" stroke="#5a4028" stroke-width="22" stroke-linecap="round"/>' for x in range(-20, 1100, 56)) + ''.join(f'<path d="M{x} 780 l8 -14" stroke="#7a5a38" stroke-width="10" stroke-linecap="round"/>' for x in range(-20, 1100, 56))
    o += '</g>'
    near = '<rect x="-300" y="1040" width="1680" height="1100" fill="#2a2420"/><rect x="-300" y="1034" width="1680" height="12" fill="#0a0806"/>' + '<ellipse cx="300" cy="1540" rx="240" ry="50" fill="#2a3a5a" opacity=".7"/><ellipse cx="780" cy="1720" rx="200" ry="40" fill="#2a3a5a" opacity=".6"/>'
    near += ''.join(f'<circle cx="{r.randint(20,1060)}" cy="{r.randint(1090,1880)}" r="{r.randint(4,12)}" fill="#4a3e34"/>' for _ in range(22))
    near += _fireflies(n, r)
    return o + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'ngu22': bg_ngu22, 'sandem22': bg_sandem22, 'hien22': bg_hien22, 'rao22': bg_rao22})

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


def soundlines(x, y, s=1.0, col='#ffd24a'):
    return f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{col}" stroke-width="10" stroke-linecap="round"><path d="M-60 -40 q-26 40 0 80"/><path d="M-110 -70 q-44 70 0 140"/><path d="M60 -40 q26 40 0 80"/><path d="M110 -70 q44 70 0 140"/></g>'
def warn(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -130 L120 70 L-120 70Z" fill="#ffd24a" stroke="#3a1a0c" stroke-width="10" stroke-linejoin="round"/><path d="M0 -60 v70" stroke="#3a1a0c" stroke-width="18" stroke-linecap="round"/><circle cx="0" cy="40" r="11" fill="#3a1a0c"/></g>'
# ---------- đồ vật tập 22 ----------
import re as _re
def dogx(x, y, s=1.0, flip=False, black=False, rot=0, cls=''):
    d = dog(0, 0, 1.0)
    if black:
        for a, b in (('#c8964a', '#2a2a32'), ('#d6a45a', '#3a3a46'), ('#b8863a', '#1e1e24'), ('#8a5a2a', '#16161c')): d = d.replace(a, b)
    i1 = d.index('<path d="M70 -70'); i2 = d.index('<circle cx="-84"'); i3 = d.index('<rect x="-52"'); i4 = d.index('<rect x="34"')
    d = d[:i1] + f'<g class="{cls}_t">' + d[i1:i2] + '</g>' + f'<g class="{cls}_h">' + d[i2:i3] + '</g>' + f'<g class="{cls}_l1">' + d[i3:i4] + '</g>' + f'<g class="{cls}_l2">' + d[i4:d.rindex('</g>')] + '</g></g>'
    sx = -s if flip else s
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({sx},{s})">{d}</g>'
def dgG(n, key, *args):
    return G(n, key, dogx(*args, cls=f's{n}_{key}'))
def dog_anim(n, key, a, d, mode='wag'):
    c = f's{n}_{key}'; i = f'#s{n}_{key}'; R = lambda per: max(1, int(d / per))
    js(f"tl.fromTo('.{c}_t',{{rotation:-12,transformOrigin:'0% 100%'}},{{rotation:20,transformOrigin:'0% 100%',duration:{.22 if mode in ('bark','wag','walk') else .5},yoyo:true,repeat:{R(.22)},ease:'sine.inOut'}},{a+.3:.2f});")
    if mode == 'howl':
        for k in range(R(2.2)):
            t = a + .5 + k * 2.2
            js(f"tl.fromTo('.{c}_h',{{rotation:0,transformOrigin:'100% 100%'}},{{rotation:24,transformOrigin:'100% 100%',duration:.7,ease:'power2.out'}},{t:.2f});tl.to('.{c}_h',{{rotation:20,transformOrigin:'100% 100%',duration:.5,yoyo:true,repeat:3,ease:'sine.inOut'}},{t+.7:.2f});tl.to('.{c}_h',{{rotation:0,transformOrigin:'100% 100%',duration:.5,ease:'power2.in'}},{t+1.9:.2f});")
        js(f"tl.fromTo('{i}',{{scaleY:1,transformOrigin:'50% 100%'}},{{scaleY:1.03,transformOrigin:'50% 100%',duration:.6,yoyo:true,repeat:{R(.6)},ease:'sine.inOut'}},{a+.9:.2f});")
    elif mode == 'bark':
        js(f"tl.fromTo('.{c}_h',{{rotation:0,transformOrigin:'100% 100%'}},{{rotation:14,transformOrigin:'100% 100%',duration:.16,yoyo:true,repeat:{R(.32)},ease:'power1.out'}},{a+.4:.2f});")
        js(f"tl.fromTo('{i}',{{y:0}},{{y:-22,duration:.16,yoyo:true,repeat:{R(.32)},ease:'power1.out'}},{a+.9:.2f});")
    elif mode == 'sleep':
        js(f"tl.fromTo('{i}',{{scaleY:.99,transformOrigin:'50% 100%'}},{{scaleY:1.035,transformOrigin:'50% 100%',duration:1.4,yoyo:true,repeat:{R(1.4)},ease:'sine.inOut'}},{a+.6:.2f});tl.fromTo('.{c}_h',{{rotation:0,transformOrigin:'100% 100%'}},{{rotation:-6,transformOrigin:'100% 100%',duration:1.6,yoyo:true,repeat:{R(1.6)},ease:'sine.inOut'}},{a+.6:.2f});")
    elif mode == 'walk':
        js(f"tl.fromTo('.{c}_l1',{{rotation:-20,transformOrigin:'50% 0%'}},{{rotation:20,transformOrigin:'50% 0%',duration:.2,yoyo:true,repeat:{R(.2)},ease:'none'}},{a+.3:.2f});tl.fromTo('.{c}_l2',{{rotation:20,transformOrigin:'50% 0%'}},{{rotation:-20,transformOrigin:'50% 0%',duration:.2,yoyo:true,repeat:{R(.2)},ease:'none'}},{a+.3:.2f});tl.fromTo('{i}',{{y:0}},{{y:-8,duration:.2,yoyo:true,repeat:{R(.2)},ease:'sine.inOut'}},{a+.3:.2f});")
    elif mode == 'listen':
        for k in range(R(1.8)):
            t = a + .6 + k * 1.8
            js(f"tl.to('.{c}_h',{{rotation:-12,transformOrigin:'100% 100%',duration:.25,ease:'power2.out'}},{t:.2f});tl.to('.{c}_h',{{rotation:8,transformOrigin:'100% 100%',duration:.35,ease:'power2.inOut'}},{t+.5:.2f});tl.to('.{c}_h',{{rotation:0,transformOrigin:'100% 100%',duration:.3}},{t+1.1:.2f});")
def bob(n, key, a, d, amp=14, per=1.4):
    js(f"tl.fromTo('#s{n}_{key}',{{y:0}},{{y:{-amp},duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.6:.2f});")
def sway(n, key, a, d, ang=4, per=1.2, org='50% 100%'):
    js(f"tl.fromTo('#s{n}_{key}',{{rotation:{-ang},transformOrigin:'{org}'}},{{rotation:{ang},transformOrigin:'{org}',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.4:.2f});")
def den_pin(x, y, rot=0, cone=True):
    o = f'<g transform="translate({x},{y}) rotate({rot})"><rect x="-14" y="-20" width="110" height="40" rx="10" fill="#4a4a54" stroke="#16161c" stroke-width="6"/><rect x="96" y="-30" width="30" height="60" rx="8" fill="#c8c8d0" stroke="#16161c" stroke-width="6"/>'
    if cone: o += '<polygon points="126,-26 520,-170 520,170 126,26" fill="#fff6b0" opacity=".35"/>'
    return o + '</g>'
def zzz(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})" font-weight="900" fill="#cfe0ff" stroke="#16204a" stroke-width="5" paint-order="stroke"><text x="0" y="0" font-size="90">Z</text><text x="70" y="-70" font-size="70">z</text><text x="120" y="-130" font-size="52">z</text></g>'
def notes(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})" fill="#ffd24a" stroke="#4a2a08" stroke-width="5"><ellipse cx="0" cy="0" rx="24" ry="18"/><path d="M22 0 V-90 q30 10 40 40" fill="none"/><ellipse cx="110" cy="-50" rx="24" ry="18"/><path d="M132 -50 V-140 q30 10 40 40" fill="none"/></g>'
def tai(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-30 80 Q-90 20 -70 -60 Q-40 -130 30 -110 Q100 -90 90 -20 Q84 30 40 40 Q10 50 20 90 Q10 130 -30 80Z" fill="#f6c8a0" stroke="#4a2a14" stroke-width="8" stroke-linejoin="round"/><path d="M-10 -40 Q10 -70 40 -50 Q50 -20 20 0" fill="none" stroke="#c8906a" stroke-width="7" stroke-linecap="round"/></g>'
def nguoila(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-70 0 Q-80 -150 -30 -190 L30 -190 Q80 -150 70 0Z" fill="#0c0c14" stroke="#000" stroke-width="5"/><circle cx="0" cy="-240" r="50" fill="#0c0c14"/><path d="M-80 -260 H80 L60 -300 H-60Z" fill="#0c0c14"/><ellipse cx="-18" cy="-236" rx="7" ry="9" fill="#ffd24a"/><ellipse cx="18" cy="-236" rx="7" ry="9" fill="#ffd24a"/></g>'
def meo_den(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="-40" rx="70" ry="40" fill="#0c0c14"/><circle cx="-60" cy="-70" r="32" fill="#0c0c14"/><path d="M-84 -94 l6 -30 l22 22Z M-48 -98 l12 -26 l12 30Z" fill="#0c0c14"/><circle cx="-70" cy="-72" r="6" fill="#ffd24a"/><circle cx="-50" cy="-72" r="6" fill="#ffd24a"/><path d="M60 -50 q50 -20 40 -80" stroke="#0c0c14" stroke-width="14" fill="none" stroke-linecap="round"/></g>'
def then_cai(x, y, mode='shut'):
    dx = 0 if mode == 'shut' else -130
    return f'<g transform="translate({x},{y})"><rect x="{-170+dx}" y="-18" width="210" height="36" rx="12" fill="#6a6a74" stroke="#0a0a0e" stroke-width="6"/><rect x="-190" y="-34" width="40" height="68" rx="8" fill="#3a3a44" stroke="#0a0a0e" stroke-width="6"/><rect x="50" y="-34" width="40" height="68" rx="8" fill="#3a3a44" stroke="#0a0a0e" stroke-width="6"/></g>'

# ---------- cảnh tập 22 ----------
def _beat(n, key, a, org, d, lo=.9, hi=1.12, per=.7):
    js(f"tl.fromTo('#s{n}_{key}',{{scale:{lo},transformOrigin:'{org}'}},{{scale:{hi},transformOrigin:'{org}',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.5:.2f});")
def _fin(n, a, d): cam(n, a, d, ['in', 'panR', 'out', 'panL', 'rise'][n % 5], '540 800')
def _sl(n, a, d, key='sl'):
    js(f"tl.fromTo('#s{n}_{key}',{{opacity:.2,scale:.9,transformOrigin:'50% 50%'}},{{opacity:1,scale:1.1,transformOrigin:'50% 50%',duration:.45,yoyo:true,repeat:{max(1,int(d/.45))},ease:'sine.inOut'}},{a+.4:.2f});")
@shot(0)
def s_tru(n, a, d):
    c = dgG(n, 'dg', 600, 1040, 2.6, False, False, 14) + G(n, 'sl', soundlines(300, 640, 1.5)) + title(n, 'NỬA ĐÊM CHÓ TRU', '#cfe0ff', 300, 92)
    pop(n, 'dg', a + .3, .5, 30); pop(n, 'pq', a + .3, .4, 30); _sl(n, a, d); dog_anim(n, 'dg', a, d, 'howl'); _fin(n, a, d); return c, 'sandem22'
@shot(1)
def s_be_tinh(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 820, 1040, 1.5) + G(n, 'sl', soundlines(780, 420, .8)) + G(n, 'q', txt(300, 560, '!', 220, '#ff5a4a')) + title(n, 'BÉ GIẬT MÌNH TỈNH', '#cfe0ff', 300, 84)
    pop(n, 'q', a + .8, .35, 20); pop(n, 'pq', a + .3, .4, 30); _sl(n, a, d); _fin(n, a, d); return c, 'ngu22'
@shot(2)
def s_ba_vo(n, a, d):
    c = U('ba', 760, 1040, 1.5) + U('kid', 360, 1040, 1.9) + G(n, 'hr', heart(560, 640, .9)) + title(n, 'ĐỪNG SỢ, NẰM YÊN', '#ffd24a', 300, 88)
    _beat(n, 'hr', a, '560 640', d); pop(n, 'hr', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'ngu22'
@shot(3)
def s_be_hoi(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 820, 1040, 1.5) + G(n, 'q', txt(300, 560, '?', 230, '#ffd24a')) + title(n, 'SAO CHÓ TRU GIỮA ĐÊM?', '#ffd24a', 300, 72)
    pop(n, 'q', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'ngu22'
@shot(4)
def s_nhin_thay(n, a, d):
    c = dgG(n, 'dg', 300, 1040, 2.1, True) + G(n, 'g1', ghost(740, 880, 1.4)) + G(n, 'g2', ghost(940, 780, 1.0)) + title(n, 'CHÓ THẤY THỨ NGƯỜI KHÔNG THẤY', '#cfe0ff', 300, 50)
    js(f"tl.fromTo('#s{n}_g1,#s{n}_g2',{{opacity:0}},{{opacity:.85,duration:.8,stagger:.3}},{a+1.0:.2f});"); pop(n, 'dg', a + .3, .5, 30); pop(n, 'pq', a + .3, .4, 30); dog_anim(n, 'dg', a, d, 'listen'); sway(n, 'g1', a, d, 5, 1.1, '50% 100%'); sway(n, 'g2', a, d, 6, 1.4, '50% 100%'); bob(n, 'g1', a, d, 26, 1.3); bob(n, 'g2', a, d, 20, 1.7); _fin(n, a, d); return c, 'sandem22'
@shot(5)
def s_sua_duoi(n, a, d):
    c = dgG(n, 'dg', 330, 1040, 2.2, True) + G(n, 'sl', soundlines(640, 700, 1.3)) + G(n, 'g1', ghost(800, 880, 1.4)) + title(n, 'SỦA LIÊN HỒI ĐỂ ĐUỔI', '#cfe0ff', 300, 78)
    js(f"tl.fromTo('#s{n}_g1',{{x:0,opacity:.9}},{{x:420,opacity:0,duration:2.0,ease:'power1.in'}},{a+1.8:.2f});"); pop(n, 'dg', a + .3, .5, 30); pop(n, 'pq', a + .3, .4, 30); _sl(n, a, d); dog_anim(n, 'dg', a, d, 'bark'); bob(n, 'g1', a, 1.8, 18, .6); _fin(n, a, d); return c, 'sandem22'
@shot(6)
def s_cho_muc(n, a, d):
    c = dgG(n, 'dg', 560, 1040, 2.4, False, True) + G(n, 'sh', shield(560, 690, .8)) + plaque(n, 540, 430, 'CHÓ MỰC, TRÁNH BỊ VONG THEO', 1.0, 'pl', 1000, 120, 44) + title(n, 'CHÓ MỰC GIỮ NHÀ', '#ffd24a', 300, 88)
    pop(n, 'dg', a + .3, .5, 30); pop(n, 'sh', a + 1.4, .4, 30); pop(n, 'pl', a + 1.0, .5, 30); pop(n, 'pq', a + .3, .4, 30); dog_anim(n, 'dg', a, d, 'wag'); _beat(n, 'sh', a, '560 690', d, .94, 1.08, .6); _fin(n, a, d); return c, 'hien22'
@shot(7)
def s_be_hoi2(n, a, d):
    c = U('kid', 330, 1040, 1.9) + U('ba', 850, 1040, 1.5) + G(n, 'q', txt(540, 640, '?', 230, '#ffd24a')) + title(n, 'MÌNH CÓ NÊN RA XEM?', '#ffd24a', 300, 80)
    pop(n, 'q', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'ngu22'
@shot(8)
def s_lac_dau(n, a, d):
    c = U('ba', 800, 1040, 1.5) + U('kid', 300, 1040, 1.8) + G(n, 'xm', xmark(540, 720, 120)) + plaque(n, 540, 470, 'ĐỪNG CHẠY RA SÂN, ĐỪNG QUÁT THÁO', 1.0, 'pl', 1020, 120, 40) + title(n, 'NGƯỜI XƯA DẶN', '#ff5a4a', 300, 92)
    pop(n, 'pl', a + .8, .5, 30); pop(n, 'xm', a + 1.6, .3, 0); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'ngu22'
@shot(9)
def s_o_yen(n, a, d):
    c = U('manO', 150, 1040, 1.4) + U('ba', 450, 1040, 1.45) + U('kid', 800, 1040, 1.7) + G(n, 'hr', heart(540, 620, .8)) + title(n, 'GIỮ BÌNH TĨNH, CHỜ CHÓ NGUÔI', '#ffd24a', 300, 54)
    _beat(n, 'hr', a, '540 620', d); pop(n, 'hr', a + .9, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'ngu22'
@shot(10)
def s_doi_thuong(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'bl', bulb(540, 620, 1.1)) + title(n, 'CÒN MỘT LẼ ĐỜI THƯỜNG', '#ffd24a', 300, 66)
    pop(n, 'bl', a + .9, .5, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'ngu22'
@shot(11)
def s_tai_tinh(n, a, d):
    c = dgG(n, 'dg', 360, 1040, 2.2, True) + G(n, 'ta', tai(600, 700, 1.3)) + G(n, 'sl', soundlines(900, 760, 1.0)) + title(n, 'TAI CHÓ RẤT THÍNH', '#cfe0ff', 300, 90)
    pop(n, 'dg', a + .3, .5, 30); pop(n, 'ta', a + 1.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); _sl(n, a, d); dog_anim(n, 'dg', a, d, 'listen'); sway(n, 'ta', a, d, 8, .5, '50% 100%'); _fin(n, a, d); return c, 'rao22'
@shot(12)
def s_nguoi_la(n, a, d):
    c = dgG(n, 'dg', 260, 1040, 1.6, True) + G(n, 'ng', nguoila(700, 1040, 1.5)) + G(n, 'mo', meo_den(920, 1040, 1.0)) + title(n, 'NGƯỜI LẠ, CON VẬT LẠ', '#cfe0ff', 300, 78)
    js(f"tl.fromTo('#s{n}_ng',{{x:120,opacity:0}},{{x:0,opacity:1,duration:.8,ease:'power2.out'}},{a+.8:.2f});"); pop(n, 'dg', a + .3, .5, 30); pop(n, 'mo', a + 1.6, .4, 30); pop(n, 'pq', a + .3, .4, 30); dog_anim(n, 'dg', a, d, 'bark'); sway(n, 'ng', a + 1.5, d, 3, 1.5, '50% 100%'); _fin(n, a, d); return c, 'rao22'
@shot(13)
def s_bao_dong(n, a, d):
    c = U('manO', 220, 1040, 1.45) + U('ba', 860, 1040, 1.5) + G(n, 'wn', warn(540, 640, 1.2)) + G(n, 'sl', soundlines(540, 640, 1.9)) + title(n, 'TIẾNG BÁO ĐỘNG CHO CẢ NHÀ', '#ffd24a', 300, 56)
    pop(n, 'wn', a + .5, .4, 30); pop(n, 'pq', a + .3, .4, 30); _sl(n, a, d); sway(n, 'wn', a, d, 7, .22, '50% 100%'); _fin(n, a, d); return c, 'ngu22'
@shot(14)
def s_kiem_then(n, a, d):
    c = U('manO', 140, 1040, 1.5) + U('kid', 940, 1040, 1.7) + G(n, 'bt', then_cai(540, 700, 'open')) + title(n, 'KIỂM TRA THEN CỬA', '#ffd24a', 300, 84)
    js(f"tl.to('#s{n}_bt',{{x:0,duration:.1}},{a:.2f});"); pop(n, 'bt', a + .4, .4, 20); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'hien22'
@shot(15)
def s_khoa_ky(n, a, d):
    c = U('manO', 140, 1040, 1.5) + U('kid', 940, 1040, 1.7) + G(n, 'bt', then_cai(540, 700, 'shut')) + G(n, 'tk', tick(540, 480, 1.0)) + title(n, 'KHÓA KỸ RỒI NGỦ LẠI', '#4ac05a', 300, 82)
    pop(n, 'bt', a + .3, .4, 20); pop(n, 'tk', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'hien22'
@shot(16)
def s_giu_nha(n, a, d):
    c = U('ba', 780, 1040, 1.5) + U('kid', 340, 1040, 1.8) + G(n, 'hr', heart(560, 620, .9)) + title(n, 'BIẾT CẨN THẬN, BIẾT GIỮ NHÀ', '#ffd24a', 300, 54)
    _beat(n, 'hr', a, '560 620', d); pop(n, 'hr', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'ngu22'
@shot(17)
def s_be_di(n, a, d):
    c = U('manO', 130, 1040, 1.5) + U('kid', 400, 1040, 1.8) + G(n, 'dp', den_pin(520, 860, -14)) + title(n, 'THEO ÔNG KIỂM CỬA', '#ffd24a', 300, 86)
    js(f"tl.to('#s{n}_dp',{{x:110,duration:1.2,ease:'none'}},{a+.6:.2f});"); pop(n, 'dp', a + .5, .4, 20); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'hien22'
@shot(18)
def s_keo_then(n, a, d):
    c = U('manO', 140, 1040, 1.5) + U('kid', 940, 1040, 1.7) + G(n, 'bt', then_cai(540, 700, 'open')) + bubble(n, 540, 470, 900, 140, 'Xong rồi, về ngủ thôi!', 54, '#6a3a1a', 'bb') + G(n, 'tk', tick(540, 860, .6)) + title(n, 'KÉO THEN CÀI CHẮC', '#ffd24a', 300, 84)
    js(f"tl.to('#s{n}_bt',{{x:130,duration:.7,ease:'power2.inOut'}},{a+.8:.2f});"); pop(n, 'bb', a + 1.6, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'hien22'
@shot(19)
def s_cho_nam(n, a, d):
    c = dgG(n, 'dg', 540, 1040, 2.3) + G(n, 'hr', heart(540, 560, .8)) + G(n, 'zz', zzz(700, 640, 1.0)) + title(n, 'CHÓ NGUÔI, ĐÊM YÊN', '#cfe0ff', 300, 88)
    _beat(n, 'hr', a, '540 560', d); pop(n, 'dg', a + .3, .5, 30); pop(n, 'hr', a + 1.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); dog_anim(n, 'dg', a, d, 'sleep'); bob(n, 'zz', a, d, 18, 1.3); _fin(n, a, d); return c, 'sandem22'
@shot(20)
def s_be_ngu(n, a, d):
    c = U('kid', 330, 1040, 1.9) + U('ba', 800, 1040, 1.5) + G(n, 'zz', zzz(240, 620, 1.0)) + G(n, 'nt', notes(760, 700, 1.0)) + title(n, 'BÀ HÁT RU, BÉ NGỦ', '#ffd24a', 300, 84)
    js(f"tl.fromTo('#s{n}_nt',{{y:40,opacity:0}},{{y:-60,opacity:1,duration:1.4,repeat:{max(1,int(d/1.4))},ease:'sine.inOut'}},{a+.6:.2f});"); pop(n, 'zz', a + 1.0, .4, 20); pop(n, 'pq', a + .3, .4, 30); bob(n, 'zz', a, d, 16, 1.2); _fin(n, a, d); return c, 'ngu22'
@shot(21)
def s_niem_tin(n, a, d):
    c = U('manO', 130, 1040, 1.4) + U('ba', 380, 1040, 1.4) + U('kid', 640, 1040, 1.6) + dgG(n, 'dg', 850, 1040, 1.1, True) + G(n, 'hr', heart(540, 640, 1.0)) + title(n, 'NIỀM TIN VÀ SỰ CẨN THẬN', '#ffd24a', 300, 58)
    _beat(n, 'hr', a, '540 640', d, .9, 1.12, .6); pop(n, 'hr', a + .5, .4, 30); pop(n, 'pq', a + .3, .4, 30); dog_anim(n, 'dg', a, d, 'wag'); _fin(n, a, d); return c, 'sandem22'
@shot(22)
def s_que_ban(n, a, d):
    c = dgG(n, 'dg', 300, 1040, 1.8, False, False, 10) + G(n, 'sl', soundlines(150, 760, 1.0)) + plaque(n, 540, 470, 'NGHE CHÓ TRU ĐÊM, ÔNG BÀ DẶN GÌ?', 1.0, 'pq', 920, 140, 38) + G(n, 'q', txt(700, 800, '?', 190, '#ffd24a'))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'q', a + d * .5, .4, 30); _sl(n, a, d); dog_anim(n, 'dg', a, d, 'howl'); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'sandem22'
@shot(23)
def s_binh_luan(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 800, 1040, 1.5) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 530, 'BÌNH LUẬN', 120, '#c0301a'))
    pop(n, 'cm', a + .2, .4, 30); _fin(n, a, d); return c, 'ngu22'

_names = ['s_tru','s_be_tinh','s_ba_vo','s_be_hoi','s_nhin_thay','s_sua_duoi','s_cho_muc','s_be_hoi2','s_lac_dau','s_o_yen','s_doi_thuong','s_tai_tinh','s_nguoi_la','s_bao_dong','s_kiem_then','s_khoa_ky','s_giu_nha','s_be_di','s_keo_then','s_cho_nam','s_be_ngu','s_niem_tin','s_que_ban','s_binh_luan']
PLAN = [(i, 1.0, f, 0) for i, f in enumerate(_names)]
