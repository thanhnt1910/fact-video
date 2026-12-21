# ---------- cảnh tập 27 ----------
def _beat(n, key, a, org, d, lo=.9, hi=1.12, per=.7):
    js(f"tl.fromTo('#s{n}_{key}',{{scale:{lo},transformOrigin:'{org}'}},{{scale:{hi},transformOrigin:'{org}',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.5:.2f});")
def _fin(n, a, d): cam(n, a, d, ['in', 'panR', 'out', 'panL', 'rise'][n % 5], '540 800')
def _ph(n, text, col='#ff9a6a'): return G(n, 'ph', txt(540, 215, text, 40, col))
G_Y = '#ffd24a'; G_W = '#fff3d6'; G_G = '#8ae08a'; G_R = '#ff7a6a'
@shot(0)
def s_chia(n, a, d):
    c = U('ba', 800, 1040, 1.6) + G(n, 'ao', ao_khau(690, 930, .7)) + U('kid', 250, 1040, 1.7) + G(n, 'k', keo(360, 900, 1.3, 0, True)) + title(n, 'ĐƯA KÉO BẰNG LƯỠI', G_R, 300, 74)
    pop(n, 'k', a + .3, .4, 30); pop(n, 'pq', a + .3, .4, 30); js(f"tl.to('#s{n}_k',{{x:90,duration:1.2,ease:'power1.inOut'}},{a + .8:.2f});"); _fin(n, a, d); return c, 'khau27'
