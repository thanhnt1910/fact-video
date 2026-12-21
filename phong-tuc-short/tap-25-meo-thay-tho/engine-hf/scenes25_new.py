# ---------- cảnh tập 25 ----------
def _beat(n, key, a, org, d, lo=.9, hi=1.12, per=.7):
    js(f"tl.fromTo('#s{n}_{key}',{{scale:{lo},transformOrigin:'{org}'}},{{scale:{hi},transformOrigin:'{org}',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.5:.2f});")
def _fin(n, a, d): cam(n, a, d, ['in', 'panR', 'out', 'panL', 'rise'][n % 5], '540 800')
def _ph(n, text, col='#ff9a6a'): return G(n, 'ph', txt(540, 215, text, 40, col))
G_Y = '#ffd24a'; G_W = '#fff3d6'; G_G = '#8ae08a'; G_R = '#ff7a6a'
@shot(0)
def s_nop(n, a, d):
    c = U('kid', 200, 1040, 1.7) + U('me', 880, 1040, 1.6) + G(n, 'tr', tranh(540, 760, .75, 'tho')) + G(n, 'dd', dau_do(620, 760, 1.2)) + title(n, 'CÔ GẠCH DẤU ĐỎ, GHI SAI', G_R, 300, 62)
    pop(n, 'tr', a + .3, .5, 40); pop(n, 'dd', a + 2.2, .35, 20); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'lop25'
@shot(1)
def s_am_uc(n, a, d):
    c = U('kid', 300, 1040, 1.8) + U('manO', 840, 1040, 1.5) + G(n, 'tr', tranh(540, 780, .45, 'tho')) + G(n, 'q', txt(300, 600, '?', 200, G_Y)) + title(n, 'MẠNG GHI THỎ MÀ?', G_Y, 300, 80)
    pop(n, 'q', a + 1.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); pop(n, 'tr', a + .3, .4, 30); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'nha25'
@shot(2)
def s_meo(n, a, d):
    c = U('manO', 250, 1040, 1.6) + U('kid', 870, 1040, 1.7) + G(n, 'm', meo(560, 1040, 1.6)) + title(n, 'NHÀ MÌNH NĂM MÃO LÀ MÈO', G_Y, 300, 58)
    pop(n, 'm', a + .5, .5, 50); pop(n, 'pq', a + .3, .4, 30); tail_anim(n, 'm', a + 1.0, d - 1.0); _fin(n, a, d); return c, 'nha25'
@shot(3)
def s_tron_mat(n, a, d):
    c = U('kid', 540, 1040, 1.8) + G(n, 'th', tho(230, 900, 1.4)) + G(n, 'm', meo(830, 900, 1.4)) + G(n, 'q', txt(540, 560, '?', 220, G_Y)) + title(n, 'MÈO HAY THỎ?', G_Y, 300, 90)
    pop(n, 'th', a + .5, .4, 40); pop(n, 'm', a + 1.2, .4, 40); pop(n, 'q', a + 1.8, .4, 30); pop(n, 'pq', a + .3, .4, 30); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'nha25'
@shot(4)
def s_lech(n, a, d):
    c = U('manO', 150, 1040, 1.4) + U('kid', 930, 1040, 1.5) + G(n, 'v', vong12(540, 760, 1.0, (1, 3))) + title(n, 'MƯỜI HAI CON GIÁP, LỆCH VÀI CHỖ', G_Y, 300, 48)
    pop(n, 'v', a + .3, .5, 30); pop(n, 'pq', a + .3, .4, 30); spin(n, 'v', a + .3, d, 25); _fin(n, a, d); return c, 'nha25'
@shot(5)
def s_vong(n, a, d):
    c = U('manO', 150, 1040, 1.4) + U('kid', 930, 1040, 1.5) + G(n, 'v', vong12(540, 780, 1.1, (0,))) + G(n, 'ch', chuot(540, 590, .8)) + title(n, 'MƯỜI HAI NĂM MỘT VÒNG', G_Y, 300, 66)
    pop(n, 'v', a + .3, .5, 30); pop(n, 'ch', a + 1.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); spin(n, 'v', a + .3, d, 60); _fin(n, a, d); return c, 'nha25'
@shot(6)
def s_mao_meo(n, a, d):
    c = U('manO', 200, 1040, 1.5) + U('kid', 880, 1040, 1.6) + G(n, 't1', txt(540, 600, 'MÃO', 160, G_Y)) + G(n, 't2', txt(540, 860, 'MẸO', 160, G_W)) + title(n, 'CHI THỨ TƯ TÊN LÀ MÃO', G_Y, 300, 62)
    pop(n, 't1', a + .5, .4, 40); pop(n, 't2', a + 2.0, .4, 40); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'nha25'
@shot(7)
def s_nham(n, a, d):
    c = U('kid', 330, 1040, 1.9) + U('manO', 880, 1040, 1.4) + G(n, 'sl', soundlines(560, 700, 1.2)) + G(n, 't', txt(620, 600, 'MẸO MÈO', 110, G_Y)) + title(n, 'NGHE GẦN NHAU THẬT', G_Y, 300, 76)
    pop(n, 't', a + .8, .4, 30); pop(n, 'sl', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 't', a + .8, '50% 50%', d, .95, 1.08, .6); _fin(n, a, d); return c, 'nha25'
