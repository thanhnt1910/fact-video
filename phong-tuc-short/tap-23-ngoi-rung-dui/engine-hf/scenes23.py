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



# ===== tập 23: ngồi rung đùi =====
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

# ---------- nền tập 23 ----------
def _grad(n, k, c1, c2):
    return f'<defs><linearGradient id="{k}{n}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
def _floor(n, c, line, y0=1040):
    f = f'<rect x="-300" y="{y0}" width="1680" height="1100" fill="{c}"/><rect x="-300" y="{y0-6}" width="1680" height="12" fill="{line}"/>'
    return f + ''.join(f'<path d="M-300 {y0+k*74} H1380" stroke="{line}" stroke-width="4" opacity=".5"/>' for k in range(15))
def bg_com23(n):
    r = _rd.Random(n * 5 + 2)
    o = f'<g id="s{n}_far">' + _grad(n, 'cg', '#f0c27a', '#c98a4e') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#cg{n})"/>'
    o += '<rect x="-300" y="700" width="1680" height="340" fill="#9a5a30" opacity=".55"/><path d="M-300 700 H1380" stroke="#5a2e14" stroke-width="8"/>'
    o += '<rect x="90" y="380" width="300" height="300" rx="10" fill="#7ab0d8" stroke="#6a3a1a" stroke-width="14"/><path d="M240 380 V680 M90 530 H390" stroke="#6a3a1a" stroke-width="10"/><circle cx="320" cy="460" r="36" fill="#ffe9a0" opacity=".9"/>'
    o += '<rect x="690" y="390" width="280" height="190" fill="#f6e6c0" stroke="#6a3a1a" stroke-width="10"/><path d="M720 470 q60 -60 120 0 t110 0 M720 530 h230" stroke="#b08a50" stroke-width="8" fill="none"/>'
    o += '<path d="M540 -300 V50" stroke="#5a2e14" stroke-width="6"/>' + f'<circle cx="540" cy="140" r="260" fill="url(#gGlow)" class="s{n}_fl" opacity=".5"/>' + '<ellipse cx="540" cy="120" rx="80" ry="62" fill="#e03a2a" stroke="#5a0a14" stroke-width="8"/><rect x="508" y="46" width="64" height="24" fill="#ffd24a" stroke="#5a0a14" stroke-width="6"/><path d="M515 176 v36 M540 180 v44 M565 176 v36" stroke="#ffd24a" stroke-width="8"/>'
    o += '</g>'
    near = _floor(n, '#a8663a', '#5a2e14')
    near += '<ellipse cx="540" cy="1580" rx="470" ry="190" fill="#d8b878" stroke="#7a5a2a" stroke-width="8"/>' + ''.join(f'<path d="M{80+k*40} 1420 Q540 1500 {80+k*40} 1740" stroke="#b8904a" stroke-width="4" fill="none" opacity=".6"/>' for k in range(0, 24))
    near += '<ellipse cx="540" cy="1590" rx="300" ry="112" fill="#8a2a1a" stroke="#3a0a08" stroke-width="8"/><ellipse cx="540" cy="1590" rx="240" ry="82" fill="none" stroke="#e8c88a" stroke-width="4" opacity=".7"/>'
    near += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="52" ry="20" fill="#f6ecd0" stroke="#5a3a1a" stroke-width="5"/><ellipse cx="{x}" cy="{y-4}" rx="40" ry="12" fill="#e8d8a8"/>' for x, y in ((430, 1560), (650, 1560), (540, 1625), (470, 1610), (620, 1612)))
    near += f'<g class="s{n}_st">' + ''.join(f'<path d="M{x} 1530 q-18 -36 0 -64 t0 -60" stroke="#fff3d6" stroke-width="9" fill="none" stroke-linecap="round" opacity=".55"/>' for x in (450, 540, 630)) + '</g>' + _fireflies(n, r, 1060, 1400, 6)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_nha23(n):
    r = _rd.Random(n * 9 + 4)
    o = f'<g id="s{n}_far">' + _grad(n, 'ng', '#cfe0b8', '#9ab888') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#ng{n})"/>'
    o += ''.join(f'<rect x="{x}" y="0" width="26" height="700" fill="#b8cfa0" opacity=".5"/>' for x in range(-20, 1100, 110))
    o += '<rect x="360" y="370" width="360" height="250" fill="#f8f0d8" stroke="#6a4a2a" stroke-width="14"/><path d="M400 590 L500 480 L560 540 L620 460 L690 590Z" fill="#6aa86a" stroke="#3a6a3a" stroke-width="6"/><circle cx="650" cy="430" r="26" fill="#ffd24a"/>'
    o += '<rect x="40" y="560" width="420" height="30" rx="8" fill="#7a4a24" stroke="#3a1c0a" stroke-width="6"/><rect x="60" y="590" width="30" height="450" fill="#6a3c1c"/><rect x="410" y="590" width="30" height="450" fill="#6a3c1c"/>'
    o += '<rect x="780" y="620" width="240" height="30" rx="8" fill="#7a4a24" stroke="#3a1c0a" stroke-width="6"/><path d="M830 620 q-30 -130 20 -200 M900 620 q10 -150 -10 -230 M960 620 q40 -110 0 -190" stroke="#3a7a3a" stroke-width="10" fill="none"/><circle cx="850" cy="420" r="26" fill="#ff7a9a"/><circle cx="890" cy="390" r="26" fill="#ffd24a"/><circle cx="960" cy="430" r="26" fill="#ff7a9a"/><rect x="820" y="650" width="160" height="140" rx="30" fill="#4a7ab0" stroke="#1a2a4a" stroke-width="7"/>'
    o += f'<circle cx="540" cy="120" r="220" fill="url(#gGlow)" class="s{n}_fl" opacity=".35"/>' + '</g>'
    near = _floor(n, '#c8b48a', '#6a5a3a')
    near += ''.join(f'<path d="M{x} 1040 L{x-160} 2100" stroke="#6a5a3a" stroke-width="3" opacity=".4"/>' for x in range(-100, 1300, 120))
    near += '<ellipse cx="540" cy="1600" rx="430" ry="170" fill="#b8402a" stroke="#4a1208" stroke-width="9"/><ellipse cx="540" cy="1600" rx="340" ry="120" fill="none" stroke="#ffd24a" stroke-width="6" opacity=".7"/>'
    near += f'<g class="s{n}_st">' + ''.join(f'<path d="M{x} 1500 q-18 -36 0 -64 t0 -60" stroke="#ffffff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".35"/>' for x in (430, 650)) + '</g>' + _fireflies(n, r, 1060, 1500, 5)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_tiem23(n):
    r = _rd.Random(n * 3 + 8)
    o = f'<g id="s{n}_far">' + _grad(n, 'tg', '#e8e0c8', '#c8b890') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#tg{n})"/>'
    o += ''.join(f'<rect x="{x}" y="-300" width="90" height="480" fill="{c}"/>' for x, c in zip(range(-90, 1200, 90), ['#d84a3a', '#f6ecd0'] * 9))
    o += '<path d="M-300 180 q45 60 90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0 t90 0" stroke="#7a2a1a" stroke-width="6" fill="#d84a3a"/>'
    for yy in (500, 690):
        o += f'<rect x="40" y="{yy}" width="1000" height="22" fill="#7a4a24" stroke="#3a1c0a" stroke-width="5"/>'
        for k in range(9):
            c = r.choice(['#4a8ab8', '#c8a04a', '#8a4a8a', '#5aa85a', '#d86a4a'])
            o += f'<rect x="{70+k*108}" y="{yy-110}" width="82" height="110" rx="14" fill="{c}" stroke="#2a1a10" stroke-width="5"/><rect x="{82+k*108}" y="{yy-80}" width="58" height="34" rx="6" fill="#f6ecd0" opacity=".8"/>'
    o += ''
    o += f'<circle cx="540" cy="300" r="300" fill="url(#gGlow)" class="s{n}_fl" opacity=".25"/></g>'
    near = _floor(n, '#8a8478', '#4a463c')
    near += ''.join(f'<path d="M{x} 1040 V2100" stroke="#4a463c" stroke-width="3" opacity=".4"/>' for x in range(-150, 1300, 150))
    near += '<rect x="-30" y="1330" width="330" height="270" rx="40" fill="#d8c898" stroke="#6a5a2a" stroke-width="8"/><path d="M0 1400 h270 M0 1460 h270" stroke="#a89868" stroke-width="5"/><rect x="800" y="1380" width="330" height="270" rx="40" fill="#d8c898" stroke="#6a5a2a" stroke-width="8"/><path d="M830 1450 h270 M830 1510 h270" stroke="#a89868" stroke-width="5"/>'
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,5)}" fill="#fff3d6" opacity=".5"/>' for _ in range(10)) + '</g>' + _fireflies(n, r, 1060, 1700, 5)
    return o + f'<g id="s{n}_near">{near}</g>'
