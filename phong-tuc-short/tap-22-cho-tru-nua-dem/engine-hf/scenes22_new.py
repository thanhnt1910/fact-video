# ---------- cảnh tập 22 ----------
def _beat(n, key, a, org, d, lo=.9, hi=1.12, per=.7):
    js(f"tl.fromTo('#s{n}_{key}',{{scale:{lo},transformOrigin:'{org}'}},{{scale:{hi},transformOrigin:'{org}',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.5:.2f});")
def _fin(n, a, d): cam(n, a, d, ['in', 'panR', 'out', 'panL', 'rise'][n % 5], '540 800')
def _sl(n, a, d, key='sl'):
    js(f"tl.fromTo('#s{n}_{key}',{{opacity:.2,scale:.9,transformOrigin:'50% 50%'}},{{opacity:1,scale:1.1,transformOrigin:'50% 50%',duration:.45,yoyo:true,repeat:{max(1,int(d/.45))},ease:'sine.inOut'}},{a+.4:.2f});")
@shot(0)
def s_tru(n, a, d):
    c = dgG(n, 'dg', 600, 1040, 2.6, False, False, 14) + G(n, 'sl', soundlines(300, 640, 1.5)) + title(n, 'NỬA ĐÊM CHÓ TRU', '#cfe0ff', 300, 92)
    pop(n, 'dg', a + .3, .5, 30); pop(n, 'pq', a + .3, .4, 30); _sl(n, a, d); dog_anim(n, 'dg', a, d, 'howl'); _fin(n, a, d); return c, 'sandem22'
@shot(1)
def s_be_tinh(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 820, 1040, 1.5) + G(n, 'sl', soundlines(780, 420, .8)) + G(n, 'q', txt(300, 560, '!', 220, '#ff5a4a')) + title(n, 'BÉ GIẬT MÌNH TỈNH', '#cfe0ff', 300, 84)
    pop(n, 'q', a + .8, .35, 20); pop(n, 'pq', a + .3, .4, 30); _sl(n, a, d); _fin(n, a, d); return c, 'ngu22'
