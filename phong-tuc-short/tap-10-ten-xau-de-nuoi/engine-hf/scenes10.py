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


# ===== cảnh tập 10: tên xấu dễ nuôi =====
def plaque(n, x, y, text, s=1.0, tag='pq', w=300, h=130, size=68):
    return G(n, tag, f'<g transform="translate({x},{y}) scale({s})"><path d="M-60 -{h/2} L-40 -{h/2+60} M60 -{h/2} L40 -{h/2+60}" stroke="#5a3a1c" stroke-width="6" fill="none"/>'
             f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="16" fill="url(#gWood)" stroke="#2a1008" stroke-width="7"/><rect x="{-w/2+10}" y="{-h/2+10}" width="{w-20}" height="{h-20}" rx="10" fill="none" stroke="#e8c88a" stroke-width="3" opacity=".6"/>'
             f'<text x="0" y="{size*.34:.0f}" text-anchor="middle" font-size="{size}" font-weight="900" fill="#fff3d6" stroke="#2a1008" stroke-width="{max(3,size//14)}" paint-order="stroke" font-family="Noto Sans,sans-serif">{text}</text></g>')
def animal(kind, x, y, s=1.0):
    o = f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="4" rx="70" ry="10" fill="#000" opacity=".2"/>'
    ol = '#3a2a22'
    if kind == 'chuot':
        o += f'<path d="M-60 -30 Q-110 -40 -100 -80" stroke="#c8a0a0" stroke-width="8" fill="none" stroke-linecap="round"/><ellipse cx="-4" cy="-40" rx="60" ry="38" fill="#a8a8b4" stroke="{ol}" stroke-width="5"/><circle cx="52" cy="-52" r="28" fill="#a8a8b4" stroke="{ol}" stroke-width="5"/><circle cx="36" cy="-80" r="16" fill="#e8b0b0" stroke="{ol}" stroke-width="4"/><circle cx="62" cy="-82" r="14" fill="#e8b0b0" stroke="{ol}" stroke-width="4"/><circle cx="62" cy="-56" r="4" fill="#111"/><circle cx="80" cy="-48" r="5" fill="#e07a8a"/><path d="M78 -44 l22 -6 M78 -42 l22 4" stroke="{ol}" stroke-width="2"/>'
    if kind == 'heo':
        o += f'<ellipse cx="0" cy="-44" rx="64" ry="44" fill="#f6b0b8" stroke="{ol}" stroke-width="5"/><circle cx="56" cy="-52" r="32" fill="#f6b0b8" stroke="{ol}" stroke-width="5"/><ellipse cx="82" cy="-48" rx="14" ry="12" fill="#f090a0" stroke="{ol}" stroke-width="4"/><path d="M40 -80 l-6 -22 l24 12z" fill="#f090a0" stroke="{ol}" stroke-width="4"/><circle cx="58" cy="-62" r="4" fill="#111"/><path d="M-64 -50 q-22 -10 -10 -26 q10 14 -4 18" stroke="{ol}" stroke-width="4" fill="none"/><rect x="-40" y="-12" width="14" height="18" fill="#f090a0" stroke="{ol}" stroke-width="3"/><rect x="26" y="-12" width="14" height="18" fill="#f090a0" stroke="{ol}" stroke-width="3"/>'
    if kind == 'chon':
        o += f'<path d="M-60 -34 Q-130 -60 -100 -110 Q-70 -70 -50 -56Z" fill="#a8683a" stroke="{ol}" stroke-width="5"/><ellipse cx="-4" cy="-36" rx="66" ry="26" fill="#c88a4a" stroke="{ol}" stroke-width="5"/><circle cx="64" cy="-46" r="24" fill="#d8a060" stroke="{ol}" stroke-width="5"/><path d="M54 -66 l-4 -16 l16 8z M72 -68 l8 -14 l6 16z" fill="#c88a4a" stroke="{ol}" stroke-width="3"/><circle cx="72" cy="-50" r="4" fill="#111"/><circle cx="86" cy="-42" r="4" fill="#222"/>'
    if kind == 'qua':
        o += f'<ellipse cx="0" cy="-52" rx="46" ry="36" fill="#222230" stroke="{ol}" stroke-width="5"/><circle cx="42" cy="-78" r="22" fill="#222230" stroke="{ol}" stroke-width="5"/><path d="M60 -82 l30 6 l-30 10z" fill="#e8a030" stroke="{ol}" stroke-width="4"/><circle cx="48" cy="-84" r="4" fill="#fff"/><path d="M-10 -50 Q-50 -70 -66 -40 Q-30 -34 -10 -50Z" fill="#33334a" stroke="{ol}" stroke-width="4"/><path d="M-10 -18 v18 M10 -18 v18" stroke="#e8a030" stroke-width="5"/>'
    if kind == 'dieu':
        o += f'<path d="M-120 -80 Q-60 -130 0 -60 Q60 -130 120 -80 Q60 -90 0 -40 Q-60 -90 -120 -80Z" fill="#8a5a30" stroke="{ol}" stroke-width="5"/><ellipse cx="0" cy="-54" rx="22" ry="30" fill="#a8703a" stroke="{ol}" stroke-width="5"/><circle cx="0" cy="-92" r="16" fill="#e8dcc0" stroke="{ol}" stroke-width="4"/><path d="M6 -92 l18 6 l-18 4z" fill="#e8a030" stroke="{ol}" stroke-width="3"/><circle cx="-2" cy="-95" r="3" fill="#111"/>'
    if kind == 'co':
        o += f'<ellipse cx="-10" cy="-100" rx="42" ry="30" fill="#fbfbf6" stroke="{ol}" stroke-width="5"/><path d="M20 -110 Q60 -150 46 -190" stroke="{ol}" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M20 -110 Q60 -150 46 -190" stroke="#fbfbf6" stroke-width="9" fill="none" stroke-linecap="round"/><circle cx="48" cy="-194" r="14" fill="#fbfbf6" stroke="{ol}" stroke-width="4"/><path d="M58 -196 l44 6 l-44 10z" fill="#e8c030" stroke="{ol}" stroke-width="4"/><circle cx="50" cy="-198" r="3" fill="#111"/><path d="M-16 -72 v70 M6 -72 v70" stroke="#d8a830" stroke-width="5"/>'
    if kind == 'ga':
        o += f'<ellipse cx="0" cy="-54" rx="48" ry="40" fill="#d85a2a" stroke="{ol}" stroke-width="5"/><circle cx="40" cy="-96" r="24" fill="#e87a3a" stroke="{ol}" stroke-width="5"/><path d="M30 -118 q4 -22 14 -10 q6 -20 14 -2 q8 -8 6 12z" fill="#d82a2a" stroke="{ol}" stroke-width="3"/><path d="M62 -96 l22 6 l-22 8z" fill="#e8c030" stroke="{ol}" stroke-width="3"/><circle cx="46" cy="-100" r="4" fill="#111"/><path d="M-44 -70 Q-84 -110 -70 -60Z" fill="#3a8a5a" stroke="{ol}" stroke-width="4"/><path d="M-10 -16 v16 M10 -16 v16" stroke="#e8a030" stroke-width="5"/>'
    return o + '</g>'