def bg_ao23(n):
    r = _rd.Random(n * 11 + 6)
    o = f'<g id="s{n}_far">' + _grad(n, 'ag', '#ffd9a8', '#c8a0d8') + f'<rect x="-300" y="-300" width="1680" height="1340" fill="url(#ag{n})"/>'
    o += '<circle cx="820" cy="360" r="120" fill="#fff0c0" opacity=".9"/><path d="M-300 640 Q100 420 420 600 T900 520 T1380 640 V760 H-300Z" fill="#8a7ab0" opacity=".7"/><path d="M-300 700 Q200 540 520 690 T1380 660 V800 H-300Z" fill="#6a8a9a" opacity=".8"/>'
    o += ''.join(f'<path d="M{x} 760 q-20 -200 6 -420 M{x+30} 760 q10 -170 -10 -360" stroke="#4a7a4a" stroke-width="14" fill="none" stroke-linecap="round"/>' for x in (60, 1000))
    o += '<rect x="-300" y="760" width="1680" height="290" fill="#5a9ab0"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w//5}" fill="none" stroke="#e8f6ff" stroke-width="4" opacity=".6" class="s{n}_ml"/>' for x, y, w in ((200, 840, 110), (700, 900, 150), (420, 980, 90), (900, 1000, 120)))
    for x, y in ((150, 880), (520, 940), (880, 860), (330, 1000), (760, 1010)):
        o += f'<ellipse cx="{x}" cy="{y}" rx="70" ry="20" fill="#4a9a5a" stroke="#2a5a3a" stroke-width="5"/>'
    for x, y in ((520, 920), (880, 842)):
        o += f'<g><path d="M{x-40} {y} q40 -80 80 0 q-40 24 -80 0Z" fill="#ff9ac0" stroke="#a03a6a" stroke-width="5"/><path d="M{x-14} {y} q14 -70 28 0Z" fill="#ffd0e4" stroke="#a03a6a" stroke-width="4"/></g>'
    o += '</g>'
    near = _floor(n, '#9a6a3a', '#4a2a10')
    near += ''.join(f'<path d="M-300 {1040+k*120} H1380" stroke="#4a2a10" stroke-width="6" opacity=".7"/>' for k in range(10)) + ''.join(f'<path d="M{x} 1040 V2100" stroke="#4a2a10" stroke-width="3" opacity=".3"/>' for x in range(-200, 1400, 260))
    near += f'<g class="s{n}_mt">' + ''.join(f'<circle cx="{r.randint(60,1020)}" cy="{r.randint(1090,1800)}" r="{r.randint(3,5)}" fill="#fff3d6" opacity=".5"/>' for _ in range(10)) + '</g>' + _fireflies(n, r, 1060, 1600, 6)
    return o + f'<g id="s{n}_near">{near}</g>'
