# ---------- cảnh tập 24 ----------
def _beat(n, key, a, org, d, lo=.9, hi=1.12, per=.7):
    js(f"tl.fromTo('#s{n}_{key}',{{scale:{lo},transformOrigin:'{org}'}},{{scale:{hi},transformOrigin:'{org}',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.5:.2f});")
def _fin(n, a, d): cam(n, a, d, ['in', 'panR', 'out', 'panL', 'rise'][n % 5], '540 800')
def _ph(n, text, col='#ff9a6a'): return G(n, 'ph', txt(540, 215, text, 40, col))
G_Y = '#ffd24a'; G_W = '#fff3d6'; G_G = '#8ae08a'; G_R = '#ff7a6a'
@shot(0)
def s_gio(n, a, d):
    c = U('kid', 640, 1040, 1.8) + desk(250, 1040, 1.0) + papers_fly(n, 'pf', 250, 880, 5) + windlines(n, 'wl', 860, 560) + title(n, 'GIÓ LÙA THẲNG VÀO NHÀ', G_Y, 300, 70)
    pop(n, 'pq', a + .3, .4, 30); wind_anim(n, 'wl', a, d, -520, .9); papers_anim(n, 'pf', a + .4, d - .4, -520, 1.4); _fin(n, a, d); return c, 'nha24'
@shot(1)
def s_nhat_giay(n, a, d):
    c = U('kid', 300, 1040, 1.8) + U('manW', 860, 1040, 1.6) + G(n, 'pp', paper(430, 1000, .9, 20) + paper(520, 1015, .9, -30)) + G(n, 'ey', eye_ic(700, 690, 1.0)) + title(n, 'NGƯỜI NGOÀI NHÌN THẲNG VÀO', G_Y, 300, 58)
    pop(n, 'ey', a + 1.8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'ey', a + 1.0, '50% 50%', d, .95, 1.1, .6); _fin(n, a, d); return c, 'nha24'
@shot(2)
def s_binh_phong(n, a, d):
    c = G(n, 'bp', binh_phong(540, 1000, 1.15)) + U('manO', 130, 1040, 1.5) + U('kid', 950, 1040, 1.6) + _ph(n, 'NGUYÊN NHÂN') + title(n, 'BÌNH PHONG CHẮN TRƯỚC CỬA', G_Y, 300, 52)
    pop(n, 'bp', a + .5, .5, 50); pop(n, 'pq', a + .3, .4, 30); pop(n, 'ph', a + .2, .3, 20); _fin(n, a, d); return c, 'hien24'
