# ---------- cảnh tập 26 ----------
def _beat(n, key, a, org, d, lo=.9, hi=1.12, per=.7):
    js(f"tl.fromTo('#s{n}_{key}',{{scale:{lo},transformOrigin:'{org}'}},{{scale:{hi},transformOrigin:'{org}',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.5:.2f});")
def _fin(n, a, d): cam(n, a, d, ['in', 'panR', 'out', 'panL', 'rise'][n % 5], '540 800')
def _ph(n, text, col='#ff9a6a'): return G(n, 'ph', txt(540, 215, text, 40, col))
G_Y = '#ffd24a'; G_W = '#fff3d6'; G_G = '#8ae08a'; G_R = '#ff7a6a'
@shot(0)
def s_vap(n, a, d):
    c = G(n, 'ng', nguong(540, 1040, 1.5)) + U('kid', 560, 1040, 1.7) + U('ba', 180, 1040, 1.6) + G(n, 'ro', ro_trung(300, 960, .9)) + trung_bay(n, 'te', 400, 880, 5) + title(n, 'VẤP CHÂN BÉ, TRỨNG VĂNG', G_R, 300, 62)
    pop(n, 'pq', a + .3, .4, 30); trung_anim(n, 'te', a + 1.8, d); js(f"tl.to('#s{n}_ro',{{x:90,rotation:25,duration:.8,ease:'power2.in'}},{a + 1.8:.2f});"); _fin(n, a, d); return c, 'hien26'
