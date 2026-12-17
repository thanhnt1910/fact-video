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
    o = f'<polygon points="{x-170*s},{y-150*s} {x},{y-290*s} {x+170*s},{y-150*s}" fill="#4a3624" stroke="#1a0e08" stroke-width="5"/>'
    o += f'<rect x="{x-130*s}" y="{y-150*s}" width="{260*s}" height="{150*s}" fill="#7a6048" stroke="#1a0e08" stroke-width="5"/>'
    for j in range(5): o += f'<path d="M{x-130*s+j*65*s} {y-150*s} V{y}" stroke="#5a4430" stroke-width="3" opacity=".7"/>'
    o += f'<rect x="{x-92*s}" y="{y-104*s}" width="{54*s}" height="{104*s}" fill="#2a1a10" stroke="#1a0e08" stroke-width="4"/>'
    o += f'<circle id="s{n}_wg{k}" cx="{x+60*s}" cy="{y-84*s}" r="{110*s}" fill="url(#gGlow)" opacity="{.9 if lit else 0}"/>'
    o += f'<rect id="s{n}_wn{k}" x="{x+30*s}" y="{y-112*s}" width="{62*s}" height="{54*s}" fill="#ffd488" stroke="#1a0e08" stroke-width="4" opacity="{.95 if lit else .1}"/>'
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

