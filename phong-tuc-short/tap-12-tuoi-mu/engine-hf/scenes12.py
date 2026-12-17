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

@shot(0, 1.0)
def s_birth(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('manW', 830, 1040, 1.5) + G(n,'bb',baby(540, 840, 1.0)) + plaque(n, 540, 540, '29 TẾT', 1.2, 'pq', 440, 150, 84)
    pop(n,'pq',a+.5,.5,30); pop(n,'bb',a+.2,.5,40); cam(n, a, d, 'in', '540 800'); return c, 'inn'
@shot(1, 1.0)
def s_two_years(n, a, d):
    c = G(n,'bs',burst(540,520,330,14,'x')) + G(n,'bb',baby(540, 1000, 1.3)) + plaque(n, 540, 520, 'HAI TUỔI!', 1.2, 'pq', 520, 160, 90)
    js(f"tl.from('#s{n}_bs',{{scale:.2,opacity:0,svgOrigin:'540 560',duration:.5,ease:'back.out(2)'}},{a+d*.45:.2f});")
    pop(n,'pq',a+d*.45,.5,30); cam(n, a, d, 'in', '540 800'); return c, 'dark'
@shot(2, 1.0)
def s_wonder(n, a, d):
    c = U('ba', 280, 1040, 1.6) + U('manO', 800, 1040, 1.6) + G(n,'q',txt(540, 600, '?', 300, '#ffd24a'))
    pop(n,'q',a+.4,.5,30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(3, 1.0)
def s_why_one(n, a, d):
    c = G(n,'bb',baby(540, 960, 1.4)) + plaque(n, 540, 330, '1', 1.3, 'pq', 240, 200, 150) + G(n,'q',txt(780, 420, '?', 220, '#ffd24a'))
    pop(n,'pq',a+.3,.5,30); pop(n,'q',a+d*.5,.4,30); cam(n, a, d, 'in', '540 800'); return c, 'dark'
@shot(4, 1.0)
def s_nine(n, a, d):
    c = '<circle cx="540" cy="780" r="300" fill="url(#gGlow)" opacity=".8"/><circle cx="540" cy="780" r="250" fill="#f6b8a0" stroke="#a8683a" stroke-width="7" opacity=".9"/>' + G(n,'bb',baby(540, 780, .8)) + plaque(n, 540, 300, '9 THÁNG 10 NGÀY', .95, 'pq', 620, 150, 66)
    js(f"tl.fromTo('#s{n}_bb',{{scale:.94,svgOrigin:'540 780'}},{{scale:1.06,svgOrigin:'540 780',duration:.9,yoyo:true,repeat:{max(1,int(d/.9))},ease:'sine.inOut'}},{a+.2:.2f});")
    pop(n,'pq',a+.4,.5,30); cam(n, a, d, 'in', '540 800'); return c, 'dark'
@shot(5, 1.0)
def s_nearly_year(n, a, d):
    cells=''.join(f'<rect class="s{n}_m" x="{140+(k%4)*200}" y="{420+(k//4)*180}" width="170" height="140" rx="16" fill="{"#e8a830" if k<10 else "#4a3a30"}" stroke="#fff3c4" stroke-width="5"/><text x="{225+(k%4)*200}" y="{515+(k//4)*180}" text-anchor="middle" font-size="64" font-weight="900" fill="#fff3d6" font-family="Noto Sans,sans-serif">{k+1}</text>' for k in range(12))
    c = cells + plaque(n, 540, 280, 'GẦN MỘT NĂM', 1.0, 'pq', 600, 140, 70)
    js(f"tl.from('.s{n}_m',{{opacity:0,y:20,duration:.2,stagger:{max(.1,d*.05):.2f}}},{a+.3:.2f});")
    pop(n,'pq',a+.2,.4,30); cam(n, a, d, 'in', '540 800'); return c, 'dark'
@shot(6, 1.0)
def s_not_zero(n, a, d):
    c = G(n,'bb',baby(540, 960, 1.2)) + G(n,'z',txt(540, 560, '0', 360, '#fff3d6') + '<path d="M300 400 L780 700" stroke="#d62a1a" stroke-width="30" stroke-linecap="round"/>')
    pop(n,'z',a+.3,.5,30); cam(n, a, d, 'in', '540 800'); return c, 'dark'
@shot(7, 1.0)
def s_grow(n, a, d):
    c = G(n,'bb',baby(540, 960, 1.0)) + plaque(n, 540, 330, '1 TUỔI', 1.2, 'pq', 480, 160, 90) + '<circle cx="540" cy="330" r="300" fill="url(#gGlow)" opacity=".6"/>'
    js(f"tl.fromTo('#s{n}_bb',{{scale:.8,svgOrigin:'540 960'}},{{scale:1.15,svgOrigin:'540 960',duration:{d*.8:.2f},ease:'sine.inOut'}},{a+.1:.2f});")
    pop(n,'pq',a+.5,.5,30); cam(n, a, d, 'in', '540 800'); return c, 'dark'
@shot(8, 1.0)
def s_names3(n, a, d):
    c = plaque(n, 540, 420, 'TUỔI MỤ', 1.2, 'p1', 520, 150, 84) + plaque(n, 540, 700, 'TUỔI TA', 1.2, 'p2', 520, 150, 84) + plaque(n, 540, 980, 'TUỔI ÂM', 1.2, 'p3', 520, 150, 84)
    for k in range(3): pop(n,f'p{k+1}',a+.3+k*d*.25,.4,40)
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
@shot(9, 1.0)
def s_cung_mu(n, a, d):
    c = U('altarT', 540, 880, 1.2) + U('bowlG', 380, 880, 1.2) + U('lampG', 700, 880, 1.2) + U('ba', 540, 1040, 1.6) + '<circle cx="540" cy="700" r="320" fill="url(#gGlow)" opacity=".4"/>'
    cam(n, a, d, 'in', '540 800'); return c, 'room'
@shot(10, 1.0)
def s_not_mu(n, a, d):
    c = U('ba', 330, 1040, 1.7) + plaque(n, 760, 560, 'TÍN NGƯỠNG', 1.0, 'pq', 460, 140, 62) + '<path d="M640 760 L880 900 M880 760 L640 900" stroke="#d62a1a" stroke-width="22" stroke-linecap="round" opacity="0"/>'
    pop(n,'pq',a+.4,.5,30); cam(n, a, d, 'in', '540 800'); return c, 'room'
@shot(11, 1.0)
def s_tet_q(n, a, d):
    c = house(n, 540, 1040, 1.7, 0, True) + plaque(n, 540, 330, 'TẾT', 1.3, 'pq', 300, 170, 110) + G(n,'q',txt(820, 520, '?', 240, '#ffd24a'))
    pop(n,'pq',a+.2,.5,30); pop(n,'q',a+.7,.4,30); cam(n, a, d, 'in', '540 800'); return c, 'vill'
@shot(12, 1.0)
def s_giao_thua(n, a, d):
    fw=burst(250,330,170,12,'x')+burst(830,260,200,14,'y')
    c = G(n,'fw',fw) + U('manO', 200, 1040, 1.4) + U('ba', 450, 1040, 1.4) + U('manW', 700, 1040, 1.4) + U('kid', 900, 1040, 1.3)
    for k,x in enumerate((200,450,700,900)):
        c += G(n,f'p{k}', txt(x, 560, '+1', 90, '#ffd24a')); pop(n,f'p{k}',a+.6+k*.35,.4,40)
    js(f"tl.from('#s{n}_fw',{{scale:.2,opacity:0,svgOrigin:'540 300',duration:.6,ease:'back.out(2)'}},{a+.2:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'yard_night'
@shot(13, 1.0)
def s_all_add(n, a, d):
    c = U('manO', 200, 1040, 1.4) + U('ba', 450, 1040, 1.4) + U('manW', 700, 1040, 1.4) + U('kid', 900, 1040, 1.3) + plaque(n, 540, 400, 'ĐẦU NĂM', 1.2, 'pq', 520, 150, 80)
    pop(n,'pq',a+.4,.5,30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(14, 1.0)
def s_use_q(n, a, d):
    c = house(n, 540, 1040, 1.7, 0, True) + G(n,'q',txt(540, 440, '?', 300, '#ffd24a'))
    pop(n,'q',a+.3,.5,30); cam(n, a, d, 'in', '540 800'); return c, 'vill'
@shot(15, 1.0)
def s_build_star(n, a, d):
    star='<path d="M0 -70 l20 46 l50 6 l-38 34 l12 50 l-44 -26 l-44 26 l12 -50 l-38 -34 l50 -6z" fill="#ffd24a" stroke="#8a5a14" stroke-width="5"/>'
    c = house(n, 300, 1040, 1.3, 0, True) + plaque(n, 300, 480, 'LÀM NHÀ', .9, 'p1', 420, 130, 62) + G(n,'st',f'<g transform="translate(780,820) scale(1.8)">{star}</g>') + plaque(n, 780, 480, 'SAO HẠN', .9, 'p2', 420, 130, 62)
    pop(n,'p1',a+.3,.4,30); pop(n,'st',a+d*.45,.5,30); pop(n,'p2',a+d*.45,.4,30); cam(n, a, d, 'in', '540 800'); return c, 'vill'
@shot(16, 1.0)
def s_school(n, a, d):
    c = U('kid', 400, 1040, 2.0) + plaque(n, 730, 600, 'TUỔI DƯƠNG', .9, 'pq', 500, 140, 60) + '<g transform="translate(800,860)"><rect x="-120" y="-130" width="240" height="260" rx="10" fill="#f6ecc8" stroke="#8a5a34" stroke-width="6"/><path d="M-80 -80 h160 M-80 -30 h160 M-80 20 h110" stroke="#8a5a34" stroke-width="6" opacity=".5"/></g>'
    pop(n,'pq',a+.4,.5,30); cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(17, 1.0)
def s_two_ages(n, a, d):
    c = house(n, 540, 1040, 1.3, 0, True) + plaque(n, 220, 420, 'TUỔI MỤ', .85, 'p1', 380, 130, 58) + plaque(n, 860, 420, 'TUỔI DƯƠNG', .85, 'p2', 400, 130, 52) + U('ba', 240, 1040, 1.3) + U('kid', 860, 1040, 1.2)
    pop(n,'p1',a+.3,.4,30); pop(n,'p2',a+d*.4,.4,30); cam(n, a, d, 'in', '540 800'); return c, 'vill'
@shot(18, 1.0)
def s_scale3(n, a, d):
    c = '<rect x="526" y="560" width="28" height="480" fill="#8a5a30" stroke="#2a1008" stroke-width="5"/><rect x="400" y="1030" width="280" height="30" rx="8" fill="#6a3a1c" stroke="#2a1008" stroke-width="5"/>'
    bm = '<rect x="140" y="548" width="800" height="24" rx="12" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="5"/>'
    for x,t in ((200,'MỤ'),(880,'DƯƠNG')): bm += f'<path d="M{x} 570 L{x-90} 760 M{x} 570 L{x+90} 760" stroke="#5a3a0c" stroke-width="5"/><path d="M{x-120} 760 Q{x} 840 {x+120} 760Z" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="5"/><text x="{x}" y="740" text-anchor="middle" font-size="64" font-weight="900" fill="#fff3d6" stroke="#2a1008" stroke-width="7" paint-order="stroke" font-family="Noto Sans,sans-serif">{t}</text>'
    c += G(n,'bm',bm) + '<circle cx="540" cy="560" r="26" fill="url(#gGold)" stroke="#5a3a0c" stroke-width="5"/>'
    js(f"tl.fromTo('#s{n}_bm',{{rotation:-5,svgOrigin:'540 560'}},{{rotation:5,svgOrigin:'540 560',duration:{max(.8,d*.45):.2f},yoyo:true,repeat:2,ease:'sine.inOut'}},{a+.2:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
@shot(19, 1.0)
def s_paper(n, a, d):
    paper = '<g transform="translate(540,700)"><rect x="-240" y="-320" width="480" height="640" rx="12" fill="#f6ecc8" stroke="#8a5a34" stroke-width="7"/><path d="M-170 -220 h340 M-170 -150 h340 M-170 -80 h340 M-170 -10 h260" stroke="#8a5a34" stroke-width="8" opacity=".5"/><circle cx="110" cy="200" r="64" fill="none" stroke="#c0392b" stroke-width="10"/></g>'
    c = G(n,'pa',paper) + plaque(n, 540, 260, 'NGÀY THÁNG', .9, 'pq', 520, 130, 60)
    pop(n,'pa',a+.2,.5,40); pop(n,'pq',a+.5,.4,30); cam(n, a, d, 'in', '540 800'); return c, 'dark'
@shot(20, 1.0)
def s_womb(n, a, d):
    c = '<circle cx="540" cy="760" r="320" fill="url(#gGlow)" opacity=".8"/><circle cx="540" cy="760" r="270" fill="#f6b8a0" stroke="#a8683a" stroke-width="7"/>' + G(n,'bb',baby(540, 760, .85)) + G(n,'ht',U('heart', 540, 330, 1.2))
    js(f"tl.from('#s{n}_ht',{{scale:.2,opacity:0,svgOrigin:'540 300',duration:.5,ease:'back.out(2.5)'}},{a+.5:.2f});tl.fromTo('#s{n}_bb',{{scale:.95,svgOrigin:'540 760'}},{{scale:1.05,svgOrigin:'540 760',duration:.9,yoyo:true,repeat:{max(1,int(d/.9))},ease:'sine.inOut'}},{a+.2:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
@shot(21, 1.0)
def s_precious(n, a, d):
    c = U('manO', 300, 1040, 1.6) + U('ba', 780, 1040, 1.5) + G(n,'bb',baby(540, 860, .8)) + G(n, 'ht', U('heart', 540, 520, 1.4))
    js(f"tl.from('#s{n}_ht',{{scale:.2,opacity:0,svgOrigin:'540 500',duration:.5,ease:'back.out(2.5)'}},{a+.4:.2f});tl.to('#s{n}_ht',{{scale:1.12,svgOrigin:'540 500',duration:.5,yoyo:true,repeat:{max(1,int(d/.5))}}},{a+1.0:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(22, 1.0)
def s_ask1(n, a, d):
    c = U('kid', 400, 1040, 1.6) + G(n, 'bb', '<g transform="translate(760,780) scale(2.4)"><use href="#bubbleS" x="0" y="0"/></g>' + txt(760, 700, '?', 150, '#d63a2a'))
    js(f"tl.from('#s{n}_bb',{{scale:.4,opacity:0,svgOrigin:'700 800',duration:.4,ease:'back.out(2)'}},{a+.3:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
@shot(23, 1.0)
def s_ask2(n, a, d):
    c = U('manO', 400, 1040, 1.6) + G(n, 'bb', '<g transform="translate(760,780) scale(2.4)"><use href="#bubbleS" x="0" y="0"/></g>' + txt(760, 700, '…?', 120, '#d63a2a'))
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


PLAN = [(0,1.0,'s_birth',0),(1,1.0,'s_two_years',0),(2,1.0,'s_wonder',0),(3,1.0,'s_why_one',0),(4,1.0,'s_nine',0),(5,1.0,'s_nearly_year',0),(6,1.0,'s_not_zero',0),(7,1.0,'s_grow',0),(8,1.0,'s_names3',0),(9,1.0,'s_cung_mu',0),(10,1.0,'s_not_mu',0),(11,1.0,'s_tet_q',0),(12,1.0,'s_giao_thua',0),(13,1.0,'s_all_add',0),(14,1.0,'s_use_q',0),(15,1.0,'s_build_star',0),(16,1.0,'s_school',0),(17,1.0,'s_two_ages',0),(18,1.0,'s_scale3',0),(19,1.0,'s_paper',0),(20,1.0,'s_womb',0),(21,1.0,'s_precious',0),(22,1.0,'s_ask1',0),(23,1.0,'s_ask2',0),(24,1.0,'s_end_comment',0)]
