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

@shot(0)
def s_two_ways(n, a, d):
    c = U('ba', 150, 1040, 1.5) + U('me', 930, 1040, 1.5) + G(n, 'tb', table(540, 950, 360)) + pl_fruits(n, 'f', 540, 930, NORTH[:1], .8)
    pop(n, 'f', a + .8, .5, 40); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(1)
def s_ba_banana(n, a, d):
    c = G(n, 'tb', table(540, 950, 560)) + G(n, 'ch', fruit('chuoi', 540, 910, 1.5)) + G(n, 'bu', fruit('buoi', 540, 770, 1.3)) + plaque(n, 540, 520, 'CHUỐI Ở DƯỚI', 1.0, 'pq', 620, 140, 66)
    pop(n, 'ch', a + .2, .5, 60); pop(n, 'bu', a + d * .45, .5, -80); pop(n, 'pq', a + .5, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(2)
def s_me_bag(n, a, d):
    ks = ['mangcau', 'dua', 'dudu', 'xoai', 'sung']; xs = [150, 345, 540, 735, 930]
    c = U('me', 540, 1040, 1.6) + ''.join(G(n, f'f{i}', fruit(k, xs[i], 620, 1.3)) for i, k in enumerate(ks))
    for i in range(5): pop(n, f'f{i}', a + .5 + i * .35, .45, 80)
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(3)
def s_kid_ask(n, a, d):
    c = U('ba', 160, 1040, 1.5) + U('kid', 540, 1040, 1.7) + U('me', 920, 1040, 1.5) + G(n, 'q', txt(540, 560, '?', 280, '#ffd24a'))
    pop(n, 'q', a + .5, .5, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(4)
def s_ngu_hanh(n, a, d):
    cols = [('KIM', '#f4f0e6', '#2a1008'), ('MỘC', '#4aa04a', '#fff'), ('THỦY', '#2a3a5a', '#fff'), ('HỎA', '#d63a2a', '#fff'), ('THỔ', '#e6b830', '#2a1008')]
    c = ''
    for i, (t, col, tc) in enumerate(cols):
        x = 120 + i * 210
        c += G(n, f'h{i}', f'<circle cx="{x}" cy="640" r="86" fill="{col}" stroke="#2a1008" stroke-width="7"/><text x="{x}" y="{660}" text-anchor="middle" font-size="46" font-weight="900" fill="{tc}" font-family="Noto Sans,sans-serif">{t}</text>')
        pop(n, f'h{i}', a + .4 + i * .45, .4, 40)
    c += U('ba', 540, 1040, 1.5) + plaque(n, 540, 470, 'NGŨ HÀNH', 1.0, 'pq', 520, 140, 80)
    pop(n, 'pq', a + .1, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(5)
def s_chuoi_hand(n, a, d):
    c = '<circle cx="540" cy="860" r="380" fill="url(#gGlow)" opacity=".5"/>' + G(n, 'tb', table(540, 950, 620)) + pl_fruits(n, 'fr', 540, 800, [('buoi', 0, -30, .9), ('mangcau', -120, -10, .8), ('quyt', 120, -10, .9)], 1.2) + G(n, 'ch', fruit('chuoi', 540, 920, 1.7)) + plaque(n, 540, 500, 'BÌNH AN, ĐÙM BỌC', 1.0, 'pq', 760, 140, 64)
    js(f"tl.fromTo('#s{n}_ch',{{scale:1.0,svgOrigin:'540 920'}},{{scale:1.08,svgOrigin:'540 920',duration:.9,yoyo:true,repeat:{max(1,int(d/.9))},ease:'sine.inOut'}},{a+.3:.2f});")
    pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(6)
def s_buoi_vang(n, a, d):
    c = '<circle cx="540" cy="800" r="360" fill="url(#gGlow)" opacity=".7"/>' + G(n, 'bu', fruit('buoi', 540, 800, 3.0)) + plaque(n, 540, 470, 'VÀNG LÀ HÀNH THỔ', 1.0, 'pq', 760, 140, 64)
    pop(n, 'bu', a + .1, .5, 40); pop(n, 'pq', a + .4, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(7)
def s_picture(n, a, d):
    c = U('kid', 300, 1040, 1.7) + U('ba', 800, 1040, 1.5) + G(n, 'tb', table(540, 950, 340)) + pl_fruits(n, 'fr', 540, 910, [('chuoi', 0, 6, .8), ('buoi', 0, -50, .7), ('quyt', -70, -10, .6), ('mangcau', 70, -10, .6)], 1.0)
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(8)
def s_me_south(n, a, d):
    c = U('kid', 160, 1040, 1.7) + U('ba', 920, 1040, 1.5) + U('me', 540, 1040, 1.6) + plaque(n, 540, 470, 'MIỀN NAM', 1.0, 'pq', 520, 140, 80) + G(n, 'sl', fruit('chuoi', 540, 610, 1.0) + '<path d="M470 540 L610 680" stroke="#d63a2a" stroke-width="16" stroke-linecap="round"/>')
    pop(n, 'pq', a + .2, .4, 30); pop(n, 'sl', a + d * .55, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(9)
def s_chui(n, a, d):
    c = G(n, 'ch', fruit('chuoi', 540, 760, 1.8)) + plaque(n, 540, 470, 'CHÚI NHỦI', 1.0, 'pq', 560, 150, 84) + '<path d="M430 1020 H650" stroke="#2a1008" stroke-width="8" stroke-linecap="round" opacity=".5"/>'
    js(f"tl.to('#s{n}_ch',{{y:240,rotation:70,svgOrigin:'540 760',duration:{d*.5:.2f},ease:'power2.in'}},{a+.6:.2f});")
    pop(n, 'pq', a + .2, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(10)
def s_cam_quyt(n, a, d):
    c = G(n, 'f1', fruit('quyt', 330, 800, 2.4)) + G(n, 'f2', fruit('cam', 760, 800, 2.4)) + plaque(n, 540, 470, 'QUÝT LÀM CAM CHỊU', 1.0, 'pq', 860, 140, 66)
    js(f"tl.to('#s{n}_f1',{{x:120,duration:.5,ease:'power2.in'}},{a+d*.5:.2f});tl.to('#s{n}_f2',{{rotation:12,y:20,duration:.6}},{a+d*.55:.2f});")
    pop(n, 'pq', a + .2, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(11)
def s_ba_oh(n, a, d):
    c = U('ba', 540, 1040, 1.8) + U('kid', 180, 1040, 1.6) + U('me', 900, 1040, 1.5) + G(n, 'q', txt(540, 520, '!', 280, '#ffd24a'))
    pop(n, 'q', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(12)
def s_each_place(n, a, d):
    c = G(n, 'tb', table(540, 960, 1000)) + pl_fruits(n, 'A', 290, 920, NORTH, 1.0) + pl_fruits(n, 'B', 790, 930, SOUTH5, .95) + plaque(n, 290, 520, 'BẮC', 1.0, 'pq1', 260, 130, 70) + plaque(n, 790, 520, 'NAM', 1.0, 'pq2', 260, 130, 70)
    pop(n, 'A', a + .3, .5, 40); pop(n, 'B', a + d * .5, .5, 40); pop(n, 'pq1', a + .4, .4, 30); pop(n, 'pq2', a + d * .5 + .2, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(13)
def s_kid_ask2(n, a, d):
    c = U('kid', 300, 1040, 1.8) + U('me', 800, 1040, 1.5) + G(n, 'tb', table(540, 950, 300)) + G(n, 'q', txt(300, 600, '?', 240, '#ffd24a'))
    pop(n, 'q', a + .4, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(14)
def s_me_read(n, a, d):
    ks = ['mangcau', 'sung', 'dua', 'dudu', 'xoai']; nm = ['MÃNG CẦU', 'SUNG', 'DỪA', 'ĐU ĐỦ', 'XOÀI']; xs = [185, 362, 540, 718, 895]
    c = U('me', 540, 1040, 1.4)
    for i, k in enumerate(ks):
        c += G(n, f'f{i}', fruit(k, xs[i], 560, 1.2) + txt(xs[i], 690, nm[i], 38, '#fff3d6'))
        pop(n, f'f{i}', a + .4 + i * d * .15, .35, 40)
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(15)
def s_sentence(n, a, d):
    c = plaque(n, 540, 520, 'CẦU SUNG VỪA ĐỦ XÀI', 1.0, 'pq', 900, 190, 74) + pl_fruits(n, 'fr', 540, 900, [('mangcau', -200, 0, 1.2), ('sung', -100, 10, 1.2), ('dua', 0, 0, 1.2), ('dudu', 100, 0, 1.0), ('xoai', 210, 10, 1.2)], 1.0)
    pop(n, 'pq', a + .3, .5, 40); pop(n, 'fr', a + .1, .4, 60); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(16)
def s_map_words(n, a, d):
    ks = ['mangcau', 'sung', 'dua', 'dudu', 'xoai']; wd = ['CẦU', 'SUNG', 'VỪA', 'ĐỦ', 'XÀI']; xs = [185, 362, 540, 718, 895]
    c = ''
    for i, k in enumerate(ks):
        c += G(n, f'f{i}', fruit(k, xs[i], 600, 1.3) + '<path d="M%d 690 v70" stroke="#ffd24a" stroke-width="7" stroke-linecap="round"/>' % xs[i] + txt(xs[i], 850, wd[i], 52, '#ffd24a'))
        pop(n, f'f{i}', a + .3 + i * d * .15, .35, 40)
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(17)
def s_kid_laugh(n, a, d):
    c = G(n, 'bs', burst(540, 700, 380, 14, 'x')) + U('kid', 540, 1040, 2.0) + U('me', 160, 1040, 1.5) + U('ba', 920, 1040, 1.5)
    js(f"tl.from('#s{n}_bs',{{scale:.2,opacity:0,svgOrigin:'540 700',duration:.5,ease:'back.out(2)'}},{a+.3:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(18)
def s_wish(n, a, d):
    c = U('me', 540, 1040, 1.6) + U('kid', 160, 1040, 1.5) + U('ba', 920, 1040, 1.5) + plaque(n, 540, 470, 'ĐỦ ĐẦY, KHÔNG THAM', 1.0, 'pq', 880, 140, 62)
    pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(19)
def s_ba_move(n, a, d):
    c = U('ba', 160, 1040, 1.5) + U('me', 920, 1040, 1.5) + G(n, 'tb', table(540, 950, 360)) + G(n, 'ch', fruit('chuoi', 540, 910, 1.0)) + G(n, 'su', fruit('sung', 540, 800, 1.0))
    js(f"tl.to('#s{n}_ch',{{x:-110,duration:.8,ease:'power2.inOut'}},{a+.6:.2f});")
    pop(n, 'su', a + d * .55, .5, -60); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(20)
def s_each_house(n, a, d):
    c = ''
    for i, x in enumerate((200, 540, 880)):
        c += house(n, x, 900, .8, i, True) + G(n, f'p{i}', fruit(['chuoi', 'xoai', 'buoi'][i], x, 960, .5))
        pop(n, f'p{i}', a + .3 + i * d * .2, .4, 40)
    c += plaque(n, 540, 470, 'MỖI NHÀ MỘT KHÁC', 1.0, 'pq', 820, 140, 66)
    pop(n, 'pq', a + .2, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(21)
def s_together(n, a, d):
    c = U('ba', 150, 1040, 1.5) + U('kid', 380, 1040, 1.7) + U('me', 930, 1040, 1.5) + G(n, 'tb', table(650, 950, 320)) + pl_fruits(n, 'fr', 650, 910, [('chuoi', 0, 6, .7), ('mangcau', -70, -20, .6), ('sung', 70, -10, .6), ('buoi', 0, -50, .6)], 1.0)
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(22)
def s_last_fruit(n, a, d):
    c = U('kid', 300, 1040, 1.9) + G(n, 'tb', table(700, 950, 440)) + pl_fruits(n, 'fr', 700, 910, [('chuoi', 0, 6, .9), ('buoi', 0, -50, .8), ('dudu', -110, -10, .7), ('mangcau', 110, -10, .7)], 1.0) + G(n, 'lf', fruit('xoai', 560, 700, 1.0))
    js(f"tl.from('#s{n}_lf',{{x:-200,y:-120,duration:.9,ease:'power2.out'}},{a+.3:.2f});tl.to('#s{n}_lf',{{x:140,y:140,duration:.6,ease:'power2.in'}},{a+d*.55:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(23)
def s_full(n, a, d):
    c = '<circle cx="540" cy="780" r="420" fill="url(#gGlow)" opacity=".7"/>' + G(n, 'tb', table(540, 950, 720)) + pl_fruits(n, 'fr', 540, 880, [('chuoi', 0, 20, 1.1), ('buoi', 0, -50, .95), ('mangcau', -150, -10, .9), ('sung', -80, 0, .9), ('dua', 150, -10, .9), ('dudu', 90, -20, .85), ('xoai', 0, -130, .9)], 1.3)
    pop(n, 'fr', a + .2, .6, 40); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(24)
def s_ask(n, a, d):
    c = pl_fruits(n, 'fr', 540, 900, [('chuoi', 0, 20, 1.0), ('buoi', 0, -40, .9), ('mangcau', -130, 0, .9), ('sung', 130, 0, .9)], 1.2) + plaque(n, 540, 500, 'MÂM QUẢ NHÀ BẠN?', 1.0, 'pq', 860, 160, 70) + G(n, 'q', txt(850, 760, '?', 220, '#ffd24a'))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'q', a + d * .5, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(25)
def s_end_comment(n, a, d):
    c = U('kid', 540, 1040, 1.6)
    c += f'<g id="s{n}_bb"><rect x="190" y="500" width="700" height="190" rx="50" fill="#fff3d6" stroke="#6b3a1c" stroke-width="8"/><polygon points="500,688 560,688 520,760" fill="#fff3d6" stroke="#6b3a1c" stroke-width="8"/>'
    c += '<text x="540" y="615" text-anchor="middle" font-size="86" font-weight="900" fill="#4a1814" font-family="Noto Sans,sans-serif">Bình luận nhé!</text></g>'
    js(f"tl.from('#s{n}_bb',{{scale:.5,opacity:0,svgOrigin:'540 740',duration:.5,ease:'back.out(2)'}},{a+.4:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'yard'

PLAN = [(i, 1.0, f, 0) for i, f in enumerate(['s_two_ways','s_ba_banana','s_me_bag','s_kid_ask','s_ngu_hanh','s_chuoi_hand','s_buoi_vang','s_picture','s_me_south','s_chui','s_cam_quyt','s_ba_oh','s_each_place','s_kid_ask2','s_me_read','s_sentence','s_map_words','s_kid_laugh','s_wish','s_ba_move','s_each_house','s_together','s_last_fruit','s_full','s_ask','s_end_comment'])]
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

@shot(0)
def s_two_ways(n, a, d):
    c = U('ba', 170, 1040, 1.5) + U('me', 910, 1040, 1.5) + G(n, 'tb', table(540, 950, 360)) + G(n, 'bn', fruit('chuoi', 170, 985, .6)) + G(n, 'bag', bag(910, 1000, .9)) + G(n, 'bu', fruit('buoi', 170, 985, .5))
    carry(n, 'bn', a, .2, -450, 1.8); moveto(n, 'bn', a, 2.6, 370, -75, .7)
    carry(n, 'bag', a, .6, 450, 1.8)
    appear(n, 'bu', a, 5.0); moveto(n, 'bu', a, 5.4, 370, -150, .7)
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(1)
def s_ba_banana(n, a, d):
    c = U('ba', 150, 1040, 1.6) + G(n, 'tb', table(540, 950, 560)) + G(n, 'ch', fruit('chuoi', 540, 910, 1.5)) + G(n, 'bu', fruit('buoi', 540, 770, 1.3)) + plaque(n, 540, 520, 'CHUỐI Ở DƯỚI', 1.0, 'pq', 620, 140, 66)
    flyfrom(n, 'ch', a, .3, -330, 80, .8); flyfrom(n, 'bu', a, d * .5, -330, 220, .8); pop(n, 'pq', a + .6, .4, 30)
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(2)
def s_me_bag(n, a, d):
    ks = ['mangcau', 'sung', 'dua', 'dudu', 'xoai']; xs = [480, 560, 640, 720, 800]
    c = U('ba', 110, 1040, 1.5) + U('me', 960, 1040, 1.6) + G(n, 'tb', table(540, 950, 640)) + fruit('chuoi', 330, 915, .8) + fruit('buoi', 330, 850, .7) + G(n, 'bag', bag(960, 1000, 1.0))
    for i, k in enumerate(ks):
        c += G(n, f'f{i}', fruit(k, xs[i], 900, .62)); flyfrom(n, f'f{i}', a, 1.2 + i * .8, 960 - xs[i], 90, .7)
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(3)
def s_kid_ask(n, a, d):
    c = U('ba', 160, 1040, 1.5) + U('kid', 540, 1040, 1.7) + U('me', 920, 1040, 1.5) + G(n, 'q', txt(540, 560, '?', 280, '#ffd24a'))
    pop(n, 'q', a + 1.8, .5, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(5)
def s_chuoi_hand(n, a, d):
    c = '<circle cx="540" cy="860" r="380" fill="url(#gGlow)" opacity=".5"/>' + U('ba', 150, 1040, 1.5) + G(n, 'tb', table(540, 950, 620)) + G(n, 'ch', fruit('chuoi', 540, 920, 1.7)) + G(n, 'a', fruit('mangcau', 440, 810, .8)) + G(n, 'b', fruit('buoi', 540, 790, .9)) + G(n, 'c', fruit('quyt', 650, 820, .9)) + plaque(n, 540, 500, 'BÌNH AN, ĐÙM BỌC', 1.0, 'pq', 760, 140, 64)
    for i, tg in enumerate('abc'): flyfrom(n, tg, a, .6 + i * 1.3, -250, 180, .7)
    pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(6)
def s_buoi_vang(n, a, d):
    c = '<circle cx="540" cy="800" r="360" fill="url(#gGlow)" opacity=".7"/>' + U('ba', 140, 1040, 1.5) + G(n, 'tb', table(540, 950, 560)) + G(n, 'bu', fruit('buoi', 540, 800, 2.4)) + plaque(n, 540, 470, 'VÀNG LÀ HÀNH THỔ', 1.0, 'pq', 760, 140, 64)
    flyfrom(n, 'bu', a, .4, -380, 120, .9); pop(n, 'pq', a + 1.2, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(7)
def s_picture(n, a, d):
    c = U('kid', 300, 1040, 1.7) + U('ba', 800, 1040, 1.5) + G(n, 'tb', table(540, 950, 340)) + pl_fruits(n, 'fr', 540, 910, [('chuoi', 0, 6, .8), ('buoi', 0, -50, .7), ('quyt', -70, -10, .6), ('mangcau', 70, -10, .6)], 1.0)
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(8)
def s_me_south(n, a, d):
    c = U('kid', 110, 1040, 1.7) + U('ba', 980, 1040, 1.5) + U('me', 720, 1040, 1.6) + G(n, 'tb', table(400, 950, 340)) + G(n, 'ch', fruit('chuoi', 400, 910, .9)) + G(n, 'bu', fruit('buoi', 400, 840, .8)) + plaque(n, 540, 470, 'MIỀN NAM', 1.0, 'pq', 520, 140, 80)
    moveto(n, 'ch', a, 2.2, 290, 80, .7); pop(n, 'pq', a + .2, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(9)
def s_chui(n, a, d):
    c = U('me', 880, 1040, 1.5) + U('kid', 160, 1040, 1.6) + G(n, 'ch', fruit('chuoi', 540, 760, 1.8)) + plaque(n, 540, 470, 'CHÚI NHỦI', 1.0, 'pq', 560, 150, 84)
    js(f"tl.to('#s{n}_ch',{{y:240,rotation:70,svgOrigin:'540 760',duration:{d*.5:.2f},ease:'power2.in'}},{a+.6:.2f});")
    pop(n, 'pq', a + .2, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(10)
def s_cam_quyt(n, a, d):
    c = U('me', 540, 1040, 1.7) + G(n, 'f1', fruit('quyt', 330, 800, 2.4)) + G(n, 'f2', fruit('cam', 760, 800, 2.4)) + plaque(n, 540, 470, 'QUÝT LÀM CAM CHỊU', 1.0, 'pq', 860, 140, 66)
    js(f"tl.to('#s{n}_f1',{{x:140,duration:.5,ease:'power2.in'}},{a+d*.5:.2f});tl.to('#s{n}_f2',{{rotation:12,y:20,duration:.6}},{a+d*.55:.2f});")
    pop(n, 'pq', a + .2, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(11)
def s_ba_oh(n, a, d):
    c = U('ba', 540, 1040, 1.8) + U('kid', 180, 1040, 1.6) + U('me', 900, 1040, 1.5) + G(n, 'q', txt(540, 520, '!', 280, '#ffd24a'))
    pop(n, 'q', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(12)
def s_each_place(n, a, d):
    c = U('ba', 90, 1040, 1.4) + U('me', 990, 1040, 1.4) + G(n, 'tb', table(540, 960, 1000)) + pl_fruits(n, 'A', 290, 920, NORTH, 1.0) + pl_fruits(n, 'B', 790, 930, SOUTH5, .95) + plaque(n, 290, 520, 'BẮC', 1.0, 'pq1', 260, 130, 70) + plaque(n, 790, 520, 'NAM', 1.0, 'pq2', 260, 130, 70)
    pop(n, 'A', a + .3, .5, 40); pop(n, 'B', a + d * .5, .5, 40); pop(n, 'pq1', a + .4, .4, 30); pop(n, 'pq2', a + d * .5 + .2, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(13)
def s_kid_ask2(n, a, d):
    c = U('kid', 330, 1040, 1.8) + U('me', 830, 1040, 1.5) + G(n, 'tb', table(580, 950, 300)) + pl_fruits(n, 'B', 580, 930, SOUTH5, .6) + G(n, 'q', txt(330, 600, '?', 240, '#ffd24a'))
    pop(n, 'q', a + 1.4, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(19)
def s_ba_move(n, a, d):
    c = U('ba', 340, 1040, 1.5) + U('me', 930, 1040, 1.5) + G(n, 'tb', table(540, 950, 360)) + G(n, 'ch', fruit('chuoi', 540, 910, 1.0)) + G(n, 'su', fruit('sung', 540, 800, 1.0))
    moveto(n, 'ch', a, 2.0, 110, 0, .8); pop(n, 'su', a + d * .6, .5, -60); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(20)
def s_each_house(n, a, d):
    c = ''
    for i, x in enumerate((200, 540, 880)):
        c += house(n, x, 900, .8, i, True) + G(n, f'p{i}', fruit(['chuoi', 'xoai', 'buoi'][i], x, 960, .5))
        pop(n, f'p{i}', a + .3 + i * d * .2, .4, 40)
    c += U('ba', 120, 1040, 1.1) + U('kid', 960, 1040, 1.2) + plaque(n, 540, 470, 'MỖI NHÀ MỘT KHÁC', 1.0, 'pq', 820, 140, 66)
    pop(n, 'pq', a + .2, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(21)
def s_together(n, a, d):
    c = U('ba', 150, 1040, 1.5) + U('kid', 380, 1040, 1.7) + U('me', 930, 1040, 1.5) + G(n, 'tb', table(650, 950, 320)) + pl_fruits(n, 'fr', 650, 910, [('chuoi', 0, 6, .7), ('buoi', 0, -50, .6)], 1.0) + G(n, 'q1', fruit('quyt', 600, 890, .5)) + G(n, 's1', fruit('sung', 710, 890, .5))
    flyfrom(n, 'q1', a, .5, -430, 90, .7); flyfrom(n, 's1', a, 1.6, 220, 90, .7); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(22)
def s_last_fruit(n, a, d):
    c = U('kid', 450, 1040, 1.9) + G(n, 'tb', table(720, 950, 440)) + pl_fruits(n, 'fr', 720, 910, [('chuoi', 0, 6, .9), ('buoi', 0, -50, .8), ('dudu', -110, -10, .7), ('mangcau', 110, -10, .7)], 1.0) + G(n, 'lf', fruit('xoai', 450, 940, .8))
    carry(n, 'lf', a, .2, -450, 1.6); moveto(n, 'lf', a, 2.6, 270, -150, .8); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(23)
def s_full(n, a, d):
    c = '<circle cx="540" cy="780" r="420" fill="url(#gGlow)" opacity=".7"/>' + U('ba', 110, 1040, 1.3) + U('kid', 300, 1040, 1.5) + U('me', 970, 1040, 1.3) + G(n, 'tb', table(640, 950, 600)) + pl_fruits(n, 'fr', 640, 885, [('chuoi', 0, 20, .9), ('buoi', 0, -45, .8), ('mangcau', -130, -10, .7), ('sung', -70, 0, .7), ('dua', 130, -10, .7), ('dudu', 75, -20, .7), ('xoai', 0, -110, .75)], 1.2)
    pop(n, 'fr', a + .2, .6, 40); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(24)
def s_ask(n, a, d):
    c = U('kid', 190, 1040, 1.6) + pl_fruits(n, 'fr', 600, 900, [('chuoi', 0, 20, 1.0), ('buoi', 0, -40, .9), ('mangcau', -130, 0, .9), ('sung', 130, 0, .9)], 1.2) + plaque(n, 540, 500, 'MÂM QUẢ NHÀ BẠN?', 1.0, 'pq', 860, 160, 70) + G(n, 'q', txt(880, 760, '?', 220, '#ffd24a'))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'q', a + d * .5, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'yard'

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