BGS_NEW.update({'com23': bg_com23, 'nha23': bg_nha23, 'tiem23': bg_tiem23, 'ao23': bg_ao23})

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
# ---------- cảnh tập 23 ----------
def _beat(n, key, a, org, d, lo=.9, hi=1.12, per=.7):
    js(f"tl.fromTo('#s{n}_{key}',{{scale:{lo},transformOrigin:'{org}'}},{{scale:{hi},transformOrigin:'{org}',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.5:.2f});")
def _fin(n, a, d): cam(n, a, d, ['in', 'panR', 'out', 'panL', 'rise'][n % 5], '540 800')
G_Y = '#ffd24a'; G_W = '#fff3d6'; G_G = '#8ae08a'; G_R = '#ff7a6a'
@shot(0)
def s_hook(n, a, d):
    c = stool(540, 2.0) + U('manW', 540, 1040, 2.0) + coinfall(n, 'cf', 440, 880, 7, 220) + G(n, 'rl', rungline(310, 900, 1.2, -1) + rungline(770, 900, 1.2, 1)) + title(n, 'RUNG ĐÙI, RỤNG LỘC', G_Y, 300, 76)
    pop(n, 'pq', a + .3, .4, 30); coin_anim(n, 'cf', a, d, 380, 1.1); shaky(n, 'rl', a, d, 6, .08); _fin(n, a, d); return c, 'com23'
