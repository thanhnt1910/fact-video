# ---------- đồ vật và cảnh tập 19 ----------
def bubble(n, x, y, w, h, text, sz=56, col='#6a3a1a', key='bb', tail='l'):
    t = f'<path d="M{x-w/2+60} {y+h/2-6} l-30 60 l80 -56Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8" stroke-linejoin="round"/>' if tail == 'l' else f'<path d="M{x+w/2-60} {y+h/2-6} l30 60 l-80 -56Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8" stroke-linejoin="round"/>'
    return G(n, key, f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="36" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8"/>' + t + txt(x, y + sz * .34, text, sz, col))
def thung(x, y, s=1.0, lid=''):
    idl = f' id="{lid}"' if lid else ''
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-130 -250 H130 L112 0 H-112Z" fill="#e8453a" stroke="#5a0e08" stroke-width="8" stroke-linejoin="round"/>'
            '<path d="M-100 -200 H100 M-104 -130 H104 M-108 -60 H108" stroke="#b02a20" stroke-width="7" opacity=".7"/><path d="M-110 -240 l10 220" stroke="#ff8a7a" stroke-width="10" opacity=".6" stroke-linecap="round"/>'
            f'<g{idl}><rect x="-142" y="-292" width="284" height="48" rx="14" fill="#f06a5a" stroke="#5a0e08" stroke-width="8"/><path d="M-60 -292 q60 -50 120 0" stroke="#5a0e08" stroke-width="9" fill="none"/></g></g>')
def khap(x, y, s=1.0, lid=''):
    idl = f' id="{lid}"' if lid else ''
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-120 -250 Q-190 -150 -140 -40 Q-120 0 -70 0 H70 Q120 0 140 -40 Q190 -150 120 -250Z" fill="#a8623a" stroke="#3a1a0a" stroke-width="8" stroke-linejoin="round"/>'
            '<path d="M-150 -150 q150 40 300 0 M-136 -80 q136 34 272 0" stroke="#7a4220" stroke-width="7" fill="none"/><path d="M-120 -230 q-24 80 -14 150" stroke="#d8905a" stroke-width="11" fill="none" stroke-linecap="round" opacity=".7"/>'
            f'<g{idl}><rect x="-136" y="-282" width="272" height="40" rx="14" fill="#8a4a28" stroke="#3a1a0a" stroke-width="8"/><path d="M-90 -282 Q0 -350 90 -282Z" fill="#9a5630" stroke="#3a1a0a" stroke-width="8" stroke-linejoin="round"/><circle cx="0" cy="-330" r="16" fill="#6a3418" stroke="#3a1a0a" stroke-width="6"/></g></g>')
def hu(x, y, s=1.0, lid=''):
    idl = f' id="{lid}"' if lid else ''
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-90 -230 Q-150 -130 -110 -30 Q-96 0 -60 0 H60 Q96 0 110 -30 Q150 -130 90 -230Z" fill="#fbfbf4" stroke="#1a3a6a" stroke-width="8" stroke-linejoin="round"/>'
            '<path d="M-120 -150 q120 30 240 0" stroke="#2a6ac0" stroke-width="9" fill="none"/><path d="M-110 -70 q110 26 220 0" stroke="#2a6ac0" stroke-width="9" fill="none"/>'
            '<g fill="none" stroke="#2a6ac0" stroke-width="6"><circle cx="0" cy="-110" r="26"/><path d="M-26 -110 h52 M0 -136 v52"/></g>'
            f'<g{idl}><rect x="-104" y="-262" width="208" height="36" rx="12" fill="#fbfbf4" stroke="#1a3a6a" stroke-width="8"/><path d="M-70 -262 Q0 -320 70 -262Z" fill="#fbfbf4" stroke="#1a3a6a" stroke-width="8" stroke-linejoin="round"/><circle cx="0" cy="-310" r="14" fill="#2a6ac0" stroke="#1a3a6a" stroke-width="5"/></g></g>')
