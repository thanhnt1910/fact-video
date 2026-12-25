// Không đồng, tập 5: Quà trả lại. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const demG = (t, u, nd, o = {}) => gac(t, u, nd, { dem: 1, ...o }) + sangLen(960, 740, 760, '#ffcf7e', .36);
const coT = { tv: 0, lo: 1 };                                                 // tivi đã bán, còn lỗ vít
const cuaHieu = (t, u, bien, m, nd, z = 1.1) => quay(960, 580, z + .05 * u, R9 + '1340" fill="#d9c9a4"/>' + hop(420, 116, 1080, 140, m, 14, 11) + chu(960, 216, bien, 92, '#fff', 800, 'middle') + hop(640, 280, 640, 560, '#a9c9d2', 4, 13, '#5a4632') + p('M960,280V840', 'none', '#5a4632', 13) + hop(900, 540, 16, 100, '#e2b04a', 6, 4) + hop(1004, 540, 16, 100, '#e2b04a', 6, 4) + p('M-500,840H2500V950H-500z', '#cfc6b0', L, 8) + p('M-500,950H2500V1700H-500z', '#8f8a86', L, 8) + nd) + gocToi;
const lop5 = (t, u, nd, ten = 1, z = 1.1) => lopToc(t, u, ghe10(1120, 1010, 1.2, ten ? 'LINH' : '') + nd, { z });
const bo2 = [0, 0, 0, 0, 0, 1, 1];
const xeLam = (x, y, k = 1) => xeCu10(x, y, k);
const CANH = [
// 1
[1, 'Đầu tháng mười', (t, u) => cuaHieu(t, u, 'LỚP CẮT TÓC', '#7a4a54', D('linh', 960, t, {}, { lo: .8, mieng: .1, nhin: [.1, -.3] }, 1.3, 1010))],
[1, 'Cùng lúc ấy', (t, u) => cuaHieu(t, u, 'DỤNG CỤ', '#3a5a70', D('dat', 960, t, {}, { lo: .8, mieng: .1, nhin: [.1, -.3] }, 1.35, 1010))],
[1, 'Đêm qua hai', (t, u) => ngu10(t, u, { mieng: -.6 }, { mieng: -.6 }, { z: 1.16 })],
[1, 'Bỏ cái gì', (t, u) => luoi + boDoNghe(560, 500, .95) + ghe10(1360, 780, 1.45, 'LINH') + chu(960, 866, 'hai món quà, phải giữ', 60, '#ffd36a', 800, 'middle')],
[1, 'Linh nghĩ mình', (t, u) => LI('hanhlang', t, u, { lo: .5, mieng: -.4, nhin: [.2, -.1] }, { x: 960, z: 1.46 })],
[1, 'Đạt nghĩ mình', (t, u) => DAT('hanhlang', t, u, { lo: .5, mieng: -.4, nhin: [-.2, -.1] }, { x: 960, z: 1.46 })],
[1, 'Rồi cả hai', (t, u) => luoi + g('translate(480,0) scale(.5) translate(-960,300)', hop(200, 100, 1520, 1100, '#7a4a54', 20, 16) + chu(960, 230, 'LỚP CẮT TÓC', 110, '#fff', 800, 'middle') + hop(640, 300, 640, 900, '#a9c9d2', 4, 13) + LUNG('linh', 960, t, 1.6, 1190)) + g('translate(1440,0) scale(.5) translate(-960,300)', hop(200, 100, 1520, 1100, '#3a5a70', 20, 16) + chu(960, 230, 'DỤNG CỤ', 110, '#fff', 800, 'middle') + hop(640, 300, 640, 900, '#a9c9d2', 4, 13) + LUNG('dat', 960, t + 1, 1.6, 1190))],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Đạt và Linh')), 1],
[2, 'Đạt và Linh', (t, u) => gac(t, u, hai10(t, { mieng: -.3 }, { mieng: -.3 }))],
[2, 'Mỗi tháng đóng', (t, u) => haiSo(t, 1, 'Mỗi tháng đóng', 'hơn 7 triệu', H(t, 2, 'bằng cả lương', .3), 'Lương của Linh', '7 triệu', '#ffb8a6', KEM)],
[2, 'Rồi Đạt mất', (t, u) => gocCay(t, u, omThang(1140, t), { z: 1.18, x: 1080, y: 680 })],
[2, 'Đêm qua lần', (t, u) => mayTinh(t, u, ['642.000', '1.179.000', '2.891.000', '4.153.000', '5.005.000', '6.505.000', '7.252.000'][Math.min(6, Math.floor(u * 8))], { nho: 'cộng dồn' })],
[2, 'Còn phải trả', (t, u) => luoi + chu(960, 330, 'CÒN PHẢI TRẢ', 80, KEM, 800, 'middle') + chuTo('HƠN 83 TRIỆU', 960, 600, 220, '#ffb8a6')],
// 2
[3, 'Lớp học nhỏ', (t, u) => lopToc(t, u, ghe10(960, 1010, 1.25, 'LINH'), { z: 1.02 + .5 * H(t, 3, 'Trên một cái', 1.2), y: 574 + 130 * H(t, 3, 'Trên một cái', 1.2) })],
[3, 'Cô đứng nhìn', (t, u) => lop5(t, u, D('linh', 660, t, {}, { xoay: .5, nhin: [.6, .3], lo: .9, mieng: .2 }, 1.35, 1060))],
[3, 'rồi nói với', (t, u) => LI('tiemtoc', t, u, { lo: 1, mieng: .1, noi: .5 * dang(t, 3, 'Em xin rút', 'Trang nghe hết'), nhin: [.3, 0] }, { x: 940, z: 1.46 })],
[3, 'Trang nghe hết', (t, u) => TG('tiemtoc', t, u, { lo: .6, mieng: -.4, noi: .5 * dang(t, 3, 'hay em cứ', 'Đó là lời'), nhin: [-.3, 0] }, { x: 980, z: 1.44 })],
[3, 'Đó là lời', (t, u) => LI('tiemtoc', t, u, { lo: .9, mieng: -.6, nhin: [.3, 0], nham: .05 }, { x: 960, z: 1.5 })],
[3, 'Rồi cô nhớ', (t, u) => bayTo(t, u, 7, .92, 1)],
[3, 'Tờ nào cũng', (t, u) => luoi + [['“Trả trước 0 đồng”', 210], ['“Lãi 0 phần trăm”', 380], ['“Mười lăm phút là xong”', 550], ['“Trả chị sau cũng được”', 720]].map(([s, y], i) => lan_(noi(u, .02 + i * .16, .12 + i * .16), chuTo(s, 960, y, 92, i === 3 ? '#ffd36a' : KEM))).join('')],
[3, 'Em cảm ơn', (t, u) => lop5(t, u, D('trang', 1330, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: .5, mieng: -.1 }, 1.3, 1060) + D('linh', 700, t, {}, { xoay: .4, nhin: [.6, 0], lo: .5, mieng: -.4, noi: .5 * tieng_(t) }, 1.35, 1060))],
[3, 'Trang trả lại', (t, u) => haiSo(t, 1, 'Đã đóng', '3 triệu', 1, 'Nhận lại', '2 triệu', KEM, '#8fd6a8')],
[3, 'Cô ấy bóc', (t, u) => canGiay(t, u, 'LINH')],
[3, 'Chị không vứt', (t, u) => TG('tiemtoc', t, u, { lo: .5, mieng: -.6, noi: .5 * tieng_(t), nhin: [-.3, 0] }, { x: 980, z: 1.48 })],
// 3
[4, 'Ở cửa hàng', (t, u) => cuaHangDC(t, u, hop(660, 800, 1100, 400, '#7d5636', 4, 10) + boDoNghe(1160, 700, .8, 0) + D('dat', 520, t, {}, { xoay: .4, nhin: [.6, .2], lo: .6 }, 1.4, 1070), { z: 1.08 })],
[4, 'Trên nắp có', (t, u) => canThung(t, u, 0)],
[4, 'Đạt xin mở', (t, u) => canThung(t, u, 1, { giay: 0, z: 1.1 })],
[4, 'Anh cầm cái', (t, u) => cuaHangDC(t, u, D('dat', 960, t, { tayP: [70, -150], gP: -1, tayT: [30, -120], gT: 1, vat: khoanTay(120, -190, .52) }, { xoay: .3, nhin: [.4, .4], lo: .3, mieng: -.6 }, 1.5, 1100), { z: 1.08 })],
[4, 'Rồi anh đặt', (t, u) => DAT('xuong', t, u, { lo: 1.1, mieng: .2, noi: .5 * dang(t, 4, 'cái này trả', 'Chủ cửa hàng'), nhin: [.2, .5] }, { x: 960, z: 1.46 })],
[4, 'Chủ cửa hàng', (t, u) => mat('chuthau', 'xuong', t, u, { lo: .4, mieng: 0, noi: .5 * dang(t, 4, 'Hàng chưa dùng', 'Vừa đúng bằng'), nhin: [-.3, .1] }, { x: 960, z: 1.42 })],
[4, 'Vừa đúng bằng', (t, u) => bang9([['Tiệm nhận lại đồ', '7.000.000', 1, '#8fd6a8'], ['Còn nợ gốc', '7.000.000', 1], ['Phí trả sớm', 'hơn 200.000', H(t, 4, 'Trả một lần', .3), '#ffb8a6']], 280)],
[4, 'Hai tháng đóng', (t, u) => haiSo(t, 1, 'Đã đóng 2 tháng', '1,5 triệu', H(t, 4, 'Đổi lại Đạt', .3), 'Được cầm máy khoan', '1 phút', '#ffb8a6', '#ffd36a')],
[4, 'Lúc về anh', (t, u) => canGiay(t, u, 'TẶNG THỢ CẢ', { k: 1.7, r: 3 })],
// 4
[5, 'Mười hai giờ', (t, u) => gac(t, u, DIBO('dat', 380 + 200 * em(kep(u * 1.3)), t, {}, { lo: .2, mieng: -.4 }, 1.25, 1020) + D('linh', 1130, t, { tayT: [-40, -110], gT: 1, tayP: [60, -40] }, { xoay: -.4, nhin: [-.6, 0], mieng: -.8, lo: .1 }, 1.25, 1020), { cuaMo_: 1, z: 1.06, x: 900 })],
[5, 'Linh khoe trước', (t, u) => LI('gac', t, u, { lo: .2, mieng: -.9, noi: .6 * dang(t, 5, 'Anh ơi bộ', 'Mặt Đạt đờ'), nhin: [-.4, 0], nham: 0 }, { x: 980, z: 1.46 })],
[5, 'Mặt Đạt đờ', (t, u) => DAT('gac', t, u, { lo: 1.4, mieng: .5, nhin: [.2, .1], nham: 0 }, { x: 960, z: 1.5 })],
[5, 'Anh vừa đem', (t, u) => cuaHangDC(t, u, hop(560, 820, 900, 400, '#7d5636', 4, 10) + boDoNghe(1010, 730, .8, 0), { z: 1.12 }) + '<rect width="1920" height="1080" fill="#fff4d0" opacity=".12"/>'],
[5, 'Hai vợ chồng', (t, u) => hai2('gac', { lo: 1.2, mieng: .4 }, { lo: 1.2, mieng: .4 }, t, u)],
[5, 'Trên tay cô', (t, u) => banGo('#c7a866', '#b0914f') + g('translate(560,460)', giayTen(0, 0, 1.6, -5, 'LINH')) + lan_(H(t, 5, 'Trên tay anh', .3), g('translate(1330,580)', giayTen(0, 0, 1.2, 4, 'TẶNG THỢ CẢ'))) + gocToi],
[5, 'Vậy là không', (t, u) => luoi + g('translate(560,860)', ghe10(0, 0, 1.4)) + boDoNghe(1360, 560, .95) + p('M360,330L760,850M760,330L360,850', 'none', '#e5533a', 28) + lan_(H(t, 5, 'Cũng không còn', .25), p('M1040,360L1680,760M1680,360L1040,760', 'none', '#e5533a', 28))],
[5, 'Linh ngồi thụp', (t, u) => gac(t, u, AN9('linh', 1000, t, { nghieng: 10, tayT: [-20, -90], tayP: [30, -100], gT: 1, gP: -1 }, { nhin: [0, .9], mi: 1, lo: 1, mieng: .1 }, 1.2, 975) + D('dat', 700, t, { nghieng: 16, tayP: [110, -60], tayT: [-20, -60] }, { xoay: .4, nhin: [.6, .7], lo: 1.3, mieng: .4 }, 1.25, 1020), { z: 1.18, y: 660 })],
[5, 'Hóa ra cô', (t, u) => LI('gac', t, u, { mi: 1, lo: .8, mieng: -1, noi: .9 * tieng_(t) }, { x: 960, z: 1.5 }) + le(960, 1.5, t)],
[5, 'Cô bảo hai', (t, u) => gac(t, u, hai10(t, { xoay: .5, nhin: [.6, 0], mieng: -.8, noi: .5 * dang(t, 5, 'May mà lấy') }, { xoay: -.4, nhin: [-.6, 0], mieng: -.9, noi: .5 * dang(t, 5, 'hai đứa mình', 'Đạt nói ừ') }), { z: 1.24, y: 700 })],
// 5
[6, 'Còn năm món', (t, u) => lich7(t, u, i => i === 5 ? noi(u, .3, .45) : i === 6 ? noi(u, .55, .7) : 0)],
[6, 'Đạt định bán', (t, u) => gac(t, u, D('dat', 760, t, { tayP: [80, -210], gP: -1 }, { xoay: .4, nhin: [.6, -.5], lo: .2 }, 1.25, 1020) + D('linh', 1130, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: .5, noi: .5 * dang(t, 6, 'khoan gọi hỏi', 'Người ta trả') }, 1.2, 1020), { z: 1.1 })],
[6, 'Người ta trả', (t, u) => TD('congso', t, u, { lo: .4, mieng: -.1, noi: .5 * dang(t, 6, 'món nào còn', 'Lần đầu tiên'), nhin: [-.1, 0] }, { x: 960, z: 1.42 })],
[6, 'Lần đầu tiên', (t, u) => hai2('gac', { lo: .3, mieng: -.5, nhin: [.3, .3] }, { lo: .3, mieng: -.5, nhin: [-.3, .3] }, t, u)],
[6, 'Cái điện thoại', (t, u) => '<rect width="1920" height="1080" fill="#e4edf0"/>' + p('M0,830H1920V1080H0z', '#c3ced2', L, 8) + g(`translate(640,500) rotate(-5) scale(${1.02 + .05 * u})`, hop(-160, -310, 320, 620, '#11181f', 44, 12) + hop(-138, -284, 276, 568, '#a9d6e0', 26) + p('M-138,120Q-40,0 40,90T138,60V284H-138z', '#5aa79a', 'none', 0)) + lan_(H(t, 6, 'Có người chịu', .3), g('translate(1300,460) rotate(4)', hop(-360, -120, 720, 240, '#ffe08a', 16, 11) + chu(0, 36, '10.000.000 đ', 92, '#a33c2c', 800, 'middle'))) + gocToi],
[6, 'Ba người cùng', (t, u) => dienMay(t, u, D('khach', 520, t, { tayP: [64, -90], gP: -1 }, { xoay: .4, nhin: [.6, .1], lo: .1 }, 1.25, 1040) + D('linh', 1180, t, {}, { xoay: -.3, nhin: [-.5, .1], lo: .3 }, 1.2, 1040) + D('dat', 1430, t, {}, { xoay: -.3, nhin: [-.5, .1], lo: .3 }, 1.25, 1040) + D('nvdm', 850, t, { chan: 'an' }, { nhin: [-.3, .3], mieng: -.4 }, 1.25, 1100) + hop(600, 850, 500, 400, '#5b6b73', 8, 10), { bang: 0, z: 1.08 })],
[6, 'Còn dư lại', (t, u) => banGo('#8f6a45', '#775637') + toTien(720, 480, -8, '#6fa3b8', '500.000', 2.2) + toTien(1180, 500, 6, '#c9705c', '200.000', 2.2) + gocToi],
[6, 'Cái tivi thì', (t, u) => bang9([['Mua', '9.600.000', 1], ['Bán lại được', '6.000.000', H(t, 6, 'giờ chỉ bán', .3), '#8fd6a8'], ['Còn nợ', 'hơn 7.000.000', H(t, 6, 'Mà nợ vẫn', .3), '#ffb8a6'], ['Phải bù thêm', '1.400.000', H(t, 6, 'Họ phải bù', .3), '#ffb8a6']], 190)],
[6, 'Người ta khiêng', (t, u) => cauThang(t, u, D('khach', 560 - 120 * u, t, { tayP: [110, -90], tayT: [40, -90], gP: -1 }, { xoay: .3, nhin: [.4, .2], lo: .3 }, 1.2, 1000) + D('giaohang', 1130 - 120 * u, t, { tayT: [-110, -90], tayP: [-40, -90], gT: 1 }, { xoay: -.4, nhin: [-.5, .2], lo: .3 }, 1.2, 1000) + tivi10(845 - 120 * u, 750, .95))],
[6, 'Trên tường còn', (t, u) => gac(t, u, '', { ...coT, z: 1.5, y: 400 })],
[6, 'Đạt khoan đấy', (t, u) => DAT('gac', t, u, { lo: .9, mieng: -.2, nhin: [.2, -.4] }, { x: 960, z: 1.44 })],
// 6
[7, 'Linh vuốt tay', (t, u) => gac(t, u, D('linh', 660, t, { tayT: [-70 + 14 * Math.sin(t * 2), -116], gT: 1 }, { xoay: -.4, nhin: [-.6, .4], lo: .7, noi: .5 * dang(t, 7, 'Bán nốt không', 'Đạt cầm bàn') }, 1.25, 1010) + D('dat', 960, t, {}, { xoay: -.4, nhin: [-.6, .1], lo: .5 }, 1.25, 1020), { ...coT, z: 1.18, x: 800 })],
[7, 'Đạt cầm bàn', (t, u) => tayNut(t, u, 1, 1)],
[7, 'Anh lắc đầu', (t, u) => DAT('gac', t, u, { lo: .5, mieng: -.4, noi: .5 * dang(t, 7, 'Cái này thì', 'Tủ lạnh cũng'), xoay: .3 * Math.sin(t * 4), nhin: [.4, .1] }, { x: 960, z: 1.46 })],
[7, 'Tủ lạnh cũng', (t, u) => luoi + tuLanh(640, 790, 1.35) + mayGiat(1250, 790, 1.45, t) + chu(640, 880, 'còn 6 tháng', 54, '#8fd6a8', 800, 'middle') + chu(1250, 880, 'còn 7 tháng', 54, '#8fd6a8', 800, 'middle')],
[7, 'Họ nhận ra', (t, u) => gac(t, u, hai10(t, { nhin: [.2, -.1], lo: .6 }, { nhin: [-.2, -.1], lo: .6 }), { ...coT, z: 1.12 })],
[7, 'Có món mua', (t, u) => haiSo(t, 1, 'Có món mua', 'vì cần', H(t, 7, 'Có món mua', .3, 2), 'Có món mua', 'vì sợ', '#8fd6a8', '#ffb8a6')],
[7, 'Còn cái xe', (t, u) => gocCay(t, u, '', { z: 1.24, x: 1180, y: 680 })],
[7, 'Món nợ lớn', (t, u) => luoi + g('translate(960,800) scale(1.5)', `<g opacity=".9">` + xm9(0, 0, 1, 0).replace(/fill="#[0-9a-f]{3,6}"/gi, 'fill="none"').replace(/stroke="#[0-9a-f]{3,6}"/gi, 'stroke="#ffb8a6" stroke-dasharray="20 14"') + '</g>') + chu(960, 170, 'nợ thật, xe không còn', 72, '#ffb8a6', 800, 'middle')],
[7, 'Từ hơn bảy', (t, u) => haiSo(t, 1, 'Mỗi tháng, trước', '7,25 triệu', H(t, 7, 'giờ còn hai', .3), 'Mỗi tháng, giờ', '2,9 triệu', '#ffb8a6', '#8fd6a8')],
// 7
[8, 'Nhưng muốn trả', (t, u) => tiemLam(t, u, g('translate(1180,966) scale(1.35)', xe(t)) + D('lam', 860, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: .3, mieng: -.1 }, 1.25, 1000) + D('dat', 520, t, {}, { xoay: .4, nhin: [.6, 0], lo: .7, noi: .4 * dang(t, 8, 'hỏi có cái', 'Chú Lâm chỉ') }, 1.3, 1010))],
[8, 'Chú Lâm chỉ', (t, u) => tiemLam(t, u, xeLam(960, 960, 1.35), { z: 1.24, y: 720 })],
[8, 'chú tự tay', (t, u) => LA('xuong', t, u, { lo: .2, mieng: -.4, noi: .4 * dang(t, 8, 'Ba triệu', 'Đạt gãi đầu'), nhin: [-.3, .1] }, { x: 960, z: 1.42 })],
[8, 'Đạt gãi đầu', (t, u) => tiemLam(t, u, D('lam', 1080, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: .3 }, 1.25, 1000) + D('dat', 720, t, { tayT: [-66, -286 + 5 * Math.sin(t * 9)], gT: 1 }, { xoay: .3, nhin: [.4, .4], lo: .9, mieng: -.1, noi: .5 * dang(t, 8, 'cháu mới có', 'Chú Lâm gật') }, 1.3, 1010), { z: 1.2 })],
[8, 'Chú Lâm gật', (t, u) => LA('xuong', t, u, { lo: .2, mieng: -.3, noi: .5 * dang(t, 8, 'Cháu cứ lấy', 'Đạt hỏi thế'), nhin: [-.3, 0] }, { x: 960, z: 1.46 })],
[8, 'Đạt hỏi thế', (t, u) => DAT('xuong', t, u, { lo: .9, mieng: 0, noi: .5 * tieng_(t), nhin: [.4, 0] }, { x: 940, z: 1.46 })],
[8, 'Chú lau tay', (t, u) => tiemLam(t, u, xeLam(1330, 960, 1.05) + D('lam', 800, t, { tayT: [-26 + 14 * Math.sin(t * 6), -86], tayP: [26, -90 + 6 * Math.cos(t * 6)], gT: 1, gP: -1, vat: p('M-40,-104q40,-24 80,0l-10,44q-30,14 -60,0z', '#c9b88f', L, 6) }, { xoay: -.2, nhin: [-.3, 0], lo: .2, mieng: -.3, noi: .5 * dang(t, 8, 'Chú sửa xe', 'Đi cẩn thận') }, 1.35, 1010), { z: 1.18 })],
[8, 'Đi cẩn thận', (t, u) => LA('xuong', t, u, { lo: 0, mieng: -.7, noi: .5 * tieng_(t), nhin: [-.2, 0] }, { x: 960, z: 1.5 })],
[8, 'Đạt móc con', (t, u) => '<rect width="1920" height="1080" fill="#6f7f86"/>' + sangLen(960, 480, 900, '#fff0d2', .4) + caGo(960, 440, 2.2 + .1 * u, 4 * Math.sin(t * 1.7)) + gocToi],
[8, 'Tính ra đó', (t, u) => phoDung(t, 5200, GIO.chieu, xeLam(1000, 1010, 1.35) + g('translate(1200,640)', caGo(0, 0, .42, 6 * Math.sin(t * 2), 0)) + D('dat', 640, t, { tayP: [80, -110], gP: -1 }, { xoay: .4, nhin: [.6, .3], mieng: -.6 }, 1.35, 1020), u, 1.1)],
// 8
[9, 'Tối ấy trong', (t, u) => demG(t, u, '', { ...coT, z: 1.04 })],
[9, 'Không có tiếng', (t, u) => demG(t, u, hai10(t, { mieng: -.4 }, { mieng: -.4 }), { ...coT, z: 1.16, y: 680 })],
[9, 'Linh lấy cái', (t, u) => demG(t, u, NG10('dat', 890, t, {}, { nhin: [0, -.1], lo: .1, mieng: -.6 }, 1.2) + D('linh', 1130, t, { tayT: [-110, -196 + 4 * Math.sin(t * 6)], gT: 1, tayP: [40, -110], vat: keoBep(-118, -210 + 4 * Math.sin(t * 6), -60, .55) }, { xoay: -.4, nhin: [-.5, .5], mieng: -.5, noi: .4 * dang(t, 9, 'Lâu rồi em', 'Cắt xong bên') }, 1.2, 1000), { ...coT, z: 1.2, y: 650 })],
[9, 'Cắt xong bên', (t, u) => '<rect width="1920" height="1080" fill="#4a5468"/>' + hop(480, 40, 960, 1100, '#8a5c3c', 20, 14) + hop(520, 80, 880, 1100, '#a9c3cc', 10, 7) + canNV('dat', 960, 900, 1.3 + .05 * u, { mieng: -.9, lo: -.1, nhin: [.1, 0], mi: chop(t), noi: .4 * dang(t, 9, 'gật gù đẹp', 'Linh cười rồi') }) + g(`translate(960,900) scale(${1.3 + .05 * u})`, p('M88,-352Q126,-340 122,-262L118,-196L100,-206L104,-260L78,-296z', NV.dat.toc, L, 6) + p('M-92,-340l-6,40l16,-18z', NV.dat.da, 'none', 0)) + gocToi],
[9, 'Linh cười rồi', (t, u) => lichTu(t, u, DS7.map(([a, b], i) => [a, b, i > 2 ? 1 : 0]), { z: .82 }) + g('translate(1650,430)', giayTen(0, 0, .95, 5, 'LINH')) + lan_(H(t, 9, 'Bên cạnh nó', .3), g('translate(1650,680)', giayTen(0, 0, .72, -4, 'TẶNG THỢ CẢ')))],
[9, 'Mai mốt mình', (t, u) => hai2('gacdem', { mieng: -.7, noi: .5 * dang(t, 9, 'Ừ mua lại', 'Đúng lúc đó') }, { mieng: -.7, noi: .5 * dang(t, 9, 'Mai mốt mình', 'Ừ mua lại') }, t, u)],
[9, 'Đúng lúc đó', (t, u) => man(t, 'toi', goiDen('20:30', 'hoa', 'Mẹ vợ'), { z: 1.14 + .05 * u })],
[9, 'Bà Hòa hỏi', (t, u) => nhaMe(t, u, D('hoa', 960, t, nghe9, { noi: .5 * tieng_(t), mieng: -.4, nhin: [-.3, 0] }, 1.35, 1040), { z: 1.1, dem: 1, lich: '8' })],
[9, 'Ra Tết mẹ', (t, u) => HO('nhame', t, u, { lo: .1, mieng: -.7, noi: .5 * tieng_(t), nhin: [-.2, 0] }, { x: 960, z: 1.46 })],
[9, 'Đạt ngẩng lên', (t, u) => demG(t, u, D('dat', 700, t, nghe9, { xoay: .3, nhin: [.5, -.7], lo: 1.4, mieng: .4, nham: 0 }, 1.25, 1010), { ...coT, z: 1.2 + .1 * u, y: 520 })],
];
const TAP = taoTap({ so: 5, ten: 'Quà trả lại', tenTap: 'KHÔNG ĐỒNG · TẬP 5', moTen: 'Đạt và Linh', CANH, ket: ['TẬP CUỐI', 'TRẢ MỘT LẦN'], GHEP2: ['trả góp', 'tủ lạnh', 'máy giặt', 'điều hòa', 'gội đầu', 'vợ chồng', 'xe máy', 'điện thoại', 'đồ nghề', 'cửa hàng', 'dụng cụ', 'khóa học', 'cắt tóc', 'đề nghị', 'tử tế', 'băng dính', 'máy khoan', 'máy hút', 'đồng hồ', 'trước hạn', 'thợ cả', 'cá gỗ', 'chìa khóa', 'sửa xe', 'cầu thang', 'lỗ vít', 'mảnh giấy', 'mẩu giấy'] });
const TIENG = [['khep_cua', 1, 'Rồi cả hai'], ['sot_giay', 3, 'Cô ấy bóc'], ['tram', 4, 'Hai tháng đóng', -19], ['tram', 5, 'Mặt Đạt đờ', -18], ['sot_giay', 6, 'Còn năm món'], ['tram', 6, 'Trên tường còn', -19], ['tram', 7, 'Món nợ lớn', -18], ['rung', 9, 'Đúng lúc đó'], ['tram', 9, 'Đạt ngẩng lên', -17]];
const khung = TAP.khung, HET = TAP.HET;