@shot(1)
def s_bua_com(n, a, d):
    c = stool(230, 1.6) + stool(600, 1.45) + stool(890, 1.6) + U('manW', 230, 1040, 1.6) + U('manO', 600, 1040, 1.45) + U('kid', 890, 1040, 1.6) + G(n, 'rl', rungline(110, 980, 1.0, -1)) + title(n, 'BỮA CƠM TỐI', G_Y, 300, 92)
    pop(n, 'pq', a + .3, .4, 30); shaky(n, 'rl', a, d, 5, .08); _fin(n, a, d); return c, 'com23'
@shot(2)
def s_dat_dua(n, a, d):
    c = stool(380, 1.75) + stool(850, 1.5) + U('manO', 380, 1040, 1.75) + U('manW', 850, 1040, 1.5) + G(n, 'du', dua_pair(540, 1420, 1.0, -8)) + title(n, 'ÔNG ĐẶT ĐŨA, LẮC ĐẦU', G_Y, 300, 66)
    js(f"tl.from('#s{n}_du',{{y:-420,rotation:-30,opacity:0,duration:.5,ease:'bounce.out'}},{a + .8:.2f});"); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'com23'
@shot(3)
def s_be_hoi(n, a, d):
    c = stool(300, 1.9) + stool(830, 1.5) + U('kid', 300, 1040, 1.9) + U('manO', 830, 1040, 1.5) + G(n, 'q', txt(300, 560, '?', 230, G_Y)) + title(n, 'SAO MẤT LỘC?', G_Y, 300, 92)
    pop(n, 'q', a + .6, .4, 30); pop(n, 'pq', a + .3, .4, 30); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'com23'
@shot(4)
def s_loc_yen(n, a, d):
    c = stool(230, 1.6) + stool(900, 1.6) + U('manO', 230, 1040, 1.6) + U('kid', 900, 1040, 1.6) + G(n, 'nh', nha_ic(620, 760, 1.15)) + coinfall(n, 'cf', 620, 1000, 5, 180) + title(n, 'LỘC CẦN CHỖ YÊN', G_Y, 300, 90)
    pop(n, 'nh', a + .4, .5, 40); pop(n, 'pq', a + .3, .4, 30); shaky(n, 'nh', a + 1.2, d - 1.2, 6, .08); coin_anim(n, 'cf', a + 1.2, d - 1.2, 300, 1.2); _fin(n, a, d); return c, 'nha23'
