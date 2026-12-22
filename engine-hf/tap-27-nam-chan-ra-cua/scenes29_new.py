# ---------- cảnh tập 29 (chip 27): nằm chân ra cửa, dựng kiểu sinh động ----------
def _fin(n, a, d, m=None): cam(n, a, d, m or ['in', 'panR', 'out', 'panL', 'rise'][n % 5], '540 800')
def _p(n, key, a, t, dy=30, dur=.4): pop(n, key, a + t, dur, dy)
def _beat(n, key, a, d, lo=.92, hi=1.1, per=.7, org='50% 50%'):
    js(f"tl.fromTo('#s{n}_{key}',{{scale:{lo},transformOrigin:'{org}'}},{{scale:{hi},transformOrigin:'{org}',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.4:.2f});")
def _mv(n, key, a, t, x=0, y=0, dur=1.0, rot=0, ease='power1.inOut'):
    js(f"tl.to('#s{n}_{key}',{{x:{x},y:{y},rotation:{rot},duration:{dur},ease:'{ease}'}},{a+t:.2f});")
def _flip(n, key, a, t, cx, cy, dur=.9):
    js(f"tl.to('#s{n}_{key}',{{scaleX:-1,svgOrigin:'{cx} {cy}',duration:{dur},ease:'power2.inOut'}},{a+t:.2f});")
def _rot(n, key, a, t, deg, cx, cy, dur=.8):
    js(f"tl.to('#s{n}_{key}',{{rotation:{deg},svgOrigin:'{cx} {cy}',duration:{dur},ease:'power2.inOut'}},{a+t:.2f});")
def _tt(n, text, col='#ffd24a', size=64): return title(n, text, col, 300, size)
Y = 1040
# ----- câu 0 -----
@shot(0, 1.0)
def s0a(n, a, d):
    c = G(n, 'ph', phan(400, Y)) + G(n, 'bn', be_nam(400, Y)) + G(n, 'zz', zzz(200, 640, 1.0)) + _tt(n, 'TRƯA NẮNG, BÉ NGỦ TRƯA')
    _p(n, 'ph', a, .2, 40); _p(n, 'bn', a, .5, 30); _p(n, 'zz', a, 1.2, 20); _p(n, 'pq', a, .3); bob(n, 'zz', a, d, 14, 1.0); _fin(n, a, d); return c, 'ph29'
@shot(0, 1.0)
def s0b(n, a, d):
    c = G(n, 'ft', chan(540, 900, 1.7)) + G(n, 'ar', khi_arrow(540, 600, 360, '#e03a2a', 22)) + _tt(n, 'CHÂN QUAY THẲNG RA CỬA', '#ff7a6a', 52)
    _p(n, 'ft', a, .2, 40); _p(n, 'ar', a, 1.0, 20); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'cua29'
# ----- câu 1 -----
@shot(1, 1.0)
def s1a(n, a, d):
    c = G(n, 'ph', phan(400, Y)) + G(n, 'bn', be_nam(400, Y)) + U('ba', 120, Y, 1.5)
    return c, 'ph29'
@shot(1, 1.2)
def s1b(n, a, d):
    c = G(n, 'ph', phan(400, Y)) + G(n, 'bn', be_nam(400, Y)) + U('ba', 800, Y, 1.5) + G(n, 'ar', khi_arrow(420, 700, 260, '#3a9ad8', 20))
    _flip(n, 'bn', a, .9, 400, 912, .9); _p(n, 'ar', a, .6, 20); _fin(n, a, d); return c, 'ph29'
@shot(1, .8)
def s1c(n, a, d):
    c = G(n, 'ph', phan(400, Y)) + G(n, 'bn', be_nam(400, Y), ' transform="translate(0,0)"') + G(n, 'tk', tick(540, 640, 1.1))
    js(f"gsap.set('#s{n}_bn',{{scaleX:-1,svgOrigin:'400 912'}});"); _p(n, 'tk', a, .5, 20); _fin(n, a, d); return c, 'ph29'