# 0 Thử nghĩ một đêm ở xóm quê xưa, cả xóm đã ngủ.
@shot(0, 1.0)
def s_vill_night(n, a, d):
    c = ''.join(house(n, x, 1040, 1.0, k) for k, x in enumerate((190, 560, 910)))
    c += ''.join(f'<text class="s{n}_z" x="{x}" y="{y}" font-size="{sz}" font-weight="900" fill="#cfe0ff" font-family="Noto Sans,sans-serif" opacity="0">z</text>' for x, y, sz in [(250, 700, 54), (290, 650, 74), (620, 640, 54), (660, 590, 74), (960, 700, 54)])
    js(f"tl.fromTo('.s{n}_z',{{opacity:0,y:30}},{{opacity:.85,y:-30,duration:1.3,stagger:.35,repeat:{max(1, int(d / 1.8))},ease:'sine.out'}},{a+.2:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'vill'
# 1 Bỗng có một tiếng huýt sáo.
@shot(1, 1.0)
def s_whistle_wave(n, a, d):
    c = ''.join(house(n, x, 1040, 1.0, k) for k, x in enumerate((190, 560, 910)))
    c += rings(n, 960, 760, a + .3, d, '#bfe0ff', 3, 'rg', 120, 10) + G(n, 'fu', txt(700, 520, 'FIU!', 150, '#ffd24a'))
    js(f"tl.from('#s{n}_fu',{{scale:.3,opacity:0,svgOrigin:'700 520',duration:.35,ease:'back.out(3)'}},{a+.3:.2f});")
    cam(n, a, d, 'panL', '540 800'); return c, 'vill'
# 2 Chỉ một tiếng thôi, mà nhiều nhà trở mình tỉnh giấc.
@shot(2, 1.0)
def s_windows_light(n, a, d):
    c = ''.join(house(n, x, 1040, 1.0, k) for k, x in enumerate((190, 560, 910)))
    c += rings(n, 540, 700, a, d, '#bfe0ff', 2, 'rg', 100, 8)
    for k in range(3): light(n, k, a + .5 + k * d * .22)
    cam(n, a, d, 'out', '540 800'); return c, 'vill'
# 3 Vì sao một tiếng huýt lại khiến người ta rùng mình đến vậy?
@shot(3, 1.0)
def s_q_shiver(n, a, d):
    c = bed(n, 290, 1010, 0) + U('manO', 720, 1040, 1.5) + G(n, 'q', txt(700, 520, '?', 300, '#ffd24a'))
    js(f"tl.from('#s{n}_q',{{scale:.2,opacity:0,svgOrigin:'700 450',duration:.5,ease:'back.out(2.5)'}},{a+.4:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'inn'
# 4 Nhiều nhà Việt vẫn dặn con cháu, ban đêm đừng huýt sáo.
@shot(4, 1.0)
def s_warn_kid(n, a, d):
    c = U('manO', 230, 1040, 1.45) + U('kid', 840, 1040, 1.6) + mouthsign(n, 540, 520)
    js(f"tl.from('#s{n}_ms',{{scale:.3,opacity:0,svgOrigin:'540 520',duration:.5,ease:'back.out(2)'}},{a+.9:.2f});")
    cam(n, a, d, 'hold', '540 800'); return c, 'yard_night'
# 5 Nghe thì nhỏ, mà lời dặn ấy gói đến bốn nỗi sợ.
@shot(5, 1.0)
def s_four_boxes(n, a, d):
    c = ''
    for k, (x, y) in enumerate([(330, 560), (750, 560), (330, 880), (750, 880)]):
        c += fearbox(n, x, y, k + 1, 1.15)
        pop(n, f'bx{k+1}', a + .4 + k * d * .17, .4, 40)
    cam(n, a, d, 'in', '540 720'); return c, 'dark'
# 6 Nỗi sợ thứ nhất là sợ thứ không nhìn thấy.
@shot(6, 1.0)
def s_fear1(n, a, d):
    c = badge(n, 1) + G(n, 'gh', U('ghostF', 540, 1100, 2.0, ' opacity=".5"')) + '<circle cx="540" cy="760" r="400" fill="url(#gGlow)" opacity=".25"/>'
    js(f"tl.from('#s{n}_bd',{{scale:.3,opacity:0,svgOrigin:'540 330',duration:.45,ease:'back.out(2)'}},{a+.1:.2f});tl.fromTo('#s{n}_gh',{{opacity:0}},{{opacity:.6,duration:{d*.6:.2f}}},{a+.3:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
# 7 Người xưa tin rằng đêm là lúc ma tà đi lại.
@shot(7, 1.0)
def s_ghosts_night(n, a, d):
    c = ''.join(house(n, x, 1040, 1.0, k) for k, x in enumerate((190, 560, 910)))
    for k, (x, y, s) in enumerate([(260, 880, .8), (620, 820, 1.0), (900, 900, .7)]):
        c += G(n, f'g{k}', U('ghostF', x, y, s, ' opacity=".6"'))
        js(f"tl.to('#s{n}_g{k}',{{x:{70 if k%2==0 else -70},y:-24,duration:{1.4+.3*k:.2f},yoyo:true,repeat:{max(1,int(d/1.6))},ease:'sine.inOut'}},{a:.2f});")
    cam(n, a, d, 'panR', '540 800'); return c, 'vill'
# 8 Tiếng huýt nghe như tiếng gọi, và gọi thì chúng sẽ vào nhà.
@shot(8, 1.0)
def s_call_in(n, a, d):
    c = house(n, 790, 1040, 1.25, 0) + U('manO', 200, 1040, 1.4)
    c += rings(n, 255, 720, a + .3, d * .7, '#bfe0ff', 3, 'rg', 90, 8)
    c += G(n, 'gh', U('ghostF', 470, 930, .85, ' opacity=".65"'))
    js(f"tl.fromTo('#s{n}_gh',{{x:0,opacity:.65}},{{x:230,opacity:0,duration:{d*.45:.2f},ease:'power1.in'}},{a+d*.45:.2f});")
    light(n, 0, a + d * .8)
    cam(n, a, d, 'in', '540 800'); return c, 'vill'
# 9 Họ tin rằng khi ấy trong nhà sẽ có người đau ốm, làm ăn khó khăn.
@shot(9, 1.0)
def s_sick(n, a, d):
    c = bed(n, 540, 1010, 0) + U('kid', 180, 1040, 1.5) + U('manW', 900, 1040, 1.4) + G(n, 'gh', U('ghostF', 540, 760, 1.0, ' opacity=".5"'))
    js(f"tl.to('#s{n}_gh',{{y:-30,duration:1.3,yoyo:true,repeat:{max(1,int(d/1.3))},ease:'sine.inOut'}},{a:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'inn'
# 10 Nỗi sợ thứ hai là sợ rắn.
@shot(10, 1.0)
def s_fear2(n, a, d):
    c = badge(n, 2) + snake(n, 90, 800, 1.7) + '<circle cx="540" cy="760" r="400" fill="url(#gGlow)" opacity=".2"/>'
    js(f"tl.from('#s{n}_bd',{{scale:.3,opacity:0,svgOrigin:'540 330',duration:.45,ease:'back.out(2)'}},{a+.1:.2f});tl.from('#s{n}_sn',{{x:-700,duration:{d*.7:.2f},ease:'power2.out'}},{a+.3:.2f});tl.to('#s{n}_sn',{{y:'+=14',duration:.6,yoyo:true,repeat:{max(1,int(d/.6))},ease:'sine.inOut'}},{a+.3:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
# 11 Có người cho rằng tiếng huýt giống tiếng gọi rắn, huýt đêm là mời rắn vào nhà.
@shot(11, 1.0)
def s_snake_come(n, a, d):
    c = house(n, 800, 1040, 1.2, 0) + U('manO', 170, 1040, 1.4) + snake(n, 280, 1000, .7)
    c += rings(n, 225, 720, a + .3, d * .5, '#bfe0ff', 3, 'rg', 90, 8)
    js(f"tl.fromTo('#s{n}_sn',{{x:0,opacity:0}},{{x:300,opacity:1,duration:{d*.7:.2f},ease:'sine.inOut'}},{a+d*.3:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'vill'
# 12 Nhà quê xưa mái thấp, vách mỏng, nghe tới đó ai chẳng rợn.
@shot(12, 1.0)
def s_low_roof(n, a, d):
    c = '<rect x="760" y="640" width="46" height="400" fill="#0c060a"/>' + snake(n, 820, 930, .8, 'sn')
    c += U('kid', 200, 1040, 1.5) + U('manO', 470, 1040, 1.4)
    js(f"tl.fromTo('#s{n}_sn',{{x:260,opacity:0}},{{x:0,opacity:1,duration:{d*.4:.2f},ease:'power2.out'}},{a+.4:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'inn'
# 13 Nỗi sợ thứ ba là sợ trộm.
@shot(13, 1.0)
def s_fear3(n, a, d):
    c = badge(n, 3) + G(n, 'th', thief(540, 1090, 2.4)) + '<circle cx="540" cy="760" r="400" fill="url(#gGlow)" opacity=".2"/>'
    js(f"tl.from('#s{n}_bd',{{scale:.3,opacity:0,svgOrigin:'540 330',duration:.45,ease:'back.out(2)'}},{a+.1:.2f});tl.from('#s{n}_th',{{y:300,opacity:0,duration:.7,ease:'power2.out'}},{a+.4:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
# 14 Người ta kể rằng huýt sáo giữa đêm là mật hiệu của kẻ trộm.
@shot(14, 1.0)
def s_signal(n, a, d):
    c = house(n, 560, 1040, 1.0, 0) + G(n, 't1', thief(140, 1040, 1.5)) + G(n, 't2', thief(960, 1040, 1.5))
    c += rings(n, 190, 760, a + .3, d * .7, '#bfe0ff', 3, 'rg', 80, 8)
    js(f"tl.from('#s{n}_t1',{{x:-300,duration:.6}},{a:.2f});tl.from('#s{n}_t2',{{x:300,duration:.6}},{a+.2:.2f});")
    cam(n, a, d, 'hold', '540 800'); return c, 'vill'
# 15a Thời chưa có điện thoại, tiếng huýt còn dùng để báo hiệu từ xa
@shot(15, 1.0)
def s_no_phone(n, a, d):
    c = '<rect x="430" y="340" width="220" height="380" rx="40" fill="#2a2a3a" stroke="#c8c8d8" stroke-width="8"/><rect x="452" y="388" width="176" height="270" rx="14" fill="#4a7ac8" opacity=".8"/>' + slash(n, 540, 530, 230)
    c = G(n, 'ph', c)
    c += U('manO', 150, 1040, 1.3) + U('manW', 930, 1040, 1.3) + rings(n, 200, 780, a + .5, d, '#bfe0ff', 3, 'rg', 80, 8)
    js(f"tl.from('#s{n}_ph',{{scale:.5,opacity:0,svgOrigin:'540 530',duration:.45,ease:'back.out(2)'}},{a+.2:.2f});tl.from('#s{n}_sl',{{scale:.4,opacity:0,svgOrigin:'540 530',duration:.35,ease:'back.out(2.5)'}},{a+.8:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'vill'
# 15b nên một tiếng lạ cũng đủ làm cả xóm đề phòng
@shot(15, 1.2)
def s_alert(n, a, d):
    c = ''.join(house(n, x, 1040, 1.0, k) for k, x in enumerate((190, 560, 910)))
    c += rings(n, 540, 640, a, d, '#bfe0ff', 3, 'rg', 100, 8)
    for k, x in enumerate((190, 560, 910)):
        light(n, k, a + .3 + k * .35)
        c += G(n, f'ex{k}', txt(x, 520, '!', 150, '#ff8a5a'))
        js(f"tl.from('#s{n}_ex{k}',{{scale:.2,opacity:0,svgOrigin:'{x} 520',duration:.3,ease:'back.out(3)'}},{a+.45+k*.35:.2f});")
    cam(n, a, d, 'out', '540 800'); return c, 'vill'
# 16 Nỗi sợ thứ tư thì chẳng cần đến ma nào cả.
@shot(16, 1.0)
def s_fear4(n, a, d):
    c = badge(n, 4) + G(n, 'gh', U('ghostF', 540, 1100, 2.0, ' opacity=".6"')) + slash(n, 540, 760, 330) + '<circle cx="540" cy="760" r="400" fill="url(#gGlow)" opacity=".2"/>'
    js(f"tl.from('#s{n}_bd',{{scale:.3,opacity:0,svgOrigin:'540 330',duration:.45,ease:'back.out(2)'}},{a+.1:.2f});tl.from('#s{n}_sl',{{scale:2,opacity:0,svgOrigin:'540 760',duration:.35,ease:'power3.in'}},{a+d*.35:.2f});tl.to('#s{n}_gh',{{opacity:0,duration:.8}},{a+d*.6:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
# 17 Ban đêm không có tiếng xe, tiếng máy, nên tiếng huýt vừa sắc vừa vang xa.
@shot(17, 1.0)
def s_quiet_far(n, a, d):
    c = ''.join(house(n, x, 1000, .55, k, k % 2 == 0) for k, x in enumerate((90, 330, 560, 790, 1010)))
    c += rings(n, 540, 760, a + .3, d, '#bfe0ff', 4, 'rg', 90, 10)
    cam(n, a, d, 'out', '540 800'); return c, 'vill'
# 18a Người đang ngủ giật mình
@shot(18, 1.2)
def s_wall_cross(n, a, d):
    c = '<polygon points="60,640 540,470 1020,640" fill="#4a3624" stroke="#1a0e08" stroke-width="6"/><rect x="90" y="640" width="900" height="400" fill="#33273a" stroke="#1a0e08" stroke-width="6"/>'
    c += '<rect x="528" y="640" width="24" height="400" fill="#7a6048" stroke="#1a0e08" stroke-width="3"/>'
    c += bed(n, 310, 1010, 0, a + .8) + bed(n, 770, 1010, 1, a + 1.5)
    c += rings(n, 60, 800, a + .2, d * .6, '#bfe0ff', 2, 'rg', 80, 9)
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
# 18b đứa trẻ tỉnh giấc, nhà xưa chỉ ngăn nhau bằng một lớp vách
@shot(18, 1.0)
def s_baby_wake(n, a, d):
    c = '<rect x="528" y="360" width="24" height="680" fill="#7a6048" stroke="#1a0e08" stroke-width="3"/>' + U('kid', 300, 1040, 1.7) + U('manW', 800, 1040, 1.4)
    cam(n, a, d, 'in', '540 800'); return c, 'inn'
# 19 Dặn con "đừng làm ồn" thì đứa nhỏ nào cũng quên.
@shot(19, 1.0)
def s_dont_noise(n, a, d):
    c = U('manO', 230, 1040, 1.45) + U('kid', 830, 1040, 1.6)
    c += G(n, 'bb', '<g transform="translate(430,640) scale(2)"><use href="#bubbleS" x="0" y="0"/></g>' + txt(430, 560, '!', 130, '#d63a2a'))
    js(f"tl.from('#s{n}_bb',{{scale:.4,opacity:0,svgOrigin:'430 600',duration:.4,ease:'back.out(2)'}},{a+.3:.2f});")
    cam(n, a, d, 'hold', '540 800'); return c, 'yard'
# 20 Dặn "coi chừng gọi ma vào nhà" thì đứa nhỏ nào cũng nhớ.
@shot(20, 1.0)
def s_ghost_warn(n, a, d):
    c = U('manO', 230, 1040, 1.45) + U('kid', 830, 1040, 1.6)
    c += G(n, 'bb', '<g transform="translate(430,640) scale(2)"><use href="#bubbleS" x="0" y="0"/></g>' + U('ghostF', 430, 640, .42, ' opacity=".8"'))
    js(f"tl.from('#s{n}_bb',{{scale:.4,opacity:0,svgOrigin:'430 600',duration:.4,ease:'back.out(2)'}},{a+.3:.2f});")
    cam(n, a, d, 'hold', '540 800'); return c, 'yard_night'
# 21 Có lẽ vì vậy mà lời dặn này sống lâu đến thế.
@shot(21, 1.0)
def s_generations(n, a, d):
    c = U('manO', 200, 1040, 1.3) + U('manW', 540, 1040, 1.3) + U('kid', 880, 1040, 1.5)
    for k, x in enumerate((200, 540, 880)):
        c += G(n, f'b{k}', f'<g transform="translate({x},640) scale(1.4)"><use href="#bubbleS" x="0" y="0"/></g>' + U('ghostF', x, 640, .3, ' opacity=".8"'))
        pop(n, f'b{k}', a + .3 + k * d * .25, .4, 30)
    cam(n, a, d, 'in', '540 800'); return c, 'yard'
# 22 "có thờ có thiêng, có kiêng có cử"
@shot(22, 1.0)
def s_couplet(n, a, d):
    c = altar(n, 540, 1040, True, True, True, True) + smoke(n, 540, 700, 0, 'sm', h=300)
    js(f"tl.to('.s{n}_sm',{{strokeDashoffset:0,duration:{d*.8:.2f},stagger:.4,ease:'sine.out'}},{a+.2:.2f});")
    flames(n, a, d); cam(n, a, d, 'in', '540 800'); return c, 'room'
# 23 Hôm nay có nhà vẫn nhắc con, có nhà chẳng để ý.
@shot(23, 1.0)
def s_two_houses(n, a, d):
    c = '<path d="M540 380 V1040" stroke="#fff3d6" stroke-width="6" stroke-dasharray="20 18" opacity=".6"/>' + U('manO', 170, 1040, 1.3) + U('kid', 400, 1040, 1.4) + U('manW', 800, 1040, 1.4)
    c += '<rect x="880" y="640" width="130" height="220" rx="20" fill="#2a2a3a" stroke="#c8c8d8" stroke-width="6"/><rect x="896" y="670" width="98" height="160" rx="8" fill="#6aa0ff"/><circle cx="945" cy="750" r="150" fill="#6aa0ff" opacity=".18"/>'
    cam(n, a, d, 'hold', '540 800'); return c, 'yard_night'
# 24 mỗi nhà một cách nghĩ
@shot(24, 1.0)
def s_scale(n, a, d):
    c = '<rect x="526" y="560" width="28" height="480" fill="#8a5a30" stroke="#2a1008" stroke-width="5"/><rect x="400" y="1030" width="280" height="30" rx="8" fill="#6a3a1c" stroke="#2a1008" stroke-width="5"/>'
    bm = '<rect x="140" y="548" width="800" height="24" rx="12" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="5"/>'
    for x in (200, 880): bm += f'<path d="M{x} 570 L{x-90} 760 M{x} 570 L{x+90} 760" stroke="#5a3a0c" stroke-width="5"/><path d="M{x-120} 760 Q{x} 840 {x+120} 760Z" fill="url(#gBrass)" stroke="#5a3a0c" stroke-width="5"/>' + txt(x, 700, '?', 130, '#fff3d6')
    c += G(n, 'bm', bm) + '<circle cx="540" cy="560" r="26" fill="url(#gGold)" stroke="#5a3a0c" stroke-width="5"/>'
    js(f"tl.fromTo('#s{n}_bm',{{rotation:-7,svgOrigin:'540 560'}},{{rotation:7,svgOrigin:'540 560',duration:{max(.8,d*.45):.2f},yoyo:true,repeat:{2},ease:'sine.inOut'}},{a+.2:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'dark'
# 25 đêm yên thì tiếng huýt ai cũng nghe
@shot(25, 1.0)
def s_final_wave(n, a, d):
    c = ''.join(house(n, x, 1040, 1.0, k, True) for k, x in enumerate((190, 560, 910)))
    c += rings(n, 540, 700, a + .2, d, '#bfe0ff', 4, 'rg', 110, 9)
    cam(n, a, d, 'out', '540 800'); return c, 'vill'
# 26 Nhà bạn có kiêng huýt sáo ban đêm không?
@shot(26, 1.0)
def s_ask_house(n, a, d):
    c = house(n, 540, 1040, 1.9, 0, True) + G(n, 'q', txt(540, 420, '?', 300, '#ffd24a'))
    js(f"tl.from('#s{n}_q',{{scale:.2,opacity:0,svgOrigin:'540 360',duration:.5,ease:'back.out(2.5)'}},{a+.3:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'vill'
# 27 Ông bà bạn dặn thế nào?
@shot(27, 1.0)
def s_ask_elders(n, a, d):
    c = U('manO', 380, 1040, 1.55) + G(n, 'bb', '<g transform="translate(760,720) scale(2.4)"><use href="#bubbleS" x="0" y="0"/></g>' + txt(760, 640, '?', 150, '#d63a2a'))
    js(f"tl.from('#s{n}_bb',{{scale:.4,opacity:0,svgOrigin:'700 760',duration:.4,ease:'back.out(2)'}},{a+.3:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'inn'
# 28 Bình luận cho mình biết.
@shot(28, 1.0)
def s_end_comment(n, a, d):
    c = U('manO', 540, 1040, 1.3)
    c += f'<g id="s{n}_bb"><rect x="190" y="360" width="700" height="190" rx="50" fill="#fff3d6" stroke="#6b3a1c" stroke-width="8"/><polygon points="500,548 560,548 520,620" fill="#fff3d6" stroke="#6b3a1c" stroke-width="8"/><rect x="496" y="542" width="70" height="14" fill="#fff3d6"/>'
    c += '<text x="540" y="475" text-anchor="middle" font-size="86" font-weight="900" fill="#4a1814" font-family="Noto Sans,sans-serif">Bình luận nhé!</text></g>'
    js(f"tl.from('#s{n}_bb',{{scale:.5,opacity:0,svgOrigin:'540 600',duration:.5,ease:'back.out(2)'}},{a+.4:.2f});")
    cam(n, a, d, 'in', '540 800'); return c, 'yard_night'

PLAN = [(0, 1.0, 's_vill_night', 0), (1, 1.0, 's_whistle_wave', 0), (2, 1.0, 's_windows_light', 0), (3, 1.0, 's_q_shiver', 0), (4, 1.0, 's_warn_kid', 0),
 (5, 1.0, 's_four_boxes', 0), (6, 1.0, 's_fear1', 0), (7, 1.0, 's_ghosts_night', 0), (8, 1.0, 's_call_in', 0), (9, 1.0, 's_sick', 0),
 (10, 1.0, 's_fear2', 0), (11, 1.0, 's_snake_come', 0), (12, 1.0, 's_low_roof', 0), (13, 1.0, 's_fear3', 0), (14, 1.0, 's_signal', 0),
 (15, 1.0, 's_no_phone', 0), (15, 1.2, 's_alert', 0), (16, 1.0, 's_fear4', 0), (17, 1.0, 's_quiet_far', 0),
 (18, 1.2, 's_wall_cross', 0), (18, 1.0, 's_baby_wake', 0), (19, 1.0, 's_dont_noise', 0), (20, 1.0, 's_ghost_warn', 0), (21, 1.0, 's_generations', 0),
 (22, 1.0, 's_couplet', 0), (23, 1.0, 's_two_houses', 0), (24, 1.0, 's_scale', 0), (25, 1.0, 's_final_wave', 0), (26, 1.0, 's_ask_house', 0),
 (27, 1.0, 's_ask_elders', 0), (28, 1.0, 's_end_comment', 0)]
def peeled(f): return f