@shot(8)
def s_gat(n, a, d):
    c = U('manO', 250, 1040, 1.6) + U('kid', 880, 1040, 1.7) + G(n, 'm', meo(560, 1040, 1.4)) + G(n, 'sl', soundlines(560, 760, 1.2)) + title(n, 'TIẾNG ĐỌC GẦN NHAU', G_Y, 300, 76)
    pop(n, 'm', a + .4, .4, 40); pop(n, 'sl', a + 1.2, .4, 30); pop(n, 'pq', a + .3, .4, 30); tail_anim(n, 'm', a + .8, d); _fin(n, a, d); return c, 'nha25'
@shot(9)
def s_dong_lua(n, a, d):
    c = U('manO', 170, 1040, 1.4) + U('kid', 920, 1040, 1.5) + G(n, 'ch', chuot(540, 1060, 1.3)) + G(n, 'bl', bo_lua(540, 1040, 1.5)) + title(n, 'CHUỘT LÀ MỐI LO CỦA LÚA', G_Y, 300, 58)
    pop(n, 'bl', a + .3, .4, 40); pop(n, 'ch', a + 1.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); shaky(n, 'ch', a + 1.4, d - 1.4, 8, .08); _fin(n, a, d); return c, 'dong25'
@shot(10)
def s_meo_giu(n, a, d):
    c = U('manO', 170, 1040, 1.4) + U('kid', 920, 1040, 1.5) + G(n, 'ch', chuot(800, 1060, 1.1)) + G(n, 'm', meo(150, 1050, 1.3)) + title(n, 'MÈO CANH CHUỘT GIỮ LÚA', G_Y, 300, 62)
    js(f"tl.to('#s{n}_m',{{x:430,duration:2.2,ease:'power1.inOut'}},{a + .8:.2f});tl.to('#s{n}_ch',{{x:260,duration:1.6,ease:'power1.in'}},{a + 2.4:.2f});")
    pop(n, 'pq', a + .3, .4, 30); tail_anim(n, 'm', a + .8, d); _fin(n, a, d); return c, 'dong25'
@shot(11)
def s_moi_nguoi(n, a, d):
    c = U('manO', 200, 1040, 1.5) + U('kid', 880, 1040, 1.6) + G(n, 'q1', txt(170, 640, '?', 150, G_Y)) + G(n, 'q2', txt(540, 560, '?', 190, G_Y)) + G(n, 'q3', txt(900, 640, '?', 150, G_Y)) + title(n, 'MỖI NGƯỜI MỘT CÁCH GIẢI THÍCH', G_Y, 300, 52)
    pop(n, 'q1', a + .5, .4, 30); pop(n, 'q2', a + 1.4, .4, 30); pop(n, 'q3', a + 2.3, .4, 30); pop(n, 'pq', a + .3, .4, 30)
    for k in ('q1', 'q2', 'q3'): bob(n, k, a + 1, d, 14, .8)
    _fin(n, a, d); return c, 'nha25'
@shot(12)
def s_trau_tranh(n, a, d):
    c = U('manO', 150, 1040, 1.5) + U('kid', 940, 1040, 1.5) + G(n, 'tr', tranh(540, 800, .85, 'trau')) + title(n, 'CHI SỬU CŨNG LÀ TRÂU', G_Y, 300, 72)
    pop(n, 'tr', a + .4, .5, 40); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'nha25'
@shot(13)
def s_ban_nha_nong(n, a, d):
    c = U('manO', 450, 1040, 1.3) + G(n, 'm', meo(140, 1060, 1.1)) + G(n, 't', trau(880, 1060, 1.1)) + G(n, 'bl', bo_lua(140, 800, .8)) + title(n, 'MỘT GIỮ LÚA, MỘT KÉO CÀY', G_Y, 300, 62)
    pop(n, 'm', a + .5, .4, 40); pop(n, 't', a + 1.8, .4, 40); pop(n, 'pq', a + .3, .4, 30); tail_anim(n, 'm', a + .8, d); tail_anim(n, 't', a + 2, d); _fin(n, a, d); return c, 'dong25'
@shot(14)
def s_gio_mao(n, a, d):
    c = U('manO', 200, 1040, 1.5) + U('manW', 880, 1040, 1.5) + G(n, 'dh', dong_ho(540, 640, 1.4)) + title(n, 'GIỜ MÃO, NĂM ĐẾN BẢY GIỜ SÁNG', G_Y, 300, 48)
    pop(n, 'dh', a + .4, .4, 30); pop(n, 'pq', a + .3, .4, 30)
    js(f"tl.fromTo('.s{n}_sun',{{y:140}},{{y:0,duration:{max(2,d-.5):.2f},ease:'power1.out'}},{a:.2f});")
    _fin(n, a, d); return c, 'sang25'