# ----- câu 2 -----
@shot(2, 1.0)
def s2a(n, a, d):
    c = U('bin', 300, Y, 1.9) + U('ba', 820, Y, 1.5) + G(n, 'q', txt(300, 520, '?', 190, '#ffd24a')); _p(n, 'q', a, .8); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'ph29'
@shot(2, .8)
def s2b(n, a, d):
    c = U('bin', 540, Y, 2.5) + G(n, 'q', txt(540, 330, '?', 170, '#ffd24a')); _p(n, 'q', a, .4); _fin(n, a, d, 'in'); return c, 'goc29'
# ----- câu 3 -----
@shot(3, 1.2)
def s3a(n, a, d):
    c = U('ba', 330, Y, 1.7) + G(n, 'tb', '<ellipse cx="740" cy="640" rx="260" ry="190" fill="#fff6dc" stroke="#6a4020" stroke-width="8"/><circle cx="560" cy="860" r="26" fill="#fff6dc" stroke="#6a4020" stroke-width="7"/><circle cx="500" cy="920" r="14" fill="#fff6dc" stroke="#6a4020" stroke-width="6"/>') + G(n, 'ic', chan(660, 660, .8) + '<path d="M780 600 h120 l-40 -40 M900 600 l-40 40" stroke="#e03a2a" stroke-width="10" fill="none" stroke-linecap="round"/>') + G(n, 'xm', xmark(740, 650, 190))
    _p(n, 'tb', a, .5); _p(n, 'ic', a, 1.0); _p(n, 'xm', a, 1.8); _fin(n, a, d); return c, 'goc29'
@shot(3, .8)
def s3b(n, a, d):
    c = U('ba', 800, Y, 1.7) + U('bin', 260, Y, 1.7) + _tt(n, 'ÔNG BÀ DẶN RỒI', '#ffd24a', 66); _p(n, 'pq', a, .3); _fin(n, a, d); return c, 'goc29'
# ----- câu 4 -----
@shot(4, 1.2)
def s4a(n, a, d):
    c = G(n, 'ph', phan(400, Y)) + G(n, 'bn', be_nam(400, Y, 1.0, True)) + G(n, 'am', ac_mong(330, 560, 1.15)); _p(n, 'ph', a, .2, 30); _p(n, 'am', a, .8, -30); _rot(n, 'bn', a, 1.0, -3, 400, 912, .3); js(f"tl.to('#s{n}_bn',{{rotation:3,svgOrigin:'400 912',duration:.35,yoyo:true,repeat:{max(1,int(d/.35))},ease:'sine.inOut'}},{a+1.3:.2f});"); _fin(n, a, d); return c, 'ph29'
@shot(4, .8)
def s4b(n, a, d):
    c = U('bin', 540, Y, 2.1) + G(n, 'am', ac_mong(540, 480, 1.0)) + _tt(n, 'GIẤC NGỦ KHÔNG YÊN', '#ff7a6a', 58); _p(n, 'am', a, .3, -30); _p(n, 'pq', a, .3); _fin(n, a, d); return c, 'goc29'
# ----- câu 5 -----
@shot(5, 1.0)
def s5a(n, a, d):
    c = U('ba', 800, Y, 1.7) + U('bin', 260, Y, 1.7) + G(n, 'bl', bulb(800, 600, 1.1)); _p(n, 'bl', a, 1.0); _beat(n, 'bl', a + .6, d); _fin(n, a, d); return c, 'goc29'
@shot(5, 1.0)
def s5b(n, a, d):
    c = G(n, 'h1', nha_nho(220, 900, 1.2)) + G(n, 'h2', nha_nho(540, 900, 1.2, '#f6e8d0')) + G(n, 'h3', nha_nho(860, 900, 1.2, '#eadcc0')) + G(n, 'q', txt(540, 560, '?', 200, '#ffd24a')) + _tt(n, 'TIN HAY KHÔNG TÙY MỖI NHÀ', '#ffd24a', 50)
    _p(n, 'h1', a, .2); _p(n, 'h2', a, .5); _p(n, 'h3', a, .8); _p(n, 'q', a, 1.2); _p(n, 'pq', a, .3); bob(n, 'q', a, d, 12, .8); _fin(n, a, d); return c, 'goc29'