@shot(5)
def s_kho_giu(n, a, d):
    c = stool(280, 1.5) + stool(830, 1.55) + U('ba', 280, 1040, 1.5) + U('me', 830, 1040, 1.55) + G(n, 'tu', tuithung(540, 700, 1.3)) + coinfall(n, 'cf', 550, 870, 5, 90) + title(n, 'KHÓ GIỮ CỦA', G_Y, 300, 92)
    pop(n, 'tu', a + .4, .5, 40); pop(n, 'pq', a + .3, .4, 30); coin_anim(n, 'cf', a + .8, d - .8, 360, 1.0); sway(n, 'tu', a, d, 4, .9, '50% 0%'); _fin(n, a, d); return c, 'nha23'
@shot(6)
def s_ngoi_yen(n, a, d):
    c = stool(230, 1.5) + stool(540, 1.4) + stool(860, 1.7) + U('manO', 230, 1040, 1.5) + U('ba', 540, 1040, 1.4) + U('kid', 860, 1040, 1.7) + G(n, 'hr', heart(540, 620, .8)) + title(n, 'NGỒI CHO YÊN', G_Y, 300, 92)
    pop(n, 'hr', a + 1.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a, '50% 50%', d, .9, 1.1, .9); _fin(n, a, d); return c, 'com23'
@shot(7)
def s_be_rung(n, a, d):
    c = stool(300, 1.9) + stool(830, 1.5) + U('kid', 300, 1040, 1.9) + U('manO', 830, 1040, 1.5) + G(n, 'rl', rungline(150, 980, 1.0, -1)) + G(n, 'q', txt(540, 640, '?', 200, G_Y)) + title(n, 'BÉ RUNG THỬ', G_Y, 300, 92)
    pop(n, 'q', a + 1.8, .4, 30); pop(n, 'pq', a + .3, .4, 30); shaky(n, 'rl', a + .4, 1.6, 5, .08); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'com23'
@shot(8)
def s_nuoc_canh(n, a, d):
    c = stool(250, 1.8) + stool(860, 1.5) + U('kid', 250, 1040, 1.8) + U('manO', 860, 1040, 1.5) + G(n, 'bb', ban_bat(555, 1000, 1.2)) + sup_drops(n, 'sd', 555, 880) + title(n, 'NƯỚC CANH SÁNH RA', G_Y, 300, 74)
    pop(n, 'bb', a + .3, .4, 30); pop(n, 'pq', a + .3, .4, 30); shaky(n, 'bb', a + .6, d - .6, 5, .07); drops_anim(n, 'sd', a + .6, d - .6, 90, .45); _fin(n, a, d); return c, 'com23'
@shot(9)
def s_le_doi(n, a, d):
    c = stool(250, 1.5) + stool(830, 1.7) + U('manO', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'bl', bulb(540, 600, 1.1)) + title(n, 'NGOÀI LỘC, CÒN MỘT LẼ', G_Y, 300, 64)
    pop(n, 'bl', a + 1.2, .5, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'bl', a + .8, '50% 50%', d, .92, 1.12, .6); _fin(n, a, d); return c, 'nha23'
@shot(10)
def s_lo_de(n, a, d):
    c = stool(300, 1.7) + stool(830, 1.55) + U('manW', 300, 1040, 1.7) + U('me', 830, 1040, 1.55) + sweat(n, 'sw', 300, 700, 3) + G(n, 'rl', rungline(170, 990, 1.0, -1)) + title(n, 'LƠ ĐỄNH, BỒN CHỒN', G_Y, 300, 88)
    pop(n, 'pq', a + .3, .4, 30); drops_anim(n, 'sw', a + .3, d, 70, .7); shaky(n, 'rl', a, d, 5, .08); _fin(n, a, d); return c, 'nha23'
