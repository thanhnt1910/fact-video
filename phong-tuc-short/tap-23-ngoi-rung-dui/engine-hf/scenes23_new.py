# ---------- cảnh tập 23 ----------
def _beat(n, key, a, org, d, lo=.9, hi=1.12, per=.7):
    js(f"tl.fromTo('#s{n}_{key}',{{scale:{lo},transformOrigin:'{org}'}},{{scale:{hi},transformOrigin:'{org}',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.5:.2f});")
def _fin(n, a, d): cam(n, a, d, ['in', 'panR', 'out', 'panL', 'rise'][n % 5], '540 800')
G_Y = '#ffd24a'; G_W = '#fff3d6'; G_G = '#8ae08a'; G_R = '#ff7a6a'
@shot(0)
def s_hook(n, a, d):
    c = stool(540, 2.0) + U('manW', 540, 1040, 2.0) + coinfall(n, 'cf', 440, 880, 7, 220) + G(n, 'rl', rungline(310, 900, 1.2, -1) + rungline(770, 900, 1.2, 1)) + title(n, 'RUNG ĐÙI, RỤNG LỘC', G_Y, 300, 76)
    pop(n, 'pq', a + .3, .4, 30); coin_anim(n, 'cf', a, d, 380, 1.1); shaky(n, 'rl', a, d, 6, .08); _fin(n, a, d); return c, 'com23'
@shot(1)
def s_bua_com(n, a, d):
    c = stool(230, 1.6) + stool(600, 1.45) + stool(890, 1.6) + U('manW', 230, 1040, 1.6) + U('manO', 600, 1040, 1.45) + U('kid', 890, 1040, 1.6) + G(n, 'rl', rungline(110, 980, 1.0, -1)) + title(n, 'BỮA CƠM TỐI', G_Y, 300, 92)
    pop(n, 'pq', a + .3, .4, 30); shaky(n, 'rl', a, d, 5, .08); _fin(n, a, d); return c, 'com23'
@shot(2)
def s_dat_dua(n, a, d):
    c = stool(380, 1.75) + stool(850, 1.5) + U('manO', 380, 1040, 1.75) + U('manW', 850, 1040, 1.5) + G(n, 'du', dua_pair(540, 1420, 1.0, -8)) + title(n, 'ÔNG ĐẶT ĐŨA, LẮC ĐẦU', G_Y, 300, 66)
    js(f"tl.from('#s{n}_du',{{y:-420,rotation:-30,opacity:0,duration:.5,ease:'bounce.out'}},{a + .8:.2f});"); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'com23'
@shot(3)
def s_be_hoi(n, a, d):
    c = stool(300, 1.9) + stool(830, 1.5) + U('kid', 300, 1040, 1.9) + U('manO', 830, 1040, 1.5) + G(n, 'q', txt(300, 560, '?', 230, G_Y)) + title(n, 'SAO MẤT LỘC?', G_Y, 300, 92)
    pop(n, 'q', a + .6, .4, 30); pop(n, 'pq', a + .3, .4, 30); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'com23'
@shot(4)
def s_loc_yen(n, a, d):
    c = stool(230, 1.6) + stool(900, 1.6) + U('manO', 230, 1040, 1.6) + U('kid', 900, 1040, 1.6) + G(n, 'nh', nha_ic(620, 760, 1.15)) + coinfall(n, 'cf', 620, 1000, 5, 180) + title(n, 'LỘC CẦN CHỖ YÊN', G_Y, 300, 90)
    pop(n, 'nh', a + .4, .5, 40); pop(n, 'pq', a + .3, .4, 30); shaky(n, 'nh', a + 1.2, d - 1.2, 6, .08); coin_anim(n, 'cf', a + 1.2, d - 1.2, 300, 1.2); _fin(n, a, d); return c, 'nha23'
@shot(5)
def s_kho_giu(n, a, d):
    c = stool(280, 1.5) + stool(830, 1.55) + U('ba', 280, 1040, 1.5) + U('me', 830, 1040, 1.55) + G(n, 'tu', tuithung(540, 700, 1.3)) + coinfall(n, 'cf', 550, 870, 5, 90) + title(n, 'KHÓ GIỮ CỦA', G_Y, 300, 92)
    pop(n, 'tu', a + .4, .5, 40); pop(n, 'pq', a + .3, .4, 30); coin_anim(n, 'cf', a + .8, d - .8, 360, 1.0); sway(n, 'tu', a, d, 4, .9, '50% 0%'); _fin(n, a, d); return c, 'nha23'
@shot(6)
def s_ngoi_yen(n, a, d):
    c = stool(230, 1.5) + stool(540, 1.4) + stool(860, 1.7) + U('manO', 230, 1040, 1.5) + U('ba', 540, 1040, 1.4) + U('kid', 860, 1040, 1.7) + G(n, 'hr', heart(540, 620, .8)) + title(n, 'NGỒI CHO YÊN', G_Y, 300, 92)
    pop(n, 'hr', a + 1.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a, '50% 50%', d, .9, 1.1, .9); _fin(n, a, d); return c, 'com23'