def emo(x, y, kind, r=70):
    o = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd864" stroke="#3a2a22" stroke-width="6"/>'
    ey = y - 10
    o += f'<circle cx="{x-24}" cy="{ey}" r="7" fill="#3a2a22"/><circle cx="{x+24}" cy="{ey}" r="7" fill="#3a2a22"/>'
    if kind == 'vui': o += f'<path d="M{x-28} {y+16} Q{x} {y+50} {x+28} {y+16}Z" fill="#d4584e" stroke="#3a2a22" stroke-width="5"/>'
    if kind == 'buon': o += f'<path d="M{x-24} {y+36} Q{x} {y+16} {x+24} {y+36}" fill="none" stroke="#3a2a22" stroke-width="6" stroke-linecap="round"/><path d="M{x-38} {ey-18} L{x-12} {ey-26} M{x+38} {ey-18} L{x+12} {ey-26}" stroke="#3a2a22" stroke-width="6" stroke-linecap="round"/><path d="M{x-24} {ey+12} q-6 20 0 30" stroke="#6ab0ff" stroke-width="6" fill="none" stroke-linecap="round"/>'
    if kind == 'gian': o += f'<path d="M{x-24} {y+34} Q{x} {y+20} {x+24} {y+34}" fill="none" stroke="#3a2a22" stroke-width="6" stroke-linecap="round"/><path d="M{x-42} {ey-26} L{x-10} {ey-12} M{x+42} {ey-26} L{x+10} {ey-12}" stroke="#a82a1a" stroke-width="8" stroke-linecap="round"/>'
    if kind == 'ghet': o += f'<path d="M{x-24} {y+30} L{x+24} {y+34}" fill="none" stroke="#3a2a22" stroke-width="6" stroke-linecap="round"/><path d="M{x-40} {ey-14} L{x-12} {ey-20} M{x+40} {ey-14} L{x+12} {ey-20}" stroke="#3a2a22" stroke-width="6" stroke-linecap="round"/>'
    return o