@shot(2)
def s_ba_vo(n, a, d):
    c = U('ba', 760, 1040, 1.5) + U('kid', 360, 1040, 1.9) + G(n, 'hr', heart(560, 640, .9)) + title(n, 'ĐỪNG SỢ, NẰM YÊN', '#ffd24a', 300, 88)
    _beat(n, 'hr', a, '560 640', d); pop(n, 'hr', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'ngu22'
@shot(3)
def s_be_hoi(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 820, 1040, 1.5) + G(n, 'q', txt(300, 560, '?', 230, '#ffd24a')) + title(n, 'SAO CHÓ TRU GIỮA ĐÊM?', '#ffd24a', 300, 72)
    pop(n, 'q', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'ngu22'
@shot(4)
def s_nhin_thay(n, a, d):
    c = dgG(n, 'dg', 300, 1040, 2.1, True) + G(n, 'g1', ghost(740, 880, 1.4)) + G(n, 'g2', ghost(940, 780, 1.0)) + title(n, 'CHÓ THẤY THỨ NGƯỜI KHÔNG THẤY', '#cfe0ff', 300, 50)
    js(f"tl.fromTo('#s{n}_g1,#s{n}_g2',{{opacity:0}},{{opacity:.85,duration:.8,stagger:.3}},{a+1.0:.2f});"); pop(n, 'dg', a + .3, .5, 30); pop(n, 'pq', a + .3, .4, 30); dog_anim(n, 'dg', a, d, 'listen'); sway(n, 'g1', a, d, 5, 1.1, '50% 100%'); sway(n, 'g2', a, d, 6, 1.4, '50% 100%'); bob(n, 'g1', a, d, 26, 1.3); bob(n, 'g2', a, d, 20, 1.7); _fin(n, a, d); return c, 'sandem22'
@shot(5)
def s_sua_duoi(n, a, d):
    c = dgG(n, 'dg', 330, 1040, 2.2, True) + G(n, 'sl', soundlines(640, 700, 1.3)) + G(n, 'g1', ghost(800, 880, 1.4)) + title(n, 'SỦA LIÊN HỒI ĐỂ ĐUỔI', '#cfe0ff', 300, 78)
    js(f"tl.fromTo('#s{n}_g1',{{x:0,opacity:.9}},{{x:420,opacity:0,duration:2.0,ease:'power1.in'}},{a+1.8:.2f});"); pop(n, 'dg', a + .3, .5, 30); pop(n, 'pq', a + .3, .4, 30); _sl(n, a, d); dog_anim(n, 'dg', a, d, 'bark'); bob(n, 'g1', a, 1.8, 18, .6); _fin(n, a, d); return c, 'sandem22'
@shot(6)
def s_cho_muc(n, a, d):
    c = dgG(n, 'dg', 560, 1040, 2.4, False, True) + G(n, 'sh', shield(560, 690, .8)) + plaque(n, 540, 430, 'CHÓ MỰC, TRÁNH BỊ VONG THEO', 1.0, 'pl', 1000, 120, 44) + title(n, 'CHÓ MỰC GIỮ NHÀ', '#ffd24a', 300, 88)
    pop(n, 'dg', a + .3, .5, 30); pop(n, 'sh', a + 1.4, .4, 30); pop(n, 'pl', a + 1.0, .5, 30); pop(n, 'pq', a + .3, .4, 30); dog_anim(n, 'dg', a, d, 'wag'); _beat(n, 'sh', a, '560 690', d, .94, 1.08, .6); _fin(n, a, d); return c, 'hien22'
@shot(7)
def s_be_hoi2(n, a, d):
    c = U('kid', 330, 1040, 1.9) + U('ba', 850, 1040, 1.5) + G(n, 'q', txt(540, 640, '?', 230, '#ffd24a')) + title(n, 'MÌNH CÓ NÊN RA XEM?', '#ffd24a', 300, 80)
    pop(n, 'q', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'ngu22'
@shot(8)
def s_lac_dau(n, a, d):
    c = U('ba', 800, 1040, 1.5) + U('kid', 300, 1040, 1.8) + G(n, 'xm', xmark(540, 720, 120)) + plaque(n, 540, 470, 'ĐỪNG CHẠY RA SÂN, ĐỪNG QUÁT THÁO', 1.0, 'pl', 1020, 120, 40) + title(n, 'NGƯỜI XƯA DẶN', '#ff5a4a', 300, 92)
    pop(n, 'pl', a + .8, .5, 30); pop(n, 'xm', a + 1.6, .3, 0); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'ngu22'
@shot(9)
def s_o_yen(n, a, d):
    c = U('manO', 150, 1040, 1.4) + U('ba', 450, 1040, 1.45) + U('kid', 800, 1040, 1.7) + G(n, 'hr', heart(540, 620, .8)) + title(n, 'GIỮ BÌNH TĨNH, CHỜ CHÓ NGUÔI', '#ffd24a', 300, 54)
    _beat(n, 'hr', a, '540 620', d); pop(n, 'hr', a + .9, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'ngu22'
@shot(10)
def s_doi_thuong(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'bl', bulb(540, 620, 1.1)) + title(n, 'CÒN MỘT LẼ ĐỜI THƯỜNG', '#ffd24a', 300, 66)
    pop(n, 'bl', a + .9, .5, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'ngu22'
@shot(11)
def s_tai_tinh(n, a, d):
    c = dgG(n, 'dg', 360, 1040, 2.2, True) + G(n, 'ta', tai(600, 700, 1.3)) + G(n, 'sl', soundlines(900, 760, 1.0)) + title(n, 'TAI CHÓ RẤT THÍNH', '#cfe0ff', 300, 90)
    pop(n, 'dg', a + .3, .5, 30); pop(n, 'ta', a + 1.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); _sl(n, a, d); dog_anim(n, 'dg', a, d, 'listen'); sway(n, 'ta', a, d, 8, .5, '50% 100%'); _fin(n, a, d); return c, 'rao22'
@shot(12)
def s_nguoi_la(n, a, d):
    c = dgG(n, 'dg', 260, 1040, 1.6, True) + G(n, 'ng', nguoila(700, 1040, 1.5)) + G(n, 'mo', meo_den(920, 1040, 1.0)) + title(n, 'NGƯỜI LẠ, CON VẬT LẠ', '#cfe0ff', 300, 78)
    js(f"tl.fromTo('#s{n}_ng',{{x:120,opacity:0}},{{x:0,opacity:1,duration:.8,ease:'power2.out'}},{a+.8:.2f});"); pop(n, 'dg', a + .3, .5, 30); pop(n, 'mo', a + 1.6, .4, 30); pop(n, 'pq', a + .3, .4, 30); dog_anim(n, 'dg', a, d, 'bark'); sway(n, 'ng', a + 1.5, d, 3, 1.5, '50% 100%'); _fin(n, a, d); return c, 'rao22'
@shot(13)
def s_bao_dong(n, a, d):
    c = U('manO', 220, 1040, 1.45) + U('ba', 860, 1040, 1.5) + G(n, 'wn', warn(540, 640, 1.2)) + G(n, 'sl', soundlines(540, 640, 1.9)) + title(n, 'TIẾNG BÁO ĐỘNG CHO CẢ NHÀ', '#ffd24a', 300, 56)
    pop(n, 'wn', a + .5, .4, 30); pop(n, 'pq', a + .3, .4, 30); _sl(n, a, d); sway(n, 'wn', a, d, 7, .22, '50% 100%'); _fin(n, a, d); return c, 'ngu22'
@shot(14)
def s_kiem_then(n, a, d):
    c = U('manO', 140, 1040, 1.5) + U('kid', 940, 1040, 1.7) + G(n, 'bt', then_cai(540, 700, 'open')) + title(n, 'KIỂM TRA THEN CỬA', '#ffd24a', 300, 84)
    js(f"tl.to('#s{n}_bt',{{x:0,duration:.1}},{a:.2f});"); pop(n, 'bt', a + .4, .4, 20); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'hien22'
@shot(15)
def s_khoa_ky(n, a, d):
    c = U('manO', 140, 1040, 1.5) + U('kid', 940, 1040, 1.7) + G(n, 'bt', then_cai(540, 700, 'shut')) + G(n, 'tk', tick(540, 480, 1.0)) + title(n, 'KHÓA KỸ RỒI NGỦ LẠI', '#4ac05a', 300, 82)
    pop(n, 'bt', a + .3, .4, 20); pop(n, 'tk', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'hien22'
@shot(16)
def s_giu_nha(n, a, d):
    c = U('ba', 780, 1040, 1.5) + U('kid', 340, 1040, 1.8) + G(n, 'hr', heart(560, 620, .9)) + title(n, 'BIẾT CẨN THẬN, BIẾT GIỮ NHÀ', '#ffd24a', 300, 54)
    _beat(n, 'hr', a, '560 620', d); pop(n, 'hr', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'ngu22'
@shot(17)
def s_be_di(n, a, d):
    c = U('manO', 130, 1040, 1.5) + U('kid', 400, 1040, 1.8) + G(n, 'dp', den_pin(520, 860, -14)) + title(n, 'THEO ÔNG KIỂM CỬA', '#ffd24a', 300, 86)
    js(f"tl.to('#s{n}_dp',{{x:110,duration:1.2,ease:'none'}},{a+.6:.2f});"); pop(n, 'dp', a + .5, .4, 20); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'hien22'
@shot(18)
def s_keo_then(n, a, d):
    c = U('manO', 140, 1040, 1.5) + U('kid', 940, 1040, 1.7) + G(n, 'bt', then_cai(540, 700, 'open')) + bubble(n, 540, 470, 900, 140, 'Xong rồi, về ngủ thôi!', 54, '#6a3a1a', 'bb') + G(n, 'tk', tick(540, 860, .6)) + title(n, 'KÉO THEN CÀI CHẮC', '#ffd24a', 300, 84)
    js(f"tl.to('#s{n}_bt',{{x:130,duration:.7,ease:'power2.inOut'}},{a+.8:.2f});"); pop(n, 'bb', a + 1.6, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'hien22'
@shot(19)
def s_cho_nam(n, a, d):
    c = dgG(n, 'dg', 540, 1040, 2.3) + G(n, 'hr', heart(540, 560, .8)) + G(n, 'zz', zzz(700, 640, 1.0)) + title(n, 'CHÓ NGUÔI, ĐÊM YÊN', '#cfe0ff', 300, 88)
    _beat(n, 'hr', a, '540 560', d); pop(n, 'dg', a + .3, .5, 30); pop(n, 'hr', a + 1.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); dog_anim(n, 'dg', a, d, 'sleep'); bob(n, 'zz', a, d, 18, 1.3); _fin(n, a, d); return c, 'sandem22'
@shot(20)
def s_be_ngu(n, a, d):
    c = U('kid', 330, 1040, 1.9) + U('ba', 800, 1040, 1.5) + G(n, 'zz', zzz(240, 620, 1.0)) + G(n, 'nt', notes(760, 700, 1.0)) + title(n, 'BÀ HÁT RU, BÉ NGỦ', '#ffd24a', 300, 84)
    js(f"tl.fromTo('#s{n}_nt',{{y:40,opacity:0}},{{y:-60,opacity:1,duration:1.4,repeat:{max(1,int(d/1.4))},ease:'sine.inOut'}},{a+.6:.2f});"); pop(n, 'zz', a + 1.0, .4, 20); pop(n, 'pq', a + .3, .4, 30); bob(n, 'zz', a, d, 16, 1.2); _fin(n, a, d); return c, 'ngu22'
@shot(21)
def s_niem_tin(n, a, d):
    c = U('manO', 130, 1040, 1.4) + U('ba', 380, 1040, 1.4) + U('kid', 640, 1040, 1.6) + dgG(n, 'dg', 850, 1040, 1.1, True) + G(n, 'hr', heart(540, 640, 1.0)) + title(n, 'NIỀM TIN VÀ SỰ CẨN THẬN', '#ffd24a', 300, 58)
    _beat(n, 'hr', a, '540 640', d, .9, 1.12, .6); pop(n, 'hr', a + .5, .4, 30); pop(n, 'pq', a + .3, .4, 30); dog_anim(n, 'dg', a, d, 'wag'); _fin(n, a, d); return c, 'sandem22'
@shot(22)
def s_que_ban(n, a, d):
    c = dgG(n, 'dg', 300, 1040, 1.8, False, False, 10) + G(n, 'sl', soundlines(150, 760, 1.0)) + plaque(n, 540, 470, 'NGHE CHÓ TRU ĐÊM, ÔNG BÀ DẶN GÌ?', 1.0, 'pq', 920, 140, 38) + G(n, 'q', txt(700, 800, '?', 190, '#ffd24a'))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'q', a + d * .5, .4, 30); _sl(n, a, d); dog_anim(n, 'dg', a, d, 'howl'); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'sandem22'
@shot(23)
def s_binh_luan(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 800, 1040, 1.5) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 530, 'BÌNH LUẬN', 120, '#c0301a'))
    pop(n, 'cm', a + .2, .4, 30); _fin(n, a, d); return c, 'ngu22'

_names = ['s_tru','s_be_tinh','s_ba_vo','s_be_hoi','s_nhin_thay','s_sua_duoi','s_cho_muc','s_be_hoi2','s_lac_dau','s_o_yen','s_doi_thuong','s_tai_tinh','s_nguoi_la','s_bao_dong','s_kiem_then','s_khoa_ky','s_giu_nha','s_be_di','s_keo_then','s_cho_nam','s_be_ngu','s_niem_tin','s_que_ban','s_binh_luan']
PLAN = [(i, 1.0, f, 0) for i, f in enumerate(_names)]