@shot(7)
def s_be_rung(n, a, d):
    c = stool(300, 1.9) + stool(830, 1.5) + U('kid', 300, 1040, 1.9) + U('manO', 830, 1040, 1.5) + G(n, 'rl', rungline(150, 980, 1.0, -1)) + G(n, 'q', txt(540, 640, '?', 200, G_Y)) + title(n, 'BÉ RUNG THỬ', G_Y, 300, 92)
    pop(n, 'q', a + 1.8, .4, 30); pop(n, 'pq', a + .3, .4, 30); shaky(n, 'rl', a + .4, 1.6, 5, .08); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'com23'
@shot(8)
def s_nuoc_canh(n, a, d):
    c = stool(250, 1.8) + stool(860, 1.5) + U('kid', 250, 1040, 1.8) + U('manO', 860, 1040, 1.5) + G(n, 'bb', ban_bat(555, 1000, 1.2)) + sup_drops(n, 'sd', 555, 880) + title(n, 'NƯỚC CANH SÁNH RA', G_Y, 300, 74)
    pop(n, 'bb', a + .3, .4, 30); pop(n, 'pq', a + .3, .4, 30); shaky(n, 'bb', a + .6, d - .6, 5, .07); drops_anim(n, 'sd', a + .6, d - .6, 90, .45); _fin(n, a, d); return c, 'com23'
@shot(9)
def s_le_doi(n, a, d):
    c = stool(250, 1.5) + stool(830, 1.7) + U('manO', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'bl', bulb(540, 600, 1.1)) + title(n, 'NGOÀI LỘC, CÒN MỘT LẼ', G_Y, 300, 64)
    pop(n, 'bl', a + 1.2, .5, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'bl', a + .8, '50% 50%', d, .92, 1.12, .6); _fin(n, a, d); return c, 'nha23'
@shot(10)
def s_lo_de(n, a, d):
    c = stool(300, 1.7) + stool(830, 1.55) + U('manW', 300, 1040, 1.7) + U('me', 830, 1040, 1.55) + sweat(n, 'sw', 300, 700, 3) + G(n, 'rl', rungline(170, 990, 1.0, -1)) + title(n, 'LƠ ĐỄNH, BỒN CHỒN', G_Y, 300, 88)
    pop(n, 'pq', a + .3, .4, 30); drops_anim(n, 'sw', a + .3, d, 70, .7); shaky(n, 'rl', a, d, 5, .08); _fin(n, a, d); return c, 'nha23'
@shot(11)
def s_doi_dien(n, a, d):
    c = stool(220, 1.6) + stool(880, 1.55) + U('manW', 220, 1040, 1.6) + U('me', 880, 1040, 1.55) + G(n, 'bb', ban_bat(550, 1010, 1.15)) + bubble(n, 560, 520, 640, 150, '... ... ...', 64, '#6a3a1a', 'bu', 'r') + title(n, 'BÀN GHẾ RUNG THEO', G_Y, 300, 84)
    pop(n, 'bb', a + .3, .4, 30); pop(n, 'bu', a + 1.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); shaky(n, 'bb', a + .4, d - .4, 6, .07); _fin(n, a, d); return c, 'nha23'
@shot(12)
def s_lam_an(n, a, d):
    c = stool(250, 1.6) + stool(850, 1.5) + U('manW', 250, 1040, 1.6) + U('manO', 850, 1040, 1.5) + G(n, 'tn', tien(540, 700, 1.6, -4)) + G(n, 'rl', rungline(130, 990, 1.0, -1)) + title(n, 'BÀN VIỆC LÀM ĂN', G_Y, 300, 90)
    pop(n, 'tn', a + .4, .5, 30); pop(n, 'pq', a + .3, .4, 30); shaky(n, 'rl', a, d, 5, .08); _fin(n, a, d); return c, 'tiem23'
