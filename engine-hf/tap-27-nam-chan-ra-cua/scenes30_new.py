# ---------- cảnh tập 29 (chip 27): nằm chân ra cửa, dựng kiểu sinh động ----------
def _fin(n, a, d, m=None): cam(n, a, d, m or ['in', 'panR', 'out', 'panL', 'rise'][n % 5], '540 800')
def _p(n, key, a, t, dy=30, dur=.4): pop(n, key, a + t, dur, dy)
def _beat(n, key, a, d, lo=.92, hi=1.1, per=.7, org='50% 50%'):
    js(f"tl.fromTo('#s{n}_{key}',{{scale:{lo},transformOrigin:'{org}'}},{{scale:{hi},transformOrigin:'{org}',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.4:.2f});")
def _mv(n, key, a, t, x=0, y=0, dur=1.0, rot=0, ease='power1.inOut'):
    js(f"tl.to('#s{n}_{key}',{{x:{x},y:{y},rotation:{rot},duration:{dur},ease:'{ease}'}},{a+t:.2f});")
def _flip(n, key, a, t, cx, cy, dur=.9):
    js(f"tl.to('#s{n}_{key}',{{scaleX:-1,svgOrigin:'{cx} {cy}',duration:.3,ease:'power2.out'}},{a+t:.2f});tl.to('#s{n}_{key}',{{y:-46,duration:.15,ease:'power2.out'}},{a+t:.2f});tl.to('#s{n}_{key}',{{y:0,duration:.25,ease:'bounce.out'}},{a+t+.15:.2f});")
def _rot(n, key, a, t, deg, cx, cy, dur=.8):
    js(f"tl.to('#s{n}_{key}',{{rotation:{deg},svgOrigin:'{cx} {cy}',duration:{dur},ease:'power2.inOut'}},{a+t:.2f});")
def WK(n, key, inner): return G(n, key, G(n, key + 'b', inner))
def _walk(n, key, a, t, dx, dur):
    _mv(n, key, a, t, dx, 0, dur, 0, 'power1.inOut')
    js(f"tl.to('#s{n}_{key}b',{{y:-16,rotation:2,svgOrigin:'540 1000',duration:.22,yoyo:true,repeat:{max(1,int(dur/.22))},ease:'sine.inOut'}},{a+t:.2f});")
ZOOM_ON = True
ZS = 1.1
def _ty(y): return round(1040 + (y - 1500) / ZS) if ZOOM_ON else y
def _tt(n, text, col='#ffd24a', size=64): return title(n, text, col, _ty(300), round(size / ZS) if ZOOM_ON else size)
Y = 1040

def _monster(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-150 0 Q-170 -200 -60 -260 Q0 -300 60 -260 Q170 -200 150 0 Q100 -40 60 0 Q0 -50 -60 0 Q-100 -40 -150 0Z" fill="#0a0a1c" stroke="#4a4a9a" stroke-width="6"/>'
            '<ellipse cx="-50" cy="-170" rx="22" ry="30" fill="#ffe46a"/><ellipse cx="50" cy="-170" rx="22" ry="30" fill="#ffe46a"/><circle cx="-46" cy="-166" r="9" fill="#1a1a3a"/><circle cx="54" cy="-166" r="9" fill="#1a1a3a"/><path d="M-60 -70 Q0 -130 60 -70" stroke="#ffe46a" stroke-width="8" fill="none" stroke-linecap="round"/></g>')
def _roomplan(n):
    o = '<rect x="120" y="320" width="840" height="820" rx="8" fill="#e8c88a" stroke="#5a3a1a" stroke-width="16"/>' + ''.join(f'<path d="M136 {340+k*82} H944" stroke="#c8a864" stroke-width="3"/>' for k in range(10))
    o += '<rect x="946" y="600" width="34" height="260" fill="#efe3c6"/><path d="M946 600 H1000 M946 860 H1000" stroke="#5a3a1a" stroke-width="10"/>' + txt(880, 585, 'CỬA', 34, '#5a3a1a')
    o += '<rect x="170" y="360" width="150" height="110" rx="10" fill="#cdb890" stroke="#6a4020" stroke-width="7"/><circle cx="800" cy="960" r="60" fill="#cdb890" stroke="#6a4020" stroke-width="7"/>'
    return o
