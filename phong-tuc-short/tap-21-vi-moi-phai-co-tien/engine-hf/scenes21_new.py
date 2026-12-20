# ---------- cảnh tập 21 ----------
def _beat(n, key, a, org, d, lo=.9, hi=1.12, per=.7):
    js(f"tl.fromTo('#s{n}_{key}',{{scale:{lo},transformOrigin:'{org}'}},{{scale:{hi},transformOrigin:'{org}',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.5:.2f});")
def _fin(n, a, d): cam(n, a, d, 'in', '540 800')
@shot(0)
def s_tang_vi(n, a, d):
    c = U('manO', 150, 1040, 1.5) + U('kid', 800, 1040, 1.8) + G(n, 'vi', vi(420, 620, 1.0, 'shut')) + title(n, 'VÍ MỚI ĐẦU NĂM', '#ffd24a', 300, 84)
    js(f"tl.fromTo('#s{n}_vi',{{x:-200,y:40,opacity:0}},{{x:0,y:0,opacity:1,duration:.7,ease:'power2.out'}},{a+.5:.2f});tl.to('#s{n}_vi',{{x:170,y:-30,duration:1.0,ease:'power1.inOut'}},{a+2.0:.2f});"); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tet21'
@shot(1)
def s_vi_trong(n, a, d):
    c = U('kid', 210, 1040, 1.9) + U('manO', 900, 1040, 1.45) + G(n, 'vi', vi(590, 640, 1.15, 'empty')) + G(n, 'q', txt(800, 520, '?', 190, '#ffd24a')) + title(n, 'VÍ TRỐNG KHÔNG', '#ffd24a', 300, 90)
    pop(n, 'vi', a + .4, .5, 40); pop(n, 'q', a + 1.6, .4, 20); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tet21'
@shot(2)
def s_ba_bo(n, a, d):
    c = U('ba', 880, 1040, 1.5) + U('kid', 220, 1040, 1.8) + G(n, 'vi', vi(540, 800, 1.25, 'empty')) + G(n, 'nt', tien(540, 380, 1.0, -8)) + G(n, 'vn', vi(540, 800, 1.25, 'note')) + title(n, 'BÀ BỎ VÀO MỘT TỜ', '#ffd24a', 300, 78)
    js(f"tl.fromTo('#s{n}_nt',{{y:-120,opacity:0}},{{y:0,opacity:1,duration:.5,ease:'power2.out'}},{a+.6:.2f});tl.to('#s{n}_nt',{{y:260,duration:.8,ease:'power2.in'}},{a+1.4:.2f});tl.to('#s{n}_nt',{{opacity:0,duration:.1}},{a+2.2:.2f});tl.fromTo('#s{n}_vn',{{opacity:0}},{{opacity:1,duration:.15}},{a+2.2:.2f});tl.to('#s{n}_vi',{{opacity:0,duration:.1}},{a+2.2:.2f});"); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tet21'
