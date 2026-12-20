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