def _bedtop(x, y):
    return (f'<g transform="translate({x},{y})"><rect x="0" y="0" width="320" height="150" rx="14" fill="#c8a060" stroke="#6a4020" stroke-width="8"/><rect x="14" y="30" width="70" height="90" rx="18" fill="#fff3d6" stroke="#8a6a3a" stroke-width="5"/><circle cx="50" cy="75" r="30" fill="#f4c9a0" stroke="#5a3a1c" stroke-width="5"/><path d="M30 58 Q50 40 70 58Z" fill="#2a1a10"/>'
            '<rect x="90" y="22" width="190" height="106" rx="16" fill="#4a8ad8" stroke="#1a3a6a" stroke-width="6"/><ellipse cx="302" cy="52" rx="22" ry="14" fill="#f4c9a0" stroke="#5a3a1c" stroke-width="5"/><ellipse cx="302" cy="96" rx="22" ry="14" fill="#f4c9a0" stroke="#5a3a1c" stroke-width="5"/></g>')
def _flake(x, y, r=10): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e8f6ff" stroke="#8ac8f0" stroke-width="4"/>'
@shot(2, 1.0)
def s2a(n, a, d):
    c = U('bin', 540, 1780, 3.3) + G(n, 'q', txt(800, 480, '?', 200, '#ffd24a')); _p(n, 'q', a, .9); bob(n, 'q', a, d, 14, .8); _fin(n, a, d, 'in'); return c, 'ph29'
@shot(2, 1.0)
def s2b(n, a, d):
    c = U('bin', 270, 1600, 2.5) + U('ba', 820, 1600, 2.2); _fin(n, a, d, 'out'); return c, 'ph29'
@shot(3, 1.2)
def s3a(n, a, d):
    c = U('ba', 320, 1260, 2.4) + G(n, 'dr', '<rect x="640" y="420" width="240" height="460" rx="10" fill="#8a5a30" stroke="#3a1c08" stroke-width="10"/><circle cx="670" cy="650" r="16" fill="#e0b848"/>') + G(n, 'xm', xmark(760, 650, 190)) + _tt(n, 'CHÂN RA CỬA: KHÔNG NÊN', '#ff7a6a', 48)
    _p(n, 'dr', a, .4); _p(n, 'xm', a, 1.4); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'goc29'
@shot(3, .8)
def s3b(n, a, d):
    c = U('bin', 540, 1700, 3.0) + _tt(n, 'ÔNG BÀ DẶN RỒI', '#ffd24a', 66); _p(n, 'pq', a, .3); _fin(n, a, d, 'out'); return c, 'ph29'
@shot(4, 1.2)
def s4a(n, a, d):
    c = G(n, 'bn', be_nam(560, 1010, 1.0, True)) + G(n, 'am', ac_mong(380, 560, 1.5)) + G(n, 'mo', _monster(1250, 940, 1.3)) + G(n, 'fl', '<rect x="-300" y="-300" width="1700" height="2500" fill="#fff"/>')
    js(f"gsap.set('#s{n}_fl',{{opacity:0}});tl.to('#s{n}_fl',{{opacity:.8,duration:.06,yoyo:true,repeat:3,ease:'none'}},{a+1.3:.2f});tl.to('#s{n}_mo',{{x:-640,duration:1.6,ease:'power2.out'}},{a+.9:.2f});")
    _p(n, 'am', a, .5, -30); _rot(n, 'bn', a, 1.0, 2, 560, 1010, .3); _mv(n, 'bn', a, 1.3, 0, -90, .14, 0, 'power2.out'); _mv(n, 'bn', a, 1.45, 0, 0, .3, 0, 'bounce.out'); _fin(n, a, d); return c, 'dem29'
@shot(4, .8)
def s4b(n, a, d):
    c = G(n, 'bn', be_nam(640, 1040, 1.7, True)) + _tt(n, 'GIẤC NGỦ KHÔNG YÊN', '#ff7a6a', 58) + G(n, 'sw', '<path d="M150 760 q-14 26 0 40 q14 -14 0 -40Z M230 700 q-14 26 0 40 q14 -14 0 -40Z" fill="#8ad0ff"/>')
    js(f"tl.to('#s{n}_bn',{{rotation:2.6,svgOrigin:'640 1040',duration:.3,yoyo:true,repeat:{max(1,int(d/.3))},ease:'sine.inOut'}},{a+.4:.2f});"); _p(n, 'pq', a, .3); _p(n, 'sw', a, .8); _fin(n, a, d, 'in'); return c, 'dem29'