@shot(11)
def s_doi_dien(n, a, d):
    c = stool(220, 1.6) + stool(880, 1.55) + U('manW', 220, 1040, 1.6) + U('me', 880, 1040, 1.55) + G(n, 'bb', ban_bat(550, 1010, 1.15)) + bubble(n, 560, 520, 640, 150, '... ... ...', 64, '#6a3a1a', 'bu', 'r') + title(n, 'BÀN GHẾ RUNG THEO', G_Y, 300, 84)
    pop(n, 'bb', a + .3, .4, 30); pop(n, 'bu', a + 1.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); shaky(n, 'bb', a + .4, d - .4, 6, .07); _fin(n, a, d); return c, 'nha23'
@shot(12)
def s_lam_an(n, a, d):
    c = stool(250, 1.6) + stool(850, 1.5) + U('manW', 250, 1040, 1.6) + U('manO', 850, 1040, 1.5) + G(n, 'tn', tien(540, 700, 1.6, -4)) + G(n, 'rl', rungline(130, 990, 1.0, -1)) + title(n, 'BÀN VIỆC LÀM ĂN', G_Y, 300, 90)
    pop(n, 'tn', a + .4, .5, 30); pop(n, 'pq', a + .3, .4, 30); shaky(n, 'rl', a, d, 5, .08); _fin(n, a, d); return c, 'tiem23'
