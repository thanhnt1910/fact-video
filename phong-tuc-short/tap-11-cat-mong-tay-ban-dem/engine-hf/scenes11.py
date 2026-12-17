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

# ===== cảnh tập 11: cắt móng tay =====
def hand(n, x, y, s=1.0, tag='hd', glow=False):
    nails=''.join(f'<ellipse cx="{fx}" cy="{fy}" rx="13" ry="18" fill="#fde3d0" stroke="#a8683a" stroke-width="3"/>' for fx,fy in [(-78,-188),(-26,-222),(26,-226),(78,-206),(120,-98)])
    fingers=''.join(f'<rect x="{fx-20}" y="{fy}" width="40" height="{h}" rx="20" fill="#f4c9a4" stroke="#a8683a" stroke-width="5"/>' for fx,fy,h in [(-78,-190,150),(-26,-226,190),(26,-230,196),(78,-210,176)])
    o=f'<g transform="translate({x},{y}) scale({s})">'
    if glow: o+='<circle cx="0" cy="-120" r="230" fill="url(#gGlow)" opacity=".7"/>'
    o+=fingers+'<rect x="-100" y="-80" width="220" height="180" rx="50" fill="#f4c9a4" stroke="#a8683a" stroke-width="5"/><rect x="100" y="-170" width="40" height="120" rx="20" transform="rotate(-24 120 -50)" fill="#f4c9a4" stroke="#a8683a" stroke-width="5"/>'+nails+'</g>'
    return G(n, tag, o)
def scissors(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M0 0 L120 -90 M0 0 L120 90" stroke="#cfd4da" stroke-width="14" stroke-linecap="round"/>'
            '<circle cx="-34" cy="-34" r="26" fill="none" stroke="#c0392b" stroke-width="12"/><circle cx="-34" cy="34" r="26" fill="none" stroke="#c0392b" stroke-width="12"/><circle cx="0" cy="0" r="8" fill="#6a7078"/></g>')
def calendar(n, x, y, s=1.0, tag='cal', marks=()):
    o=f'<g transform="translate({x},{y}) scale({s})"><rect x="-330" y="-300" width="660" height="650" rx="24" fill="#fff3d6" stroke="#6b3a1c" stroke-width="8"/><rect x="-330" y="-300" width="660" height="110" rx="24" fill="#b82a1e" stroke="#6b3a1c" stroke-width="8"/>'
    o+='<text x="0" y="-222" text-anchor="middle" font-size="64" font-weight="900" fill="#fff3d6" font-family="Noto Sans,sans-serif">THÁNG</text>'
    for k in range(30):
        r,c=divmod(k,6); cx=-250+c*100; cy=-120+r*100
        o+=f'<text x="{cx}" y="{cy+16}" text-anchor="middle" font-size="44" font-weight="800" fill="#6b3a1c" font-family="Noto Sans,sans-serif">{k+1}</text>'
    ring=''
    for i,k in enumerate(marks):
        r,c=divmod(k-1,6); ring+=f'<circle class="s{n}_rg" cx="{-250+c*100}" cy="{-120+r*100}" r="40" fill="none" stroke="#d62a1a" stroke-width="9"/>'
    return G(n, tag, o+ring+'</g>')

@shot(0, 1.0)
def s_night_nail(n, a, d):
    c = U('kid', 400, 1040, 1.8) + scissors(560, 700, .8, -10) + '<circle cx="720" cy="520" r="260" fill="url(#gGlow)" opacity=".45"/>'
    cam(n, a, d, 'in', '540 800'); return c, 'inn'
@shot(1, 1.0)
def s_ba_stop(n, a, d):
    c = U('ba', 250, 1040, 1.6) + U('kid', 780, 1040, 1.6) + G(n,'ex',txt(250, 560, '!', 200, '#ffd24a'))
    pop(n,'ex',a+.9,.4,30); cam(n, a, d, 'in', '540 800'); return c, 'inn'
