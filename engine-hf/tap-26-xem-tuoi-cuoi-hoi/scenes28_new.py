# ---------- cảnh tập 28 (chip 26, tuổi mệnh) ----------
def _beat(n, key, a, org, d, lo=.9, hi=1.12, per=.7):
    js(f"tl.fromTo('#s{n}_{key}',{{scale:{lo},transformOrigin:'{org}'}},{{scale:{hi},transformOrigin:'{org}',duration:{per},yoyo:true,repeat:{max(1,int(d/per))},ease:'sine.inOut'}},{a+.5:.2f});")
def _fin(n, a, d): cam(n, a, d, ['in', 'panR', 'out', 'panL', 'rise'][n % 5], '540 800')
def _ph(n, text, col='#ff9a6a'): return G(n, 'ph', txt(540, 215, text, 40, col))
G_Y = '#ffd24a'; G_W = '#fff3d6'; G_G = '#8ae08a'; G_R = '#ff7a6a'; G_B = '#8a2a1a'
def _spin(n, key, a, d, deg=360): js(f"tl.to('#s{n}_{key}',{{rotation:{deg},transformOrigin:'50% 50%',duration:{max(d,1):.2f},ease:'none'}},{a:.2f});")
@shot(0)
def s_tra(n, a, d):
    c = G(n, 'tb', tra_ban(540, 1040, 1.5)) + U('ba', 130, 1040, 1.3) + U('me', 340, 1040, 1.3) + U('manW', 740, 1040, 1.3) + U('manO', 950, 1040, 1.3) + title(n, 'BÀN NGÀY CƯỚI LAN VÀ NAM', G_Y, 300, 54)
    pop(n, 'tb', a + .3, .4, 40); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'pk28'
@shot(1)
def s_dat_giay(n, a, d):
    c = G(n, 'tb', tra_ban(440, 1040, 1.3)) + G(n, 'gt', giay_tuoi(440, 800, .8)) + U('ba', 900, 1040, 1.6) + U('me', 130, 1040, 1.4) + title(n, 'KHOAN CHỐT NGÀY ĐÃ', G_Y, 300, 72)
    pop(n, 'tb', a + .3, .4, 40); pop(n, 'gt', a + 1.2, .5, 40); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'pk28'