@shot(1)
def s_gat(n, a, d):
    c = G(n, 'bn', ban_go(540, 1040, 1.4)) + G(n, 'k', keo(640, 890, 1.2, 0, False)) + U('ba', 850, 1040, 1.6) + U('kid', 230, 1040, 1.7) + title(n, 'BÀ ĐẶT XUỐNG BÀN ĐÃ', G_Y, 300, 66)
    pop(n, 'bn', a + .3, .4, 40); pop(n, 'k', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'khau27'
@shot(2)
def s_tui(n, a, d):
    c = U('kid', 540, 1040, 1.9) + G(n, 'ph', txt(540, 560, 'GIÚP BÀ MÀ', 110, G_W)) + title(n, 'CON CHỈ ĐỊNH GIÚP', G_Y, 300, 76)
    pop(n, 'ph', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'khau27'
@shot(3)
def s_cuoi(n, a, d):
    c = U('manO', 250, 1040, 1.6) + U('kid', 840, 1040, 1.7) + title(n, 'ÔNG BÀ DẶN TỪ XƯA', G_Y, 300, 70)
    pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'bep27'
@shot(4)
def s_hoi1(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('manO', 830, 1040, 1.5) + G(n, 'q', txt(300, 560, '?', 200, G_Y)) + title(n, 'DẶN GÌ Ạ?', G_Y, 300, 96)
    pop(n, 'q', a + .6, .4, 30); pop(n, 'pq', a + .3, .4, 30); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'bep27'
@shot(5)
def s_dat(n, a, d):
    c = G(n, 'bn', ban_go(540, 1040, 1.3)) + G(n, 'k', keo(260, 900, 1.2, 0, False)) + U('manO', 150, 1040, 1.5) + U('kid', 930, 1040, 1.5) + title(n, 'ĐẶT XUỐNG, NGƯỜI KIA TỰ CẦM', G_Y, 300, 48)
    pop(n, 'bn', a + .3, .4, 40); pop(n, 'pq', a + .3, .4, 30); js(f"tl.fromTo('#s{n}_k',{{x:-60,y:-120,opacity:0}},{{x:260,y:0,opacity:1,duration:.9,ease:'power2.out'}},{a + 1.0:.2f});"); _fin(n, a, d); return c, 'bep27'
@shot(6)
def s_xk(n, a, d):
    c = U('manO', 170, 1040, 1.5) + U('ba', 910, 1040, 1.5) + G(n, 'k', keo(540, 880, 1.5, 0, True)) + G(n, 'ts', tia_set(540, 650, .8)) + title(n, 'DAO KÉO LÀ XUNG KHẮC', G_R, 300, 62)
    pop(n, 'k', a + .3, .4, 30); pop(n, 'ts', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'ts', a + 1.4, '50% 50%', d, .92, 1.1, .7); _fin(n, a, d); return c, 'tet27'
@shot(7)
def s_tet(n, a, d):
    c = U('manW', 170, 1040, 1.5) + U('ba', 910, 1040, 1.5) + G(n, 'hq', hop_qua(380, 900, 1.0)) + G(n, 'k', keo(640, 860, 1.2, 0, False)) + G(n, 'xm', xmark(640, 760, 100)) + title(n, 'TẾT KIÊNG TẶNG DAO KÉO', G_R, 300, 58)
    pop(n, 'hq', a + .4, .4, 30); pop(n, 'k', a + 1.2, .4, 30); pop(n, 'xm', a + 2.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'tet27'
@shot(8)
def s_me_tin(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('manO', 830, 1040, 1.5) + G(n, 'q', txt(300, 560, '?', 200, G_Y)) + title(n, 'CÓ PHẢI MÊ TÍN?', G_Y, 300, 80)
    pop(n, 'q', a + .6, .4, 30); pop(n, 'pq', a + .3, .4, 30); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'bep27'
@shot(9)
def s_ly(n, a, d):
    c = U('manO', 250, 1040, 1.5) + U('kid', 830, 1040, 1.7) + G(n, 'bl', bulb(540, 600, 1.1)) + _ph(n, 'LẼ ĐỜI THƯỜNG', '#8ae08a') + title(n, 'TIN HAY KHÔNG, CÓ LÝ THẬT', G_Y, 300, 54)
    pop(n, 'bl', a + 1.2, .5, 30); pop(n, 'pq', a + .3, .4, 30); pop(n, 'ph', a + .2, .3, 20); _beat(n, 'bl', a + .8, '50% 50%', d, .92, 1.12, .6); _fin(n, a, d); return c, 'bep27'
@shot(10)
def s_cua(n, a, d):
    c = U('kid', 150, 1040, 1.5) + U('ba', 930, 1040, 1.5) + G(n, 'k', keo(430, 880, 1.3, 0, True)) + G(n, 'tc', tay_cua(700, 900, 1.0)) + G(n, 'xm', xmark(540, 700, 90)) + title(n, 'TRAO TẬN TAY, LƯỠI CỨA', G_R, 300, 54)
    pop(n, 'k', a + .3, .4, 30); pop(n, 'tc', a + 1.0, .4, 30); pop(n, 'xm', a + 2.2, .4, 30); pop(n, 'pq', a + .3, .4, 30); js(f"tl.to('#s{n}_k',{{x:150,duration:1.0,ease:'power1.inOut'}},{a + .8:.2f});"); _fin(n, a, d); return c, 'khau27'
@shot(11)
def s_ban(n, a, d):
    c = G(n, 'bn', ban_go(540, 1040, 1.4)) + G(n, 'k', keo(540, 890, 1.3, 0, False)) + U('kid', 170, 1040, 1.6) + U('ba', 910, 1040, 1.5) + G(n, 'tk', tick(540, 640, 1.2)) + title(n, 'NHÌN RÕ, CẦM CHẮC', G_G, 300, 78)
    pop(n, 'bn', a + .3, .4, 40); pop(n, 'k', a + .8, .4, 30); pop(n, 'tk', a + 1.8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'khau27'
@shot(12)
def s_tom1(n, a, d):
    c = U('manO', 150, 1040, 1.4) + U('ba', 420, 1040, 1.4) + U('kid', 900, 1040, 1.6) + G(n, 'sh', shield(650, 660, .9)) + G(n, 'hr', heart(650, 860, .6)) + title(n, 'GIỮ AN TOÀN CHO NHAU', G_Y, 300, 62)
    pop(n, 'sh', a + .8, .4, 30); pop(n, 'hr', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'san27'
@shot(13)
def s_hoi2(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 830, 1040, 1.5) + G(n, 'q', txt(300, 560, '?', 200, G_Y)) + title(n, 'VẬY GIÚP BÀ SAO Ạ?', G_Y, 300, 72)
    pop(n, 'q', a + .6, .4, 30); pop(n, 'pq', a + .3, .4, 30); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'khau27'
@shot(14)
def s_khep(n, a, d):
    c = G(n, 'bn', ban_go(540, 1040, 1.3)) + G(n, 'k', keo(520, 890, 1.3, 180, False)) + U('manO', 150, 1040, 1.5) + U('ba', 930, 1040, 1.5) + _ph(n, 'CÁN VỀ PHÍA BÀ', '#6ac8ff') + title(n, 'KHÉP LƯỠI LẠI', G_Y, 300, 84)
    pop(n, 'bn', a + .3, .4, 40); pop(n, 'k', a + 1.0, .4, 30); pop(n, 'ph', a + .2, .3, 20); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'khau27'
@shot(15)
def s_nhac(n, a, d):
    c = G(n, 'bn', ban_go(420, 1040, 1.3)) + G(n, 'k', keo(400, 890, 1.3, 180, False)) + U('ba', 850, 1040, 1.6) + title(n, 'BÀ CẦN THÌ TỰ NHẤC', G_Y, 300, 70)
    pop(n, 'bn', a + .3, .4, 40); pop(n, 'pq', a + .3, .4, 30); js(f"tl.to('#s{n}_k',{{x:260,y:-90,duration:1.2,ease:'power1.inOut'}},{a + 1.6:.2f});"); _fin(n, a, d); return c, 'khau27'
@shot(16)
def s_be_dat(n, a, d):
    c = G(n, 'bn', ban_go(700, 1040, 1.3)) + G(n, 'k', keo(260, 800, 1.3, 180, False)) + U('kid', 250, 1040, 1.7) + U('ba', 930, 1040, 1.5) + title(n, 'BÉ ĐẶT KÉO XUỐNG BÀN', G_G, 300, 62)
    pop(n, 'bn', a + .3, .4, 40); pop(n, 'pq', a + .3, .4, 30); js(f"tl.to('#s{n}_k',{{x:420,y:90,duration:1.4,ease:'sine.inOut'}},{a + .8:.2f});"); _fin(n, a, d); return c, 'khau27'
@shot(17)
def s_khau(n, a, d):
    c = G(n, 'bn', ban_go(420, 1040, 1.3)) + G(n, 'k', keo(400, 890, 1.2, 180, False)) + U('ba', 850, 1040, 1.6) + G(n, 'ao', ao_khau(700, 930, .7)) + G(n, 'hr', heart(540, 620, .7)) + title(n, 'BÀ KHÂU TIẾP, MỈM CƯỜI', G_Y, 300, 56)
    pop(n, 'bn', a + .3, .4, 40); pop(n, 'hr', a + 1.6, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a + 1.6, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'khau27'
@shot(18)
def s_khen(n, a, d):
    c = U('ba', 800, 1040, 1.6) + U('kid', 250, 1040, 1.7) + G(n, 'hr', heart(540, 640, .9)) + title(n, 'CON CHU ĐÁO LẮM', G_Y, 300, 80)
    pop(n, 'hr', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a + .8, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'san27'
@shot(19)
def s_xep(n, a, d):
    c = U('kid', 300, 1040, 1.8) + G(n, 'ro', ro_khau(780, 1040, 1.3)) + title(n, 'XẾP KIM CHỈ VÀO RỔ', G_Y, 300, 66)
    pop(n, 'ro', a + .4, .4, 40); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'khau27'
@shot(20)
def s_khen2(n, a, d):
    c = U('manO', 150, 1040, 1.4) + U('ba', 420, 1040, 1.4) + U('kid', 900, 1040, 1.6) + G(n, 'ro', ro_khau(660, 1040, 1.0)) + G(n, 'tk', tick(660, 700, 1.0)) + title(n, 'BÉ BIẾT Ý, AI CŨNG KHEN', G_G, 300, 56)
    pop(n, 'ro', a + .3, .4, 40); pop(n, 'tk', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'khau27'
@shot(21)
def s_niem(n, a, d):
    c = U('manO', 150, 1040, 1.4) + U('ba', 420, 1040, 1.4) + U('kid', 900, 1040, 1.6) + G(n, 'sh', shield(650, 660, .9)) + G(n, 'hr', heart(650, 860, .6)) + title(n, 'TRÁNH XUNG KHẮC, GIỮ AN TOÀN', G_Y, 300, 48)
    pop(n, 'sh', a + .8, .4, 30); pop(n, 'hr', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'bep27'
@shot(22)
def s_que_ban(n, a, d):
    c = U('ba', 260, 1040, 1.55) + U('manO', 830, 1040, 1.5) + G(n, 'k', keo(540, 960, 1.2, 0, False)) + plaque(n, 540, 290, 'NHÀ BẠN CÓ DẶN KHÔNG', 1.0, 'pq', 960, 140, 56) + plaque(n, 540, 350, 'ĐƯA DAO KÉO TẬN TAY?', 1.0, 'pb', 960, 140, 52) + G(n, 'q', txt(540, 600, '?', 200, G_Y))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'pb', a + .6, .4, 30); pop(n, 'q', a + d * .5, .4, 30); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'san27'
@shot(23)
def s_binh_luan(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 800, 1040, 1.5) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 530, 'BÌNH LUẬN', 120, '#c8301a'))
    pop(n, 'cm', a + .2, .4, 30); _fin(n, a, d); return c, 'san27'

_names = ['s_chia','s_gat','s_tui','s_cuoi','s_hoi1','s_dat','s_xk','s_tet','s_me_tin','s_ly','s_cua','s_ban','s_tom1','s_hoi2','s_khep','s_nhac','s_be_dat','s_khau','s_khen','s_xep','s_khen2','s_niem','s_que_ban','s_binh_luan']
PLAN = [(i, 1.0, f, 0) for i, f in enumerate(_names)]