@shot(3)
def s_be_hoi(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 800, 1040, 1.5) + G(n, 'vn', vi(540, 640, 1.0, 'note')) + G(n, 'q', txt(300, 570, '?', 230, '#ffd24a')) + title(n, 'SAO PHẢI BỎ TIỀN?', '#ffd24a', 300, 80)
    pop(n, 'q', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tet21'
@shot(4)
def s_vai_to(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'ts', tien(380, 640, .95, -14) + tien(540, 600, .95, 0) + tien(700, 640, .95, 14)) + title(n, 'VÍ MỚI, ĐỂ SẴN VÀI TỜ', '#ffd24a', 300, 64)
    js(f"tl.from('#s{n}_ts',{{y:-200,opacity:0,duration:.7,ease:'bounce.out'}},{a+.9:.2f});"); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tet21'
@shot(5)
def s_vi_tung(n, a, d):
    c = U('manW', 250, 1040, 1.5) + U('ba', 830, 1040, 1.5) + G(n, 'vi', vi(540, 700, 1.2, 'empty')) + G(n, 'xm', xmark(540, 560, 120)) + title(n, 'VÍ TRỐNG, DỄ TÚNG THIẾU', '#cfe0ff', 300, 62)
    pop(n, 'vi', a + .3, .5, 30); pop(n, 'xm', a + 1.4, .3, 0); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong21'
@shot(6)
def s_tien_goi(n, a, d):
    c = U('ba', 230, 1040, 1.5) + U('kid', 850, 1040, 1.7) + G(n, 'vi', vi(540, 800, 1.3, 'note')) + G(n, 'cn', xu(300, 480, 1.0) + xu(540, 380, 1.0) + xu(780, 480, 1.0) + tien(420, 300, .7, -10) + tien(660, 300, .7, 10)) + title(n, 'TIỀN GỌI TIỀN', '#ffd24a', 300, 92)
    js(f"tl.fromTo('#s{n}_cn',{{y:-260,opacity:0}},{{y:200,opacity:1,duration:1.1,ease:'power1.in'}},{a+.8:.2f});tl.to('#s{n}_cn',{{opacity:0,duration:.2}},{a+1.9:.2f});tl.fromTo('#s{n}_cn',{{y:-260,opacity:0}},{{y:200,opacity:1,duration:1.1,ease:'power1.in'}},{a+2.6:.2f});tl.to('#s{n}_cn',{{opacity:0,duration:.2}},{a+3.7:.2f});"); _beat(n, 'vi', a, '540 800', d, .96, 1.06, .5); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong21'
@shot(7)
def s_von_dau(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'nt', tien(540, 700, 1.7, -4)) + G(n, 'hr', heart(540, 480, .7)) + plaque(n, 540, 920, 'MONG CẢ NĂM ĐỦ ĐẦY', 1.0, 'pl', 900, 120, 52) + title(n, 'GIỮ LÀM VỐN', '#ffd24a', 300, 96)
    pop(n, 'nt', a + .4, .5, 30); pop(n, 'hr', a + 1.4, .4, 30); pop(n, 'pl', a + 2.0, .5, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tet21'
@shot(8)
def s_gat_gu(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 820, 1040, 1.5) + G(n, 'vi', vi(540, 700, 1.0, 'empty')) + G(n, 'q', txt(300, 570, '?', 230, '#ffd24a')) + title(n, 'NẾU CON TIÊU HẾT?', '#ffd24a', 300, 82)
    pop(n, 'vi', a + .5, .4, 30); pop(n, 'q', a + 1.2, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong21'
@shot(9)
def s_chua_lai(n, a, d):
    c = U('manO', 230, 1040, 1.5) + U('kid', 850, 1040, 1.8) + G(n, 'nt', tien(540, 720, 1.6, -3)) + G(n, 'tk', tick(540, 480, .9)) + title(n, 'CHỪA LẠI MỘT TỜ', '#ffd24a', 300, 92)
    pop(n, 'nt', a + .4, .5, 30); pop(n, 'tk', a + 1.6, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'san21'
@shot(10)
def s_vi_rong_duong(n, a, d):
    c = U('manW', 330, 1040, 1.7) + G(n, 'vi', vi(700, 760, 1.2, 'empty')) + G(n, 'q', txt(330, 500, '?', 200, '#ffd24a')) + G(n, 'sw', '<path d="M240 560 q-10 30 0 44 q10 -14 0 -44Z M440 560 q-10 30 0 44 q10 -14 0 -44Z" fill="#7ac0ff" stroke="#1a5a9a" stroke-width="4"/>') + title(n, 'VÍ RỖNG GIỮA ĐƯỜNG', '#a6502a', 300, 74)
    pop(n, 'vi', a + .5, .4, 30); pop(n, 'q', a + 1.0, .4, 30); pop(n, 'sw', a + 1.6, .3, 10); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'duong21'
@shot(11)
def s_long_yen(n, a, d):
    c = U('manO', 200, 1040, 1.45) + U('ba', 880, 1040, 1.5) + G(n, 'vi', vi(540, 760, 1.3, 'note')) + G(n, 'hr', heart(540, 500, .75)) + title(n, 'GIỮ CHO LÒNG YÊN', '#ffd24a', 300, 86)
    _beat(n, 'hr', a, '540 500', d); pop(n, 'vi', a + .4, .5, 30); pop(n, 'hr', a + 1.2, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tet21'
@shot(12)
def s_doi_thuong(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'bl', bulb(540, 620, 1.1)) + title(n, 'CÒN MỘT LẼ ĐỜI THƯỜNG', '#a6502a', 300, 66)
    pop(n, 'bl', a + .9, .5, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong21'
@shot(13)
def s_viec_gap(n, a, d):
    c = U('me', 200, 1040, 1.55) + U('manW', 880, 1040, 1.55) + G(n, 'vi', vi(540, 760, .8, 'note')) + G(n, 'nt', tien(540, 640, .8, -6)) + plaque(n, 540, 470, 'KHÔNG PHẢI CUỐNG CUỒNG ĐI VAY', 1.0, 'pl', 980, 130, 44) + title(n, 'GẶP VIỆC GẤP', '#a6502a', 300, 90)
    js(f"tl.to('#s{n}_nt',{{x:250,y:-30,duration:1.3,ease:'power1.inOut'}},{a+1.2:.2f});"); pop(n, 'vi', a + .4, .4, 30); pop(n, 'pl', a + .9, .5, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'duong21'
@shot(14)
def s_vi_gon(n, a, d):
    c = U('me', 160, 1040, 1.5) + U('kid', 920, 1040, 1.7) + G(n, 'vi', vi(540, 700, 1.3, 'neat')) + G(n, 'tk', tick(540, 480, .8)) + title(n, 'VÍ GỌN, TIỀN NGAY NGẮN', '#4ac05a', 300, 66)
    pop(n, 'vi', a + .4, .5, 30); pop(n, 'tk', a + 1.5, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong21'
@shot(15)
def s_vi_bua(n, a, d):
    c = U('me', 160, 1040, 1.5) + U('kid', 920, 1040, 1.7) + G(n, 'vi', vi(540, 700, 1.3, 'stuffed')) + G(n, 'q', txt(260, 520, '?', 200, '#ffd24a')) + G(n, 'fl', tien(760, 520, .7, 20)) + title(n, 'LỤC MÃI KHÔNG RA', '#a6502a', 300, 86)
    js(f"tl.fromTo('#s{n}_fl',{{x:0,y:0,opacity:1}},{{x:240,y:-300,opacity:0,rotation:40,duration:2.0,ease:'power1.in'}},{a+1.6:.2f});"); pop(n, 'vi', a + .4, .5, 30); pop(n, 'q', a + 1.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong21'
@shot(16)
def s_dan_giu(n, a, d):
    c = U('manO', 230, 1040, 1.5) + U('kid', 850, 1040, 1.8) + G(n, 'cn', xu(440, 780, 1.3) + xu(540, 740, 1.3) + xu(640, 780, 1.3) + xu(540, 690, 1.3)) + G(n, 'hr', heart(540, 470, .6)) + title(n, 'TRÂN TRỌNG ĐỒNG TIỀN', '#ffd24a', 300, 68)
    js(f"tl.from('#s{n}_cn',{{y:-240,opacity:0,duration:.8,stagger:.18,ease:'bounce.out'}},{a+.6:.2f});"); pop(n, 'hr', a + 1.8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'san21'
@shot(17)
def s_ngan_kin(n, a, d):
    c = U('ba', 230, 1040, 1.5) + U('kid', 850, 1040, 1.7) + G(n, 'vi', vi(540, 780, 1.3, 'shut')) + G(n, 'ar', '<path d="M540 520 V620" stroke="#ffd24a" stroke-width="20" stroke-linecap="round"/><path d="M490 580 L540 650 L590 580" stroke="#ffd24a" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/>') + plaque(n, 540, 400, 'CẤT NGĂN KÍN NHẤT', 1.0, 'pl', 860, 120, 54) + title(n, 'ĐỪNG ĐEM TIÊU', '#ff5a4a', 300, 90)
    js(f"tl.fromTo('#s{n}_ar',{{y:-20}},{{y:20,duration:.5,yoyo:true,repeat:{max(1,int(d/.5))},ease:'sine.inOut'}},{a+.8:.2f});"); pop(n, 'vi', a + .4, .5, 30); pop(n, 'ar', a + .9, .3, 10); pop(n, 'pl', a + .6, .5, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong21'
@shot(18)
def s_be_xep(n, a, d):
    c = U('kid', 200, 1040, 1.9) + U('ba', 930, 1040, 1.5) + G(n, 'vi', vi(590, 760, 1.15, 'empty')) + G(n, 'nt', tien(590, 400, 1.0, 0)) + G(n, 'vn', vi(590, 760, 1.15, 'note')) + G(n, 'tk', tick(830, 520, .7)) + title(n, 'XẾP THẬT PHẲNG PHIU', '#4ac05a', 300, 70)
    js(f"tl.fromTo('#s{n}_nt',{{y:-80,opacity:0}},{{y:0,opacity:1,duration:.4,ease:'power2.out'}},{a+.5:.2f});tl.to('#s{n}_nt',{{y:260,duration:.9,ease:'power2.in'}},{a+1.3:.2f});tl.to('#s{n}_nt',{{opacity:0,duration:.1}},{a+2.2:.2f});tl.fromTo('#s{n}_vn',{{opacity:0}},{{opacity:1,duration:.15}},{a+2.2:.2f});tl.to('#s{n}_vi',{{opacity:0,duration:.1}},{a+2.2:.2f});"); pop(n, 'tk', a + 2.6, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong21'
@shot(19)
def s_ong_ngon(n, a, d):
    c = U('manO', 230, 1040, 1.5) + U('kid', 850, 1040, 1.8) + bubble(n, 540, 520, 860, 140, 'Giữ cho kỹ nhé con!', 54, '#6a3a1a', 'bb') + G(n, 'vi', vi(540, 820, 1.0, 'shut')) + title(n, 'VÍ NÀY CỦA CON', '#ffd24a', 300, 88)
    pop(n, 'bb', a + .6, .4, 30); pop(n, 'vi', a + 1.2, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'san21'
@shot(20)
def s_be_om(n, a, d):
    c = U('kid', 250, 1040, 2.0) + U('ba', 940, 1040, 1.4) + G(n, 'vi', vi(640, 760, .85, 'shut')) + G(n, 'hr', heart(640, 560, .6)) + bubble(n, 540, 430, 760, 140, 'Con sẽ giữ ạ!', 56, '#6a3a1a', 'bb', 'l') + title(n, 'CON SẼ GIỮ Ạ', '#ffd24a', 300, 92)
    _beat(n, 'hr', a, '640 560', d); pop(n, 'vi', a + .3, .4, 30); pop(n, 'hr', a + 1.0, .4, 30); pop(n, 'bb', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'san21'
@shot(21)
def s_loc_dau_nam(n, a, d):
    c = U('manO', 150, 1040, 1.35) + U('ba', 390, 1040, 1.35) + U('me', 690, 1040, 1.35) + U('kid', 930, 1040, 1.55) + G(n, 'hr', heart(540, 600, 1.0)) + G(n, 'cn', ''.join(xu(120 + k * 200, 380 + (k % 2) * 60, .8) for k in range(5))) + title(n, 'LỘC ĐẦU NĂM, NẾP DÀNH DỤM', '#ffd24a', 300, 52)
    js(f"tl.fromTo('#s{n}_cn',{{y:-300,opacity:0}},{{y:240,opacity:1,duration:1.6,stagger:.2,ease:'power1.in'}},{a+.8:.2f});"); _beat(n, 'hr', a, '540 600', d, .9, 1.12, .6); pop(n, 'hr', a + .4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tet21'
@shot(22)
def s_que_ban(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + plaque(n, 540, 470, 'NHÀ BẠN DẶN GÌ VỀ TIỀN BẠC?', 1.0, 'pq', 980, 140, 42) + G(n, 'q', txt(540, 720, '?', 170, '#ffd24a'))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'q', a + d * .5, .4, 30); _fin(n, a, d); return c, 'tet21'
@shot(23)
def s_binh_luan(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 800, 1040, 1.5) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 530, 'BÌNH LUẬN', 120, '#c0301a'))
    pop(n, 'cm', a + .2, .4, 30); _fin(n, a, d); return c, 'san21'

_names = ['s_tang_vi','s_vi_trong','s_ba_bo','s_be_hoi','s_vai_to','s_vi_tung','s_tien_goi','s_von_dau','s_gat_gu','s_chua_lai','s_vi_rong_duong','s_long_yen','s_doi_thuong','s_viec_gap','s_vi_gon','s_vi_bua','s_dan_giu','s_ngan_kin','s_be_xep','s_ong_ngon','s_be_om','s_loc_dau_nam','s_que_ban','s_binh_luan']
PLAN = [(i, 1.0, f, 0) for i, f in enumerate(_names)]