@shot(13)
def s_thieu_tin(n, a, d):
    c = stool(250, 1.5) + stool(850, 1.6) + U('manO', 250, 1040, 1.5) + U('manW', 850, 1040, 1.6) + G(n, 'tn', tien(540, 700, 1.6, -4)) + G(n, 'xm', xmark(540, 700, 150)) + title(n, 'THIẾU TIN, TIỀN KHÓ VÀO', G_Y, 300, 62)
    pop(n, 'tn', a + .3, .4, 30); pop(n, 'xm', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tiem23'
@shot(14)
def s_mat_tin(n, a, d):
    c = stool(240, 1.5) + stool(860, 1.7) + U('manO', 240, 1040, 1.5) + U('kid', 860, 1040, 1.7) + G(n, 'sh', shield(540, 640, 1.5) + crack(540, 640, 1.5)) + coinfall(n, 'cf', 540, 800, 4, 80) + title(n, 'RUNG MẤT CHỮ TÍN', G_Y, 300, 88)
    pop(n, 'sh', a + .4, .5, 30); pop(n, 'pq', a + .3, .4, 30); shaky(n, 'sh', a + 1.4, d - 1.4, 5, .07); coin_anim(n, 'cf', a + 1.6, d - 1.6, 280, 1.2); _fin(n, a, d); return c, 'ao23'
@shot(15)
def s_long_chua(n, a, d):
    c = stool(300, 1.9) + stool(830, 1.5) + U('kid', 300, 1040, 1.9) + U('ba', 830, 1040, 1.5) + G(n, 'hr', heart(540, 640, 1.0)) + G(n, 'rl', rungline(150, 980, 1.0, -1)) + title(n, 'LÒNG CHƯA YÊN', G_Y, 300, 92)
    pop(n, 'hr', a + .5, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a, '50% 50%', d, .85, 1.2, .35); shaky(n, 'rl', a, d, 5, .08); _fin(n, a, d); return c, 'ao23'
@shot(16)
def s_long_yen(n, a, d):
    c = stool(250, 1.5) + stool(830, 1.7) + U('manO', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'hr', heart(540, 640, 1.0)) + title(n, 'NGỒI YÊN, LÒNG YÊN', G_G, 300, 86)
    pop(n, 'hr', a + .5, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a, '50% 50%', d, .95, 1.1, 1.4); _fin(n, a, d); return c, 'ao23'
@shot(17)
def s_chu_ngoi(n, a, d):
    c = stool(400, 1.9) + stool(880, 1.45) + U('manW', 400, 1040, 1.9) + U('manO', 880, 1040, 1.45) + sweat(n, 'sw', 400, 640, 2) + title(n, 'CHÚ NGỒI THẲNG LƯNG', G_Y, 300, 70)
    pop(n, 'pq', a + .3, .4, 30); drops_anim(n, 'sw', a + 1.2, d - 1.2, 60, .8); _fin(n, a, d); return c, 'com23'
@shot(18)
def s_be_ngay(n, a, d):
    c = stool(540, 2.0) + U('kid', 540, 1040, 2.0) + G(n, 'tk', tick(820, 700, 1.1)) + title(n, 'BÉ NGỒI NGAY NGẮN', G_G, 300, 72)
    pop(n, 'tk', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'com23'
@shot(19)
def s_gap_thit(n, a, d):
    c = stool(260, 1.6) + stool(840, 1.7) + U('manO', 260, 1040, 1.6) + U('kid', 840, 1040, 1.7) + G(n, 'th', thit(420, 760, 1.2)) + title(n, 'NGỒI YÊN MỚI ĂN NGON', G_Y, 300, 66)
    js(f"tl.fromTo('#s{n}_th',{{x:0,y:0}},{{x:300,y:-60,duration:1.2,ease:'sine.inOut'}},{a + 1.0:.2f});"); pop(n, 'th', a + .6, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'com23'
@shot(20)
def s_com_am(n, a, d):
    c = stool(140, 1.3) + stool(400, 1.3) + stool(670, 1.35) + stool(930, 1.5) + U('manO', 140, 1040, 1.3) + U('ba', 400, 1040, 1.3) + U('manW', 670, 1040, 1.35) + U('kid', 930, 1040, 1.5) + G(n, 'hr', heart(540, 560, .8)) + title(n, 'BỮA CƠM LẠI ẤM', G_Y, 300, 92)
    pop(n, 'hr', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'com23'
@shot(21)
def s_niem_tin(n, a, d):
    c = stool(150, 1.4) + stool(420, 1.4) + stool(900, 1.6) + U('manO', 150, 1040, 1.4) + U('ba', 420, 1040, 1.4) + U('kid', 900, 1040, 1.6) + G(n, 'sh', shield(640, 650, .9)) + G(n, 'hr', heart(640, 840, .6)) + title(n, 'GIỮ LỘC, GIỮ DÁNG, GIỮ TÍN', G_Y, 300, 58)
    pop(n, 'sh', a + .8, .4, 30); pop(n, 'hr', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'nha23'
@shot(22)
def s_que_ban(n, a, d):
    c = stool(260, 1.6) + stool(820, 1.5) + U('manW', 260, 1040, 1.6) + U('ba', 820, 1040, 1.5) + G(n, 'rl', rungline(130, 980, 1.0, -1)) + plaque(n, 540, 300, 'ÔNG BÀ CÓ DẶN KHÔNG RUNG ĐÙI?', 1.0, 'pq', 960, 140, 48) + G(n, 'q', txt(540, 760, '?', 200, G_Y))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'q', a + d * .5, .4, 30); shaky(n, 'rl', a, d, 5, .08); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'nha23'
@shot(23)
def s_binh_luan(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 800, 1040, 1.5) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 530, 'BÌNH LUẬN', 120, '#c8301a'))
    pop(n, 'cm', a + .2, .4, 30); _fin(n, a, d); return c, 'nha23'

_names = ['s_hook','s_bua_com','s_dat_dua','s_be_hoi','s_loc_yen','s_kho_giu','s_ngoi_yen','s_be_rung','s_nuoc_canh','s_le_doi','s_lo_de','s_doi_dien','s_lam_an','s_thieu_tin','s_mat_tin','s_long_chua','s_long_yen','s_chu_ngoi','s_be_ngay','s_gap_thit','s_com_am','s_niem_tin','s_que_ban','s_binh_luan']
PLAN = [(i, 1.0, f, 0) for i, f in enumerate(_names)]
