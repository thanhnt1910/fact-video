// Không đồng, tập 4: Bảy tờ giấy. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const demG = (t, u, nd, o = {}) => gac(t, u, nd, { dem: 1, ...o }) + sangLen(960, 740, 760, '#ffcf7e', .36);
const vac = { tayP: [70, -176], gP: -1, vat: g('translate(40,-166) rotate(84)', thang10(0, 250, .78, 0, 620)) };
const trongTui = (t, u) => '<rect width="1920" height="1080" fill="#8a6a4a"/>' + sangLen(960, 480, 900, '#fff0d2', .4) + caGo(960, 440, 2.2 + .1 * u, 4 * Math.sin(t * 1.7)) + gocToi;
const xe0 = (t, u) => toGop(t, u, 'TRẢ GÓP XE MÁY', [['Mỗi tháng', '1.712.000 đ', 1], ['Bảo hiểm mất xe', 'không mua', H(t, 3, 'bảo hiểm mất xe', .3), '#b5402f']]);
const n5 = (t, u) => bayTo(t, u, 5, .94);
const tongK = (t) => [['Sáu trăm bốn', '642.000'], ['Năm trăm ba', '1.179.000'], ['Một triệu bảy', '2.891.000'], ['Một triệu hai', '4.153.000'], ['Tám trăm năm', '5.005.000'], ['Một triệu rưỡi', '6.505.000'], ['Bảy trăm bốn', '7.252.000']].reduce((a, [c, s]) => t >= T_(7, c) ? s : a, '642.000');
const cot7 = (t, u) => luoi + DS7.map(([a, b], i) => { const k = noi(u, .04 + i * .08, .14 + i * .08), h = [58, 46, 137, 105, 69, 120, 62][i] * 3.4; return hop(250 + i * 210, 800 - h * k, 150, h * k, ['#6fbf8c', '#5aa7b8', '#c8453a', '#e2b04a', '#8f7fb8', '#d98aa0', '#e08a3c'][i], 8, 8) + chu(325 + i * 210, 868, a, 34, KEM, 700, 'middle'); }).join('') + chuTo('món nào cũng nhỏ', 800, 230, 100, '#8fd6a8');
const CANH = [
// 1
[1, 'Cuối tháng chín', (t, u) => gocCay(t, u, D('dat', tron(560, 840, em(kep(u * 1.6))), t, vac, { xoay: .4, nhin: [.6, .1], lo: H(t, 1, 'thì đứng khựng', .3), mieng: .3 * H(t, 1, 'thì đứng khựng', .3) }, 1.3, 1010), { khoa: 0, z: 1.04 })],
[1, 'Dưới gốc cây', (t, u) => gocCay(t, u, '', { z: 1.36, x: 1260, y: 700 })],
[1, 'Chỉ có cái', (t, u) => '<rect width="1920" height="1080" fill="#cfc6b0"/>' + p('M640,0L520,1080M1400,0L1500,1080M0,500H1920', 'none', '#b5ab93', 9) + khoaDut(920, 480, 2.1 + .1 * u, 0) + [0, 1, 2, 3].map(i => p(`M${400 + i * 330},${780 - 90 * (i % 2)}q40,-34 74,4q-36,26 -74,-4z`, '#7fae70', L, 6)).join('') + gocToi],
[1, 'Xe mới đi', (t, u) => haiSo(t, 1, 'Đã đi', '4 tháng', 1, 'Còn phải trả', '20 tháng', KEM, '#ffb8a6') + g('translate(960,0)', `<g opacity=".5">${xm9(0, 880, 1.1)}</g>`)],
[1, 'Chìa khóa vẫn', (t, u) => trongTui(t, u)],
[1, 'Trước mặt anh', (t, u) => gocCay(t, u, D('dat', 1190, t, { tayT: [-40, -60], tayP: [40, -60] }, { xoay: -.5, nhin: [-.7, 0], lo: 1.1, mieng: .4 }, 1.3, 1010), { z: 1.18, x: 900 })],
[1, 'Năm nghìn đồng', (t, u) => luoi + chu(960, 330, 'GỬI XE', 80, KEM, 800, 'middle') + chuTo('5.000 đ', 960, 600, 240, '#ffd36a')],
[1, 'Trưa nay anh', (t, u) => mat('dat', 'chieu', t, u, { lo: 1.2, mieng: .5, noi: .3 * dang(t, 1, 'thôi dựng ngoài'), nhin: [.2, .5], nham: 0 }, { x: 960, z: 1.46 })],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Đạt và Linh')), 1],
[2, 'Đạt và Linh', (t, u) => gac(t, u, hai10(t, { mieng: -.5 }, { mieng: -.6 }))],
[2, 'Rồi mỗi người', (t, u) => luoi + boDoNghe(560, 500, .95) + ghe10(1360, 780, 1.45, 'LINH') + chu(560, 800, 'quà cho Đạt', 64, '#ffd36a', 800, 'middle') + chu(1360, 860, 'quà cho Linh', 64, '#ffd36a', 800, 'middle')],
[2, 'Giấu giếm thành', (t, u) => gac(t, u, D('dat', 660, t, {}, { xoay: -.4, nhin: [-.6, .2], lo: .6, mieng: .2 }, 1.25, 1010) + D('linh', 1230, t, {}, { xoay: .4, nhin: [.6, .2], lo: .6, mieng: .2 }, 1.2, 1010))],
// 2
[3, 'Đạt ra công', (t, u) => phuong(t, u, D('ca', 1180, t, { chan: 'an', tayT: [-60, -40], tayP: [50, -40] }, { xoay: -.4, nhin: [-.5, .3], lo: .3, mieng: .1 }, 1.25, 1010) + D('dat', 620, t, {}, { xoay: .4, nhin: [.6, .1], lo: 1, mieng: .3 }, 1.3, 1030), giay10(1100, 748, 0, 1.2))],
[3, 'Anh trực ban', (t, u) => mat('ca', 'congso', t, u, { lo: .7, mieng: .1, noi: .5 * dang(t, 3, 'có tin tôi', 'Ra khỏi cổng'), nhin: [-.2, .1], nham: .1 }, { x: 960, z: 1.44 })],
[3, 'Ra khỏi cổng', (t, u) => phoDung(t, 5200, GIO.chieu, DIBO('dat', 820 + 160 * u, t, {}, { lo: .6, mieng: .1, nhin: [.3, -.3] }, 1.3, 1010), u, 1.08)],
[3, 'Hồi mua cái', (t, u) => toGop(t, u, 'TRẢ GÓP TỦ LẠNH', [['Tiền máy', '600.000 đ', 1], ['Bảo hiểm khoản vay', '30.000 đ', 1, '#b5402f'], ['Phí thu hộ', '12.000 đ', 1]], { dau: p(`M-520,${-82}H${-520 + 1020 * em(kep(u * 2))}`, 'none', C10.do, 12) })],
[3, 'Anh mừng rỡ', (t, u) => phoDung(t, 5200, GIO.chieu, D('dat', 900, t, nghe9, { lo: .3, mieng: -.6, noi: .4 * tieng_(t), nhin: [.3, 0] }, 1.4, 1030), u, 1.14)],
[3, 'Cô tổng đài', (t, u) => TD('congso', t, u, { lo: .4, mieng: -.1, noi: .5 * dang(t, 3, 'dạ đấy là', 'Khi người vay'), nhin: [-.1, 0] }, { x: 960, z: 1.42 })],
[3, 'Khi người vay', (t, u) => bang9([['Người vay mất', 'có trả thay', 1, '#8fd6a8'], ['Thương tật nặng', 'có trả thay', H(t, 3, 'hoặc bị thương', .25), '#8fd6a8'], ['Mất xe', 'KHÔNG', H(t, 3, 'Còn đây là', .25), '#ffb8a6']], 280, 'BẢO HIỂM KHOẢN VAY')],
[3, 'Đạt gọi tới', (t, u) => phoDung(t, 5600, GIO.chieu, D('dat', 1020, t, nghe9, { lo: 1, mieng: .3, nhin: [-.3, .3] }, 1.4, 1030), u, 1.2)],
[3, 'Dạ bảo hiểm', (t, u) => xe0(t, u)],
[3, 'Rồi giọng bên', (t, u) => mat('nvxe', 'congso', t, u, { lo: .7, mieng: -.3, noi: .5 * dang(t, 3, 'Em chia buồn', 'Mồng bảy tới'), nhin: [-.1, .1] }, { x: 960, z: 1.42 })],
[3, 'Mồng bảy tới', (t, u) => ngay9(t, u, '7', 'ĐÓNG TIỀN XE') + lan_(H(t, 3, 'một triệu bảy', .3), chuTo('1.712.000', 1610, 560, 92, '#ffb8a6'))],
[3, 'Kẻ trộm lấy', (t, u) => luoi + g(`translate(${560 - 900 * em(kep(u * 1.5))},0)`, xm9(0, 760, 1.35)) + lan_(H(t, 3, 'Còn món nợ', .3), g(`translate(1360,${480}) rotate(-3)`, hop(-300, -220, 600, 440, '#fdfaf0', 8, 11) + hop(-300, -220, 600, 90, C10.do, 8, 11) + chu(0, -154, 'CÒN NỢ XE', 54, '#fff', 800, 'middle') + chu(0, 40, '20 tháng', 110, '#a33c2c', 800, 'middle') + chu(0, 140, '× 1.712.000 đ', 58, DEN, 800, 'middle')))],
// 3
[4, 'Lúc ấy anh', (t, u) => gocCay(t, u, D('dat', 1130, t, nghe9, { lo: 1.4, mieng: .5, noi: .5 * dang(t, 4, 'Em ơi mất', 'Linh đang gội'), nhin: [-.2, .4] }, 1.35, 1020), { z: 1.24, x: 1080, y: 660 })],
[4, 'Linh đang gội', (t, u) => goiDau(t, u)],
[4, 'Nghe giọng chồng', (t, u) => LI('tiemtoc', t, u, { lo: 1.3, mieng: .3, noi: .5 * dang(t, 4, 'anh đang ở', 'Rồi cô xin'), nhin: [.2, 0], nham: 0 }, { x: 960, z: 1.46 })],
[4, 'Rồi cô xin', (t, u) => tiemToc(t, u, D('thocat', 1240, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: .7, mieng: .1 }, 1.3, 1060) + DIBO('linh', 760 - 260 * u, t, {}, { xoay: -.8, nhin: [-.6, 0], lo: 1.1, mieng: .3 }, 1.3, 1050) + [0, 1, 2].map(i => `<circle cx="${690 - 260 * u + i * 60}" cy="${800 + 16 * (i % 2)}" r="${16 + 4 * i}" fill="#fbfdfd" stroke="#c9dcdf" stroke-width="4"/>`).join(''), { z: 1.1 })],
[4, 'Cô chạy xe', (t, u) => phoDung(t, 5000 + 1500 * u, GIO.chieu, g(`translate(960,${1010 + 3 * Math.sin(t * 11)})`, g('translate(-150,-150) scale(1.05)', nguoi('linh', { chanT: [70, 100], chanP: [96, 100], tayT: [40, -70], tayP: [60, -70], dau: { xoay: .6, nhin: [.6, 0], lo: 1.2, mieng: .3, mi: chop(t) } })) + g('', xm9(0, 0, 1.12, 0).replace(/#d8352a/g, '#5f8f7a')) + g('translate(-10,-150) scale(1.1)', nguoi('khach', { chanT: [70, 100], chanP: [96, 100], tayT: [116, -86], tayP: [130, -86], dau: { mu: '#3f8a5a', xoay: .6, nhin: [.6, 0], mieng: 0, mi: chop(t + 1) } }))), 0, 1.12)],
[4, 'Đạt ngồi trên', (t, u) => gocCay(t, u, omThang(1140, t), { z: 1.22, x: 1100, y: 690 })],
[4, 'Cô định hỏi', (t, u) => gocCay(t, u, omThang(1140, t, { xoay: -.3, nhin: [-.4, -.2] }) + D('linh', 760, t, { tayT: [-40, -60] }, { xoay: .4, nhin: [.7 * Math.sin(t * 1.5), .3], lo: 1.1, mieng: .3 }, 1.25, 1010), { z: 1.16, x: 1000, y: 660 })],
[4, 'Cô ngồi xuống', (t, u) => gocCay(t, u, AN9('linh', 850, t, { tayT: [-30, -30], tayP: [70, -60] }, { xoay: .4, nhin: [.6, .1], lo: .8, mieng: -.1, noi: .5 * dang(t, 4, 'Người còn là', 'Một tháng nay') }, 1.12, 1010) + omThang(1140, t, { xoay: -.4, nhin: [-.5, .1] }), { z: 1.28, x: 1020, y: 740 })],
[4, 'Một tháng nay', (t, u) => mat('linh', 'chieu', t, u, { lo: .8, mieng: -.3, nhin: [.4, .2], nham: .1 }, { x: 960, z: 1.5 })],
[4, 'Đạt gục đầu', (t, u) => gocCay(t, u, AN9('dat', 1090, t, { nghieng: -16, tayT: [-20, -50], tayP: [40, -50] }, { mi: 1, lo: 1.4, mieng: .5, noi: .3 * dang(t, 4, 'anh xin lỗi') }, 1.2, 1010) + AN9('linh', 900, t, { tayT: [-30, -40], tayP: [110, -96] }, { xoay: .4, nhin: [.4, .5], lo: 1, mieng: .1 }, 1.14, 1010) + thang10(1330, 1000, .75, 12), { z: 1.32, x: 1010, y: 760 })],
// 4
[5, 'Thợ điều hòa', (t, u) => phoDung(t, 4800, GIO.nang, D('dat', 860, t, vac, { lo: .9, mieng: .2, nhin: [.4, 0], mohoi: .5 }, 1.3, 1010), u, 1.06)],
[5, 'Thang dài ba', (t, u) => luoi + g('translate(560,560)', hop(-330, -210, 660, 330, '#e2b04a', 34, 12) + hop(-296, -170, 380, 130, '#a9d6e0', 10, 8) + hop(120, -170, 130, 260, '#a9d6e0', 8, 8) + p('M-330,20H330', 'none', L, 7) + [-190, 190].map(a => `<circle cx="${a}" cy="124" r="56" fill="#23282c" stroke="${L}" stroke-width="9"/><circle cx="${a}" cy="124" r="24" fill="#9aa5a8"/>`).join('')) + p('M400,360L720,680M720,360L400,680', 'none', '#e5533a', 26) + thang10(1250, 820, 1, 0, 620) + chuTo('3 mét', 1500, 560, 130, '#ffd36a')],
[5, 'Xe ôm chở', (t, u) => haiSo(t, 1, 'Xe ôm chở thang', '1 chuyến', H(t, 5, 'mất luôn nửa', .3), 'Mất luôn', 'nửa ngày công', KEM, '#ffb8a6')],
[5, 'Ba hôm liền', (t, u) => phoDung(t, 5600 + 200 * u, GIO.nang, DIBO('dat', 900, t, vac, { lo: 1, mieng: .4, mohoi: 1, nhin: [.5, .2] }, 1.3, 1010), 0, 1.12)],
[5, 'Công ty bảo', (t, u) => DAT('pho', t, u, { lo: 1.2, mieng: .4, nhin: [-.2, .5], mohoi: .5 }, { x: 960, z: 1.44 })],
[5, 'Tối mồng hai', (t, u) => DN10(t, u, [[-140, ['Khoản trả góp', 'tủ lạnh', 'mai tới hạn'], 1, '#f8d9d2', '#a33c2c', 46], [110, ['642.000 đ'], 1, '#fff3cf', '#a33c2c', 62]], { gio: '20:40', nen: 'toi' })],
[5, 'Đạt mở ví', (t, u) => demG(t, u, NG10('dat', 960, t, { tayT: [-30, -66 + 4 * Math.sin(t * 4)], tayP: [30, -66], gT: 1, gP: -1, vat: hop(-44, -92, 88, 46, '#7a5338', 6, 6) + toTien(0, -98 + 4 * Math.sin(t * 4), -4, '#c98a5a', '50.000', .32) }, { nhin: [0, .8], lo: 1, mieng: .3 }, 1.25), { z: 1.2, y: 700 })],
[5, 'Anh nói với', (t, u) => demG(t, u, hai10(t, { xoay: .5, nhin: [.6, 0], lo: .8, noi: .5 * tieng_(t) }, { xoay: -.4, nhin: [-.6, 0], lo: .7 }), { z: 1.16, y: 680 })],
[5, 'Linh nhìn anh', (t, u) => LI('gacdem', t, u, { lo: .8, mieng: .1, noi: .5 * dang(t, 5, 'Hết thật à', 'Ừ Hết thật'), nhin: [-.4, 0], nham: 0 }, { x: 960, z: 1.48, sl: .4 })],
[5, 'Ừ Hết thật', (t, u) => DAT('gacdem', t, u, { lo: .6, mieng: -.1, noi: .5 * tieng_(t), nhin: [.4, 0], nham: 0 }, { x: 960, z: 1.48, sl: .4 })],
// 5
[6, 'Mười giờ đêm', (t, u) => n5(t, u)],
[6, 'Linh đứng dậy', (t, u) => demG(t, u, D('linh', 640, t, { tayT: [-92, -96], gT: 1, tayP: [30, -60] }, { xoay: -.5, nhin: [-.5, .5], lo: .9, mieng: .2 }, 1.2, 1000) + NG10('dat', 1080, t, {}, { xoay: -.4, nhin: [-.6, -.2], lo: .6 }), { z: 1.16, x: 800 })],
[6, 'Cô không dám', (t, u) => LI('gacdem', t, u, { lo: 1.2, mieng: .3, nhin: [.5, .7] }, { x: 960, z: 1.46, sl: .4 })],
[6, 'Đạt đọc Bộ', (t, u) => toGop(t, u, 'TRẢ GÓP BỘ ĐỒ NGHỀ', [['Đồ nghề điện lạnh', '12 món', 1], ['Người mua', 'Linh', H(t, 6, 'Người mua Linh', .25), '#1f4f9a'], ['Giữ tại cửa hàng', 'tới cuối tháng 10', H(t, 6, 'giữ tại cửa', .25)]])],
[6, 'Cuối tháng mười', (t, u) => DAT('gacdem', t, u, { lo: 1.2, mieng: .4, nhin: [.1, .5], nham: 0 }, { x: 960, z: 1.5, sl: .4 })],
[6, 'Bảy trăm bốn', (t, u) => bienLai10(t, u, [['Người nộp', 'Linh', 1], ['Số tiền', '747.000 đ', 1, '#b5402f'], ['Cho', 'quà của Đạt', H(t, 6, 'không phải cô', .3), '#1f7a56']])],
[6, 'Đạt đứng lên', (t, u) => demG(t, u, NG10('linh', 900, t, {}, { xoay: .4, nhin: [.7, -.1], lo: .7, mieng: .2 }) + D('dat', 1270, t, { tayP: [80, -40], gP: 1 }, { xoay: .5, nhin: [.5, .6], lo: .6 }, 1.22, 1010), { tlo: { mo: 1, sang: 1, nd: hop(-70, -60, 140, 44, '#8fb58c', 6, 5) + hop(-60, -74, 120, 20, '#fdfaf0', 3, 4) }, z: 1.14, x: 1120 })],
[6, 'Dưới lớp báo', (t, u) => '<rect width="1920" height="1080" fill="#e4eef1"/>' + hop(240, 90, 1440, 860, '#cfe0e6', 40, 13) + [0, 1, 2, 3].map(i => g(`translate(${430 + i * 90},${300 + (i % 2) * 130}) scale(1.5)`, rau10(0, 0, .7))).join('') + g('translate(1130,520) rotate(5)', hop(-330, -290, 660, 580, '#fdfaf0', 6, 10) + hop(-330, -290, 660, 100, C10.do, 6, 10) + chu(0, -218, 'TRẢ GÓP', 60, '#fff', 800, 'middle') + p('M-260,-90H260M-260,0H260M-260,90H120', 'none', '#cfd4cc', 16)) + g(`translate(${1130 + 420 * em(kep(u * 2.4))},${500 - 60 * em(kep(u * 2.4))}) rotate(${9 + 10 * u})`, p('M-360,-300H350L370,310H-340z', '#d9d8cc', L, 9) + chu(0, -190, 'BÁO', 100, '#7b8790', 800, 'middle') + p('M-280,-120H290M-280,-60H290M-280,0H290M-280,60H290M-280,120H290M-280,180H180', 'none', '#b3b5aa', 12)) + gocToi],
[6, 'Linh nhìn thấy', (t, u) => LI('gacdem', t, u, { lo: -.4, mieng: .4, nhin: [0, .6], nham: .05 }, { x: 960, z: 1.48, sl: .4 })],
[6, 'Rồi cô đọc', (t, u) => toGop(t, u, 'TRẢ GÓP', [['Dòng 1', 'Khóa học cắt tóc', H(t, 6, 'Khóa học cắt', .2)], ['Dòng 2', 'Học viên: Linh', H(t, 6, 'Học viên Linh', .2), '#1f4f9a']], { z: 1.02, dau: chu(500, 340, 'Trang', 56, '#7b8790', 700, 'end') })],
[6, 'Cô đọc đi', (t, u) => LI('gacdem', t, u, { lo: 1.4, mieng: .5, nhin: [.25 * Math.sin(t * 3), .6], nham: 0 }, { x: 960, z: 1.52, sl: .4 })],
[6, 'Rồi cô đấm', (t, u) => demG(t, u, NG10('dat', 830, t, { nghieng: -4 + 3 * Math.sin(t * 8) }, { xoay: .4, nhin: [.6, 0], lo: .8, mieng: -.4 }, 1.2) + NG10('linh', 1080, t, { tayT: [-84 + 22 * Math.sin(t * 8), -150], gT: 1, tayP: [30, -60] }, { xoay: -.4, nhin: [-.5, .2], lo: 1.3, mieng: .5, noi: .5 * dang(t, 6, 'Đồng nghiệp của', 'Đạt cười') }, 1.16), { z: 1.3, y: 720 })],
[6, 'Đạt cười nước', (t, u) => DAT('gacdem', t, u, { lo: 1, mieng: -.8, noi: .5 * dang(t, 6, 'Em gầy đi'), nhin: [.3, .1] }, { x: 960, z: 1.5, sl: .4 }) + le(960, 1.5, t)],
// 6
[7, 'Cười xong khóc', (t, u) => demG(t, u, hai10(t, { nhin: [.2, .7], lo: .5, mieng: 0 }, { nhin: [-.2, .7], lo: .5, mieng: 0 }, { tayT: [-20, -44], tayP: [30, -40], vat: hop(-20, -60, 50, 34, '#33404c', 5, 5) }, { tayT: [-34, -70], tayP: [34, -70], gT: 1, gP: -1, vat: g('translate(0,-84)', hop(-34, -44, 68, 90, '#fdfaf0', 3, 5) + hop(-34, -44, 68, 18, C10.do, 3, 5)) }), { z: 1.24, y: 700 })],
[7, 'Sáu trăm bốn', (t, u) => mayTinh(t, u, tongK(t), { nho: 'cộng dồn' })],
[7, 'Mỗi tháng bảy', (t, u) => chu9([['7.252.000 đ', 1, '#ffb8a6', 230], ['mỗi tháng', 1, KEM, 90]], 520)],
[7, 'Linh nhìn con', (t, u) => LI('gacdem', t, u, { lo: 1, mieng: .3, noi: .5 * dang(t, 7, 'thế là cả', 'Lương hai vợ'), nhin: [0, .5] }, { x: 960, z: 1.46, sl: .4 })],
[7, 'Lương hai vợ', (t, u) => bang9([['Lương hai người', '17.000.000', 1], ['Nhà, ăn, xăng xe', '− 9.500.000', H(t, 7, 'Thuê nhà ăn', .25)], ['Trả góp', '− 7.252.000', H(t, 7, 'Trừ đi chỗ', .25), '#ffb8a6'], ['Còn lại', '≈ 250.000', H(t, 7, 'mỗi tháng còn', .25), '#ffb8a6']], 190)],
[7, 'Hai người đi', (t, u) => luoi + chanDung('dat', 620, 450, 230, { lo: 1, mieng: .2, mohoi: .6, mi: chop(t) }, 'lắp điều hòa') + chanDung('linh', 1300, 450, 230, { lo: 1, mieng: .2, mi: chop(t + 1) }, 'gội đầu')],
[7, 'Mà chỉ cần', (t, u) => { const k = em(kep(u * 1.4 - .3)); return luoi + [0, 1, 2, 3, 4].map(i => g(`translate(${620 + i * 190},820) rotate(${Math.min(68, Math.max(0, 90 * (k * 1.8 - i * .2)))})`, hop(-34, -420, 68, 420, ['#c8453a', '#e2b04a', '#6fbf8c', '#5aa7b8', '#8f7fb8'][i], 8, 9))).join('') + p('M300,826H1720', 'none', KEM, 8) + g(`translate(${tron(340, 480, kep(u * 4))},0)`, xm9(0, 826, .62)); }],
// 7
[8, 'Đạt lật hết', (t, u) => demG(t, u, NG10('dat', 960, t, { tayT: [-34, -66], tayP: [40, -66 + 8 * Math.sin(t * 3)], gT: 1, gP: -1, vat: g('translate(0,-80)', hop(-40, -46, 80, 96, '#fdfaf0', 3, 5) + p('M-26,-24H26M-26,-6H26M-26,12H10', 'none', '#b9c0bc', 5)) }, { nhin: [0, .8], lo: 1, mieng: .2 }, 1.25), { z: 1.22, y: 700 })],
[8, 'Hơn tám mươi', (t, u) => luoi + chu(960, 330, 'CÒN NỢ', 80, KEM, 800, 'middle') + chuTo('HƠN 83 TRIỆU', 960, 600, 220, '#ffb8a6')],
[8, 'Linh nhìn quanh', (t, u) => gac(t, u, '', { dem: 1, z: 1.14, x: tron(760, 1160, em(u)), y: 590 }) + sangLen(960, 740, 760, '#ffcf7e', .3)],
[8, 'Hồi tháng hai', (t, u) => gac(t, u, hai10(t, { mieng: -.7 }, { mieng: -.8 }), { tl: 0, mg: 0, tv: 0, z: 1.08 })],
[8, 'Hồi ấy họ', (t, u) => haiSo(t, 1, 'Tháng hai', 'có 4 triệu', 1, 'Bây giờ', 'nợ 83 triệu', '#8fd6a8', '#ffb8a6')],
[8, 'Cô hỏi sao', (t, u) => LI('gacdem', t, u, { lo: 1, mieng: .2, noi: .5 * tieng_(t), nhin: [-.4, 0] }, { x: 980, z: 1.46, sl: .4 })],
[8, 'Đạt nghĩ mãi', (t, u) => DAT('gacdem', t, u, { lo: .8, mieng: .1, noi: .4 * dang(t, 8, 'Vì chẳng có', 'Món nào cũng'), nhin: [-.2, -.4] }, { x: 940, z: 1.46, sl: .4 })],
[8, 'Món nào cũng', (t, u) => cot7(t, u)],
[8, 'Với lại món', (t, u) => demG(t, u, hai10(t, { xoay: .5, nhin: [.6, 0], lo: .8, mieng: -.1, noi: .4 * tieng_(t) }, { xoay: -.5, nhin: [-.6, 0], lo: .8, mieng: -.1 }), { z: 1.22, y: 700 })],
[8, 'Thương nhau thì', (t, u) => chu9([['Thương nhau', 1, KEM, 110], ['thì ít ai cộng.', 1, '#ffd36a', 130]], 430)],
[8, 'Còn người bán', (t, u) => ND_('dienmay', t, u, { lo: .1, mieng: -.9, nhin: [-.2, 0] }, { x: 960, z: 1.44 })],
// 8
[9, 'Họ viết lại', (t, u) => lich7(t, u)],
[9, 'Rồi hai người', (t, u) => ngu10(t, u)],
[9, 'Linh thì thầm', (t, u) => ngu10(t, u, {}, { noi: .4 * tieng_(t) }, { z: 1.16 })],
[9, 'Đạt đáp khóa', (t, u) => ngu10(t, u, { noi: .4 * tieng_(t) }, {}, { z: 1.24 })],
[9, 'Cả hai cùng', (t, u) => ngu10(t, u, { mieng: -.7, noi: .3 * dang(t, 9, 'cùng nói ừ', 'Sáng hôm sau') }, { mieng: -.7, noi: .3 * dang(t, 9, 'cùng nói ừ', 'Sáng hôm sau') }, { z: 1.32 })],
[9, 'Sáng hôm sau', (t, u) => phoDung(t, 5200, GIO.som, DIBO('dat', 1060 + 420 * u, t, {}, { lo: .5, mieng: 0 }, 1.25, 1010) + g(`translate(${1720 - 420 * u},0) scale(-1,1)`, DIBO('linh', 860, t + .4, {}, { lo: .5, mieng: 0 }, 1.2, 1010)), 0, 1.06)],
[9, 'Linh bảo đi', (t, u) => baMat(t, u, ['linh', 'dat'], i => ({ lo: .5, mieng: -.3, noi: .4 * (i ? dang(t, 9, 'Đạt cũng bảo', 'Không ai đi') : dang(t, 9, 'Linh bảo đi', 'Đạt cũng bảo')), nhin: [i ? .5 : -.5, .1], xoay: i ? .4 : -.4 }), 'pho')],
[9, 'Không ai đi', (t, u) => luoi + chanDung('linh', 560, 420, 210, { xoay: -.4, nhin: [-.6, 0], lo: .7, mi: chop(t) }, 'tới lớp cắt tóc') + chanDung('dat', 1360, 420, 210, { xoay: .4, nhin: [.6, 0], lo: .7, mi: chop(t + 1) }, 'tới cửa hàng dụng cụ')],
];
const TAP = taoTap({ so: 4, ten: 'Bảy tờ giấy', tenTap: 'KHÔNG ĐỒNG · TẬP 4', moTen: 'Đạt và Linh', CANH, ket: ['TẬP 5', 'QUÀ TRẢ LẠI'], GHEP2: ['trả góp', 'tủ lạnh', 'máy giặt', 'điều hòa', 'hợp đồng', 'gội đầu', 'vợ chồng', 'bảo hiểm', 'khoản vay', 'xe máy', 'điện thoại', 'đồ nghề', 'cửa hàng', 'đồng nghiệp', 'khóa học', 'cắt tóc', 'học viên', 'công an', 'trình báo', 'trực ban', 'tổng đài', 'thương tật', 'hồ sơ', 'cá gỗ', 'vỉa hè', 'xe buýt', 'xe ôm', 'gốc cây', 'chìa khóa', 'xà phòng'] });
const TIENG = [['tram', 1, 'Dưới gốc cây', -17], ['tram', 3, 'Kẻ trộm lấy', -18], ['rung', 5, 'Tối mồng hai'], ['sot_giay', 6, 'Mười giờ đêm'], ['sot_giay', 6, 'Đạt đọc Bộ'], ['sot_giay', 6, 'Dưới lớp báo'], ...['Sáu trăm bốn', 'Năm trăm ba', 'Một triệu bảy', 'Một triệu hai', 'Tám trăm năm', 'Một triệu rưỡi', 'Bảy trăm bốn'].map(c => ['cham', 7, c, -21]), ['tram', 7, 'Mỗi tháng bảy', -17], ['tram', 8, 'Hơn tám mươi', -17], ['sot_giay', 9, 'Họ viết lại'], ['tram', 9, 'Không ai đi', -18]];
const khung = TAP.khung, HET = TAP.HET;