def hop(n, tag, a, d, h=22, per=.5):
    js(f"tl.to('#s{n}_{tag}',{{y:-{h},duration:{per/2:.2f},yoyo:true,repeat:{max(1,int(d/per))*2 - 1},ease:'sine.out'}},{a:.2f});")

# 0 Thử nghĩ một đứa bé vừa chào đời... ông nội đặt tên là Chuột
@shot(0, 1.0)
def s_name_yard(n, a, d):
    c = U('manO', 230, 1040, 1.5) + U('ba', 540, 1040, 1.5) + U('manW', 860, 1040, 1.5) + plaque(n, 540, 560, 'CHUỘT', 1.3)
    pop(n, 'pq', a + d * .45, .5, -40)
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
# 1 Chuột ư?
@shot(1, 1.0)
def s_chuot_q(n, a, d):
    c = plaque(n, 540, 640, 'CHUỘT', 1.9) + G(n, 'qq', txt(540, 360, '?', 300, '#ffd24a')) + G(n, 'mo', animal('chuot', 540, 1040, 2.0))
    js(f"tl.from('#s{n}_qq',{{scale:.2,opacity:0,svgOrigin:'540 300',duration:.45,ease:'back.out(2.5)'}},{a+.25:.2f});tl.from('#s{n}_mo',{{y:80,opacity:0,duration:.4}},{a+.4:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
# 2 Thương cháu như thế, mà lại gọi cháu bằng cái tên chẳng ai ưa?
@shot(2, 1.0)
def s_parents_surprise(n, a, d):
    c = U('ba', 230, 1040, 1.5) + U('manW', 540, 1040, 1.5) + U('manO', 860, 1040, 1.5) + G(n, 'q', txt(385, 640, '?', 200, '#ffd24a'))
    pop(n, 'q', a + .7, .4, 20)
    cam(n, a, d, 'hold', '540 800'); return c, 'yard'
# 3 Vì sao nhiều nhà xưa thương con...
@shot(3, 1.0)
def s_why_q(n, a, d):
    c = house(n, 540, 1040, 1.7, 0, True) + U('kid', 540, 1040, 1.5) + G(n, 'q', txt(540, 440, '?', 300, '#ffd24a'))
    pop(n, 'q', a + .3, .5, 30)
    cam(n, a, d, 'in', '540 800'); return c, 'vill'
# 4 Những cái tên như thế không hiếm.
@shot(4, 1.0)
def s_plaque_row(n, a, d):
    c = ''.join(plaque(n, 270 + (k % 2) * 540, 420 + (k // 2) * 230, '…', 1.0, f'pq{k}', 440, 150, 90) for k in range(6))
    for k in range(6): pop(n, f'pq{k}', a + .2 + k * d * .1, .35, 30)
    cam(n, a, d, 'in', '540 700'); return c, 'dark'
# 5 Cu, Hĩm, Tí, Út
@shot(5, 1.0)
def s_names_a(n, a, d):
    c = ''
    for k, (nm, x, y) in enumerate([('Cu', 290, 500), ('Hĩm', 790, 500), ('Tí', 290, 780), ('Út', 790, 780)]):
        c += plaque(n, x, y, nm, 1.25, f'pq{k}', 320, 150, 86); pop(n, f'pq{k}', a + .2 + k * d * .2, .4, 40)
    cam(n, a, d, 'in', '540 700'); return c, 'dark'
# 6 Heo, Quạ, Chồn, Cò
@shot(6, 1.0)
def s_names_b(n, a, d):
    c = ''
    for k, (nm, kd, x, y) in enumerate([('Heo', 'heo', 290, 560), ('Quạ', 'qua', 790, 560), ('Chồn', 'chon', 290, 960), ('Cò', 'co', 790, 960)]):
        c += G(n, f'pq{k}', animal(kd, x, y, 1.15) + plaque(n, x, y - 230 if kd != 'co' else y - 280, nm, .85, f'lb{k}', 300, 130, 74)); pop(n, f'pq{k}', a + .2 + k * d * .2, .4, 40)
    cam(n, a, d, 'in', '540 700'); return c, 'dark'
# 7 Người xưa tin rằng tên con càng xấu thì con càng dễ nuôi.
@shot(7, 1.0)
def s_easy(n, a, d):
    c = U('manO', 200, 1040, 1.5) + U('ba', 880, 1040, 1.5) + U('kid', 540, 1040, 1.4)
    c += G(n, 'bd', '<rect x="250" y="360" width="580" height="150" rx="40" fill="url(#gGold)" stroke="#fff3c4" stroke-width="8"/>' + txt(540, 465, 'DỄ NUÔI', 100, '#8a1c10'))
    js(f"tl.from('#s{n}_bd',{{scale:.4,opacity:0,svgOrigin:'540 440',duration:.5,ease:'back.out(2)'}},{a+.6:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
# 8 quỷ thần để ý thì khó nuôi
@shot(8, 1.0)
def s_ghost_peek(n, a, d):
    c = bed(n, 540, 1010, 0) + G(n, 'gh', U('ghostF', 230, 700, 1.0, ' opacity=".6"')) + '<circle cx="230" cy="560" r="150" fill="#ff5a3a" opacity=".12"/>'
    c += f'<g id="s{n}_eye"><ellipse cx="200" cy="610" rx="12" ry="8" fill="#ff5a3a"/><ellipse cx="260" cy="610" rx="12" ry="8" fill="#ff5a3a"/></g>'
    js(f"tl.fromTo('#s{n}_gh',{{x:-60,opacity:0}},{{x:0,opacity:.6,duration:.9}},{a+.2:.2f});tl.to('#s{n}_gh',{{x:40,y:-16,duration:1.3,yoyo:true,repeat:{max(1,int(d/1.4))},ease:'sine.inOut'}},{a+1.1:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'inn'
# 9 tên đẹp như tấm biển chỉ đường
@shot(9, 1.0)
def s_pretty_sign(n, a, d):
    c = house(n, 780, 1040, 1.6, 0, True) + plaque(n, 780, 460, 'TÊN ĐẸP', 1.1, 'pq', 360, 140, 66)
    c += f'<circle cx="780" cy="460" r="260" fill="url(#gGlow)" opacity=".55" id="s{n}_gl"/><path d="M80 760 L420 760 M360 710 L430 760 L360 810" stroke="#ffd24a" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    c += G(n, 'gh', U('ghostF', 140, 1000, .9, ' opacity=".6"'))
    js(f"tl.to('#s{n}_gl',{{opacity:.15,duration:.5,yoyo:true,repeat:{max(1,int(d/.5))}}},{a:.2f});tl.fromTo('#s{n}_gh',{{x:-100}},{{x:430,duration:{d*.8:.2f},ease:'sine.inOut'}},{a+.3:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'vill'
# 10 tên xấu như tấm màn che, quỷ quay đi
@shot(10, 1.0)
def s_ugly_curtain(n, a, d):
    c = house(n, 780, 1040, 1.6, 0, False) + plaque(n, 780, 460, 'TÊN XẤU', 1.1, 'pq', 360, 140, 66)
    c += G(n, 'cu', '<rect x="640" y="660" width="280" height="380" fill="#8a3a2a" stroke="#2a1008" stroke-width="6" opacity=".92"/>' + ''.join(f'<path d="M{660+k*38} 664 V1036" stroke="#6a2a1a" stroke-width="4"/>' for k in range(7)))
    c += G(n, 'gh', U('ghostF', 520, 1000, .9, ' opacity=".6"'))
    js(f"tl.from('#s{n}_cu',{{y:-380,duration:.5,ease:'bounce.out'}},{a+.3:.2f});tl.to('#s{n}_gh',{{x:-380,opacity:0,duration:{d*.5:.2f},ease:'power1.in'}},{a+d*.45:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'vill'
# 11 lời cầu bình an
@shot(11, 1.0)
def s_peace(n, a, d):
    c = U('ba', 230, 1040, 1.5) + U('manW', 850, 1040, 1.5) + U('kid', 540, 1040, 1.4)
    c += G(n, 'bd', '<rect x="270" y="360" width="540" height="150" rx="40" fill="url(#gGold)" stroke="#fff3c4" stroke-width="8"/>' + txt(540, 465, 'BÌNH AN', 100, '#8a1c10'))
    js(f"tl.from('#s{n}_bd',{{scale:.4,opacity:0,svgOrigin:'540 440',duration:.5,ease:'back.out(2)'}},{a+.4:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
# 12 Cái tên xấu cũng có nhiều kiểu.
@shot(12, 1.0)
def s_kinds(n, a, d):
    c = ''
    for k, (nm, x, y) in enumerate([('Tý', 270, 400), ('Heo', 810, 400), ('Vui', 270, 650), ('Cu', 810, 650), ('Chuột', 270, 900), ('Quạ', 810, 900)]):
        c += plaque(n, x, y, nm, .95, f'pq{k}', 300, 130, 72); pop(n, f'pq{k}', a + .2 + k * d * .1, .35, 30)
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
# 13 năm sinh: Tý, Dậu
@shot(13, 1.0)
def s_zodiac(n, a, d):
    c = G(n, 'a', animal('chuot', 290, 960, 1.7) + plaque(n, 290, 500, 'Tý', 1.1, 'p1', 300, 150, 90)) + G(n, 'b', animal('ga', 790, 960, 1.7) + plaque(n, 790, 500, 'Dậu', 1.1, 'p2', 300, 150, 90))
    pop(n, 'a', a + .3, .5, 40); pop(n, 'b', a + d * .5, .5, 40); hop(n, 'a', a + .9, d * .4); hop(n, 'b', a + d * .5 + .5, d * .4)
    cam(n, a, d, 'hold', '540 800'); return c, 'yard'
# 14 con vật quanh nhà
@shot(14, 1.0)
def s_animals_row(n, a, d):
    c = ''
    for k, (kd, x) in enumerate([('chuot', 130), ('heo', 330), ('chon', 540), ('qua', 740), ('dieu', 840), ('co', 1000)]):
        if k >= 4: continue
        c += G(n, f'an{k}', animal(kd, x, 1040, 1.05))
        pop(n, f'an{k}', a + .2 + k * d * .15, .4, 40)
    c += G(n, 'an4', animal('dieu', 360, 600, .9)) + G(n, 'an5', animal('co', 860, 1040, .85))
    pop(n, 'an4', a + d * .6, .4, -40); pop(n, 'an5', a + d * .75, .4, 40)
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
# 15 cảm xúc: vui buồn giận ghét
@shot(15, 1.0)
def s_feelings(n, a, d):
    c = ''
    for k, (kd, x, y) in enumerate([('vui', 290, 520), ('buon', 790, 520), ('gian', 290, 860), ('ghet', 790, 860)]):
        c += G(n, f'em{k}', emo(x, y, kd, 100)); pop(n, f'em{k}', a + .2 + k * d * .2, .4, 30)
    c += plaque(n, 540, 1050, 'tên lạ tai', .9, 'pq', 460, 130, 60)
    pop(n, 'pq', a + d * .8, .4, 30)
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
# 16 tên ở nhà
@shot(16, 1.0)
def s_home_name(n, a, d):
    c = house(n, 760, 1040, 1.75, 0, True) + plaque(n, 760, 380, 'TÊN Ở NHÀ', .95, 'pq', 400, 130, 56) + U('kid', 250, 1040, 1.6)
    pop(n, 'pq', a + .3, .5, 30)
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
# 17 tên khai sinh một đằng, tên ở nhà một nẻo
@shot(17, 1.0)
def s_two_names(n, a, d):
    paper = '<g transform="translate(290,700)"><rect x="-190" y="-250" width="380" height="500" rx="10" fill="#f6ecc8" stroke="#8a5a34" stroke-width="7"/><path d="M-130 -170 h260 M-130 -110 h260 M-130 -50 h200 M-130 10 h240" stroke="#8a5a34" stroke-width="7" opacity=".5"/><circle cx="90" cy="150" r="52" fill="none" stroke="#c0392b" stroke-width="9"/></g>' + txt(290, 380, 'KHAI SINH', 54, '#8a3a1a')
    c = G(n, 'pa', paper) + plaque(n, 800, 700, 'Tép', 1.2, 'pq', 360, 160, 90) + txt(800, 540, 'Ở NHÀ', 54, '#ffd24a') + U('kid', 800, 1040, 1.2)
    pop(n, 'pa', a + .3, .5, 40); pop(n, 'pq', a + d * .5, .5, 40)
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
# 18 Củ Tỏi
@shot(18, 1.0)
def s_cu_toi(n, a, d):
    toi = '<g transform="translate(790,700)"><path d="M0 -150 Q-14 -120 -10 -100 M0 -150 Q14 -120 10 -100" stroke="#cfc8b0" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M-110 20 Q-120 -90 0 -110 Q120 -90 110 20 Q80 120 0 120 Q-80 120 -110 20Z" fill="#fbf6ea" stroke="#8a7a60" stroke-width="7"/><path d="M-30 -100 Q-60 10 -30 118 M30 -100 Q60 10 30 118" stroke="#d8cfb4" stroke-width="5" fill="none"/></g>'
    c = U('kid', 300, 1040, 1.7) + G(n, 'tt', toi) + plaque(n, 790, 480, 'Củ Tỏi', .9, 'pq', 360, 130, 64) + G(n, 'gh', U('ghostF', 640, 960, .6, ' opacity=".6"'))
    js(f"tl.to('#s{n}_gh',{{x:420,opacity:0,duration:{d*.6:.2f},ease:'power1.in'}},{a+d*.3:.2f});")
    pop(n, 'tt', a + .3, .5, 40)
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
# 19 tên mang ước mơ của cha mẹ
@shot(19, 1.0)
def s_dreams(n, a, d):
    c = U('ba', 230, 1040, 1.5) + U('manW', 540, 1040, 1.5) + U('kid', 870, 1040, 1.4)
    for k, x in enumerate((230, 540)):
        c += G(n, f'b{k}', f'<g transform="translate({x},720) scale(1.5)"><use href="#bubbleS" x="0" y="0"/></g>' + f'<path d="M{x} 640 l12 28 l30 4 l-22 20 l6 30 l-26 -16 l-26 16 l6 -30 l-22 -20 l30 -4z" fill="#ffd24a" stroke="#8a5a14" stroke-width="4"/>')
        pop(n, f'b{k}', a + .3 + k * d * .25, .4, 30)
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
# 20 đi học bị trêu
@shot(20, 1.0)
def s_school_tease(n, a, d):
    c = U('kid', 200, 1040, 1.6) + U('kid', 700, 1040, 1.5) + U('kid', 920, 1040, 1.5)
    c += plaque(n, 200, 620, 'Chuột', .6, 'pq', 300, 130, 70)
    cam(n, a, d, 'hold', '540 800'); return c, 'yard'
# 21 Hai nỗi lo ấy, nỗi lo nào cũng có cái lý
@shot(21, 1.0)
def s_scale2(n, a, d):
    c = '<rect x="526" y="560" width="28" height="480" fill="#8a5a30" stroke="#2a1008" stroke-width="5"/><rect x="400" y="1030" width="280" height="30" rx="8" fill="#6a3a1c" stroke="#2a1008" stroke-width="5"/>'
    bm = '<rect x="140" y="548" width="800" height="24" rx="12" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="5"/>'
    for x in (200, 880): bm += f'<path d="M{x} 570 L{x-90} 760 M{x} 570 L{x+90} 760" stroke="#5a3a0c" stroke-width="5"/><path d="M{x-120} 760 Q{x} 840 {x+120} 760Z" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="5"/>'
    bm += U('ghostF', 200, 760, .3, ' opacity=".8"') + U('kid', 880, 760, .4)
    c += G(n, 'bm', bm) + '<circle cx="540" cy="560" r="26" fill="url(#gGold)" stroke="#5a3a0c" stroke-width="5"/>'
    js(f"tl.fromTo('#s{n}_bm',{{rotation:-6,svgOrigin:'540 560'}},{{rotation:6,svgOrigin:'540 560',duration:{max(.8,d*.45):.2f},yoyo:true,repeat:2,ease:'sine.inOut'}},{a+.2:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
# 22 lo cho đứa trẻ yên ổn lúc còn bé
@shot(22, 1.0)
def s_baby_sleep(n, a, d):
    c = bed(n, 540, 1010, 0) + ''.join(f'<text class="s{n}_z" x="{x}" y="{y}" font-size="{sz}" font-weight="900" fill="#cfe0ff" font-family="Noto Sans,sans-serif" opacity="0">z</text>' for x, y, sz in [(400, 780, 60), (440, 720, 80)])
    js(f"tl.fromTo('.s{n}_z',{{opacity:0,y:30}},{{opacity:.85,y:-30,duration:1.3,stagger:.4,repeat:{max(1,int(d/1.8))},ease:'sine.out'}},{a+.2:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'inn'
# 23 lo cho đứa trẻ tự tin lúc lớn lên
@shot(23, 1.0)
def s_confident(n, a, d):
    c = U('kid', 540, 1040, 2.0) + '<circle cx="860" cy="360" r="120" fill="url(#gSun)"/><circle cx="860" cy="360" r="50" fill="#fffbe6"/>'
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
# 25 ông ôm bé: lòng thương con
@shot(25, 1.0)
def s_hug(n, a, d):
    c = U('manO', 400, 1040, 1.7) + U('kid', 700, 1040, 1.5) + G(n, 'ht', U('heart', 540, 560, 1.4))
    js(f"tl.from('#s{n}_ht',{{scale:.2,opacity:0,svgOrigin:'540 520',duration:.5,ease:'back.out(2.5)'}},{a+.4:.2f});tl.to('#s{n}_ht',{{scale:1.12,svgOrigin:'540 520',duration:.5,yoyo:true,repeat:{max(1,int(d/.5))}}},{a+1.0:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
# 26 Bạn có tên ở nhà không?
@shot(26, 1.0)
def s_ask_home(n, a, d):
    c = house(n, 540, 1040, 1.7, 0, True) + plaque(n, 540, 400, '?', 1.0, 'pq', 220, 160, 110)
    pop(n, 'pq', a + .3, .5, 30)
    cam(n, a, d, 'in', '540 800'); return c, 'vill'
# 27 Tên ấy có nghĩa là gì?
@shot(27, 1.0)
def s_ask_meaning(n, a, d):
    c = U('kid', 400, 1040, 1.6) + G(n, 'bb', '<g transform="translate(760,780) scale(2.4)"><use href="#bubbleS" x="0" y="0"/></g>' + txt(760, 700, '?', 150, '#d63a2a'))
    js(f"tl.from('#s{n}_bb',{{scale:.4,opacity:0,svgOrigin:'700 800',duration:.4,ease:'back.out(2)'}},{a+.3:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'yard'

@shot(24, 1.0)
def s_scale_q(n, a, d):
    c = '<rect x="526" y="560" width="28" height="480" fill="#8a5a30" stroke="#2a1008" stroke-width="5"/><rect x="400" y="1030" width="280" height="30" rx="8" fill="#6a3a1c" stroke="#2a1008" stroke-width="5"/>'
    bm = '<rect x="140" y="548" width="800" height="24" rx="12" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="5"/>'
    for x in (200, 880): bm += f'<path d="M{x} 570 L{x-90} 760 M{x} 570 L{x+90} 760" stroke="#5a3a0c" stroke-width="5"/><path d="M{x-120} 760 Q{x} 840 {x+120} 760Z" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="5"/>' + txt(x, 700, '?', 130, '#fff3d6')
    c += G(n, 'bm', bm) + '<circle cx="540" cy="560" r="26" fill="url(#gGold)" stroke="#5a3a0c" stroke-width="5"/>'
    js(f"tl.fromTo('#s{n}_bm',{{rotation:-7,svgOrigin:'540 560'}},{{rotation:7,svgOrigin:'540 560',duration:{max(.8,d*.45):.2f},yoyo:true,repeat:{2},ease:'sine.inOut'}},{a+.2:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
@shot(28, 1.0)
def s_end_comment(n, a, d):
    c = U('manO', 540, 1040, 1.3)
    c += f'<g id="s{n}_bb"><rect x="190" y="500" width="700" height="190" rx="50" fill="#fff3d6" stroke="#6b3a1c" stroke-width="8"/><polygon points="500,688 560,688 520,760" fill="#fff3d6" stroke="#6b3a1c" stroke-width="8"/><rect x="496" y="682" width="70" height="14" fill="#fff3d6"/>'
    c += '<text x="540" y="615" text-anchor="middle" font-size="86" font-weight="900" fill="#4a1814" font-family="Noto Sans,sans-serif">Bình luận nhé!</text></g>'
    js(f"tl.from('#s{n}_bb',{{scale:.5,opacity:0,svgOrigin:'540 740',duration:.5,ease:'back.out(2)'}},{a+.4:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'yard_night'

PLAN = [(0, 1.0, 's_vill_night', 0), (1, 1.0, 's_whistle_wave', 0), (2, 1.0, 's_windows_light', 0), (3, 1.0, 's_q_shiver', 0), (4, 1.0, 's_warn_kid', 0),
 (5, 1.0, 's_four_boxes', 0), (6, 1.0, 's_fear1', 0), (7, 1.0, 's_ghosts_night', 0), (8, 1.0, 's_call_in', 0), (9, 1.0, 's_sick', 0),
 (10, 1.0, 's_fear2', 0), (11, 1.0, 's_snake_come', 0), (12, 1.0, 's_low_roof', 0), (13, 1.0, 's_fear3', 0), (14, 1.0, 's_signal', 0),
 (15, 1.0, 's_no_phone', 0), (15, 1.2, 's_alert', 0), (16, 1.0, 's_fear4', 0), (17, 1.0, 's_quiet_far', 0),
 (18, 1.2, 's_wall_cross', 0), (18, 1.0, 's_baby_wake', 0), (19, 1.0, 's_dont_noise', 0), (20, 1.0, 's_ghost_warn', 0), (21, 1.0, 's_generations', 0),
 (22, 1.0, 's_couplet', 0), (23, 1.0, 's_two_houses', 0), (24, 1.0, 's_scale', 0), (25, 1.0, 's_final_wave', 0), (26, 1.0, 's_ask_house', 0),
 (27, 1.0, 's_ask_elders', 0), (28, 1.0, 's_end_comment', 0)]
def peeled(f): return f


PLAN = [(0,1.0,'s_name_yard',0),(1,1.0,'s_chuot_q',0),(2,1.0,'s_parents_surprise',0),(3,1.0,'s_why_q',0),(4,1.0,'s_plaque_row',0),(5,1.0,'s_names_a',0),(6,1.0,'s_names_b',0),(7,1.0,'s_easy',0),
 (8,1.0,'s_ghost_peek',0),(9,1.0,'s_pretty_sign',0),(10,1.0,'s_ugly_curtain',0),(11,1.0,'s_peace',0),(12,1.0,'s_kinds',0),(13,1.0,'s_zodiac',0),(14,1.0,'s_animals_row',0),(15,1.0,'s_feelings',0),
 (16,1.0,'s_home_name',0),(17,1.0,'s_two_names',0),(18,1.0,'s_cu_toi',0),(19,1.0,'s_dreams',0),(20,1.0,'s_school_tease',0),(21,1.0,'s_scale2',0),(22,1.0,'s_baby_sleep',0),(23,1.0,'s_confident',0),
 (24,1.0,'s_scale_q',0),(25,1.0,'s_hug',0),(26,1.0,'s_ask_home',0),(27,1.0,'s_ask_meaning',0),(28,1.0,'s_end_comment',0)]
def peeled(f): return f