# ----- câu 6 -----
@shot(6, 1.0)
def s6a(n, a, d):
    c = U('manO', 200, Y, 1.0) + U('ba', 900, Y, 1.0) + _tt(n, 'CỬA LÀ LỐI RA VÀO', '#ffd24a', 66)
    _p(n, 'pq', a, .3); _fin(n, a, d); return c, 'cua29'
@shot(6, 1.2)
def s6b(n, a, d):
    c = G(n, 'ph', phan(400, Y)) + G(n, 'bn', be_nam(400, Y)) + gio(n, 'wd', 860, 760) + gio(n, 'w2', 860, 880)
    gio_go(n, 'wd', a, d, -420); gio_go(n, 'w2', a + .3, d, -420); _fin(n, a, d); return c, 'ph29'
# ----- câu 7 -----
@shot(7, 1.0)
def s7a(n, a, d):
    c = G(n, 'ph', phan(400, Y)) + G(n, 'bn', be_nam(400, Y)) + gio(n, 'wd', 900, 700) + gio(n, 'w2', 900, 800, '#bfe4ff') + gio(n, 'w3', 900, 900)
    gio_go(n, 'wd', a, d, -320); gio_go(n, 'w2', a + .2, d, -320); gio_go(n, 'w3', a + .4, d, -320); _fin(n, a, d, 'panR'); return c, 'ph29'
@shot(7, 1.0)
def s7b(n, a, d):
    c = G(n, 'ft', chan(700, 900, 1.6)) + gio(n, 'wd', 1000, 640) + gio(n, 'w2', 1000, 780) + gio(n, 'w3', 1000, 920)
    gio_go(n, 'wd', a, d, -420); gio_go(n, 'w2', a + .2, d, -420); gio_go(n, 'w3', a + .4, d, -420); _fin(n, a, d, 'in'); return c, 'cua29'
# ----- câu 8 -----
@shot(8, 1.0)
def s8a(n, a, d):
    c = G(n, 'ft', chan(540, 900, 1.7, True)) + _tt(n, 'CHÂN LẠNH BUỐT', '#8ad0ff', 78)
    _p(n, 'ft', a, .2, 30); _p(n, 'pq', a, .3); js(f"tl.to('#s{n}_ft',{{x:8,duration:.07,yoyo:true,repeat:{max(2,int(d/.07)-2)},ease:'none'}},{a+.5:.2f});"); _fin(n, a, d, 'in'); return c, 'cua29'
@shot(8, 1.0)
def s8b(n, a, d):
    c = U('bin', 540, Y, 2.1) + _tt(n, 'TỈNH DẬY MỎI VÀ NHỨC', '#ffd24a', 56); _p(n, 'pq', a, .3); _fin(n, a, d); return c, 'goc29'
# ----- câu 9 -----
@shot(9, 1.0)
def s9a(n, a, d):
    c = U('ba', 200, Y, 1.5) + U('bin', 880, Y, 1.5) + _tt(n, 'CÒN NỮA, BÀ BẢO', '#ffd24a', 66); _p(n, 'pq', a, .3); _fin(n, a, d); return c, 'goc29'
@shot(9, 1.2)
def s9b(n, a, d):
    c = G(n, 'ph', phan(400, Y)) + G(n, 'bn', be_nam(400, Y)) + G(n, 'ln', '<path d="M1010 1130 Q760 1110 560 1160 Q420 1190 140 1180" stroke="#e03a2a" stroke-width="12" fill="none" stroke-dasharray="26 18" stroke-linecap="round"/><path d="M150 1150 l-40 30 l44 22" stroke="#e03a2a" stroke-width="12" fill="none" stroke-linecap="round"/>') + _tt(n, 'NGƯỜI ĐI QUA DỄ VẤP', '#ff7a6a', 56)
    _p(n, 'ln', a, .5, 0); _p(n, 'pq', a, .3); _fin(n, a, d); return c, 'ph29'
# ----- câu 10 -----
@shot(10, 1.0)
def s10a(n, a, d):
    c = U('manO', 540, Y, 1.7) + G(n, 'nc', noi_canh(540, 780, 1.1)); _p(n, 'nc', a, .5); _fin(n, a, d); return c, 'bep29'