def hat(x, y, s=1.0, rot=0, col='#fffbe8'):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-48 0 C-30 -22 30 -22 48 -2 C30 20 -30 20 -48 0Z" fill="{col}" stroke="#7a6a3a" stroke-width="4" stroke-linejoin="round"/><path d="M-30 -4 q30 -8 60 0" stroke="#e8dcaa" stroke-width="3" fill="none"/></g>'
def gao_pile(x, y, s=1.0, mold=False):
    o = f'<g transform="translate({x},{y}) scale({s})"><path d="M-170 0 Q-150 -90 -60 -130 Q0 -170 60 -130 Q150 -90 170 0Z" fill="#fff4d0" stroke="#7a6a3a" stroke-width="7" stroke-linejoin="round"/>'
    o += ''.join(f'<path d="M{a} {b} l22 -8" stroke="#d8c88a" stroke-width="5" stroke-linecap="round"/>' for a, b in ((-110, -30), (-60, -70), (0, -100), (50, -60), (100, -30), (-20, -40), (30, -20), (-80, -10)))
    if mold: o += ''.join(f'<ellipse cx="{a}" cy="{b}" rx="{r}" ry="{r*.7:.0f}" fill="#5a9a4a" stroke="#2a4a1a" stroke-width="3" opacity=".9"/>' for a, b, r in ((-80, -50, 30), (10, -90, 26), (80, -40, 34), (-20, -20, 22), (45, -85, 16)))
    return o + '</g>'
def mot(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="24" ry="14" fill="#3a2418" stroke="#120804" stroke-width="3"/><circle cx="-24" cy="-2" r="10" fill="#3a2418" stroke="#120804" stroke-width="3"/>'
            '<path d="M-10 10 l-8 14 M4 12 l0 16 M16 10 l8 14 M-10 -10 l-8 -14 M4 -12 l0 -16 M16 -10 l8 -14" stroke="#120804" stroke-width="4" stroke-linecap="round"/></g>')
