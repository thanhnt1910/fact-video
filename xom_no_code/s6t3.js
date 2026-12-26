// Ký hộ, tập 3: Tên trên cái quán đóng cửa. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const quayTr3 = hop(1120, 640, 900, 44, '#fff0cf', 8, 9) + hop(1150, 684, 860, 360, '#58a588', 4, 10);
const hopTien = (t, u, mo = 1) => quay(960, 560, 1.05 + .06 * u, R9 + '2000" fill="#7f7a63"/>' + hop(300, 640, 1320, 900, '#6b4a2e', 10, 13) + p('M960,660V1500', 'none', L, 9) + (mo ? xap(930, 470, 6, M5, '500.000', 1.7) : '') + hopBanh(960, 636, 2.9, mo)) + nhan('#b9c4d8') + gocToi;
const tho9 = (t, x, y) => D('thanh', x, t, { tayT: [-90 + 34 * Math.sin(t * 4), -60], tayP: [10 + 34 * Math.sin(t * 4), -56], gT: 1, gP: -1 }, { nhin: [-.3, .8], lo: .3, mieng: 0 }, 1.25, y);
const banMoc = (t, x, y) => hop(x - 260, y, 520, 34, '#b9803f', 6, 8) + p(`M${x - 200},${y + 34}V${y + 190}M${x + 200},${y + 34}V${y + 190}`, 'none', L, 24) + hop(x - 230, y - 30, 420, 30, '#e0b070', 4, 7) + g(`translate(${f1(x - 60 + 60 * Math.sin(t * 4))},${y - 30})`, hop(-60, -46, 120, 46, '#7a4a2a', 8, 7));
const damBao = (t, x, y) => [...Array(7)].map((_, i) => p(`M${x + i * 34 - 100},${y + (i * 17) % 26}q10,-16 22,0`, 'none', '#e8c48a', 7)).join('');
const ngoai3 = (t, u, nd, dem = 0) => nen9(R9 + `1330" fill="${dem ? '#5b6468' : '#b9b294'}"/>` + hop(560, 130, 380, 710, '#6e5136', 6, 12) + hop(600, 170, 300, 670, dem ? '#ffd98a' : '#e6d6a6', 0) + hop(1160, 200, 330, 260, dem ? '#ffd98a' : '#8fb5bd', 0, 11) + p('M1325,200V460M1160,330H1490', 'none', L, 7) + p('M-500,840H2500V1700H-500z', dem ? '#474a4b' : '#a09a88', L, 8) + nd, 960, 590, 1.08, u) + (dem ? nhan('#d9d2c0') : '');
const DEM_ = /^(Duyên bảo mượn)/
const CANH = [
// 1
[1, 'Đêm mồng mười', (t, u) => ngay9(t, u, '10', 'THÁNG MƯỜI MỘT')],
[1, 'Trong tài khoản', (t, u) => nh9(t, u, [[-60, ['Số dư hiện tại'], 1, '#e8f3ee', DEN, 42]], { so: '0 đ', soM: '#b5402f', gio: '23:58', nen: 'toi', z: 1.16 })],
[1, 'Không phải chị', (t, u) => mat('duyen', 'dem', t, u, { lo: .2, mieng: .1, nhin: [.1, 0], nham: .14 }, { sl: .3 })],
[1, 'Lương của chị', (t, u) => hopTien(t, u)],
[1, 'Chị cố ý', (t, u) => mat('duyen', 'dem', t, u, { lo: -.5, mieng: .1, nhin: [0, 0], nham: .12 }, { sl: .35, z: 1.56 })],
[1, 'Màn hình sáng', (t, u) => nh9(t, u, [[-150, ['Tài khoản của quý', 'khách không đủ', 'số dư'], 1, '#f8d9d2', '#a33c2c', 44]], { gio: '00:00', nen: 'toi', z: 1.16 })],
[1, 'Duyên đọc xong', (t, u) => giuong9(t, u, { d: { lo: -.2, mieng: .1, mi: tron(.1, 1, kep(u * 1.6 - .5)) }, dt_: 0 })],
[1, 'Từ ngày ký', (t, u) => mat('duyen', 'dem', t, u, { lo: -.2, mieng: -.4, nhin: [0, -.3], nham: .25 }, { sl: .3, z: 1.44 })],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Duyên đứng tên')), 1],
[2, 'Duyên đứng tên', (t, u) => hopDong(t, u, { dong: [['Người vay', 'Duyên', 1], ['Số tiền', '120 triệu', H(t, 2, 'một trăm hai', .3)], ['Người tiêu', 'em trai', H(t, 2, 'cho em trai', .3), '#b5402f']], ky: 1 })],
[2, 'Sáu tháng Quý', (t, u) => luoi + [...Array(7)].map((_, i) => { const k = i < 6 ? noi(u, .02 + i * .04, .1 + i * .04) : H(t, 2, 'Tới tháng mười', .3); return lan_(k, hop(215 + i * 215, 400, 190, 220, '#143240', 24, 8) + chu(310 + i * 215, 478, 'tháng ' + (i + 4), 42, KEM, 700, 'middle') + (i < 6 ? p(`M${270 + i * 215},545l28,30l54,-62`, 'none', '#8fd6a8', 20) : chu(310 + i * 215, 580, '?', 96, '#ffb8a6', 800, 'middle'))); }).join('')],
// 2
[3, 'Ba hôm sau', (t, u) => tin9(t, u, [['a', -270, ['Em gửi chị', 'chưa?'], 1, 0, 0, 42], ['b', -90, ['Mai chị nhé'], H(t, 3, 'mai chị nhé', .3), 0, 0, 42]], { gio: '19:20' })],
[3, 'Một tuần sau', (t, u) => tin9(t, u, [['a', -270, ['Hôm nay được', 'không em?'], 1, 0, 0, 42], ['b', -90, ['Cuối tuần', 'chị nhé'], H(t, 3, 'cuối tuần chị', .3), 0, 0, 42]], { gio: '20:05' })],
[3, 'Nửa tháng sau', (t, u) => man(t, 'toi', goiAi('quy', '20:40', 'Quý', t > T_(3, 'Tối muộn mới') ? 'Không trả lời' : 'Đang gọi…', '', { mieng: -.7 }), { z: 1.14 })],
[3, 'Tối muộn mới', (t, u) => tin9(t, u, [['b', -200, ['Em xin lỗi chị.', 'Em đang xoay.'], noi(u, .1, .2), 0, 0, 46]], { gio: '23:12' })],
[3, 'Mỗi lần điện', (t, u) => sieuThi(t, u, D('duyen', 1010, t, { ...camDt }, { nhin: [0, .7], lo: .9, mieng: .2 }, 1.5, 1060) + bangTen9(1044, 523))],
[3, 'Lần thì quảng', (t, u) => man(t, 'toi', giaoDien('10:15', 'Tin nhắn', '#5b6b73', [['Khuyến mãi 50%!', 'Lần thì quảng'], ['Đổi ca nhé chị', 'lần thì chị'], ['Quý: (chưa có)', 'Không lần nào']].map(([s, c], i) => bong(-212, -260 + i * 140, 424, [s], i === 2 ? '#f8d9d2' : '#fff', i === 2 ? '#a33c2c' : DEN, H(t, 3, c, .3), 44)).join('')), { z: 1.16 + .05 * u })],
[3, 'Thành biết chuyện', (t, u) => phong12(t, u, D('thanh', 330, t, { tayT: [-50, -76 + 8 * Math.sin(t * 4)], tayP: [40, -76 - 8 * Math.sin(t * 4)], gT: 1, gP: -1 }, { nhin: [.4, .3], xoay: .2 }, 1.3, 1010) + D('duyen', 800, t, { tayT: [-34, -96], tayP: [34, -96], gT: 1, gP: -1, vat: `<ellipse cx="0" cy="-108" rx="42" ry="42" fill="#fff" stroke="${L}" stroke-width="6"/><ellipse cx="0" cy="-108" rx="25" ry="25" fill="none" stroke="#cbd8d8" stroke-width="5"/>` }, { nhin: [-.1, .7], lo: .8 }, 1.25, 1010), { z: 1.12, x: 760 })],
[3, 'Mấy hôm của', (t, u) => TN('tro12', t, u, { lo: .4, mieng: .1, noi: .5 * tieng_(t), nhin: [.4, .1] }, { x: 880, z: 1.44 })],
[3, 'Duyên lau cái', (t, u) => banGo('#7a7460', '#6a6552') + g(`translate(960,520) rotate(${f1(6 * Math.sin(t * 2.4))}) scale(${1.05 + .05 * u})`, `<circle r="330" fill="#fdfdf8" stroke="${L}" stroke-width="13"/><circle r="215" fill="none" stroke="#d5dcda" stroke-width="12"/>`) + g(`translate(${f1(960 + 130 * Math.sin(t * 2.4))},${f1(520 + 60 * Math.cos(t * 2.4))})`, p('M-190,-80Q-60,-150 80,-110T210,40Q120,150 -40,110T-190,-80z', '#c9653f', L, 10) + p('M-120,-40Q0,-80 120,0M-60,60Q40,20 130,50', 'none', '#96442a', 8)) + gocToi],
// 3
[4, 'Mồng một tháng', (t, u) => canHo(t, u, D('bacu', 1290, t, { tayT: [-70, -90], gT: 1, vat: cocNuoc9(-78, -84) }, { xoay: -.2, mieng: -.6, nhin: [-.4, 0] }, 1.2, 1010) + D('thanh', 640, t, {}, { xoay: .3, nhin: [.4, 0], mieng: -.4 }, 1.25, 1010) + D('duyen', 930, t, {}, { xoay: .2, nhin: [.3, -.2], mieng: -.6 }, 1.25, 1010))],
[4, 'Bà rót nước', (t, u) => canHo(t, u, '', { z: 1.9, x: 1200, y: 390 })],
[4, 'Bà bảo nhà', (t, u) => CU('canho', t, u, { lo: .3, mieng: -.8, noi: .5 * dang(t, 4, 'nhà này nuôi', 'Họ đặt cọc'), nhin: [-.3, 0], nham: .25 }, { x: 1000, z: 1.42 })],
[4, 'Họ đặt cọc', (t, u) => bang9([['Đặt cọc', '30 triệu', 1], ['Vay ngân hàng', '400 triệu', H(t, 4, 'Còn bốn trăm', .3)]], 300)],
[4, 'Giấy cọc ghi', (t, u) => hopDong(t, u, { tieu: 'GIẤY ĐẶT CỌC', dong: [['Tiền cọc', '30.000.000 đ', 1], ['Hạn', '1 tháng', H(t, 4, 'hạn là một', .3), '#b5402f'], ['Quá hạn', 'mất cọc', H(t, 4, 'thì mất cọc', .3), '#b5402f']], ky: 1, ky2: 1, trang: '' }).replace('Người vay', 'Bên mua').replace('Cùng vay', 'Bên bán')],
[4, 'Thành đọc tờ', (t, u) => TN('canho', t, u, { lo: .3, mieng: 0, noi: .5 * dang(t, 4, 'Lương em lương', 'Duyên nghĩ tới'), nhin: t > T_(4, 'Lương em lương') ? [.5, 0] : [0, .7] }, { x: 880, z: 1.44 })],
[4, 'Duyên nghĩ tới', (t, u) => DN('canho', t, u, { lo: 1.1, mieng: .2, nhin: [-.5, .4], noi: .4 * dang(t, 4, 'không anh ạ', 'Hôm sau họ') }, { x: 1040, z: 1.46 })],
[4, 'Hôm sau họ', (t, u) => nganHang(t, u, NGK('thanh', 480, t, { mieng: -.4 }) + NGK('duyen', 780, t, { lo: .6, mieng: -.1 }), { sau: ngan3(t, 'conv', { nv: { mieng: -.6 } }) })],
[4, 'Tối về Thành', (t, u) => ngoai3(t, u, tho9(t, 960, 1010) + banMoc(t, 940, 830) + damBao(t, 960, 1040), 1)],
[4, 'Anh đóng một', (t, u) => ngoai3(t, u, noi9(1130, 1010, 1.35) + D('thanh', 640, t, {}, { xoay: .3, nhin: [.5, .5], mieng: -.6 }, 1.25, 1010), 1)],
// 4
[5, 'Ba hôm sau', (t, u) => sieuThi(t, u, D('duyen', 1130, t, {}, { xoay: -.3, nhin: [-.5, .3], mieng: -.2 }, 1.4, 1060) + D('quay9', 720, t, { tayP: [110, -140], gP: -1, vat: g('translate(122,-150)', hop(-20, -38, 40, 76, '#11181f', 6, 5) + hop(-15, -31, 30, 60, '#cfeaf4', 3)) }, { xoay: .3, nhin: [.5, 0], noi: .5 * dang(t, 5, 'Chị Duyên đây', 'Trong ảnh Quý') }, 1.4, 1060))],
[5, 'Trong ảnh Quý', (t, u) => anhXe0(t, u, 1.16)],
[5, 'Yên xe còn', (t, u) => luoi + xm9(960, 880, 2.05 + .06 * u)],
[5, 'Cậu cười giơ', (t, u) => anhXe0(t, u, 1.5)],
[5, 'Duyên nhìn tấm', (t, u) => DN('sieuthi', t, u, { lo: .8, mieng: .4, nhin: [.1, .6], nham: .06 }, { x: 960, z: 1.46 })],
[5, 'Bốn triệu ba', (t, u) => bang9([['Tháng mười', 'chưa trả', 1, '#ffb8a6'], ['Tháng mười một', 'chưa nói gì', H(t, 5, 'Tháng này sắp', .3), '#ffb8a6'], ['Xe máy', 'MỚI', H(t, 5, 'Vậy mà nó', .3)]], 220)],
[5, 'Chiều ấy chị', (t, u) => sieuThi(t, u, D('duyen', 1010, t, { tayT: [-60, -70], tayP: [56, -70], gT: 1, gP: -1 }, { nhin: [.4, -.2], lo: .3, mieng: .4 }, 1.5, 1060) + bangTen9(1044, 523) + D('khach', 330, t, { tayP: [80, -120], gP: -1, vat: hop(66, -170, 34, 60, '#fff', 3, 4) }, { xoay: .4, nhin: [.5, 0], lo: .8, mieng: .3 }, 1.35, 1110))],
[5, 'Tối về Duyên', (t, u) => phong12(t, u, AN9('duyen', 1130, t, { tayT: [-90, -100], gT: 1, vat: g('translate(-104,-116)', hop(-20, -38, 40, 76, '#11181f', 6, 5) + hop(-15, -31, 30, 60, '#cfeaf4', 3)) }, { xoay: -.3, nhin: [-.5, 0], lo: -.3, mieng: .4 }, 1.35) + AN9('thanh', 780, t, {}, { xoay: .3, nhin: [.5, .3], lo: .4 }, 1.35), { z: 1.16 })],
[5, 'em hỏi nó', (t, u) => TN('tro12', t, u, { lo: .5, mieng: 0, noi: .5 * tieng_(t), nhin: [.4, 0] }, { x: 880, z: 1.42 })],
[5, 'Duyên bảo mượn', (t, u) => DN('tro12', t, u, { lo: -.7, mieng: .4, noi: .6 * tieng_(t), nhin: [-.3, 0], nham: .05 }, { x: 1040, z: 1.46 })],
[5, 'Thành không cãi', (t, u) => ngoai3(t, u, tho9(t, 960, 1010) + banMoc(t, 940, 830) + damBao(t, 960, 1040), 1)],
[5, 'Tiếng bào đều', (t, u) => banGo('#b9803f', '#a06c32') + [...Array(5)].map((_, i) => p(`M0,${220 + i * 190}q480,-30 960,0t960,0`, 'none', '#8f5e2a', 7, 'opacity=".5"')).join('') + g(`translate(${f1(960 + 330 * Math.sin(t * 3))},560)`, hop(-270, -120, 540, 240, '#7a4a2a', 26, 13) + hop(-50, -80, 100, 160, '#cfd8da', 6, 9) + p('M-200,-60Q-230,0 -200,60', 'none', '#5a3218', 14)) + damBao(t, 700, 860) + gocToi],
// 5
[6, 'Thứ bảy Duyên', (t, u) => matDuong(g(`translate(${tron(620, 1240, u)},990) scale(-1.05,1.05)`, xeKhach(0, 0, -700 * u)), u, 1.06)],
[6, 'Chị xuống xe', (t, u) => truong9(t, u, chayHS(t, 0, 300, 7), 0)],
[6, 'Nhưng chúng chạy', (t, u) => quanDoi(t, u, chayHS(t, 100, 330, 8, 1010))],
[6, 'Còn quán của', (t, u) => quanTS(t, u, D('duyen', 1390, t, {}, { xoay: -.4, nhin: [-.5, -.2], lo: 1.2, mieng: .4 }, 1.3, 1020), { mo: 0, to_: 1 })],
[6, 'Trên cửa dán', (t, u) => quanTS(t, u, '', { mo: 0, to_: 1, z: 1.7, y: 560 })],
[6, 'Duyên cúi xuống', (t, u) => DN('pho', t, u, { lo: 1, mieng: .3, nhin: [.1, .5], nham: .3 }, { x: 960, z: 1.5 })],
[6, 'Mười hai cái', (t, u) => trongTS(t, u, '', { up: 1, dem: 1, z: 1.12 }) + '<rect width="1920" height="1080" fill="#0c1512" opacity=".25"/>'],
[6, 'Bụi phủ một', (t, u) => trongTS(t, u, [...Array(26)].map((_, i) => `<circle cx="${f1(200 + ngau(i) * 1300 + 14 * Math.sin(t * .6 + i))}" cy="${f1(300 + ((ngau(i + 40) * 600 + t * 14) % 600))}" r="${f1(4 + 5 * ngau(i + 80))}" fill="#f4eed6" opacity=".55"/>`).join(''), { up: 1, dem: 1, z: 1.5, x: 640, y: 720 })],
[6, 'Cô bán xôi', (t, u) => mat('coxoi', 'pho', t, u, { lo: .7, mieng: .1, noi: .5 * dang(t, 6, 'quán ấy đóng', 'Cậu chủ hiền'), nhin: [-.4, 0] }, { x: 1000, z: 1.42 })],
[6, 'Cậu chủ hiền', (t, u) => quanTS(t, u, D('quy', 700, t, { tayP: [104, -130], gP: -1, vat: cocTS(116, -96, .5) }, { xoay: .4, nhin: [.5, 0], mieng: -.4, lo: 1 }, 1.3, 1010) + D('coxoi', 1040, t, { tayT: [-50, -90], gT: 1 }, { xoay: -.3, nhin: [-.5, .1], mieng: -.4, lo: .7 }, 1.25, 1010) + D('bacu', 1330, t, {}, { xoay: -.4, nhin: [-.5, 0], mieng: -.4 }, 1.15, 1010), { den: 0 }) + '<rect width="1920" height="1080" fill="#c99a5a" opacity=".16"/>'],
[6, 'Duyên ngẩng lên', (t, u) => DN('pho', t, u, { lo: 1.3, mieng: .5, nhin: [0, -.8], nham: 0 }, { x: 960, z: 1.42 })],
[6, 'Tấm biển vẫn', (t, u) => quanTS(t, u, '', { mo: 0, z: 1.5, y: 260 })],
[6, 'Tên chị treo', (t, u) => luoi + bienTS(960, 480, 1.85 + .08 * u, 1)],
// 6
[7, 'Chị đi bộ', (t, u) => congMe(t, u, DIBO('duyen', tron(560, 900, u), t, {}, { lo: -.6, mieng: .4 }, 1.2, 1010))],
[7, 'thì Quý phóng', (t, u) => congMe(t, u, D('duyen', 640, t, {}, { xoay: .4, nhin: [.5, 0], lo: -.4, mieng: .4 }, 1.25, 1010) + g(`translate(${tron(1700, 1220, em(kep(u * 2)))},1010) scale(-1.05,1.05)`, g('translate(-20,-232) scale(1.18)', nguoi('quy', { chan: 'an', tayT: [70, -96], tayP: [112, -100], gT: -1, gP: -1, dau: { mu: '#d8dcd6', xoay: .6, nhin: [.5, 0] } })) + xm9(0, 0, 1)))],
[7, 'Mày có tiền', (t, u) => DN('que', t, u, { lo: -.9, mieng: .6, noi: .9 * tieng_(t), nhin: [.4, 0], nham: 0 }, { x: 860, z: 1.5 })],
[7, 'Quý đứng sững', (t, u) => QN('que', t, u, { lo: 1.4, mieng: .4, noi: .5 * dang(t, 7, 'Chị ơi cái', 'Chị cắt ngang'), nhin: [-.4, 0], nham: 0 }, { x: 1040, z: 1.48 })],
[7, 'Chị cắt ngang', (t, u) => DN('que', t, u, { lo: -.8, mieng: .6, noi: .9 * dang(t, 7, 'Quán đóng từ', 'Mẹ từ trong'), nhin: [.4, .1], nham: 0 }, { x: 900, z: 1.56 })],
[7, 'Mẹ từ trong', (t, u) => congMe(t, u, D('duyen', 560, t, {}, { xoay: .4, nhin: [.5, 0], lo: -.5, mieng: .4 }, 1.2, 1010) + D('quy', 1330, t, {}, { xoay: -.3, nhin: [-.4, .5], lo: 1.1, mieng: .3 }, 1.2, 1010) + DIBO('me9', tron(1080, 950, em(kep(u * 1.6))), t, {}, { xoay: -.3, lo: 1.2, mieng: .4 }, 1.15, 1010))],
[7, 'Con ơi em', (t, u) => MN('que', t, u, { lo: 1.3, mieng: .5, noi: .7 * tieng_(t), nhin: [-.4, 0] }, { x: 1000, z: 1.46 })],
[7, 'Duyên quay sang', (t, u) => DN('que', t, u, { lo: .9, mieng: .5, noi: .5 * dang(t, 7, 'Hôm ấy mẹ', 'Mẹ đứng im'), nhin: [.4, 0], nham: .05 }, { x: 900, z: 1.46 })],
[7, 'Mẹ đứng im', (t, u) => congMe(t, u, D('me9', 960, t, { kP: [120, -150], tayP: [50, -222 + 10 * Math.sin(t * 2)], gP: -1 }, { lo: 1.3, mieng: .4, nhin: [0, .7] }, 1.35, 1050), { z: 1.2, y: 640 })],
[7, 'Quý mở miệng', (t, u) => QN('que', t, u, { lo: 1.3, mieng: .3, noi: .25 + .15 * Math.sin(t * 3), nhin: [-.5, 0], nham: 0 }, { x: 1040, z: 1.5 })],
[7, 'Nhưng Duyên đã', (t, u) => congMe(t, u, D('quy', 1240, t, { tayT: [-110, -110], gT: 1 }, { xoay: -.4, nhin: [-.5, 0], lo: 1.3, mieng: .5 }, 1.2, 1010) + DIBO('duyen', tron(620, 330, u), t, {}, { xoay: -.7, nhin: [-.5, .1], lo: -.5, mieng: .4 }, 1.25, 1020))],
[7, 'Có một câu', (t, u) => chu9([['“CÁI XE NÀY', 1, KEM, 150], ['LÀ EM…”', 1, KEM, 150]], 430)],
// 7
[8, 'Trên xe khách', (t, u) => trongXe9(t, u, D('duyen', 1130, t, { tayT: [-40, -40], tayP: [40, -40], gT: 1, gP: -1 }, { nhin: [-.6, -.1], lo: .7, mieng: .3, xoay: -.3 }, 1.6, 1330))],
[8, 'nhớ lại đĩa', (t, u) => nhaMe(t, u, AN9('quyb', 1080, t, { tayT: [-80, -60], gT: 1 }, { lo: .7, mieng: -.3, nhin: [-.4, .5] }, 1.05, 950) + diaTrung(860, 985, .8, t), { dem: 1, lich: 0, z: 1.3, y: 700 })],
[8, 'Đứa bé ấy', (t, u) => luoi + chanDung('quyb', 640, 460, 260, { mieng: -.6, mi: chop(t) }, 'mười một tuổi') + lan_(noi(u, .15, .3), chanDung('quy', 1290, 460, 260, { mieng: .1, lo: .8, mi: chop(t + 1) }, 'bây giờ'))],
[8, 'Càng thương chị', (t, u) => mat('duyen', 'pho', t, u, { lo: -.3, mieng: .5, nhin: [-.3, .2] }, { x: 960, z: 1.46 })],
[8, 'Rồi chị nghĩ', (t, u) => bang9([['Tháng mười', 'chị bù', 1, '#ffb8a6'], ['Tháng mười một', 'chị bù?', H(t, 8, 'Tháng này mình', .3), '#ffb8a6'], ['Tháng mười hai', 'chị bù?', H(t, 8, 'thì tháng sau', .3), '#ffb8a6'], ['Hai mươi bảy tháng nữa', '…', H(t, 8, 'Nó sẽ để', .3), '#ffb8a6']], 150)],
[8, 'Nợ của ai', (t, u) => DN('pho', t, u, { lo: -.6, mieng: .2, noi: .4 * tieng_(t), nhin: [.2, 0], nham: .06 }, { x: 960, z: 1.5 })],
[8, 'Mình không trả', (t, u) => luoi + chanDung('caunv', 520, 460, 230, { mieng: 0, mi: chop(t) }, 'Ngân hàng') + chanDung('quy', 1400, 460, 230, { lo: 1, mieng: .3, mi: chop(t + 1) }, 'Quý') + p(`M780,460H${780 + 330 * em(kep(u * 2))}`, 'none', '#ffd36a', 18) + lan_(noi(u, .4, .5), p('M1080,420l44,40l-44,40', 'none', '#ffd36a', 18) + chuTo('?', 945, 420, 130, '#ffb8a6'))],
[8, 'Nghe rất có', (t, u) => DN('pho', t, u, { lo: -.2, mieng: -.1, nhin: [.1, .1] }, { x: 1000, z: 1.42 })],
[8, 'Hôm sau chị', (t, u) => mayATM(t, u > .45 ? '11.000.000' : '11.000.000', 'RÚT TIỀN').replace('Đang đếm tiền…', 'Lương tháng này')],
[8, 'Chị rút hai', (t, u) => mayATM(t, H(t, 8, 'tới khi màn', .01) ? '0' : '11.000.000', 'SỐ DƯ').replace('Đang đếm tiền…', 'Cảm ơn quý khách')],
[8, 'Người đứng sau', (t, u) => phoDung(t, 5500, GIO.ngay, D('duyen', 780, t, { tayT: [-30, -80], tayP: [34, -80], gT: 1, gP: -1, vat: g('translate(0,-84) scale(.34)', xap(0, 0, 6, M5, '', 1)) }, { xoay: .2, nhin: [.2, .5], lo: .5, mieng: .1 }, 1.35, 1010) + D('khach', 1180, t, { tayT: [-90, -90], gT: 1 }, { xoay: -.3, nhin: [-.4, 0], lo: .8, mieng: -.2 }, 1.35, 1010), u)],
[8, 'Chị cảm ơn', (t, u) => banGo('#5a4a3a', '#4c3d2f') + g('translate(960,900)', p('M-420,240V-260Q0,-330 420,-260V240z', '#8c5a3a', L, 13) + p('M-420,-230Q0,-160 420,-230', 'none', '#5f3a24', 12)) + g(`translate(${f1(960 + 4 * Math.sin(t * 17))},${f1(tron(330, 560, em(kep(u * 1.5))))})`, xap(-20, 40, 8, M5, '500.000', 2.1)) + g('translate(960,900)', p('M-420,240V-180Q0,-110 420,-180V240z', '#a06a44', L, 13) + hop(-60, -160, 120, 60, '#e2b04a', 10, 8)) + gocToi],
[8, 'Mười mấy năm', (t, u) => DN('pho', t, u, { lo: .9, mieng: .3, nhin: [.3, .4] }, { x: 960, z: 1.44 })],
[8, 'Chị có kể', (t, u) => phong12(t, u, AN9('thanh', 780, t, {}, { xoay: .3, nhin: [.5, 0], lo: .5 }, 1.35) + AN9('duyen', 1130, t, {}, { xoay: -.2, nhin: [-.4, .1], lo: -.2, noi: .4 * tieng_(t) }, 1.35), { z: 1.16 })],
[8, 'Nhưng chuyện rút', (t, u) => hopTien(t, u, 0)],
[8, 'Đêm mồng mười', (t, u) => tin9(t, u, [['a', -270, ['Tài khoản không', 'đủ số dư'], 1, 0, 0, 40], ['a', -110, ['Nợ của em.', 'Em tự trả đi.'], H(t, 8, 'Nợ của em', .3), '#f8d9d2', '#a33c2c', 46]], { gio: '00:05' })],
[8, 'Rồi chị ngủ', (t, u) => giuong9(t, u, { d: { mi: 1, mieng: -.4, lo: 0 }, dt_: 0 })],
[8, 'Mười hai giờ', (t, u) => manNH(t, u, [['Khách hàng', 'Duyên', H(t, 8, 'Bên cạnh là', .3)], ['Số ngày quá hạn', H(t, 8, 'Số ngày quá', .01) ? '1' : '0', 1, H(t, 8, 'Số ngày quá', .01) ? '#c0392b' : DEN]], { tieu: '00:00' }) + '<rect width="1920" height="1080" fill="#0a141c" opacity=".18"/>'],
];
const TAP = taoTap({ so: 3, ten: 'Tên trên cái quán đóng cửa', tenTap: 'KÝ HỘ · TẬP 3', moTen: 'Sáu tháng Quý', CANH, ket: ['TẬP 4', 'MỘT CÁI TÊN'], GHEP2: ['siêu thị', 'thu ngân', 'ngân hàng', 'trà sữa', 'tài khoản', 'số dư', 'quá hạn', 'học sinh', 'cây bàng', 'cửa sổ', 'cửa cuốn', 'khe cửa', 'mặt bằng', 'thị trấn', 'xe khách', 'xe máy', 'đặt cọc', 'tiền cọc', 'giấy cọc', 'mồng mười', 'mồng một', 'bốn trăm', 'một trăm', 'hai mươi', 'ba mươi', 'mười hai', 'mười một', 'bốn triệu', 'triệu ba', 'vạch chì', 'ni lông', 'quảng cáo', 'hả giận', 'bà cụ', 'tan lớp', 'học thêm'] });
const TIENG = [['tut', 1, 'Trong tài khoản', -24], ['ting', 1, 'Màn hình sáng', -20], ['ting', 3, 'mai chị nhé', -21], ['ting', 3, 'cuối tuần chị', -21], ['ting', 3, 'Tối muộn mới', -20], ['cham', 5, 'Trong ảnh Quý', -18], ['cham', 7, 'Mày có tiền', -16], ['tram', 6, 'Tên chị treo', -17], ['tram', 7, 'Có một câu', -18], ['tram', 8, 'Nghe rất có', -20], ['cham', 8, 'Mười hai giờ', -17], ['sot_giay', 4, 'Giấy cọc ghi']];
const khung = TAP.khung, HET = TAP.HET;