@shot(5, 1.0)
def s5a(n, a, d):
    c = G(n, 'h1', nha_nho(190, 880, 1.25)) + G(n, 'h2', nha_nho(540, 900, 1.25, '#f6e8d0')) + G(n, 'h3', nha_nho(890, 880, 1.25, '#eadcc0')) + G(n, 'k1', tick(190, 560, .9)) + G(n, 'k2', xmark(540, 560, 90)) + G(n, 'k3', txt(890, 620, '?', 170, '#ffd24a')) + _tt(n, 'TIN HAY KHÔNG TÙY MỖI NHÀ', '#ffd24a', 48)
    _p(n, 'h1', a, .2); _p(n, 'h2', a, .5); _p(n, 'h3', a, .8); _p(n, 'k1', a, 1.2); _p(n, 'k2', a, 1.6); _p(n, 'k3', a, 2.0); _p(n, 'pq', a, .3); _fin(n, a, d, 'panR'); return c, 'pho29'
@shot(5, 1.0)
def s5b(n, a, d):
    c = U('ba', 540, 1260, 2.4) + G(n, 'bl', bulb(800, 520, 1.2)) + _tt(n, 'MỘT LÝ DO ĐỜI THƯỜNG', '#ffd24a', 52); _p(n, 'bl', a, 1.0); _beat(n, 'bl', a + .6, d); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'hien29'
@shot(6, 1.2)
def s6a(n, a, d):
    c = G(n, 'pl', _roomplan(n)) + G(n, 'bd', _bedtop(300, 665)) + ''.join(f'<path class="s{n}_wv" d="M1010 {y} H360" stroke="#4a9ae8" stroke-width="16" stroke-dasharray="52 34" fill="none" stroke-linecap="round"/>' for y in (640, 730, 820)) + _tt(n, 'NẰM NGAY GIỮA DÒNG GIÓ', '#2a6ab8', 52)
    js(f"tl.to('.s{n}_wv',{{strokeDashoffset:-900,duration:{max(d,2):.2f},ease:'none'}},{a+.4:.2f});tl.from('.s{n}_wv',{{opacity:0,duration:.4,stagger:.2}},{a+.3:.2f});"); _p(n, 'pl', a, .1, 0); _p(n, 'bd', a, .5, 30); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'plan29'
@shot(8, 1.2)
def s8a(n, a, d):
    c = G(n, 'bn', be_nam(560, 1040, 1.5)) + ''.join(_flake(x, y) for x, y in ((820, 760), (900, 700), (760, 660), (960, 800))) + '<rect x="-100" y="500" width="1300" height="700" fill="#4a8ad8" opacity=".14"/>' + _tt(n, 'CHÂN LẠNH BUỐT', '#8ad0ff', 78)
    js(f"tl.to('#s{n}_bn',{{x:6,duration:.06,yoyo:true,repeat:{max(2,int(d/.06)-2)},ease:'none'}},{a+.5:.2f});"); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'ky29'
@shot(9, 1.0)
def s9a(n, a, d):
    c = U('ba', 540, 1260, 2.4) + _tt(n, 'CÒN NỮA, BÀ BẢO', '#ffd24a', 66); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'hien29'
@shot(11, 1.2)
def s11b(n, a, d):
    c = U('bin', 280, Y, 1.9) + G(n, 'ong', U('manO', 880, Y, 1.6)) + G(n, 'sp', '<ellipse cx="960" cy="1030" rx="230" ry="36" fill="#e8a040" opacity=".9"/>') + G(n, 'nc', noi_canh(470, 1030, .8)) + G(n, 'ex', txt(280, 520, 'ÁI!', 150, '#ff5a4a')) + G(n, 'ex2', txt(780, 520, 'ỐI!', 140, '#ff9a3a'))
    js(f"gsap.set('#s{n}_ong',{{rotation:-95,svgOrigin:'880 1040'}});tl.to('#s{n}_nc',{{rotation:360,svgOrigin:'470 980',duration:1.2,ease:'power2.out'}},{a:.2f});tl.to('#s{n}_ong',{{y:-6,duration:.3,yoyo:true,repeat:{max(1,int(d/.3))}}},{a+.4:.2f});")
    _p(n, 'sp', a, .2, 0, .2); _p(n, 'ex', a, .3); _p(n, 'ex2', a, .7); _fin(n, a, d); return c, 'ph29'