@shot(10, 1.2)
def s10b(n, a, d):
    c = G(n, 'ph', phan(400, Y)) + G(n, 'bn', be_nam(400, Y)) + U('manO', 960, Y - 4, 1.3) + G(n, 'nc', noi_canh(1000, 730, .7)); _mv(n, 'nc', a, .3, -300, 0, 2.0, 0, 'none'); _fin(n, a, d); return c, 'ph29'
# ----- câu 11 -----
@shot(11, 1.0)
def s11a(n, a, d):
    c = G(n, 'ph', phan(400, Y)) + G(n, 'bn', be_nam(400, Y)) + U('manO', 720, Y - 4, 1.3) + G(n, 'nc', noi_canh(640, 730, .7)) + G(n, 'sp', '<ellipse cx="640" cy="1000" rx="120" ry="26" fill="#e8a040" opacity=".9"/><circle cx="600" cy="960" r="12" fill="#e8a040"/><circle cx="700" cy="950" r="10" fill="#e8a040"/>') + G(n, 'ex', txt(640, 560, '!', 220, '#ff5a4a'))
    _mv(n, 'nc', a, .6, -80, -260, .5, -50); _mv(n, 'nc', a, 1.1, -140, 270, .45, -160, 'power2.in'); _p(n, 'sp', a, 1.5, 0, .2); _p(n, 'ex', a, .6); js(f"tl.fromTo('#s{n}_ex',{{scale:1}},{{scale:1.25,transformOrigin:'50% 50%',duration:.1,yoyo:true,repeat:3}},{a+1.55:.2f});tl.to('#s{n}',{{x:18,duration:.05,yoyo:true,repeat:7,ease:'none'}},{a+1.56:.2f});tl.to('#s{n}',{{x:0,duration:.05}},{a+2.0:.2f});"); _fin(n, a, d, 'panL'); return c, 'ph29'
@shot(11, 1.2)
def s11b(n, a, d):
    c = U('bin', 300, Y, 1.9) + U('manO', 800, Y, 1.7) + G(n, 'ex', txt(300, 470, 'ÁI!', 150, '#ff5a4a')) + G(n, 'ex2', txt(800, 330, 'ỐI!', 140, '#ff9a3a')); _p(n, 'ex', a, .3); _p(n, 'ex2', a, .6); _fin(n, a, d); return c, 'goc29'
# ----- câu 12 -----
@shot(12, 1.0)
def s12a(n, a, d):
    c = U('bin', 330, Y, 1.9) + G(n, 'tb', '<ellipse cx="760" cy="620" rx="260" ry="200" fill="#fff6dc" stroke="#6a4020" stroke-width="8"/><circle cx="520" cy="860" r="26" fill="#fff6dc" stroke="#6a4020" stroke-width="7"/><circle cx="460" cy="920" r="14" fill="#fff6dc" stroke="#6a4020" stroke-width="6"/>') + G(n, 'ic', chan(760, 650, .85, True)); _p(n, 'tb', a, .4); _p(n, 'ic', a, .9); _fin(n, a, d); return c, 'goc29'
@shot(12, 1.0)
def s12b(n, a, d):
    c = U('bin', 540, Y, 2.2) + _tt(n, 'LẦN TRƯỚC LẠNH CẢ CHÂN', '#8ad0ff', 54); _p(n, 'pq', a, .3); _fin(n, a, d); return c, 'goc29'
# ----- câu 13 -----
@shot(13, 1.2)
def s13a(n, a, d):
    c = G(n, 'ph', phan(500, Y)) + G(n, 'bn', be_nam(500, Y)) + U('ba', 150, Y, 1.4) + G(n, 'tk', tick(560, 640, 1.1))
    js(f"gsap.set('#s{n}_bn',{{scaleX:-1,svgOrigin:'500 912'}});"); _p(n, 'tk', a, 1.0, 20); _fin(n, a, d); return c, 'ph29'