@shot(2, 1.0)
def s_nail_q(n, a, d):
    c = hand(n, 400, 980, 1.5) + G(n,'sc',scissors(740, 760, 1.2, 12)) + G(n,'qq',txt(540, 300, '?', 280, '#ffd24a'))
    js(f"tl.from('#s{n}_qq',{{scale:.2,opacity:0,svgOrigin:'540 260',duration:.45,ease:'back.out(2.5)'}},{a+.4:.2f});tl.to('#s{n}_sc',{{rotation:-8,svgOrigin:'740 760',duration:.35,yoyo:true,repeat:{max(1,int(d/.35))}}},{a+.2:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
@shot(3, 1.0)
def s_why2(n, a, d):
    c = house(n, 540, 1040, 1.7, 0, True) + G(n,'q',txt(540, 440, '?', 300, '#ffd24a'))
    pop(n,'q',a+.3,.5,30); cam(n, a, d, 'in', '540 800'); return c, 'vill'
@shot(4, 1.0)
def s_belief(n, a, d):
    c = hand(n, 540, 1000, 1.7, 'hd', True) + plaque(n, 540, 330, 'NIỀM TIN', 1.1, 'pq', 460, 150, 80)
    pop(n,'pq',a+.4,.5,30); cam(n, a, d, 'in', '540 800'); return c, 'dark'
@shot(5, 1.0)
def s_part_body(n, a, d):
    c = U('kid', 540, 1040, 2.3) + plaque(n, 220, 400, 'TÓC', .9, 'p1', 260, 120, 66) + plaque(n, 860, 560, 'MÓNG', .9, 'p2', 300, 120, 66)
    pop(n,'p1',a+.5,.4,30); pop(n,'p2',a+d*.5,.4,30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(6, 1.0)
def s_tinhkhi(n, a, d):
    sp=''.join(f'<circle class="s{n}_sp" cx="{x}" cy="{y}" r="{r}" fill="#ffe98a"/>' for x,y,r in [(330,640,12),(760,560,16),(640,420,10),(430,420,14),(840,760,10)])
    c = hand(n, 540, 1000, 1.6, 'hd', True) + sp + plaque(n, 540, 300, 'TINH KHÍ', 1.1, 'pq', 460, 150, 78)
    js(f"tl.fromTo('.s{n}_sp',{{opacity:0,y:30}},{{opacity:1,y:-30,duration:.9,stagger:.25,yoyo:true,repeat:{max(1,int(d/1.5))},ease:'sine.inOut'}},{a+.3:.2f});")
    pop(n,'pq',a+.5,.5,30); cam(n, a, d, 'in', '540 800'); return c, 'dark'
@shot(7, 1.0)
def s_moon_q(n, a, d):
    c = '<circle cx="540" cy="620" r="260" fill="url(#gSun)"/><circle cx="540" cy="620" r="170" fill="#fffbe6"/>' + G(n,'q',txt(540, 700, '?', 260, '#8a5a14'))
    pop(n,'q',a+.4,.5,30); cam(n, a, d, 'in', '540 800'); return c, 'night'
@shot(8, 1.0)
def s_yinyang(n, a, d):
    c = '<circle cx="290" cy="620" r="170" fill="#ffb347" stroke="#fff3c4" stroke-width="8"/>' + plaque(n, 290, 330, 'DƯƠNG', .8, 'p1', 340, 130, 64) + '<circle cx="790" cy="620" r="170" fill="#fffbe6" stroke="#bfc8ff" stroke-width="8"/><circle cx="840" cy="590" r="150" fill="#2a2a5a"/>' + plaque(n, 790, 330, 'ÂM', .8, 'p2', 260, 130, 64)
    c = G(n,'sun',c.split('<g transform')[0]) if False else c
    pop(n,'p1',a+.3,.4,30); pop(n,'p2',a+d*.55,.4,30); cam(n, a, d, 'in', '540 800'); return c, 'dark'
@shot(9, 1.0)
def s_nail_dark(n, a, d):
    nailp='<path d="M-60 0 Q0 50 60 0 Q40 -22 0 -26 Q-40 -22 -60 0Z" fill="#fde3d0" stroke="#a8683a" stroke-width="5"/>'
    c = G(n,'nl',f'<g transform="translate(540,420)">{nailp}</g>') + G(n,'gh',U('ghostF',800,1040,1.1,' opacity=".6"'))
    js(f"tl.fromTo('#s{n}_nl',{{y:0}},{{y:560,rotation:40,svgOrigin:'540 420',duration:{d*.6:.2f},ease:'power1.in'}},{a+.3:.2f});tl.fromTo('#s{n}_gh',{{x:120,opacity:0}},{{x:0,opacity:.6,duration:.8}},{a+d*.45:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
@shot(10, 1.0)
def s_seventh(n, a, d):
    c = house(n, 540, 1040, 1.5, 0, True) + G(n,'g1',U('ghostF',200,1040,.9,' opacity=".6"')) + G(n,'g2',U('ghostF',880,1040,.9,' opacity=".6"')) + plaque(n, 540, 330, 'THÁNG BẢY', 1.1, 'pq', 520, 150, 76)
    js(f"tl.fromTo('#s{n}_g1',{{x:-80,opacity:0}},{{x:0,opacity:.6,duration:.8}},{a+.4:.2f});tl.fromTo('#s{n}_g2',{{x:80,opacity:0}},{{x:0,opacity:.6,duration:.8}},{a+.9:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'vill'
@shot(11, 1.0)
def s_dim_lamp(n, a, d):
    c = U('kid', 540, 1040, 1.9) + scissors(300, 700, .8, 20) + U('lampG', 850, 1040, 1.6) + '<circle cx="850" cy="780" r="220" fill="url(#gGlow)" opacity=".5"/>'
    cam(n, a, d, 'in', '540 800'); return c, 'inn'
@shot(12, 1.0)
def s_cal(n, a, d):
    c = calendar(n, 540, 560, 1.25)
    pop(n,'cal',a+.2,.5,40); cam(n, a, d, 'in', '540 700'); return c, 'dark'
@shot(13, 1.0)
def s_cal_red(n, a, d):
    c = calendar(n, 540, 560, 1.25, 'cal', (1,14,15,18,23,28,29,30))
    js(f"tl.from('.s{n}_rg',{{scale:0,opacity:0,transformOrigin:'center center',svgOrigin:'0 0',duration:.3,stagger:{d*.08:.2f}}},{a+.3:.2f});") if False else js(f"tl.from('.s{n}_rg',{{opacity:0,duration:.25,stagger:{max(.2,d*.09):.2f}}},{a+.3:.2f});")
    cam(n, a, d, 'in', '540 700'); return c, 'dark'
@shot(14, 1.0)
def s_newyear(n, a, d):
    c = U('manO', 230, 1040, 1.5) + U('ba', 540, 1040, 1.5) + U('kid', 850, 1040, 1.4) + plaque(n, 540, 400, 'MỒNG MỘT', 1.1, 'pq', 520, 150, 76)
    pop(n,'pq',a+.4,.5,30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(15, 1.0)
def s_keep_still(n, a, d):
    c = U('manO', 300, 1040, 1.7) + U('kid', 760, 1040, 1.6)
    cam(n, a, d, 'hold', '540 800'); return c, 'yard'
@shot(16, 1.0)
def s_many_homes(n, a, d):
    c = house(n, 200, 1040, 1.0, 0, True) + house(n, 540, 1040, 1.0, 1, True) + house(n, 880, 1040, 1.0, 2, True)
    cam(n, a, d, 'in', '540 800'); return c, 'vill'

@shot(17, 1.0)
def s_scale_q2(n, a, d):
    c = '<rect x="526" y="560" width="28" height="480" fill="#8a5a30" stroke="#2a1008" stroke-width="5"/><rect x="400" y="1030" width="280" height="30" rx="8" fill="#6a3a1c" stroke="#2a1008" stroke-width="5"/>'
    bm = '<rect x="140" y="548" width="800" height="24" rx="12" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="5"/>'
    for x in (200, 880): bm += f'<path d="M{x} 570 L{x-90} 760 M{x} 570 L{x+90} 760" stroke="#5a3a0c" stroke-width="5"/><path d="M{x-120} 760 Q{x} 840 {x+120} 760Z" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="5"/>'
    bm += '<text x="200" y="740" text-anchor="middle" font-size="90" font-weight="900" fill="#ffd24a" stroke="#2a1008" stroke-width="8" paint-order="stroke" font-family="Noto Sans,sans-serif">?</text><text x="880" y="740" text-anchor="middle" font-size="90" font-weight="900" fill="#ffd24a" stroke="#2a1008" stroke-width="8" paint-order="stroke" font-family="Noto Sans,sans-serif">?</text>'
    c += G(n, 'bm', bm) + '<circle cx="540" cy="560" r="26" fill="url(#gGold)" stroke="#5a3a0c" stroke-width="5"/>'
    js(f"tl.fromTo('#s{n}_bm',{{rotation:-6,svgOrigin:'540 560'}},{{rotation:6,svgOrigin:'540 560',duration:{max(.8,d*.45):.2f},yoyo:true,repeat:2,ease:'sine.inOut'}},{a+.2:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
@shot(18, 1.0)
def s_ba_look(n, a, d):
    c = U('ba', 330, 1040, 1.7) + U('kid', 780, 1040, 1.6)
    cam(n, a, d, 'in', '540 800'); return c, 'inn'
@shot(19, 1.0)
def s_kid_put(n, a, d):
    c = U('kid', 540, 1040, 2.0) + '<rect x="620" y="1000" width="260" height="40" rx="8" fill="url(#gWood)" stroke="#2a1008" stroke-width="5"/>' + G(n,'sc',scissors(750, 960, .6, 0))
    js(f"tl.from('#s{n}_sc',{{y:-160,opacity:0,duration:.5,ease:'bounce.out'}},{a+d*.4:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'inn'
@shot(20, 1.0)
def s_hug2(n, a, d):
    c = U('manO', 330, 1040, 1.6) + U('ba', 780, 1040, 1.5) + U('kid', 540, 1040, 1.4) + G(n, 'ht', U('heart', 540, 560, 1.4))
    js(f"tl.from('#s{n}_ht',{{scale:.2,opacity:0,svgOrigin:'540 520',duration:.5,ease:'back.out(2.5)'}},{a+.4:.2f});tl.to('#s{n}_ht',{{scale:1.12,svgOrigin:'540 520',duration:.5,yoyo:true,repeat:{max(1,int(d/.5))}}},{a+1.0:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(21, 1.0)
def s_ask_nail(n, a, d):
    c = U('kid', 400, 1040, 1.6) + G(n, 'bb', '<g transform="translate(760,780) scale(2.4)"><use href="#bubbleS" x="0" y="0"/></g>' + txt(760, 700, '?', 150, '#d63a2a'))
    js(f"tl.from('#s{n}_bb',{{scale:.4,opacity:0,svgOrigin:'700 800',duration:.4,ease:'back.out(2)'}},{a+.3:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'yard'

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


PLAN = [(0,1.0,'s_night_nail',0),(1,1.0,'s_ba_stop',0),(2,1.0,'s_nail_q',0),(3,1.0,'s_why2',0),(4,1.0,'s_belief',0),(5,1.0,'s_part_body',0),(6,1.0,'s_tinhkhi',0),(7,1.0,'s_moon_q',0),(8,1.0,'s_yinyang',0),(9,1.0,'s_nail_dark',0),(10,1.0,'s_seventh',0),(11,1.0,'s_dim_lamp',0),(12,1.0,'s_cal',0),(13,1.0,'s_cal_red',0),(14,1.0,'s_newyear',0),(15,1.0,'s_keep_still',0),(16,1.0,'s_many_homes',0),(17,1.0,'s_scale_q2',0),(18,1.0,'s_ba_look',0),(19,1.0,'s_kid_put',0),(20,1.0,'s_hug2',0),(21,1.0,'s_ask_nail',0),(22,1.0,'s_end_comment',0)]