@shot(12, 1.2)
def s12a(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y, 1.0, True)) + gio(n, 'wd', 940, 760) + gio(n, 'w2', 940, 880, '#bfe4ff') + ''.join(_flake(x, y) for x, y in ((700, 700), (780, 640), (860, 800))) + '<rect x="-100" y="300" width="1300" height="1000" fill="#4a7ac8" opacity=".16"/>' + _tt(n, 'LẦN TRƯỚC LẠNH CẢ CHÂN', '#8ad0ff', 52)
    gio_go(n, 'wd', a, d, -380); gio_go(n, 'w2', a + .3, d, -380); _p(n, 'pq', a, .3); _fin(n, a, d); return c, 'ky29'
@shot(12, 1.0)
def s12b(n, a, d):
    c = U('bin', 540, 1750, 3.2) + ''.join(_flake(x, y, 9) for x, y in ((300, 520), (780, 560), (860, 760))); _fin(n, a, d, 'in'); return c, 'ky29'
@shot(14, 1.2)
def s14b(n, a, d):
    c = U('bin', 540, 1330, 2.8) + G(n, 'bk', '<path d="M-20 1250 Q540 1190 1100 1250 V2000 H-20Z" fill="#4a8ad8" stroke="#1a3a6a" stroke-width="9"/><path d="M200 1230 V2000 M460 1200 V2000 M720 1200 V2000 M940 1230 V2000" stroke="#9ac4f4" stroke-width="8" opacity=".7"/>')
    js(f"tl.from('#s{n}_bk',{{y:620,duration:1.2,ease:'power2.out'}},{a+.4:.2f});"); _fin(n, a, d, 'in'); return c, 'ph29'
@shot(16, 1.0)
def s16a(n, a, d):
    c = U('bin', 540, 1780, 3.3) + G(n, 'q', txt(820, 480, '?', 200, '#ffd24a')); _p(n, 'q', a, .6); bob(n, 'q', a, d, 14, .8); _fin(n, a, d, 'in'); return c, 'ph29'
@shot(16, 1.0)
def s16b(n, a, d):
    c = U('ba', 540, 1420, 3.0) + G(n, 'bl', bulb(820, 560, 1.1)); _p(n, 'bl', a, .6); _fin(n, a, d, 'in'); return c, 'ph29'
@shot(17, 1.2)
def s17a(n, a, d):
    c = G(n, 'pl', _roomplan(n)) + G(n, 'bd', _bedtop(300, 665)) + ''.join(f'<path class="s{n}_wv" d="M1010 {y} H360" stroke="#4a9ae8" stroke-width="16" stroke-dasharray="52 34" fill="none" stroke-linecap="round"/>' for y in (640, 730, 820)) + G(n, 'lo', '<path d="M1000 800 Q760 800 700 920 Q660 1000 540 1000" stroke="#e8a040" stroke-width="20" stroke-dasharray="40 26" fill="none" stroke-linecap="round"/>') + _tt(n, 'TRÁNH LUỒNG GIÓ VÀ LỐI ĐI', '#2a6ab8', 46)
    js(f"tl.to('.s{n}_wv',{{strokeDashoffset:-900,duration:{max(d,2):.2f},ease:'none'}},{a+.2:.2f});"); _p(n, 'pl', a, .1, 0); _p(n, 'bd', a, .3, 30); _p(n, 'lo', a, 1.6, 0); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'plan29'
@shot(17, 1.2)
def s17b(n, a, d):
    c = G(n, 'pl', _roomplan(n)) + G(n, 'bd', _bedtop(300, 665)) + G(n, 'tk', tick(230, 900, 1.2)) + _tt(n, 'CHỌN GÓC YÊN', '#3a9a3a', 70)
    js(f"tl.to('#s{n}_bd',{{x:-110,y:330,duration:1.3,ease:'power2.inOut'}},{a+.5:.2f});"); _p(n, 'pl', a, .1, 0); _p(n, 'tk', a, 1.8, 20); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'plan29'