def coin(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><circle r="40" fill="#ffd24a" stroke="#7a5a0a" stroke-width="7"/><circle r="26" fill="none" stroke="#c89a1a" stroke-width="5"/><rect x="-6" y="-18" width="12" height="36" rx="3" fill="#c89a1a"/></g>'
def toi(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M0 -40 q-50 10 -44 50 q8 40 44 40 q36 0 44 -40 q6 -40 -44 -50Z" fill="#fff6e6" stroke="#7a6a4a" stroke-width="5"/><path d="M0 -40 v-26 M-18 -30 q-8 30 0 64 M18 -30 q8 30 0 64" stroke="#c8b890" stroke-width="4" fill="none"/></g>'
def ot(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M0 -60 q-40 60 -10 130 q30 -10 32 -50 q6 -50 -22 -80Z" fill="#e0301a" stroke="#6a0a08" stroke-width="5"/><path d="M0 -60 l8 -22" stroke="#2a6a1a" stroke-width="8" stroke-linecap="round"/></g>'
def chuot(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-70 -10 q-60 10 -80 -30" stroke="#8a7a7a" stroke-width="8" fill="none" stroke-linecap="round"/><ellipse cx="0" cy="-30" rx="70" ry="40" fill="#a89a9a" stroke="#3a2a2a" stroke-width="6"/>'
            '<circle cx="64" cy="-38" r="26" fill="#a89a9a" stroke="#3a2a2a" stroke-width="6"/><circle cx="46" cy="-62" r="16" fill="#f0b0b0" stroke="#3a2a2a" stroke-width="5"/><circle cx="84" cy="-40" r="5" fill="#3a2a2a"/><circle cx="58" cy="-44" r="5" fill="#120804"/></g>')
def ke_go(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-150" y="-70" width="300" height="26" rx="6" fill="#8a5a2a" stroke="#2a1608" stroke-width="6"/><rect x="-130" y="-44" width="26" height="44" fill="#6a4220" stroke="#2a1608" stroke-width="5"/><rect x="104" y="-44" width="26" height="44" fill="#6a4220" stroke="#2a1608" stroke-width="5"/></g>'
def purse(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-70 -20 Q-100 60 -50 90 H50 Q100 60 70 -20 Q40 -50 0 -40 Q-40 -50 -70 -20Z" fill="#c88a3a" stroke="#4a2a0a" stroke-width="7" stroke-linejoin="round"/>'
            '<path d="M-40 -34 Q0 -70 40 -34" fill="#e8b45a" stroke="#4a2a0a" stroke-width="6"/><circle cx="0" cy="30" r="30" fill="#ffd24a" stroke="#7a5a0a" stroke-width="6"/><rect x="-5" y="14" width="10" height="32" rx="3" fill="#c89a1a"/></g>')
def arrow_dn(x, y, s=1.0, col='#e03a2a'):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-40 -70 H40 V10 H80 L0 90 L-80 10 H-40Z" fill="{col}" stroke="#4a0a08" stroke-width="7" stroke-linejoin="round"/></g>'
def arrow_up(x, y, s=1.0, col='#4ac05a'):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-40 70 H40 V-10 H80 L0 -90 L-80 -10 H-40Z" fill="{col}" stroke="#0a3a10" stroke-width="7" stroke-linejoin="round"/></g>'
def bulb(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle r="150" fill="url(#gGlow)" opacity=".8"/><path d="M0 -70 Q-56 -70 -56 -14 Q-56 18 -26 40 V62 H26 V40 Q56 18 56 -14 Q56 -70 0 -70Z" fill="#fff0a0" stroke="#7a5a0a" stroke-width="7" stroke-linejoin="round"/>'
            '<rect x="-26" y="62" width="52" height="30" rx="8" fill="#9a9a9a" stroke="#3a3a3a" stroke-width="6"/></g>')
def spark(x, y, s=1.0, col='#fff6b0'):
    return f'<path d="M{x} {y-40*s} Q{x+6*s} {y-6*s} {x+40*s} {y} Q{x+6*s} {y+6*s} {x} {y+40*s} Q{x-6*s} {y+6*s} {x-40*s} {y} Q{x-6*s} {y-6*s} {x} {y-40*s}Z" fill="{col}" stroke="#c8941a" stroke-width="3"/>'
def house(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-130 0 V-110 L0 -200 L130 -110 V0Z" fill="#f0d8a8" stroke="#4a2a0a" stroke-width="8" stroke-linejoin="round"/><path d="M-160 -100 L0 -220 L160 -100" stroke="#a84a2a" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            '<rect x="-34" y="-80" width="68" height="80" fill="#8a5a2a" stroke="#4a2a0a" stroke-width="6"/></g>')
def thungrac(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-90 -170 H90 L74 0 H-74Z" fill="#6a7a8a" stroke="#1a2a3a" stroke-width="8" stroke-linejoin="round"/><rect x="-104" y="-204" width="208" height="38" rx="10" fill="#8a9aaa" stroke="#1a2a3a" stroke-width="8"/><path d="M-50 -150 l8 130 M0 -150 v130 M50 -150 l-8 130" stroke="#4a5a6a" stroke-width="7"/></g>'
def khap_cut(n, x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-120 -250 Q-190 -150 -140 -40 Q-120 0 -70 0 H70 Q120 0 140 -40 Q190 -150 120 -250Z" fill="#7a4220" stroke="#3a1a0a" stroke-width="8" stroke-linejoin="round"/>'
            '<path d="M-100 -240 Q-150 -150 -110 -50 Q-96 -14 -60 -14 H60 Q96 -14 110 -50 Q150 -150 100 -240Z" fill="#2a1608"/>'
            f'<g id="s{n}_lv"><path d="M-136 -118 Q-140 -60 -108 -40 Q-92 -18 -60 -16 H60 Q92 -18 108 -40 Q140 -60 136 -118Z" fill="#fff4d0" stroke="#7a6a3a" stroke-width="5"/></g>'
            '<path d="M-170 -118 H170" stroke="#e03a2a" stroke-width="8" stroke-dasharray="22 14"/></g>')
def ladle(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M0 0 V-190" stroke="#8a5a2a" stroke-width="14" stroke-linecap="round"/><path d="M-36 0 Q-36 50 0 50 Q36 50 36 0Z" fill="#c8a24a" stroke="#4a2a0a" stroke-width="7" stroke-linejoin="round"/></g>'

@shot(0)
def s_mua_thung(n, a, d):
    c = U('kid', 230, 1040, 1.8) + U('me', 830, 1040, 1.5) + G(n, 'tn', thung(540, 1040, 1.25)) + G(n, 'sp', spark(400, 780, 1.4) + spark(700, 700, 1.1) + spark(620, 860, .9)) + title(n, 'THÙNG NHỰA MỚI TINH', '#ffd24a', 300, 80)
    js(f"tl.from('#s{n}_tn',{{x:560,duration:.7,ease:'back.out(1.3)'}},{a+.3:.2f});tl.fromTo('#s{n}_sp',{{opacity:.2,scale:.8,transformOrigin:'540 780'}},{{opacity:1,scale:1.15,transformOrigin:'540 780',duration:.5,yoyo:true,repeat:{max(1,int(d/.5))}}},{a+1.0:.2f});")
    pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bep'
@shot(1)
def s_ba_xua(n, a, d):
    c = U('ba', 230, 1040, 1.5) + U('me', 830, 1040, 1.5) + G(n, 'tn', thung(560, 1040, 1.0)) + G(n, 'xm', xmark(560, 800, 140)) + bubble(n, 480, 560, 760, 150, 'Thôi chết, đừng đổ!', 54, '#6a3a1a', 'bb') + title(n, 'ĐỪNG ĐỔ GẠO VÀO ĐÂY', '#ff5a4a', 300, 72)
    pop(n, 'bb', a + .5, .4, 30); pop(n, 'xm', a + 1.2, .3, 0); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bep'
@shot(2)
def s_ngheo(n, a, d):
    c = U('ba', 190, 1040, 1.5) + U('kid', 880, 1040, 1.7) + plaque(n, 540, 540, 'GẠO THÙNG NHỰA = NHÀ NGHÈO', 1.0, 'pl', 1020, 140, 46) + G(n, 'pr', purse(520, 860, 1.4) + arrow_dn(720, 860, .7)) + title(n, 'NHÀ SẼ NGHÈO!', '#ff5a4a', 300, 100)
    pop(n, 'pl', a + .8, .5, 30); pop(n, 'pr', a + 1.6, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bep'
@shot(3)
def s_be_hoi(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 800, 1040, 1.5) + G(n, 'tn', thung(580, 1040, .8)) + G(n, 'q', txt(300, 590, '?', 230, '#ffd24a')) + title(n, 'SAO THÙNG ĐẸP MÀ NGHÈO?', '#ffd24a', 300, 58)
    pop(n, 'q', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bep'
@shot(4)
def s_hat_ngoc(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'hg', f'<circle cx="540" cy="640" r="200" fill="url(#gGlow)" opacity=".8"/>' + hat(540, 640, 3.0, -20) + spark(400, 560, 1.4) + spark(690, 700, 1.2) + spark(450, 760, .9)) + title(n, 'HẠT NGỌC TRỜI BAN', '#ffd24a', 300, 88)
    js(f"tl.fromTo('#s{n}_hg',{{scale:.94,transformOrigin:'540 640'}},{{scale:1.06,transformOrigin:'540 640',duration:.8,yoyo:true,repeat:{max(1,int(d/.8))+1},ease:'sine.inOut'}},{a+.4:.2f});"); pop(n, 'hg', a + .4, .5, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'ruong'
@shot(5)
def s_kho_nho(n, a, d):
    c = U('ba', 230, 1040, 1.5) + U('kid', 850, 1040, 1.7) + G(n, 'hs', house(540, 800, 1.5) + heart(540, 660, .6)) + plaque(n, 540, 470, 'GẠO LÀ KHO CỦA NHÀ', 1.0, 'pl', 900, 130, 56) + title(n, 'CHỖ CẤT PHẢI TỬ TẾ', '#ffd24a', 300, 74)
    pop(n, 'hs', a + .5, .5, 40); pop(n, 'pl', a + 1.2, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'kho'
@shot(6)
def s_khap(n, a, d):
    c = U('ba', 190, 1040, 1.4) + U('kid', 900, 1040, 1.6) + G(n, 'kh', khap(540, 1040, 1.7, f's{n}_lid')) + title(n, 'CHIẾC KHẠP ĐẤT NUNG', '#ffd24a', 300, 78)
    js(f"tl.fromTo('#s{n}_lid',{{y:0}},{{y:-22,duration:.5,yoyo:true,repeat:3,ease:'sine.inOut'}},{a+.8:.2f});"); pop(n, 'kh', a + .3, .5, 40); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'kho'
@shot(7)
def s_kin_mat(n, a, d):
    c = U('kid', 190, 1040, 1.6) + U('ba', 900, 1040, 1.4) + G(n, 'kh', khap(560, 1040, 1.5)) + G(n, 'ms', chuot(40, 1180, 1.0)) + G(n, 'xm', xmark(380, 1010, 90)) + title(n, 'KÍN, MÁT, CHUỘT CHỊU', '#ffd24a', 300, 70)
    js(f"tl.fromTo('#s{n}_ms',{{x:-150}},{{x:360,duration:1.3,ease:'power1.out'}},{a+.5:.2f});tl.to('#s{n}_ms',{{x:-260,y:20,duration:.9,ease:'power1.in'}},{a+2.3:.2f});"); pop(n, 'xm', a + 1.9, .3, 0); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'kho'
@shot(8)
def s_nhua_long(n, a, d):
    c = U('ba', 230, 1040, 1.5) + U('me', 850, 1040, 1.5) + G(n, 'tn', thung(540, 1040, 1.3, f's{n}_lid')) + title(n, 'MỎNG, NẮP LỎNG LẺO', '#ff5a4a', 300, 84)
    js(f"tl.fromTo('#s{n}_lid',{{rotation:-3,svgOrigin:'0 -290'}},{{rotation:5,svgOrigin:'0 -290',duration:.4,yoyo:true,repeat:{max(1,int(d/.4))},ease:'sine.inOut'}},{a+.6:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bep'
@shot(9)
def s_cua_quy(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'cn', ''.join(coin(430 + k * 110, 760 - (k % 2) * 40, .9) for k in range(4))) + title(n, 'CẤT TẠM, CỦA KHÓ Ở LẠI', '#ffd24a', 300, 58)
    js(f"tl.to('#s{n}_cn',{{y:-260,opacity:0,duration:{d*.7:.2f},ease:'power1.in'}},{a+.9:.2f});"); pop(n, 'cn', a + .4, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'kho'
@shot(10)
def s_hay_la(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 820, 1040, 1.5) + G(n, 'th', '<ellipse cx="540" cy="560" rx="200" ry="110" fill="#fff3d6" stroke="#6a4a2a" stroke-width="8"/><circle cx="410" cy="700" r="16" fill="#fff3d6" stroke="#6a4a2a" stroke-width="6"/><circle cx="360" cy="760" r="9" fill="#fff3d6" stroke="#6a4a2a" stroke-width="5"/>' + gao_pile(540, 640, .75, True)) + title(n, 'HAY BÀ SỢ GẠO HỎNG?', '#ffd24a', 300, 72)
    pop(n, 'th', a + .6, .5, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bep'
@shot(11)
def s_le_that(n, a, d):
    c = U('ba', 200, 1040, 1.4) + U('me', 540, 1040, 1.4) + U('kid', 880, 1040, 1.6) + G(n, 'bl', bulb(540, 620, 1.1)) + title(n, 'CÒN MỘT LẼ RẤT THẬT', '#ffd24a', 300, 74)
    pop(n, 'bl', a + .9, .5, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bep'
@shot(12)
def s_hoi_nuoc(n, a, d):
    c = U('kid', 130, 1040, 1.6) + U('me', 800, 1040, 1.3) + G(n, 'tn', thung(470, 1040, 1.1)) + G(n, 'dr', ''.join(f'<path d="M{420+k*50} {760+k%2*30} q-12 22 0 34 q12 -12 0 -34Z" fill="#7ac8ff" stroke="#1a5a9a" stroke-width="3"/>' for k in range(3))) + title(n, 'THÙNG KÍN SÁT BẾP NÓNG', '#ff9a4a', 300, 58)
    js(f"tl.fromTo('#s{n}_dr',{{y:0,opacity:1}},{{y:70,opacity:.2,duration:.9,repeat:{max(1,int(d/.9))},stagger:.2,ease:'power1.in'}},{a+.7:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bep_lua'
@shot(13)
def s_moc_mot(n, a, d):
    c = U('kid', 160, 1040, 1.6) + U('ba', 920, 1040, 1.4) + G(n, 'gp', gao_pile(540, 1040, 1.5, True)) + G(n, 'mt', mot(460, 920, 1.2) + mot(620, 880, 1.2) + mot(540, 970, 1.1)) + title(n, 'ẨM LÀ MỐC, LÀ MỌT', '#a6e04a', 300, 82)
    js(f"tl.fromTo('#s{n}_mt',{{x:-40}},{{x:40,duration:1.1,yoyo:true,repeat:{max(1,int(d/1.1))},ease:'sine.inOut'}},{a+.5:.2f});"); pop(n, 'gp', a + .3, .5, 40); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bep'
@shot(14)
def s_do_di(n, a, d):
    c = U('me', 200, 1040, 1.5) + U('kid', 510, 1040, 1.7) + G(n, 'tr', thungrac(850, 1040, 1.2)) + G(n, 'gr', ''.join(hat(760 + k * 30, 560, 1.0, k * 20) for k in range(5))) + G(n, 'cn', ''.join(coin(500 + k * 90, 700, .7) for k in range(3))) + title(n, 'HAO GẠO, HAO CẢ TIỀN', '#ff5a4a', 300, 70)
    js(f"tl.fromTo('#s{n}_gr',{{y:0,opacity:1}},{{y:380,opacity:1,duration:.8,repeat:{max(1,int(d/.8))},stagger:.15,ease:'power1.in'}},{a+.5:.2f});tl.to('#s{n}_cn',{{y:-300,opacity:0,duration:{d*.5:.2f},ease:'power1.in'}},{a+d*.45:.2f});"); pop(n, 'cn', a + d * .4, .3, 20); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bep'
@shot(15)
def s_kho_kha(n, a, d):
    c = U('ba', 230, 1040, 1.5) + U('kid', 850, 1040, 1.7) + G(n, 'pr', purse(540, 780, 1.4) + arrow_dn(700, 760, .8)) + title(n, 'HAO MÃI, KHÓ KHÁ LÊN', '#ffd24a', 300, 66)
    js(f"tl.fromTo('#s{n}_pr',{{scale:1.1,transformOrigin:'540 780'}},{{scale:.85,transformOrigin:'540 780',duration:1.2,ease:'power1.inOut'}},{a+.6:.2f});"); pop(n, 'pr', a + .4, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bep_e'
@shot(16)
def s_kho_rao(n, a, d):
    c = U('ba', 190, 1040, 1.5) + U('kid', 900, 1040, 1.6) + G(n, 'ke', ke_go(560, 1040, 1.3) + f'<g transform="translate(560,{1040-70*1.3}) scale(1.0)">' + _sack(0, 0, 1.1) + '</g>') + G(n, 'up', arrow_up(560, 640, .8)) + title(n, 'KHÔ RÁO, KÊ CAO', '#4ac05a', 300, 92)
    pop(n, 'ke', a + .3, .5, 40); pop(n, 'up', a + 1.2, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bep'
@shot(17)
def s_toi_ot(n, a, d):
    c = U('kid', 200, 1040, 1.7) + U('ba', 890, 1040, 1.4) + G(n, 'kh', khap(560, 1040, 1.3)) + G(n, 'ti', toi(520, 400, .8) + ot(620, 380, .7, 20) + toi(570, 340, .6)) + G(n, 'ms', mot(900, 1180, 1.2) + mot(980, 1230, 1.0)) + title(n, 'TỎI KHÔ, ỚT KHÔ ĐUỔI MỌT', '#ffd24a', 300, 52)
    js(f"tl.fromTo('#s{n}_ti',{{y:0,opacity:1}},{{y:480,opacity:0,duration:1.1,ease:'power1.in'}},{a+.7:.2f});tl.to('#s{n}_ms',{{x:260,duration:1.4,ease:'power1.in'}},{a+1.8:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bep'
@shot(18)
def s_dung_vet(n, a, d):
    c = U('ba', 190, 1040, 1.4) + U('kid', 900, 1040, 1.6) + G(n, 'kc', khap_cut(n, 540, 1040, 1.7)) + G(n, 'ld', ladle(380, 880, 1.0, 20)) + plaque(n, 540, 470, 'CHỪA LẠI NỬA KHẠP', 1.0, 'pl', 880, 130, 56) + title(n, 'ĐỪNG VÉT TẬN ĐÁY', '#ffd24a', 300, 80)
    js(f"tl.fromTo('#s{n}_lv',{{y:-90}},{{y:0,duration:1.2,ease:'power1.out'}},{a+.4:.2f});"); pop(n, 'kc', a + .3, .5, 40); pop(n, 'pl', a + 1.6, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'kho'
@shot(19)
def s_yen_long(n, a, d):
    c = U('ba', 200, 1040, 1.4) + U('me', 540, 1040, 1.4) + U('kid', 880, 1040, 1.6) + G(n, 'hr', heart(540, 640, 1.2)) + plaque(n, 540, 440, 'CÒN GẠO LÀ YÊN LÒNG', 1.0, 'pq', 900, 130, 56)
    js(f"tl.fromTo('#s{n}_hr',{{scale:.9,transformOrigin:'540 640'}},{{scale:1.12,transformOrigin:'540 640',duration:.7,yoyo:true,repeat:{max(1,int(d/.7))},ease:'sine.inOut'}},{a+.5:.2f});"); pop(n, 'hr', a + .5, .4, 30); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bep_e'
@shot(20)
def s_doi_hu(n, a, d):
    c = U('kid', 190, 1040, 1.7) + U('me', 840, 1040, 1.5) + G(n, 'hu', hu(540, 1040, 1.3, f's{n}_lid')) + G(n, 'gr', ''.join(hat(640 + (k % 3) * 8, 540, .9, k * 25) for k in range(5))) + title(n, 'ĐỔI SANG HŨ SỨ CÓ NẮP', '#ffd24a', 300, 62)
    js(f"tl.fromTo('#s{n}_gr',{{y:0,opacity:1}},{{y:420,opacity:0,duration:.9,repeat:{max(1,int(d/.9))},stagger:.14,ease:'power1.in'}},{a+.6:.2f});tl.fromTo('#s{n}_lid',{{y:-70}},{{y:0,duration:.6,ease:'bounce.out'}},{a+.2:.2f});"); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bep'
@shot(21)
def s_quy_gao(n, a, d):
    c = U('ba', 230, 1040, 1.5) + U('kid', 850, 1040, 1.7) + G(n, 'hu', hu(540, 1040, 1.1)) + G(n, 'sd', shield(540, 560, 1.0) + heart(540, 560, .4)) + title(n, 'QUÝ GẠO, GIỮ GẠO TỐT', '#ffd24a', 300, 74)
    pop(n, 'sd', a + d * .35, .5, 40); pop(n, 'pq', a + .3, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'bep_e'
@shot(22)
def s_que_ban(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + plaque(n, 540, 470, 'NHÀ BẠN DẶN GÌ KHI CẤT GẠO?', 1.0, 'pq', 920, 140, 42) + G(n, 'q', txt(540, 720, '?', 170, '#ffd24a'))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'q', a + d * .5, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'ruong'
@shot(23)
def s_binh_luan(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 800, 1040, 1.5) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 530, 'BÌNH LUẬN', 120, '#c0301a'))
    pop(n, 'cm', a + .2, .4, 30); cam(n, a, d, 'in', '540 800'); return c, 'ruong'

_names = ['s_mua_thung','s_ba_xua','s_ngheo','s_be_hoi','s_hat_ngoc','s_kho_nho','s_khap','s_kin_mat','s_nhua_long','s_cua_quy','s_hay_la','s_le_that','s_hoi_nuoc','s_moc_mot','s_do_di','s_kho_kha','s_kho_rao','s_toi_ot','s_dung_vet','s_yen_long','s_doi_hu','s_quy_gao','s_que_ban','s_binh_luan']
PLAN = [(i, 1.0, f, 0) for i, f in enumerate(_names)]