@shot(2)
def s_nhan(n, a, d):
    c = U('me', 540, 1040, 1.9) + G(n, 'q', txt(540, 560, '?', 200, G_Y)) + title(n, 'THỜI NAY CÒN XEM TUỔI?', G_Y, 300, 62)
    pop(n, 'q', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'pk28'
@shot(3)
def s_ba_cuoi(n, a, d):
    c = U('ba', 800, 1040, 1.7) + U('me', 250, 1040, 1.7) + title(n, 'BÀ BIẾT CON NGHĨ GÌ', G_Y, 300, 66)
    pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'pk28'
@shot(4)
def s_ong(n, a, d):
    c = U('manO', 800, 1040, 1.6) + U('manW', 250, 1040, 1.6) + title(n, 'BÀ ĐÂU CÓ CỐ CHẤP', G_Y, 300, 70)
    pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'pk28'
@shot(5)
def s_hai_ho(n, a, d):
    c = G(n, 'l1', txt(270, 560, 'NHÀ GÁI', 64, G_B)) + G(n, 'l2', txt(800, 560, 'NHÀ TRAI', 64, G_B)) + G(n, 'ar', khi_arrow(330, 700, 420, '#3a9ad8', 18)) + U('ba', 130, 1040, 1.3) + U('me', 380, 1040, 1.3) + U('manW', 700, 1040, 1.3) + U('manO', 950, 1040, 1.3) + title(n, 'CƯỚI HỎI LÀ VIỆC LỚN', G_B, 300, 68)
    pop(n, 'l1', a + .5, .4, 30); pop(n, 'l2', a + 1.2, .4, 30); pop(n, 'ar', a + 2.0, .4, 20); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'giay28'
@shot(6)
def s_vong(n, a, d):
    c = G(n, 'vg', vong_giap(540, 760, 1.15)) + G(n, 'hr', heart(540, 760, .8)) + title(n, 'XEM TUỔI, MONG HÒA THUẬN', G_B, 300, 56)
    pop(n, 'vg', a + .3, .5, 40); pop(n, 'hr', a + 2.2, .4, 30); pop(n, 'pq', a + .3, .4, 30); _spin(n, 'vg', a + .3, d - .3, 8); _beat(n, 'hr', a + 2.2, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'giay28'
@shot(7)
def s_nam_hoi(n, a, d):
    c = U('manW', 300, 1040, 1.8) + G(n, 'gt', giay_tuoi(800, 800, .9)) + G(n, 'q', txt(300, 560, '?', 190, G_Y)) + title(n, 'TUỔI HỢP LÀ QUYẾT ĐỊNH?', G_B, 300, 58)
    pop(n, 'gt', a + .4, .5, 40); pop(n, 'q', a + .8, .4, 30); pop(n, 'pq', a + .3, .4, 30); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'giay28'
@shot(8)
def s_hp(n, a, d):
    c = U('manO', 250, 1040, 1.6) + G(n, 'gt', giay_tuoi(830, 800, .8)) + G(n, 'xm', xmark(830, 800, 100)) + G(n, 'hr', heart(540, 640, .9)) + title(n, 'HẠNH PHÚC Ở CÁCH ĐỐI ĐÃI', G_B, 300, 52)
    pop(n, 'gt', a + .3, .4, 40); pop(n, 'xm', a + 1.2, .4, 30); pop(n, 'hr', a + 2.2, .5, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a + 2.2, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'giay28'
@shot(9)
def s_tran_an(n, a, d):
    c = U('ba', 200, 1040, 1.5) + U('manO', 900, 1040, 1.5) + G(n, 'gt', giay_tuoi(540, 860, .7)) + G(n, 'sh', shield(540, 600, 1.0)) + title(n, 'XEM TUỔI LÀ CÁCH TRẤN AN', G_B, 300, 56)
    pop(n, 'gt', a + .3, .4, 40); pop(n, 'sh', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'giay28'
@shot(10)
def s_thuong(n, a, d):
    c = U('me', 330, 1040, 1.7) + U('ba', 740, 1040, 1.6) + G(n, 'hr', heart(540, 620, .9)) + title(n, 'LAN THƯƠNG BÀ HƠN', G_Y, 300, 76)
    pop(n, 'hr', a + 1.2, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a + 1.2, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'pk28'
@shot(11)
def s_phat_long(n, a, d):
    c = U('manO', 200, 1040, 1.5) + U('ba', 900, 1040, 1.5) + G(n, 'gt', giay_tuoi(540, 850, .7)) + G(n, 'xm', xmark(540, 850, 100)) + title(n, 'QUÊN BƯỚC NÀY, CÁC CỤ PHẬT LÒNG', G_Y, 300, 44)
    pop(n, 'gt', a + .3, .4, 40); pop(n, 'xm', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'den28'
@shot(12)
def s_noi_ra(n, a, d):
    c = U('me', 200, 1040, 1.5) + U('manW', 900, 1040, 1.5) + G(n, 'b1', bong_noi(300, 640, 1.0)) + G(n, 'b2', bong_noi(540, 560, 1.0)) + G(n, 'b3', bong_noi(780, 640, 1.0)) + title(n, 'CẢ HỌ NÓI RA NÓI VÀO', G_Y, 300, 60)
    pop(n, 'b1', a + .5, .4, 30); pop(n, 'b2', a + 1.2, .4, 30); pop(n, 'b3', a + 1.9, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'den28'
@shot(13)
def s_cho_yen(n, a, d):
    c = U('ba', 250, 1040, 1.6) + U('manO', 830, 1040, 1.6) + G(n, 'gt', giay_tuoi(540, 840, .8)) + G(n, 'tk', tick(540, 720, 1.0)) + title(n, 'XEM CHO YÊN, TRỌN LỄ NGHĨA', G_Y, 300, 50)
    pop(n, 'gt', a + .3, .4, 40); pop(n, 'tk', a + 1.6, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'den28'
@shot(14)
def s_ton_trong(n, a, d):
    c = U('ba', 130, 1040, 1.3) + U('me', 380, 1040, 1.3) + U('manW', 700, 1040, 1.3) + U('manO', 950, 1040, 1.3) + G(n, 'hr', heart(540, 740, 1.0)) + title(n, 'AI CŨNG THẤY ĐƯỢC TÔN TRỌNG', G_Y, 300, 48)
    pop(n, 'hr', a + 1.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a + 1.0, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'den28'
@shot(15)
def s_lan_hoi(n, a, d):
    c = U('me', 300, 1040, 1.9) + U('ba', 830, 1040, 1.5) + G(n, 'q', txt(300, 560, '?', 200, G_Y)) + title(n, 'TỤI CON CẦN LÀM GÌ?', G_Y, 300, 70)
    pop(n, 'q', a + .6, .4, 30); pop(n, 'pq', a + .3, .4, 30); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'pk28'
@shot(16)
def s_ba_xem(n, a, d):
    c = U('ba', 800, 1040, 1.6) + G(n, 'gt', giay_tuoi(550, 840, .75)) + U('me', 200, 1040, 1.4) + title(n, 'BÀ XEM, CẢ NHÀ CÙNG BÀN', G_Y, 300, 54)
    pop(n, 'gt', a + .4, .5, 40); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'pk28'
@shot(17)
def s_lich(n, a, d):
    c = G(n, 'lc', lich_to(540, 760, 1.0, (2, 3))) + U('manO', 170, 1040, 1.5) + U('ba', 920, 1040, 1.5) + title(n, 'NGÀY CẢ HAI NHÀ ĐỀU RẢNH', G_Y, 300, 52)
    pop(n, 'lc', a + .3, .5, 40); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'hien28'
@shot(18)
def s_gat(n, a, d):
    c = G(n, 'lc', lich_to(300, 780, .8, (2, 3))) + G(n, 'tk', tick(300, 560, .9)) + U('ba', 800, 1040, 1.7) + title(n, 'NGÀY NÀY HỢP Ý CẢ NHÀ', G_G, 300, 58)
    pop(n, 'lc', a + .3, .4, 40); pop(n, 'tk', a + 1.4, .4, 30); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'hien28'
@shot(19)
def s_nhe(n, a, d):
    c = U('me', 300, 1040, 1.8) + U('manW', 800, 1040, 1.8) + G(n, 'hr', heart(540, 640, .9)) + title(n, 'LAN VÀ NAM NHẸ NHÕM', G_Y, 300, 66)
    pop(n, 'hr', a + 1.0, .4, 30); pop(n, 'pq', a + .3, .4, 30); _beat(n, 'hr', a + 1.0, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'hien28'
@shot(20)
def s_chen(n, a, d):
    c = G(n, 'tb', tra_ban(540, 1040, 1.5)) + U('ba', 130, 1040, 1.3) + U('me', 340, 1040, 1.3) + U('manW', 740, 1040, 1.3) + U('manO', 950, 1040, 1.3) + title(n, 'CHỐT NGÀY, NÂNG CHÉN TRÀ', G_Y, 300, 54)
    pop(n, 'tb', a + .3, .4, 40); pop(n, 'pq', a + .3, .4, 30); _fin(n, a, d); return c, 'pk28'
@shot(21)
def s_niem(n, a, d):
    c = G(n, 'vg', vong_giap(300, 800, .7)) + G(n, 'sh', shield(780, 700, .9)) + G(n, 'hr', heart(780, 900, .6)) + title(n, 'TRẤN AN, ĐỒNG THUẬN, VUN ĐẮP', G_B, 300, 46)
    pop(n, 'vg', a + .3, .4, 40); pop(n, 'sh', a + 1.0, .4, 30); pop(n, 'hr', a + 1.6, .4, 30); pop(n, 'pq', a + .3, .4, 30); _spin(n, 'vg', a + .3, d - .3, 8); _beat(n, 'hr', a + 1.6, '50% 50%', d, .9, 1.12, .8); _fin(n, a, d); return c, 'giay28'
@shot(22)
def s_que_ban(n, a, d):
    c = U('ba', 260, 1040, 1.55) + U('manO', 830, 1040, 1.5) + G(n, 'gt', giay_tuoi(540, 900, .6)) + plaque(n, 540, 290, 'NHÀ BẠN LÚC CƯỚI', 1.0, 'pq', 960, 140, 56) + plaque(n, 540, 350, 'CÓ XEM TUỔI KHÔNG?', 1.0, 'pb', 960, 140, 56) + G(n, 'q', txt(540, 620, '?', 200, G_Y))
    pop(n, 'pq', a + .3, .4, 30); pop(n, 'pb', a + .6, .4, 30); pop(n, 'q', a + d * .5, .4, 30); bob(n, 'q', a, d, 14, .8); _fin(n, a, d); return c, 'hien28'
@shot(23)
def s_binh_luan(n, a, d):
    c = U('me', 300, 1040, 1.9) + U('manW', 800, 1040, 1.7) + G(n, 'cm', '<rect x="150" y="360" width="780" height="260" rx="40" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9"/><path d="M300 620 l-40 80 l110 -80Z" fill="#fff3d6" stroke="#6a4a2a" stroke-width="9" stroke-linejoin="round"/>' + txt(540, 530, 'BÌNH LUẬN', 120, '#c8301a'))
    pop(n, 'cm', a + .2, .4, 30); _fin(n, a, d); return c, 'hien28'

_names = ['s_tra','s_dat_giay','s_nhan','s_ba_cuoi','s_ong','s_hai_ho','s_vong','s_nam_hoi','s_hp','s_tran_an','s_thuong','s_phat_long','s_noi_ra','s_cho_yen','s_ton_trong','s_lan_hoi','s_ba_xem','s_lich','s_gat','s_nhe','s_chen','s_niem','s_que_ban','s_binh_luan']
PLAN = [(i, 1.0, f, 0) for i, f in enumerate(_names)]