@shot(3)
def s_be_hoi(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('manO', 830, 1040, 1.5) + G(n, 'q', txt(300, 560, '?', 230, G_Y)) + title(n, 'BÌNH PHONG ĐỂ LÀM GÌ?', G_Y, 300, 76)
    pop(n, 'q', a + .6, .4, 30); pop(n, 'pq', a + .3, .4, 30); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'hien24'
@shot(4)
def s_don_khi(n, a, d):
    c = U('manO', 200, 1040, 1.6) + U('kid', 900, 1040, 1.6) + G(n, 'kc', khi_curve(300, 560)) + title(n, 'CỬA CHÍNH ĐÓN KHÍ VÀO NHÀ', G_Y, 300, 58)
    pop(n, 'kc', a + 1.0, .5, 20); pop(n, 'pq', a + .3, .4, 30); bob(n, 'kc', a + 1.0, d, 12, .8); _fin(n, a, d); return c, 'hien24'
@shot(5)
def s_xoc_thang(n, a, d):
    c = U('manO', 170, 1040, 1.5) + U('kid', 920, 1040, 1.6) + G(n, 'ar', khi_arrow(100, 600, 880)) + title(n, 'KHÍ XỘC THẲNG, KHÓ TỤ', G_R, 300, 72)
    pop(n, 'pq', a + .3, .4, 30)
    js(f"tl.fromTo('#s{n}_ar',{{x:-300,opacity:0}},{{x:0,opacity:1,duration:.9,repeat:{max(1, int(d / 1.3))},repeatDelay:.4,ease:'power1.out'}},{a + 1.0:.2f});")
    _fin(n, a, d); return c, 'hien24'
@shot(6)
def s_phong_ngu(n, a, d):
    c = U('ba', 250, 1040, 1.5) + U('me', 830, 1040, 1.55) + G(n, 'd1', door_ic(200, 760, 1.2)) + G(n, 'd2', door_ic(880, 760, 1.0, '#8a5a3a')) + G(n, 'ar', khi_arrow(280, 640, 500)) + G(n, 'xm', xmark(540, 640, 90)) + title(n, 'CỬA NGỦ XUNG CỬA LỚN', G_Y, 300, 70)
    pop(n, 'd1', a + .3, .4, 30); pop(n, 'd2', a + .5, .4, 30); pop(n, 'ar', a + 1.0, .4, 20); pop(n, 'xm', a + 1.8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'nha24'
@shot(7)
def s_cho_dat(n, a, d):
    c = U('manO', 540, 1040, 1.4) + G(n, 'nh', binh_phong(230, 1000, .85)) + G(n, 'tw', tuong_thap(800, 830, 1.0, 340)) + title(n, 'SAU CỬA, TRƯỚC SÂN', G_Y, 300, 80)
    pop(n, 'nh', a + .5, .4, 40); pop(n, 'tw', a + 1.6, .4, 40); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'hien24'
@shot(8)
def s_le_doi(n, a, d):
    c = U('manO', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'bl', bulb(540, 600, 1.1)) + _ph(n, 'GIẢI THÍCH', '#8ae08a') + title(n, 'NGOÀI KHÍ, CÒN LẼ ĐỜI THƯỜNG', G_Y, 300, 56)
    pop(n, 'bl', a + 1.2, .5, 30); pop(n, 'pq', a + .3, .4, 30); pop(n, 'ph', a + .2, .3, 20); _beat(n, 'bl', a + .8, '50% 50%', d, .92, 1.12, .6); _fin(n, a, d); return c, 'nha24'
@shot(9)
def s_chan_gio(n, a, d):
    c = U('manO', 170, 1040, 1.5) + U('kid', 920, 1040, 1.6) + G(n, 'bp', binh_phong(520, 1000, 1.4)) + windlines(n, 'wl', 760, 680) + dust(n, 'du', 380, 640, 8) + title(n, 'CHẮN GIÓ LÙA, ĐỠ BỤI', G_Y, 300, 76)
    pop(n, 'bp', a + .3, .4, 40); pop(n, 'pq', a + .3, .4, 30); wind_anim(n, 'wl', a + .6, d - .6, -200, .8); dust_anim(n, 'du', a + .8, d - .8, 1.2); _fin(n, a, d); return c, 'nha24'
@shot(10)
def s_rieng_tu(n, a, d):
    c = U('manW', 150, 1040, 1.6) + U('me', 900, 1040, 1.55) + G(n, 'ey', eye_ic(330, 760, .9)) + G(n, 'bp', binh_phong(560, 1000, 1.3)) + G(n, 'xm', xmark(560, 760, 100)) + title(n, 'CHE MẮT NGƯỜI NGOÀI', G_Y, 300, 76)
    pop(n, 'ey', a + .5, .4, 30); pop(n, 'bp', a + .3, .4, 40); pop(n, 'xm', a + 1.8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'ngo24'
@shot(11)
def s_re_buoc(n, a, d):
    c = G(n, 'bp', binh_phong(420, 1000, 1.1)) + U('manW', 720, 1040, 1.6) + U('manO', 950, 1040, 1.5) + title(n, 'RẼ MỘT BƯỚC, CHÀO HỎI', G_Y, 300, 76)
    pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'hien24'
@shot(12)
def s_tom_lai(n, a, d):
    c = U('manO', 150, 1040, 1.4) + U('ba', 540, 1040, 1.4) + U('kid', 930, 1040, 1.6) + G(n, 'wi', windlines(0, 'x', 150, 540).replace(f'class="s0_xw"', f'class="s{n}_wiw"')) + G(n, 'ey', eye_ic(540, 600, .8) + xmark(540, 600, 70)) + G(n, 'hr', heart(870, 600, .8)) + title(n, 'GIỮ GIÓ, RIÊNG TƯ, LỄ NGHĨA', G_Y, 300, 56)
    pop(n, 'wi', a + .6, .4, 30); pop(n, 'ey', a + 1.4, .4, 30); pop(n, 'hr', a + 2.2, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a + 2.2, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'nha24'
@shot(13)
def s_nha_nay(n, a, d):
    c = U('me', 260, 1040, 1.55) + U('manW', 840, 1040, 1.6) + G(n, 'bl', bulb(540, 620, 1.0)) + _ph(n, 'GIẢI PHÁP', '#6ac8ff') + title(n, 'NHÀ NHỎ VẪN GIỮ Ý ẤY', G_Y, 300, 76)
    pop(n, 'bl', a + 1.0, .5, 30); pop(n, 'pq', a + .3, .4, 30); pop(n, 'ph', a + .2, .3, 20); _beat(n, 'bl', a + .8, '50% 50%', d, .92, 1.12, .6); _fin(n, a, d); return c, 'phong24'
@shot(14)
def s_tam_che(n, a, d):
    c = U('me', 140, 1040, 1.3) + U('manW', 940, 1040, 1.3) + G(n, 'tw', tuong_thap(300, 990, .8, 340)) + G(n, 'tc', tam_che(540, 990, .8)) + G(n, 'cc', chau_cay(780, 990, 1.1)) + title(n, 'TƯỜNG, TẤM CHE, CHẬU CÂY', G_Y, 300, 64)
    pop(n, 'tw', a + .6, .4, 40); pop(n, 'tc', a + 1.6, .4, 40); pop(n, 'cc', a + 2.6, .4, 40); pop(n, 'pq', a + .3, .4, 30); sway(n, 'cc', a + 3, d, 3, 1.1, '50% 100%'); _fin(n, a, d); return c, 'phong24'
@shot(15)
def s_cau_thang(n, a, d):
    c = U('manW', 940, 1040, 1.6) + G(n, 'st', stairs(250, 1040, 1.1)) + G(n, 'ar', khi_arrow(500, 700, -240, '#e03a2a', 18)) + G(n, 'tu', tu_trang_tri(560, 1040, .8)) + title(n, 'CẦU THANG ĐỐI CỬA', G_Y, 300, 76)
    pop(n, 'st', a + .4, .4, 40); pop(n, 'ar', a + 1.0, .4, 20); pop(n, 'tu', a + 2.0, .4, 40); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong24'
@shot(16)
def s_dung_chan(n, a, d):
    c = U('me', 540, 1040, 1.5) + G(n, 'bp', binh_phong(260, 800, .9) + xmark(260, 640, 80)) + G(n, 'cc', chau_cay(820, 800, 1.0) + tick(820, 620, .9)) + title(n, 'ĐỪNG CHẮN LỐI ĐI, ÁNH SÁNG', G_Y, 300, 56)
    pop(n, 'bp', a + .5, .4, 40); pop(n, 'cc', a + 2.0, .4, 40); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong24'
@shot(17)
def s_dat_chau(n, a, d):
    c = U('kid', 280, 1040, 1.7) + U('manO', 880, 1040, 1.5) + G(n, 'cc', chau_cay(400, 930, .9)) + _ph(n, 'KẾT QUẢ', '#8ae08a') + title(n, 'ĐẶT CHẬU CÂY CẠNH CỬA', G_Y, 300, 62)
    js(f"tl.to('#s{n}_cc',{{x:280,duration:1.8,ease:'sine.inOut'}},{a + .8:.2f});"); pop(n, 'cc', a + .4, .4, 30); pop(n, 'pq', a + .3, .4, 30); pop(n, 'ph', a + .2, .3, 20); _fin(n, a, d); return c, 'phong24'
@shot(18)
def s_giay_yen(n, a, d):
    c = U('kid', 540, 1040, 1.7) + desk(540, 1040, 1.2) + G(n, 'cc', chau_cay(900, 1040, 1.2)) + windlines(n, 'wl', 960, 720, .6) + title(n, 'GIẤY NẰM YÊN', G_G, 300, 92)
    pop(n, 'pq', a + .3, .4, 30); wind_anim(n, 'wl', a + .3, d - .3, -90, .9); sway(n, 'cc', a, d, 3, 1.1, '50% 100%'); _fin(n, a, d); return c, 'phong24'
@shot(19)
def s_hoc_bai(n, a, d):
    c = U('kid', 330, 1040, 1.7) + desk(330, 1040, 1.1) + U('manW', 960, 1040, 1.3) + G(n, 'cc', chau_cay(580, 1040, 1.0)) + title(n, 'BÉ HỌC BÀI THOẢI MÁI', G_Y, 300, 76)
    pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'phong24'
@shot(20)
def s_am_cung(n, a, d):
    c = U('manO', 140, 1040, 1.3) + U('ba', 400, 1040, 1.3) + U('manW', 670, 1040, 1.35) + U('kid', 930, 1040, 1.5) + G(n, 'hr', heart(540, 560, .8)) + title(n, 'GỌN GÀNG, ẤM CÚNG', G_Y, 300, 84)
    pop(n, 'hr', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'nha24'
@shot(21)
def s_niem_tin(n, a, d):
    c = U('manO', 150, 1040, 1.4) + U('ba', 420, 1040, 1.4) + U('kid', 900, 1040, 1.6) + G(n, 'sh', shield(650, 650, .9)) + G(n, 'hr', heart(650, 840, .6)) + title(n, 'GIỮ KHÍ, GIỮ RIÊNG TƯ, GIỮ LỄ', G_Y, 300, 54)
    pop(n, 'sh', a + .8, .4, 30); pop(n, 'hr', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'hien24'
@shot(22)
def s_que_ban(n, a, d):
    c = U('me', 260, 1040, 1.55) + U('manW', 830, 1040, 1.6) + G(n, 'cc', chau_cay(540, 1000, 1.3)) + plaque(n, 540, 290, 'NHÀ BẠN CÓ BÌNH PHONG,', 1.0, 'pq', 960, 140, 48) + plaque(n, 540, 350, 'CHẬU CÂY CHẮN CỬA KHÔNG?', 1.0, 'pb', 960, 140, 48) + G(n, 'q', txt(540, 640, '?', 200, G_Y))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'pb', a + .6, .4, 30); pop(n, 'q', a + d * .5, .4, 30); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'phong24'
@shot(23)
def s_binh_luan(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 800, 1040, 1.5) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 530, 'BÌNH LUẬN', 120, '#c8301a'))
    pop(n, 'cm', a + .2, .4, 30); _fin(n, a, d); return c, 'phong24'

_names = ['s_gio','s_nhat_giay','s_binh_phong','s_be_hoi','s_don_khi','s_xoc_thang','s_phong_ngu','s_cho_dat','s_le_doi','s_chan_gio','s_rieng_tu','s_re_buoc','s_tom_lai','s_nha_nay','s_tam_che','s_cau_thang','s_dung_chan','s_dat_chau','s_giay_yen','s_hoc_bai','s_am_cung','s_niem_tin','s_que_ban','s_binh_luan']
PLAN = [(i, 1.0, f, 0) for i, f in enumerate(_names)]