@shot(13, 1.0)
def s13b(n, a, d):
    c = G(n, 'ph', phan(400, Y)) + G(n, 'bn', be_nam(400, Y)) + U('manO', 990, Y - 4, 1.3) + G(n, 'nc', noi_canh(1030, 730, .7)) + G(n, 'tk', tick(620, 660, 1.0))
    js(f"gsap.set('#s{n}_bn',{{scaleX:-1,svgOrigin:'400 912'}});"); _mv(n, 'nc', a, .2, -700, 0, 2.4, 0, 'none'); _p(n, 'tk', a, 1.6, 20); _fin(n, a, d, 'panL'); return c, 'ph29'
# ----- câu 14 -----
@shot(14, 1.0)
def s14a(n, a, d):
    c = G(n, 'ph', phan(400, Y)) + G(n, 'bn', be_nam(400, Y)) + G(n, 'ar', khi_arrow(400, 700, 280, '#3a9ad8', 20)); _flip(n, 'bn', a, .5, 400, 912, .9); _p(n, 'ar', a, .3, 20); _fin(n, a, d); return c, 'ph29'
@shot(14, 1.0)
def s14b(n, a, d):
    c = G(n, 'ft', chan(540, 900, 1.7)) + G(n, 'ch', '<path d="M140 1050 L940 1050 L940 800 Q540 720 140 800Z" fill="#4a8ad8" stroke="#1a3a6a" stroke-width="8"/><path d="M200 700 V1050 M420 670 V1050 M660 670 V1050 M880 700 V1050" stroke="#9ac4f4" stroke-width="7" opacity=".7"/>')
    _mv(n, 'ch', a, .2, 0, 0, .1); js(f"tl.from('#s{n}_ch',{{y:520,duration:1.1,ease:'power2.out'}},{a+.4:.2f});"); _fin(n, a, d, 'in'); return c, 'goc29'
# ----- câu 15 -----
@shot(15, 1.0)
def s15a(n, a, d):
    c = G(n, 'rm', rem_cua(190, 700, 1.0, .35)) + U('ba', 600, Y, 1.6)
    js(f"tl.to('#s{n}_rm',{{scaleX:1.5,svgOrigin:'130 700',duration:1.2,ease:'power1.inOut'}},{a+.5:.2f});"); _fin(n, a, d); return c, 'ph29'
@shot(15, 1.0)
def s15b(n, a, d):
    c = G(n, 'cl', cua_la(830, 1040, 1.0, 0)) + U('ba', 560, Y, 1.6)
    js(f"gsap.set('#s{n}_cl',{{scaleX:.15,svgOrigin:'830 700'}});tl.to('#s{n}_cl',{{scaleX:1,svgOrigin:'830 700',duration:1.2,ease:'power1.inOut'}},{a+.3:.2f});"); _fin(n, a, d, 'panR'); return c, 'ph29'
# ----- câu 16 -----
@shot(16, 1.0)
def s16a(n, a, d):
    c = U('bin', 300, Y, 1.9) + U('ba', 820, Y, 1.5) + G(n, 'q', txt(300, 520, '?', 190, '#ffd24a')); _p(n, 'q', a, .6); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'goc29'
@shot(16, 1.0)
def s16b(n, a, d):
    c = U('ba', 540, Y, 2.0) + G(n, 'bl', bulb(540, 520, 1.0)); _p(n, 'bl', a, .6); _fin(n, a, d, 'in'); return c, 'goc29'
# ----- câu 17: sơ đồ nhìn từ trên xuống -----
def _plan(n, k):
    o = '<rect x="140" y="420" width="800" height="640" rx="10" fill="#f6ecd2" stroke="#6a4020" stroke-width="12"/><rect x="900" y="620" width="80" height="240" fill="#bfe8ff" stroke="#6a4020" stroke-width="8"/>' + txt(940, 600, 'CỬA', 40, '#6a4020')
    o += '<rect x="260" y="500" width="150" height="320" rx="10" fill="#c8a060" stroke="#6a4020" stroke-width="8"/>'  # giường giữa nhà
    return o