@shot(15)
def s_hieu(n, a, d):
    c = U('kid', 330, 1040, 1.9) + U('manO', 880, 1040, 1.4) + G(n, 'bl', bulb(560, 640, 1.1)) + G(n, 'm', meo(130, 600, .5)) + G(n, 't', trau(960, 600, .5)) + title(n, 'GỌI NĂM BẰNG CON VẬT QUANH MÌNH', G_Y, 300, 43)
    pop(n, 'bl', a + .8, .5, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'bl', a + .8, '50% 50%', d, .92, 1.12, .6); _fin(n, a, d); return c, 'nha25'
@shot(16)
def s_khen(n, a, d):
    c = U('manO', 300, 1040, 1.6) + U('kid', 800, 1040, 1.7) + G(n, 'hr', heart(540, 600, 1.0)) + title(n, 'CON GIÁP LÀ CHUYỆN CỦA MÌNH', G_Y, 300, 56)
    pop(n, 'hr', a + 1.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a + 1.0, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'nha25'
@shot(17)
def s_ve_lai(n, a, d):
    c = U('kid', 330, 1040, 1.7) + U('manO', 880, 1040, 1.5) + G(n, 'tr', tranh(640, 720, .7, 'meo')) + title(n, 'VẼ LẠI TRANH, MÈO BÊN BÓ LÚA', G_Y, 300, 52)
    pop(n, 'tr', a + .5, .5, 40); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'nha25'
@shot(18)
def s_co_khen(n, a, d):
    c = U('me', 250, 1040, 1.6) + U('kid', 830, 1040, 1.8) + G(n, 'tr', tranh(540, 780, .6, 'meo')) + G(n, 'sao', ngoi_sao(540, 560, 1.2)) + title(n, 'CÔ TẶNG BÉ NGÔI SAO', G_Y, 300, 76)
    pop(n, 'sao', a + 1.8, .5, 30); pop(n, 'pq', a + .3, .4, 30); pop(n, 'tr', a + .3, .4, 30); _beat(n, 'sao', a + 1.8, '50% 50%', d, .9, 1.15, .6); _fin(n, a, d); return c, 'lop25'
@shot(19)
def s_khoe(n, a, d):
    c = U('kid', 150, 1040, 1.5) + U('kid', 480, 1040, 1.45) + U('kid', 810, 1040, 1.55) + G(n, 'tr', tranh(540, 700, .5, 'meo')) + title(n, 'KỂ MÈO GIỮ LÚA, TRÂU KÉO CÀY', G_Y, 300, 52)
    pop(n, 'tr', a + .4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'lop25'
@shot(20)
def s_o_len(n, a, d):
    c = U('kid', 150, 1040, 1.5) + U('kid', 480, 1040, 1.45) + U('kid', 810, 1040, 1.55) + G(n, 'q', txt(540, 640, '?', 200, G_Y)) + title(n, 'ĐÒI VỀ HỎI ÔNG BÀ', G_Y, 300, 76)
    pop(n, 'q', a + 1.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'lop25'
@shot(21)
def s_niem(n, a, d):
    c = U('manO', 150, 1040, 1.4) + U('ba', 420, 1040, 1.4) + U('kid', 900, 1040, 1.6) + G(n, 'v', vong12(650, 700, .55, (1, 3))) + G(n, 'bl', bo_lua(560, 1040, .9)) + title(n, 'CON GIÁP MANG NẾP NHÀ NÔNG', G_Y, 300, 52)
    pop(n, 'v', a + .6, .4, 30); pop(n, 'pq', a + .3, .4, 30); spin(n, 'v', a + .6, d, 30); _fin(n, a, d); return c, 'sang25'
@shot(22)
def s_que_ban(n, a, d):
    c = U('ba', 260, 1040, 1.55) + U('manO', 830, 1040, 1.5) + G(n, 'v', vong12(540, 740, .75, ())) + plaque(n, 540, 290, 'BẠN TUỔI CON GÌ?', 1.0, 'pq', 960, 140, 60) + G(n, 'q', txt(540, 1000, '?', 140, G_Y))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'v', a + .5, .4, 30); pop(n, 'q', a + d * .5, .4, 30); spin(n, 'v', a + .5, d, 60); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'sang25'
@shot(23)
def s_binh_luan(n, a, d):
    c = U('kid', 300, 1040, 1.9) + U('ba', 800, 1040, 1.5) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 530, 'BÌNH LUẬN', 120, '#c8301a'))
    pop(n, 'cm', a + .2, .4, 30); _fin(n, a, d); return c, 'sang25'

_names = ['s_nop','s_am_uc','s_meo','s_tron_mat','s_lech','s_vong','s_mao_meo','s_nham','s_gat','s_dong_lua','s_meo_giu','s_moi_nguoi','s_trau_tranh','s_ban_nha_nong','s_gio_mao','s_hieu','s_khen','s_ve_lai','s_co_khen','s_khoe','s_o_len','s_niem','s_que_ban','s_binh_luan']
PLAN = [(i, 1.0, f, 0) for i, f in enumerate(_names)]