@shot(18, 1.0)
def s18b(n, a, d):
    c = G(n, 'bn', be_nam(540, 1040, 1.7)) + G(n, 'hr', heart(860, 620, .7)) + G(n, 'h2', heart(300, 560, .5)) + '<rect x="-100" y="300" width="1300" height="1000" fill="#ffb040" opacity=".16"/>' + _tt(n, 'VỪA ẤM VỪA YÊN', '#ffd24a', 70)
    js(f"tl.to('#s{n}_bn',{{scale:1.015,svgOrigin:'540 1040',duration:1.2,yoyo:true,repeat:{max(1,int(d/1.2))},ease:'sine.inOut'}},{a:.2f});"); _p(n, 'hr', a, .6); _p(n, 'h2', a, 1.2); _beat(n, 'hr', a + .6, d, .9, 1.12, .8); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'chieu29'
@shot(19, 1.0)
def s19b(n, a, d):
    c = U('bin', 540, 1760, 3.2) + G(n, 'zz', zzz(780, 560, 1.1)); _p(n, 'zz', a, .6, 20); bob(n, 'zz', a, d, 14, 1.0); _fin(n, a, d, 'in'); return c, 'chieu29'
@shot(22, 1.0)
def s22a(n, a, d):
    c = U('bin', 280, Y, 2.0) + U('ba', 820, Y, 1.7) + plaque(n, 540, _ty(270), 'NHÀ BẠN CÓ AI DẶN', 1.0, 'pq', 960, 140, 58) + plaque(n, 540, _ty(350), 'KHÔNG NẰM CHÂN RA CỬA?', 1.0, 'pb', 960, 140, 50) + G(n, 'q', txt(540, 600, '?', 200, '#ffd24a'))
    _p(n, 'pq', a, .3); _p(n, 'pb', a, .6); _p(n, 'q', a, 1.3); bob(n, 'q', a, d, 14, .8); _fin(n, a, d, 'in'); return c, 'hien29'
@shot(23, 1.0)
def s23a(n, a, d):
    c = U('bin', 300, Y, 1.9) + U('ba', 800, Y, 1.5) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 530, 'BÌNH LUẬN', 120, '#c8301a'))
    _p(n, 'cm', a, .2); _fin(n, a, d); return c, 'hien29'

@shot(0, .8)
def s0_(n, a, d):
    c = G(n, 'pl', _roomplan(n)) + G(n, 'sb', '<path d="M1000 590 L430 470 L430 990 L1000 870Z" fill="#ffe27a" opacity=".38"/>') + G(n, 'bd', _bedtop(300, 665)) + G(n, 'zz', zzz(300, 600, 1.2)) + _tt(n, 'NHÌN TỪ TRÊN XUỐNG', '#2a6ab8', 54)
    js(f"tl.fromTo('#s{n}_sb',{{opacity:.15}},{{opacity:.5,duration:.8,yoyo:true,repeat:{max(1,int(d/.8))},ease:'sine.inOut'}},{a:.2f});"); _p(n, 'pl', a, .1, 0); _p(n, 'bd', a, .4, 30); _p(n, 'zz', a, .9, 20); bob(n, 'zz', a, d, 14, 1.0); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'plan29'