@shot(17, 1.0)
def s17a(n, a, d):
    c = G(n, 'pl', _plan(n, 0)) + G(n, 'wd', '<path d="M940 740 H260" stroke="#4a9ae8" stroke-width="22" stroke-dasharray="40 24" fill="none" stroke-linecap="round"/><path d="M290 700 l-50 40 l50 40" stroke="#4a9ae8" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/>') + _tt(n, 'TRÁNH LUỒNG GIÓ', '#8ad0ff', 66)
    _p(n, 'pl', a, .2); _p(n, 'wd', a, 1.0, 0); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'goc29'
@shot(17, 1.0)
def s17b(n, a, d):
    c = G(n, 'pl', _plan(n, 1)) + G(n, 'lo', '<path d="M940 820 H540 Q420 820 420 920 V1030" stroke="#e8a040" stroke-width="22" stroke-dasharray="40 24" fill="none" stroke-linecap="round"/>') + _tt(n, 'VÀ LỐI ĐI LẠI', '#ffb06a', 66)
    _p(n, 'pl', a, .2); _p(n, 'lo', a, .8, 0); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'goc29'
@shot(17, 1.0)
def s17c(n, a, d):
    o = '<rect x="140" y="420" width="800" height="640" rx="10" fill="#f6ecd2" stroke="#6a4020" stroke-width="12"/><rect x="900" y="620" width="80" height="240" fill="#bfe8ff" stroke="#6a4020" stroke-width="8"/>' + txt(940, 600, 'CỬA', 40, '#6a4020')
    c = G(n, 'pl', o) + G(n, 'bd', '<rect x="170" y="880" width="320" height="150" rx="10" fill="#c8a060" stroke="#6a4020" stroke-width="8"/>') + G(n, 'tk', tick(330, 780, 1.1)) + _tt(n, 'CHỌN GÓC YÊN', '#8ae08a', 70)
    _p(n, 'pl', a, .2); _p(n, 'bd', a, .6); _p(n, 'tk', a, 1.2); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'goc29'
# ----- câu 18 -----
@shot(18, 1.0)
def s18a(n, a, d):
    c = G(n, 'ph', phan(440, Y)) + G(n, 'bn', be_nam(440, Y)) + G(n, 'hr', heart(840, 760, .8))
    js(f"gsap.set('#s{n}_bn',{{scaleX:-1,svgOrigin:'440 912'}});"); _p(n, 'hr', a, .8); _beat(n, 'hr', a + .6, d, .9, 1.12, .8); _fin(n, a, d); return c, 'goc29'
@shot(18, 1.0)
def s18b(n, a, d):
    c = G(n, 'ft', chan(540, 900, 1.6)) + G(n, 'ch', '<path d="M60 1050 L1020 1050 L1020 780 Q540 690 60 780Z" fill="#e8a040" stroke="#7a4a14" stroke-width="8"/><path d="M200 780 V1050 M420 750 V1050 M660 750 V1050 M880 780 V1050" stroke="#ffd890" stroke-width="7" opacity=".7"/>') + _tt(n, 'VỪA ẤM VỪA YÊN', '#ffd24a', 70); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'goc29'
# ----- câu 19 -----
@shot(19, 1.0)
def s19a(n, a, d):
    c = G(n, 'ph', phan(400, Y)) + G(n, 'bn', be_nam(400, Y)) + G(n, 'zz', zzz(180, 660, 1.0))
    js(f"gsap.set('#s{n}_bn',{{scaleX:-1,svgOrigin:'400 912'}});tl.to('#s{n}_bn',{{y:-6,duration:1.2,yoyo:true,repeat:{max(1,int(d/1.2))},ease:'sine.inOut'}},{a:.2f});"); _p(n, 'zz', a, .6, 20); bob(n, 'zz', a, d, 14, 1.0); _fin(n, a, d); return c, 'goc29'
@shot(19, 1.0)
def s19b(n, a, d):
    c = U('bin', 540, Y, 2.3) + G(n, 'zz', zzz(780, 600, 1.1)); _p(n, 'zz', a, .6, 20); bob(n, 'zz', a, d, 14, 1.0); _fin(n, a, d, 'in'); return c, 'goc29'