@shot(1)
def s_dan(n, a, d):
    c = U('ba', 250, 1040, 1.6) + U('kid', 840, 1040, 1.7) + G(n, 'tv', trung_vo(540, 1060, .9)) + title(n, 'ĐỪNG NGỒI NGAY NGƯỠNG CỬA', G_Y, 300, 58)
    pop(n, 'tv', a + .3, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'hien26'
@shot(2)
def s_phung(n, a, d):
    c = U('kid', 540, 1040, 1.9) + G(n, 'q', txt(540, 580, '?', 220, G_Y)) + title(n, 'NGỒI CHÚT THÔI MÀ?', G_Y, 300, 80)
    pop(n, 'q', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'hien26'
@shot(3)
def s_ke(n, a, d):
    c = U('manO', 250, 1040, 1.6) + U('kid', 840, 1040, 1.7) + title(n, 'ÔNG KỂ CHO NGHE', G_Y, 300, 84)
    pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'nha26'
@shot(4)
def s_ranh_gioi(n, a, d):
    c = U('manO', 150, 1040, 1.4) + U('kid', 930, 1040, 1.5) + G(n, 'ng', nguong(540, 1040, 1.2)) + G(n, 'l1', txt(260, 600, 'NGOÀI', 80, G_W)) + G(n, 'l2', txt(820, 600, 'TRONG', 80, G_Y)) + title(n, 'NGƯỠNG CỬA LÀ RANH GIỚI', G_Y, 300, 62)
    pop(n, 'ng', a + .3, .4, 40); pop(n, 'l1', a + 1.4, .4, 30); pop(n, 'l2', a + 2.2, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'nha26'
@shot(5)
def s_don(n, a, d):
    c = U('manO', 150, 1040, 1.4) + U('manW', 930, 1040, 1.5) + G(n, 'ng', nguong(540, 1040, 1.1)) + G(n, 'ar', khi_arrow(120, 640, 700, '#3a9ad8', 18)) + title(n, 'CỬA CHÍNH ĐÓN KHÁCH, ĐÓN KHÍ', G_Y, 300, 52)
    pop(n, 'ng', a + .3, .4, 40); pop(n, 'ar', a + 1.2, .4, 20); pop(n, 'pq', a + .3, .4, 30)
    js(f"tl.fromTo('#s{n}_ar',{{x:-200,opacity:0}},{{x:0,opacity:1,duration:.9,repeat:{max(1, int(d / 1.4))},repeatDelay:.5,ease:'power1.out'}},{a + 1.2:.2f});"); _fin(n, a, d); return c, 'nha26'
@shot(6)
def s_can_loc(n, a, d):
    c = G(n, 'ng', nguong(540, 1040, 1.1)) + U('kid', 540, 1040, 1.5) + U('manW', 920, 1040, 1.5) + G(n, 'ar', khi_arrow(100, 640, 400, '#3a9ad8', 18)) + G(n, 'xm', xmark(500, 640, 90)) + title(n, 'NGỒI CHẮN LỐI, TIN LÀ CẢN LỘC', G_R, 300, 54)
    pop(n, 'ar', a + .6, .4, 20); pop(n, 'xm', a + 1.6, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'nha26'
@shot(7)
def s_gai(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 840, 1040, 1.6) + G(n, 'tv', trung_vo(600, 1070, .9)) + title(n, 'BÀ VẤP THẬT RỒI CÒN GÌ', G_Y, 300, 56)
    pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'hien26'
@shot(8)
def s_le_doi(n, a, d):
    c = U('manO', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'bl', bulb(540, 600, 1.1)) + _ph(n, 'LẼ ĐỜI THƯỜNG', '#8ae08a') + title(n, 'TIN HAY KHÔNG, CÒN LẼ ĐỜI', G_Y, 300, 56)
    pop(n, 'bl', a + 1.2, .5, 30); pop(n, 'pq', a + .3, .4, 30); pop(n, 'ph', a + .2, .3, 20); _beat(n, 'bl', a + .8, '50% 50%', d, .92, 1.12, .6); _fin(n, a, d); return c, 'nha26'
@shot(9)
def s_di_lai(n, a, d):
    c = G(n, 'ng', nguong(540, 1040, 1.1)) + U('ba', 160, 1040, 1.5) + U('manW', 940, 1040, 1.5) + G(n, 'ro', ro_trung(290, 960, .7)) + title(n, 'CẢ NHÀ ĐI LẠI QUA CỬA', G_Y, 300, 62)
    pop(n, 'ng', a + .3, .4, 40); pop(n, 'ro', a + .6, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'nha26'
@shot(10)
def s_de_vo(n, a, d):
    c = G(n, 'ng', nguong(540, 1040, 1.1)) + U('kid', 540, 1040, 1.5) + U('ba', 180, 1040, 1.5) + G(n, 'tv', trung_vo(780, 1070, .8)) + G(n, 'xm', xmark(540, 620, 90)) + title(n, 'DỄ VẤP, DỄ NGÃ, DỄ ĐỔ VỠ', G_R, 300, 54)
    pop(n, 'ng', a + .3, .4, 40); pop(n, 'tv', a + 1.6, .4, 30); pop(n, 'xm', a + 2.2, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'nha26'
@shot(11)
def s_gio_lua(n, a, d):
    c = G(n, 'ng', nguong(540, 1040, 1.1)) + U('kid', 540, 1040, 1.5) + U('manO', 200, 1040, 1.4) + windlines(n, 'wl', 700, 700) + title(n, 'GIÓ LÙA, NGỒI LÂU DỄ LẠNH', G_Y, 300, 56)
    pop(n, 'ng', a + .3, .4, 40); pop(n, 'pq', a + .3, .4, 30); wind_anim(n, 'wl', a + .5, d - .5, -420, .9); _fin(n, a, d); return c, 'nha26'
@shot(12)
def s_tom(n, a, d):
    c = U('manO', 150, 1040, 1.4) + U('ba', 420, 1040, 1.4) + U('kid', 900, 1040, 1.6) + G(n, 'sh', shield(650, 660, .9)) + G(n, 'hr', heart(650, 860, .6)) + title(n, 'GIỮ LỘC, GIỮ AN TOÀN', G_Y, 300, 72)
    pop(n, 'sh', a + .8, .4, 30); pop(n, 'hr', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'san26'
@shot(13)
def s_hoi(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('manO', 830, 1040, 1.5) + G(n, 'q', txt(300, 560, '?', 200, G_Y)) + title(n, 'VẬY NGỒI Ở ĐÂU Ạ?', G_Y, 300, 80)
    pop(n, 'q', a + .6, .4, 30); pop(n, 'pq', a + .3, .4, 30); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'san26'
@shot(14)
def s_chi_hien(n, a, d):
    c = U('manO', 200, 1040, 1.6) + U('kid', 420, 1040, 1.6) + G(n, 'ar', khi_arrow(480, 800, 400, '#3a9ad8', 20)) + G(n, 'gh', ghe_nho(900, 1040, 1.2)) + _ph(n, 'GIẢI PHÁP', '#6ac8ff') + title(n, 'CHẾCH SANG BÊN MỘT BƯỚC', G_Y, 300, 58)
    pop(n, 'ar', a + 1.0, .4, 20); pop(n, 'gh', a + 2.0, .4, 40); pop(n, 'ph', a + .2, .3, 20); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'goc26'
@shot(15)
def s_ghe_chieu(n, a, d):
    c = U('ba', 150, 1040, 1.4) + U('kid', 930, 1040, 1.5) + G(n, 'gh', ghe_nho(340, 1040, 1.3)) + G(n, 'ch', chieu(720, 1040, 1.2)) + title(n, 'GHẾ NHỎ, CHIẾU GÓC HIÊN', G_Y, 300, 60)
    pop(n, 'gh', a + .5, .4, 40); pop(n, 'ch', a + 1.6, .4, 40); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'goc26'
@shot(16)
def s_loi_trong(n, a, d):
    c = G(n, 'ng', nguong(540, 1040, 1.1)) + U('manO', 150, 1040, 1.4) + U('manW', 930, 1040, 1.5) + G(n, 'tk', tick(540, 640, 1.2)) + title(n, 'ĐỂ TRỐNG LỐI RA VÀO', G_G, 300, 74)
    pop(n, 'ng', a + .3, .4, 40); pop(n, 'tk', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'san26'
@shot(17)
def s_xach_ghe(n, a, d):
    c = U('kid', 300, 1040, 1.7) + U('ba', 840, 1040, 1.5) + G(n, 'gh', ghe_nho(150, 1040, 1.0)) + G(n, 'tv', trung_vo(600, 1070, .7)) + G(n, 'cho', choi(960, 1040, 1.0)) + _ph(n, 'KẾT QUẢ', '#8ae08a') + title(n, 'XÁCH GHẾ RA GÓC HIÊN', G_Y, 300, 68)
    js(f"tl.to('#s{n}_gh',{{x:620,duration:1.8,ease:'sine.inOut'}},{a + .8:.2f});"); js(f"tl.to('#s{n}_tv',{{opacity:0,duration:.6}},{a + 3.2:.2f});"); sway(n, 'cho', a, d, 8, .6, '50% 100%'); pop(n, 'ph', a + .2, .3, 20); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'goc26'
@shot(18)
def s_ba_di(n, a, d):
    c = G(n, 'ng', nguong(540, 1040, 1.1)) + U('ba', 250, 1040, 1.6) + G(n, 'ro', ro_trung(250, 960, .9)) + title(n, 'BÀ BƯỚC MỘT MẠCH, KHÔNG VẤP', G_G, 300, 50)
    js(f"tl.to('#s{n}_ro',{{x:560,duration:2.6,ease:'power1.inOut'}},{a + .6:.2f});"); pop(n, 'ng', a + .3, .4, 40); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'hien26'
@shot(19)
def s_hang_xom(n, a, d):
    c = G(n, 'ng', nguong(540, 1040, 1.1)) + U('manW', 220, 1040, 1.6) + U('ba', 900, 1040, 1.5) + G(n, 'hr', heart(540, 600, .8)) + title(n, 'KHÁCH VÀO NHÀ DỄ DÀNG', G_Y, 300, 64)
    pop(n, 'ng', a + .3, .4, 40); pop(n, 'hr', a + 1.6, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a + 1.6, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'hien26'
@shot(20)
def s_be_choi(n, a, d):
    c = U('kid', 540, 1040, 1.8) + G(n, 'ch', chieu(540, 1050, 1.1)) + G(n, 'cho', choi(960, 1040, 1.0)) + title(n, 'NGỒI CHỖ NÀO CŨNG VUI', G_Y, 300, 62)
    pop(n, 'pq', a + .3, .4, 30); sway(n, 'cho', a, d, 6, .8, '50% 100%'); _fin(n, a, d); return c, 'goc26'
@shot(21)
def s_niem(n, a, d):
    c = U('manO', 150, 1040, 1.4) + U('ba', 420, 1040, 1.4) + U('kid', 900, 1040, 1.6) + G(n, 'sh', shield(650, 660, .9)) + G(n, 'hr', heart(650, 860, .6)) + title(n, 'GIỮ LỘC, GIỮ LỐI ĐI', G_Y, 300, 76)
    pop(n, 'sh', a + .8, .4, 30); pop(n, 'hr', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'hien26'
@shot(22)
def s_que_ban(n, a, d):
    c = U('ba', 260, 1040, 1.55) + U('manO', 830, 1040, 1.5) + G(n, 'ng', nguong(540, 1040, 1.0)) + plaque(n, 540, 290, 'NHÀ BẠN CÓ DẶN KHÔNG', 1.0, 'pq', 960, 140, 56) + plaque(n, 540, 350, 'NGỒI NGƯỠNG CỬA?', 1.0, 'pb', 960, 140, 56) + G(n, 'q', txt(540, 560, '?', 200, G_Y))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'pb', a + .6, .4, 30); pop(n, 'q', a + d * .5, .4, 30); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'san26'
@shot(23)
def s_binh_luan(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 800, 1040, 1.5) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 530, 'BÌNH LUẬN', 120, '#c8301a'))
    pop(n, 'cm', a + .2, .4, 30); _fin(n, a, d); return c, 'san26'

_names = ['s_vap','s_dan','s_phung','s_ke','s_ranh_gioi','s_don','s_can_loc','s_gai','s_le_doi','s_di_lai','s_de_vo','s_gio_lua','s_tom','s_hoi','s_chi_hien','s_ghe_chieu','s_loi_trong','s_xach_ghe','s_ba_di','s_hang_xom','s_be_choi','s_niem','s_que_ban','s_binh_luan']
PLAN = [(i, 1.0, f, 0) for i, f in enumerate(_names)]