@shot(13)
def s_thieu_tin(n, a, d):
    c = stool(250, 1.5) + stool(850, 1.6) + U('manO', 250, 1040, 1.5) + U('manW', 850, 1040, 1.6) + G(n, 'tn', tien(540, 700, 1.6, -4)) + G(n, 'xm', xmark(540, 700, 150)) + title(n, 'THIẾU TIN, TIỀN KHÓ VÀO', G_Y, 300, 62)
    pop(n, 'tn', a + .3, .4, 30); pop(n, 'xm', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tiem23'
@shot(14)
def s_mat_tin(n, a, d):
    c = stool(240, 1.5) + stool(860, 1.7) + U('manO', 240, 1040, 1.5) + U('kid', 860, 1040, 1.7) + G(n, 'sh', shield(540, 640, 1.5) + crack(540, 640, 1.5)) + coinfall(n, 'cf', 540, 800, 4, 80) + title(n, 'RUNG MẤT CHỮ TÍN', G_Y, 300, 88)
    pop(n, 'sh', a + .4, .5, 30); pop(n, 'pq', a + .3, .4, 30); shaky(n, 'sh', a + 1.4, d - 1.4, 5, .07); coin_anim(n, 'cf', a + 1.6, d - 1.6, 280, 1.2); _fin(n, a, d); return c, 'ao23'
@shot(15)
def s_long_chua(n, a, d):
    c = stool(300, 1.9) + stool(830, 1.5) + U('kid', 300, 1040, 1.9) + U('ba', 830, 1040, 1.5) + G(n, 'hr', heart(540, 640, 1.0)) + G(n, 'rl', rungline(150, 980, 1.0, -1)) + title(n, 'LÒNG CHƯA YÊN', G_Y, 300, 92)
    pop(n, 'hr', a + .5, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a, '50% 50%', d, .85, 1.2, .35); shaky(n, 'rl', a, d, 5, .08); _fin(n, a, d); return c, 'ao23'
@shot(16)
def s_long_yen(n, a, d):
    c = stool(250, 1.5) + stool(830, 1.7) + U('manO', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'hr', heart(540, 640, 1.0)) + title(n, 'NGỒI YÊN, LÒNG YÊN', G_G, 300, 86)
    pop(n, 'hr', a + .5, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a, '50% 50%', d, .95, 1.1, 1.4); _fin(n, a, d); return c, 'ao23'
@shot(17)
def s_chu_ngoi(n, a, d):
    c = stool(400, 1.9) + stool(880, 1.45) + U('manW', 400, 1040, 1.9) + U('manO', 880, 1040, 1.45) + sweat(n, 'sw', 400, 640, 2) + title(n, 'CHÚ NGỒI THẲNG LƯNG', G_Y, 300, 70)
    pop(n, 'pq', a + .3, .4, 30); drops_anim(n, 'sw', a + 1.2, d - 1.2, 60, .8); _fin(n, a, d); return c, 'com23'
@shot(18)
def s_be_ngay(n, a, d):
    c = stool(540, 2.0) + U('kid', 540, 1040, 2.0) + G(n, 'tk', tick(820, 700, 1.1)) + title(n, 'BÉ NGỒI NGAY NGẮN', G_G, 300, 72)
    pop(n, 'tk', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'com23'
@shot(19)
def s_gap_thit(n, a, d):
    c = stool(260, 1.6) + stool(840, 1.7) + U('manO', 260, 1040, 1.6) + U('kid', 840, 1040, 1.7) + G(n, 'th', thit(420, 760, 1.2)) + title(n, 'NGỒI YÊN MỚI ĂN NGON', G_Y, 300, 66)
    js(f"tl.fromTo('#s{n}_th',{{x:0,y:0}},{{x:300,y:-60,duration:1.2,ease:'sine.inOut'}},{a + 1.0:.2f});"); pop(n, 'th', a + .6, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'com23'
@shot(20)
def s_com_am(n, a, d):
    c = stool(140, 1.3) + stool(400, 1.3) + stool(670, 1.35) + stool(930, 1.5) + U('manO', 140, 1040, 1.3) + U('ba', 400, 1040, 1.3) + U('manW', 670, 1040, 1.35) + U('kid', 930, 1040, 1.5) + G(n, 'hr', heart(540, 560, .8)) + title(n, 'BỮA CƠM LẠI ẤM', G_Y, 300, 92)
    pop(n, 'hr', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'com23'
@shot(21)
def s_niem_tin(n, a, d):
    c = stool(150, 1.4) + stool(420, 1.4) + stool(900, 1.6) + U('manO', 150, 1040, 1.4) + U('ba', 420, 1040, 1.4) + U('kid', 900, 1040, 1.6) + G(n, 'sh', shield(640, 650, .9)) + G(n, 'hr', heart(640, 840, .6)) + title(n, 'GIỮ LỘC, GIỮ DÁNG, GIỮ TÍN', G_Y, 300, 58)
    pop(n, 'sh', a + .8, .4, 30); pop(n, 'hr', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'nha23'
@shot(22)
def s_que_ban(n, a, d):
    c = stool(260, 1.6) + stool(820, 1.5) + U('manW', 260, 1040, 1.6) + U('ba', 820, 1040, 1.5) + G(n, 'rl', rungline(130, 980, 1.0, -1)) + plaque(n, 540, 300, 'ÔNG BÀ CÓ DẶN KHÔNG RUNG ĐÙI?', 1.0, 'pq', 960, 140, 48) + G(n, 'q', txt(540, 760, '?', 200, G_Y))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'q', a + d * .5, .4, 30); shaky(n, 'rl', a, d, 5, .08); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'nha23'
@shot(23)
def s_binh_luan(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 800, 1040, 1.5) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 530, 'BÌNH LUẬN', 120, '#c8301a'))
    pop(n, 'cm', a + .2, .4, 30); _fin(n, a, d); return c, 'nha23'

_names = ['s_hook','s_bua_com','s_dat_dua','s_be_hoi','s_loc_yen','s_kho_giu','s_ngoi_yen','s_be_rung','s_nuoc_canh','s_le_doi','s_lo_de','s_doi_dien','s_lam_an','s_thieu_tin','s_mat_tin','s_long_chua','s_long_yen','s_chu_ngoi','s_be_ngay','s_gap_thit','s_com_am','s_niem_tin','s_que_ban','s_binh_luan']
PLAN = [(i, 1.0, f, 0) for i, f in enumerate(_names)]