# ----- câu 20 -----
@shot(20, 1.2)
def s20a(n, a, d):
    c = G(n, 'ph', phan(400, Y)) + G(n, 'bn', be_nam(400, Y)) + U('ba', 850, Y, 1.5) + G(n, 'qt', quat(640, 640, 1.0))
    js(f"gsap.set('#s{n}_bn',{{scaleX:-1,svgOrigin:'400 912'}});tl.to('#s{n}_qt',{{rotation:18,svgOrigin:'640 700',duration:.4,yoyo:true,repeat:{max(1,int(d/.4))},ease:'sine.inOut'}},{a+.3:.2f});"); _fin(n, a, d); return c, 'goc29'
@shot(20, .8)
def s20b(n, a, d):
    c = U('ba', 540, Y, 2.0) + G(n, 'hr', heart(540, 560, .8)); _p(n, 'hr', a, .5); _beat(n, 'hr', a + .5, d, .9, 1.12, .8); _fin(n, a, d, 'in'); return c, 'goc29'
# ----- câu 21: tổng kết ba ý -----
@shot(21, 1.0)
def s21a(n, a, d):
    c = G(n, 'i1', ac_mong(190, 760, .8)) + G(n, 'i2', gio(n, 'x', 410, 640, '#9ad0ff', 3)) + G(n, 'i3', noi_canh(850, 800, 1.0) + '<path d="M740 880 q-20 -30 -60 -10" stroke="#e03a2a" stroke-width="10" fill="none" stroke-linecap="round"/>') + _tt(n, 'GIẤC YÊN, GIÓ LẠNH, VẤP NGÃ', '#ffd24a', 46)
    _p(n, 'i1', a, .3); _p(n, 'i2', a, 1.2); _p(n, 'i3', a, 2.2); _p(n, 'pq', a, .3); _fin(n, a, d, 'in'); return c, 'goc29'
@shot(21, 1.0)
def s21b(n, a, d):
    c = U('ba', 200, Y, 1.4) + U('bin', 480, Y, 1.4) + U('manO', 880, Y, 1.4) + G(n, 'sh', shield(680, 620, .9)) + G(n, 'hr', heart(680, 820, .6)) + _tt(n, 'ẤM CHÂN, YÊN GIẤC, AN TOÀN', '#8ae08a', 46)
    _p(n, 'sh', a, .5); _p(n, 'hr', a, 1.1); _p(n, 'pq', a, .3); _beat(n, 'hr', a + 1.0, d, .9, 1.12, .8); _fin(n, a, d); return c, 'goc29'
# ----- câu 22 -----
@shot(22, 1.0)
def s22a(n, a, d):
    c = G(n, 'ft', chan(540, 1000, 1.2)) + G(n, 'ar', khi_arrow(540, 700, 300, '#e03a2a', 20)) + G(n, 'q', txt(540, 560, '?', 200, '#ffd24a')) + plaque(n, 540, 270, 'NHÀ BẠN CÓ AI DẶN', 1.0, 'pq', 960, 140, 58) + plaque(n, 540, 350, 'KHÔNG NẰM CHÂN RA CỬA?', 1.0, 'pb', 960, 140, 50)
    _p(n, 'pq', a, .3); _p(n, 'pb', a, .6); _p(n, 'ft', a, .9); _p(n, 'q', a, 1.6); bob(n, 'q', a, d, 14, .8); _fin(n, a, d, 'in'); return c, 'goc29'
# ----- câu 23 -----
@shot(23, 1.0)
def s23a(n, a, d):
    c = U('bin', 300, Y, 1.9) + U('ba', 800, Y, 1.5) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 530, 'BÌNH LUẬN', 120, '#c8301a'))
    _p(n, 'cm', a, .2); _fin(n, a, d); return c, 'goc29'

_names = [f.__name__ for r, w, f, dy in SCENES if f.__name__.startswith('s') and f.__name__[1].isdigit()]
PLAN = []
for r, w, f, dy in SCENES:
    if f.__name__[:1] == 's' and f.__name__[1:2].isdigit() and f.__module__ is not None and f.__name__ in _names: PLAN.append((r, w, f.__name__, 0))