@shot(0, 1.0)
def s0a(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + G(n, 'zz', zzz(200, 640, 1.0)) + _tt(n, 'TRƯA NẮNG, BÉ NGỦ TRƯA')
    _p(n, 'ph', a, .2, 40); _p(n, 'bn', a, .5, 30); _p(n, 'zz', a, 1.2, 20); _p(n, 'pq', a, .3); bob(n, 'zz', a, d, 14, 1.0); _fin(n, a, d); return c, 'ph29'

@shot(0, 1.0)
def s0b(n, a, d):
    c = G(n, 'ft', chan(540, 900, 1.7)) + G(n, 'ar', khi_arrow(540, 600, 360, '#e03a2a', 22)) + _tt(n, 'CHÂN QUAY THẲNG RA CỬA', '#ff7a6a', 52)
    _p(n, 'ft', a, .2, 40); _p(n, 'ar', a, 1.0, 20); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'cua29'

@shot(1, 1.0)
def s1a(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + WK(n, 'bw', U('ba', -260, Y, 1.5)); _walk(n, 'bw', a, .1, 380, min(1.6, d - .3)); _fin(n, a, d, 'panR')
    return c, 'ph29'

@shot(1, 1.2)
def s1b(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + U('ba', 800, Y, 1.5) + G(n, 'ar', khi_arrow(420, 700, 260, '#3a9ad8', 20))
    _flip(n, 'bn', a, .9, 400, 912, .9); _p(n, 'ar', a, .6, 20); _fin(n, a, d); return c, 'ph29'

@shot(6, 1.2)
def s6b(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + gio(n, 'wd', 860, 760) + gio(n, 'w2', 860, 880)
    gio_go(n, 'wd', a, d, -420); gio_go(n, 'w2', a + .3, d, -420); _fin(n, a, d); return c, 'ph29'

@shot(7, 1.0)
def s7a(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + gio(n, 'wd', 900, 700) + gio(n, 'w2', 900, 800, '#bfe4ff') + gio(n, 'w3', 900, 900)
    gio_go(n, 'wd', a, d, -320); gio_go(n, 'w2', a + .2, d, -320); gio_go(n, 'w3', a + .4, d, -320); _fin(n, a, d, 'panR'); return c, 'ph29'

@shot(7, 1.0)
def s7b(n, a, d):
    c = G(n, 'ft', chan(700, 900, 1.6)) + gio(n, 'wd', 1000, 640) + gio(n, 'w2', 1000, 780) + gio(n, 'w3', 1000, 920)
    gio_go(n, 'wd', a, d, -420); gio_go(n, 'w2', a + .2, d, -420); gio_go(n, 'w3', a + .4, d, -420); _fin(n, a, d, 'in'); return c, 'cua29'

@shot(8, 1.0)
def s8b(n, a, d):
    c = U('bin', 540, Y, 2.1) + _tt(n, 'TỈNH DẬY MỎI VÀ NHỨC', '#ffd24a', 56); _p(n, 'pq', a, .3); _fin(n, a, d); return c, 'goc29'

@shot(9, 1.2)
def s9b(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + G(n, 'ln', '<path d="M1010 1130 Q760 1110 560 1160 Q420 1190 140 1180" stroke="#e03a2a" stroke-width="12" fill="none" stroke-dasharray="26 18" stroke-linecap="round"/><path d="M150 1150 l-40 30 l44 22" stroke="#e03a2a" stroke-width="12" fill="none" stroke-linecap="round"/>') + _tt(n, 'NGƯỜI ĐI QUA DỄ VẤP', '#ff7a6a', 56)
    c += WK(n, 'pp', U('manW', 1010, 1130, 1.25)); _walk(n, 'pp', a, .6, -870, 2.6); _p(n, 'ln', a, .5, 0); _p(n, 'pq', a, .3); _fin(n, a, d); return c, 'ph29'

@shot(10, 1.0)
def s10a(n, a, d):
    c = U('manO', 540, Y, 1.7) + G(n, 'nc', noi_canh(540, 1000, 1.1)); _p(n, 'nc', a, .5); _fin(n, a, d); return c, 'bep29'

@shot(10, 1.2)
def s10b(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + WK(n, 'og', U('manO', 960, Y - 4, 1.3)) + G(n, 'nc', noi_canh(960, 1020, .7)); _mv(n, 'nc', a, .3, -300, 0, 2.0, 0, 'none'); _walk(n, 'og', a, .3, -300, 2.0); _fin(n, a, d, 'panL'); return c, 'ph29'

@shot(11, 1.0)
def s11a(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + G(n, 'og', U('manO', 720, Y - 4, 1.3)) + G(n, 'nc', noi_canh(720, 1020, .7)) + G(n, 'sp', '<ellipse cx="640" cy="1000" rx="120" ry="26" fill="#e8a040" opacity=".9"/><circle cx="600" cy="960" r="12" fill="#e8a040"/><circle cx="700" cy="950" r="10" fill="#e8a040"/>') + G(n, 'ex', txt(640, 560, '!', 220, '#ff5a4a'))
    _rot(n, 'og', a, .6, -22, 720, 1040, .35); _rot(n, 'og', a, 1.1, -92, 720, 1040, .45); _mv(n, 'nc', a, .6, -80, -260, .5, -50); _mv(n, 'nc', a, 1.1, -140, 270, .45, -160, 'power2.in'); _p(n, 'sp', a, 1.5, 0, .2); _p(n, 'ex', a, .6); js(f"tl.fromTo('#s{n}_ex',{{scale:1}},{{scale:1.25,transformOrigin:'50% 50%',duration:.1,yoyo:true,repeat:3}},{a+1.55:.2f});tl.to('#s{n}',{{x:18,duration:.05,yoyo:true,repeat:7,ease:'none'}},{a+1.56:.2f});tl.to('#s{n}',{{x:0,duration:.05}},{a+2.0:.2f});"); _fin(n, a, d, 'panL'); return c, 'ph29'

@shot(13, 1.2)
def s13a(n, a, d):
    c = G(n, 'ph', phan(530, Y)) + G(n, 'bn', be_nam(530, Y)) + U('ba', 150, Y, 1.4) + G(n, 'tk', tick(560, 640, 1.1))
    js(f"gsap.set('#s{n}_bn',{{scaleX:-1,svgOrigin:'530 912'}});"); _p(n, 'tk', a, 1.0, 20); _fin(n, a, d); return c, 'ph29'

@shot(13, 1.0)
def s13b(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + WK(n, 'og', U('manO', 990, Y - 4, 1.3)) + G(n, 'nc', noi_canh(990, 1020, .7)) + G(n, 'tk', tick(620, 660, 1.0))
    js(f"gsap.set('#s{n}_bn',{{scaleX:-1,svgOrigin:'470 912'}});"); _mv(n, 'nc', a, .2, -700, 0, 2.4, 0, 'none'); _walk(n, 'og', a, .2, -700, 2.4); _p(n, 'tk', a, 1.6, 20); _fin(n, a, d, 'panL'); return c, 'ph29'

@shot(13, .7)
def s13c(n, a, d):
    c = U('bin', 540, 1780, 3.3) + G(n, 'tk', tick(820, 560, 1.2)); _p(n, 'tk', a, .5, 20); _fin(n, a, d, 'in'); return c, 'goc29'
@shot(15, .7)
def s15c(n, a, d):
    c = U('ba', 540, 1500, 3.0) + G(n, 'sn', '<circle cx="860" cy="470" r="70" fill="#ffd96a" opacity=".8"/>'); _p(n, 'sn', a, .4, 0); _fin(n, a, d, 'in'); return c, 'ph29'
@shot(18, .7)
def s18c(n, a, d):
    c = U('bin', 540, 1780, 3.3) + G(n, 'hr', heart(820, 520, 1.1)); _p(n, 'hr', a, .4); _beat(n, 'hr', a + .5, d, .9, 1.12, .8); _fin(n, a, d, 'in'); return c, 'chieu29'
@shot(14, 1.0)
def s14a(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + G(n, 'ar', khi_arrow(400, 700, 280, '#3a9ad8', 20)); _flip(n, 'bn', a, .5, 400, 912, .9); _p(n, 'ar', a, .3, 20); _fin(n, a, d); return c, 'ph29'

@shot(15, 1.0)
def s15a(n, a, d):
    c = G(n, 'rm', rem_cua(190, 700, 1.0, .35)) + WK(n, 'bw', U('ba', 1000, Y, 1.6))
    js(f"tl.to('#s{n}_rm',{{scaleX:1.5,svgOrigin:'130 700',duration:1.2,ease:'power1.inOut'}},{a+1.0:.2f});"); _walk(n, 'bw', a, .0, -400, 1.0); _fin(n, a, d, 'panL'); return c, 'ph29'

@shot(15, 1.0)
def s15b(n, a, d):
    c = G(n, 'cl', cua_la(830, 1040, 1.0, 0)) + U('ba', 560, Y, 1.6)
    c += G(n, 'dim', '<rect x="-100" y="-100" width="1300" height="2100" fill="#3a2040"/>'); js(f"gsap.set('#s{n}_dim',{{opacity:0}});tl.to('#s{n}_dim',{{opacity:.3,duration:1.4}},{a+.8:.2f});gsap.set('#s{n}_cl',{{scaleX:.15,svgOrigin:'830 700'}});tl.to('#s{n}_cl',{{scaleX:1,svgOrigin:'830 700',duration:1.2,ease:'power1.inOut'}},{a+.3:.2f});"); _fin(n, a, d, 'panR'); return c, 'ph29'

@shot(18, 1.0)
def s18a(n, a, d):
    c = G(n, 'ph', phan(440, Y)) + G(n, 'bn', be_nam(440, Y)) + G(n, 'hr', heart(840, 760, .8))
    js(f"gsap.set('#s{n}_bn',{{scaleX:-1,svgOrigin:'440 912'}});"); _p(n, 'hr', a, .8); _beat(n, 'hr', a + .6, d, .9, 1.12, .8); _fin(n, a, d); return c, 'ph29'

@shot(19, 1.0)
def s19a(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + G(n, 'zz', zzz(180, 660, 1.0))
    js(f"gsap.set('#s{n}_bn',{{scaleX:-1,svgOrigin:'470 912'}});tl.to('#s{n}_bn',{{y:-6,duration:1.2,yoyo:true,repeat:{max(1,int(d/1.2))},ease:'sine.inOut'}},{a:.2f});"); _p(n, 'zz', a, .6, 20); bob(n, 'zz', a, d, 14, 1.0); _fin(n, a, d); return c, 'chieu29'

@shot(20, 1.2)
def s20a(n, a, d):
    c = G(n, 'ph', phan(470, Y)) + G(n, 'bn', be_nam(470, Y)) + U('ba', 850, Y, 1.5) + G(n, 'qt', quat(640, 640, 1.0))
    js(f"gsap.set('#s{n}_bn',{{scaleX:-1,svgOrigin:'470 912'}});tl.to('#s{n}_qt',{{rotation:18,svgOrigin:'640 700',duration:.4,yoyo:true,repeat:{max(1,int(d/.4))},ease:'sine.inOut'}},{a+.3:.2f});"); _fin(n, a, d); return c, 'chieu29'

@shot(20, .8)
def s20b(n, a, d):
    c = U('ba', 540, Y, 2.0) + G(n, 'hr', heart(540, 560, .8)); _p(n, 'hr', a, .5); _beat(n, 'hr', a + .5, d, .9, 1.12, .8); _fin(n, a, d, 'in'); return c, 'chieu29'

@shot(21, 1.0)
def s21a(n, a, d):
    c = G(n, 'i1', ac_mong(190, 760, .8)) + G(n, 'i2', gio(n, 'x', 410, 640, '#9ad0ff', 3)) + G(n, 'i3', noi_canh(850, 800, 1.0) + '<path d="M740 880 q-20 -30 -60 -10" stroke="#e03a2a" stroke-width="10" fill="none" stroke-linecap="round"/>') + _tt(n, 'GIẤC YÊN, GIÓ LẠNH, VẤP NGÃ', '#ffd24a', 46)
    _p(n, 'i1', a, .3); _p(n, 'i2', a, 1.2); _p(n, 'i3', a, 2.2); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'hien29'

@shot(21, 1.0)
def s21b(n, a, d):
    c = U('ba', 200, Y, 1.4) + U('bin', 480, Y, 1.4) + U('manO', 880, Y, 1.4) + G(n, 'sh', shield(680, 620, .9)) + G(n, 'hr', heart(680, 820, .6)) + _tt(n, 'ẤM CHÂN, YÊN GIẤC, AN TOÀN', '#8ae08a', 46)
    _p(n, 'sh', a, .5); _p(n, 'hr', a, 1.1); _p(n, 'pq', a, .3); _beat(n, 'hr', a + 1.0, d, .9, 1.12, .8); _fin(n, a, d); return c, 'hien29'

_shots = sorted([(r, f.__name__) for r, w, f, dy in SCENES if f.__name__[:1] == 's' and f.__name__[1:2].isdigit()], key=lambda t: t[0:2])
_wt = {f.__name__: w for r, w, f, dy in SCENES}
PLAN = [(r, _wt[nm], nm, 0) for r, nm in _shots]
