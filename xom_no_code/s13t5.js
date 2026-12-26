// Nghỉ là lỗ, tập 5: Năm ngày ở nhà
const NHA5 = (t, u, nd, o = {}) => nha16(t, u, nd, { tranh: 1, ...o });
const NGU5 = (t, u, o = {}) => NHA5(t, u, giuong16(980, 930, 1.25, t, {}, 'thai16m').replace(/<path d="M300,-60V-330"[\s\S]*$/, '</g>'), { may: 0, ...o });
const KH5 = (t, u, d = {}, nd = '', o = {}) => khau16(t, u, d, nd, { dem: 1, xap_: 7, tranh: 1, ...o });
const VK5 = (t, u, k, o = {}) => vai16(t, u, k, o);
const TR5 = (t, u, a = {}, b = {}, c = {}) => truong9(t, u, D('thai16', 700, t, {}, { xoay: .4, nhin: [.5, .1], ...a }, 1.32, 1035) + G6(960, t, {}, { nhin: [.4, -.4], ...c }, .9, 1035) + D('cogiao16', 1220, t, {}, { xoay: -.4, nhin: [-.5, .1], ...b }, 1.24, 1035), 0);
const BAN5 = (t, u, a = {}, b = {}, o = {}, oa = {}) => NHA5(t, u, D('thai16', 720, t, { chan: 'an', tayT: [-50, -60], tayP: [60, -60], ...oa }, { xoay: .2, nhin: [.1, .7], ...a }, 1.36, 1090) + (b ? D('hien16', 1110, t, { chan: 'an', tayT: [-60, -50], tayP: [50, -50] }, { xoay: -.3, nhin: [-.5, .1], ...b }, 1.27, 1090) : '') + banBep(p('M480,800L520,772H930L960,800z', '#23262c', L, 7)), { dem: 1, may: 0, ...o });
const NOI_ = [[/phongN\('(\w+)'/, 'pho'], [/(bai16|cua16|SAU2)[\s\S]*dem: 1|COGAO/, 'dem'], [/bai16|SAU2|cua16/, 'pho'], [/dem: 0/, 'nha16'], [/HAI1|TOI2|VC6|KH5|BAN5|(khau16|nha16|NHA5)[\s\S]*dem: 1/, 'nha16d'], [/khau16|nha16|NHA5/, 'nha16'], [/QT6/, 'congso'], [/show16|SHOW1/, 'congso'], [/kho16/, 'xuong'], [/sk16/, 'tiec'], [/hLang16|VIEN3|vien11/, 'vien16d']];
const GIU = { 'Anh nhìn mãi': [0, 1, 2, 6, 10, 11] };
const CANH = [
[1, 'Trên tường nhà', (t, u) => NHA5(t, u, '', { z: 1.5, x: 1180, y: 330, may: 0 })],
[1, 'Có mẹ', (t, u) => tranh16(t, u)],
[1, 'Anh nhìn mãi', (t, u) => NHA5(t, u, D('thai16', 760, t, {}, { xoay: .5, nhin: [.5, -.4], lo: .4 }, 1.36, 1035) + G6(1060, t, {}, { nhin: [-.4, -.4], mieng: -.2 }, .92, 1035), { may: 0 })],
[1, 'Thế bố đâu', (t, u) => TA('nha16', t, u, { lo: .7, ...N_(t), nhin: [.3, .3] })],
[1, 'Con bé chỉ', (t, u) => tranh16(t, u, { khoanh: kep(u * 2) || .01 })],
[1, 'Bố ở trong', (t, u) => GO('nha16', t, u, { mieng: -.2, nhin: [-.3, -.3], ...N_(t) })],
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Anh Thái vay')), 1],
[2, 'Anh Thái vay', (t, u) => luoi + chanDung('thai16', 560, 460, 210, { mieng: -.1 }) + chu(1290, 340, 'chạy khách mỗi ngày', 62, KEM, 700, 'middle') + chuTo('16 tiếng', 1290, 530, 170, '#ffd36a')],
[2, 'Rồi anh ngủ', (t, u) => cau16(t, u, { x0: 1100, x1: 1100, lech: -5, dam: 1, chay: 0 })],
[2, 'Xe nằm xưởng', (t, u) => xuong16(t, u)],
[2, 'Và lần đầu', (t, u) => NHA5(t, u, D('thai16', 760, t, {}, { lo: .4 }, 1.36, 1035))],
// 2
[3, 'Ngày thứ nhất', (t, u) => NGU5(t, u)],
[3, 'Ngủ từ sáng', (t, u) => GIUONG1(t, u, 'thai16', { mi: 1, mieng: 0 })],
[3, 'Anh tỉnh dậy', (t, u) => TAM6('nha16d', t, u, { mi: .3, lo: .4, nhin: [.5, 0] })],
[3, 'Đồng hồ chỉ', (t, u) => quay(960, 540, 1, R9 + '1700" fill="#3a4657"/>') + g(`translate(960,450) scale(${1.02 + .05 * u})`, `<circle r="290" fill="#fdf6e4" stroke="${L}" stroke-width="22"/>` + [...Array(12)].map((_, i) => g(`rotate(${i * 30})`, p('M0,-256V-222', 'none', L, 12))).join('') + p('M-3,30V-210', 'none', L, 13, 'stroke-linecap="round"') + p('M3,24V-140', 'none', L, 22, 'stroke-linecap="round"') + `<circle r="20" fill="${L}"/>`) + gocToi],
[3, 'Chị Hiên ngồi', (t, u) => LUNG1(t, u, phongN('phongtoi', 3, t), 'hien16', sangLen(1300, 260, 520, '#ffd36a', .7), { x: 900, y: 760, z: 1.3 })],
[3, 'Bên cạnh là', (t, u) => KH5(t, u, { mi: .3 }, '', { z: 1.35, x: 1150, y: 740 })],
[3, 'Đây không phải', (t, u) => haiSo(t, 1, 'Mọi khi', 'đồ của khách', H(t, 3, 'Đây là hàng', .2) || .01, 'Đêm nay', 'may gia công', KEM, '#ffd36a').replace(/font-size="130"/g, 'font-size="96"')],
[3, 'Anh hỏi em', (t, u) => KH5(t, u, { mi: .3 }, D('thai16m', 640, t, {}, { xoay: .4, nhin: [.5, .2], lo: .8, ...N_(t) }, 1.36, 1035))],
[3, 'Chị không quay', (t, u) => HIE6('nha16d', t, u, { mi: .3, nhin: [.3, .6], mieng: .1 })],
[3, 'Từ tháng tư', (t, u) => HIE6('nha16d', t, u, { mi: .3, nhin: [.2, .6], ...N_(t), mieng: 0 }, { z: 1.46 })],
[3, 'Tháng tư là', (t, u) => haiSo(t, 1, 'Trước tháng 4', '7,2 triệu', 1, 'Từ tháng 4', '9,1 triệu', KEM, '#ffb8a6')],
[3, 'Có hai kỳ', (t, u) => TAM6('nha16d', t, u, { mi: 0, lo: 1, mieng: .3 })],
[3, 'Hóa ra tối', (t, u) => nh9(t, u, [[-60, ['Người gửi: Hiên', 'Đã nộp trước hạn', 'một ngày'], 1, '#fff', DEN, 42]], { so: '+ 1.500.000 đ', gio: '22:40', nen: 'toi' })],
[3, 'Chị không nói', (t, u) => KH5(t, u, { lo: .8, mieng: .2 }, D('thai16m', 640, t, {}, { xoay: .4, nhin: [.5, .2], lo: 1.1, mieng: .3 }, 1.36, 1035))],
[3, 'chị sợ anh', (t, u) => HIE6('nha16d', t, u, { lo: 1, mieng: .3, nhin: [-.3, .2] })],
// 3
[4, 'Ngày thứ ba', (t, u) => truong9(t, u, DIBO('thai16', 520 + 240 * u, t, {}, {}, 1.32, 1035) + MADI(780 + 240 * u, t, {}, {}, .9, 1035, 'gao16'), 0)],
[4, 'Cô giáo nhìn', (t, u) => TR5(t, u, {}, { lo: .4, mieng: .1 })],
[4, 'Anh là gì', (t, u) => CG16('nha16', t, u, { lo: .5, mieng: 0, ...N_(t) })],
[4, 'Buổi chiều anh', (t, u) => cua16(t, u, BAC6(960, t, {}, { nhin: [-.4, .3], mieng: 0 }, .95, 1010, 'gao16') + D('thai16', 640, t, { dai: 62, chanT: [-40, 112], chanP: [40, 112], tayT: [40, -50], tayP: [150, -40], gP: 1 }, { xoay: .5, nhin: [.6, .7] }, 1.36, 1035))],
[4, 'Nó để yên', (t, u) => GO('nha16', t, u, { mieng: 0, nhin: [-.3, .5] })],
[4, 'như với một', (t, u) => TA('nha16', t, u, { lo: 1, mieng: .3, nhin: [.3, .4] })],
[4, 'Đến tối Gạo', (t, u) => NHA5(t, u, D('thai16', 1160, t, { chan: 'an' }, { xoay: -.4, nhin: [-.5, .4] }, 1.36, 1080) + MADI(520 + 300 * kep(u * 1.5), t, { tayT: [-34, -96], tayP: [34, -96], gT: 1, gP: -1, vat: hop(-24, -128, 48, 56, '#cfeaf2', 5, 6) }, { mieng: .1 }, .95, 1035, 'gao16'), { dem: 1, may: 0 })],
[4, 'Rồi nó hỏi', (t, u) => GO('nha16d', t, u, { lo: .4, mieng: 0, nhin: [.3, -.4], ...N_(t) })],
[4, 'Hai chữ ở', (t, u) => TA('nha16d', t, u, { mi: 0, lo: 1.2, mieng: .4 })],
[4, 'làm anh nhớ', (t, u) => danhGia(t, u, 5)],
[4, 'Đêm con sốt', (t, u) => hLang16(t, u, {}, {}, { ta: 1 })],
[4, 'rồi bỏ đi', (t, u) => hLang16(t, u, {}, { nhin: [-.6, 0], lo: 1.1 }, { ta: 0 })],
[4, 'Vợ anh đã', (t, u) => danhGia(t, u, 5, [['Tài xế lái rất êm.', 1], ['Nhưng không ở lại.', 1]])],
// 4
[5, 'Đêm thứ tư', (t, u) => BAN5(t, u, { mieng: .1 }, 0)],
[5, 'Một tháng trừ', (t, u) => VK5(t, u, [['Còn sau xăng, ăn', '21 triệu', 1], ['Tiền cái xe', '− 11 triệu', H(t, 5, 'Trừ tiền cái', .2), '#ffb8a6'], ['Còn', '10 triệu', H(t, 5, 'Còn mười triệu', .2), '#9be0ac']])],
[5, 'Mười sáu tiếng', (t, u) => VK5(t, u, [['Mỗi ngày', '16 tiếng', 1], ['Mỗi tháng', '30 ngày', H(t, 5, 'ba mươi ngày', .2)], ['Cộng', '480 tiếng', H(t, 5, 'Bốn trăm tám', .2), '#ffd36a']])],
[5, 'Hai mươi mốt nghìn đồng', (t, u) => VK5(t, u, [['10 triệu : 480 tiếng', '', 1], ['Một giờ', '21.000 đ', 1, '#ffb8a6']])],
[5, 'Rồi anh tính', (t, u) => kho16(t, u, D('thai16', 520, t, {}, {}, 1.36, 1035))],
[5, 'Mười một triệu hai', (t, u) => VK5(t, u, [['Lương lái xe tải', '11 triệu', 1], ['Mỗi tháng', '208 tiếng', H(t, 5, 'hai trăm lẻ', .2)], ['Một giờ', '53.000 đ', H(t, 5, 'Năm mươi ba nghìn đồng', .2), '#9be0ac']])],
[5, 'Anh kiểm tra', (t, u) => BAN5(t, u, { lo: 1.1, mieng: .3 }, 0, { z: 1.2, x: 800, y: 700 })],
[5, 'Phấn gãy trong', (t, u) => banGo('#b38a60', '#9b744e') + g(`translate(960,470) rotate(-14) scale(3.2)`, g(`translate(${-46 - 8 * kep(u * 4)},0) rotate(-5)`, p('M-60,-20H44L34,-6L46,4L36,20H-60z', '#f6f4ee', L, 6)) + g(`translate(${50 + 8 * kep(u * 4)},4) rotate(7)`, p('M-46,-20H56V20H-54L-44,4L-56,-6z', '#f6f4ee', L, 6))) + gocToi],
[5, 'Anh đã bỏ', (t, u) => haiSo(t, 1, 'Việc đã bỏ', '53.000 đ/giờ', H(t, 5, 'mua lấy một', .2) || .01, 'Vay để mua', '21.000 đ/giờ', '#9be0ac', '#ffb8a6').replace(/font-size="130"/g, 'font-size="96"') + lan_(H(t, 5, 'để vay bốn', .2), chuTo('vay 400 triệu', 960, 760, 110, '#ffd36a'))],
// 5
[6, 'Chị Hiên đứng', (t, u) => NHA5(t, u, D('hien16', 1090, t, {}, { xoay: -.4, nhin: [-.5, .4], lo: .7 }, 1.27, 1035) + D('thai16', 720, t, { chan: 'an', tayT: [-50, -60], tayP: [60, -60] }, { nhin: [.1, .7], lo: .8 }, 1.36, 1090) + banBep(p('M480,800L520,772H930L960,800z', '#23262c', L, 7)), { dem: 1, may: 0 })],
[6, 'Con số ấy', (t, u) => HIE6('nha16d', t, u, { lo: .7, mieng: .1, nhin: [-.3, .5] })],
[6, 'Anh Thái nói', (t, u) => TA('nha16d', t, u, { lo: .8, nhin: [0, .7], ...N_(t) })],
[6, 'Ngày anh lái', (t, u) => bai16(t, u, D('k16b', 330, t, {}, { xoay: .5, nhin: [.6, 0], mieng: -.6 }, 1.2, 1035) + D('k16c', 640, t, {}, { xoay: .5, nhin: [.6, 0], mieng: -.5 }, 1.28, 1035) + G6(880, t, {}, { xoay: .5, mieng: -.9 }, .9, 1035), { taxi: 0 })],
[6, 'Giờ cả xóm', (t, u) => TA('nha16d', t, u, { lo: 1.2, mieng: .5, nhin: [0, .3], ...N_(t) }, { z: 1.46 })],
[6, 'Chị ngồi xuống', (t, u) => BAN5(t, u, { lo: .8 }, {})],
[6, 'Xóm người ta', (t, u) => HIE6('nha16d', t, u, { lo: .5, mieng: -.1, nhin: [-.4, 0], ...N_(t) })],
[6, 'Con mình thì', (t, u) => cua16(t, u, BAC6(960, t, {}, { mieng: .1, nhin: [-.6, 0] }))],
[6, 'Anh im lặng', (t, u) => BAN5(t, u, { lo: 1, mieng: .3 }, { ...N_(t) })],
[6, 'Em không tiếc', (t, u) => HIE6('nha16d', t, u, { lo: .9, mieng: .1, nhin: [-.3, .1], ...N_(t) }, { z: 1.46 })],
[6, 'Em chỉ sợ', (t, u) => man(t, 'toi', `<rect x="-240" y="-430" width="480" height="860" fill="#1c2a36"/>` + g('translate(0,-120)', canNV_o('thai16', 110)) + chu(0, 80, 'Anh Thái', 60, '#fff', 800, 'middle') + chu(0, 146, 'đang gọi...', 42, '#9fb4bf', 700, 'middle') + [[-100, '#d8402c'], [100, '#1f8a4c']].map(([a, m]) => `<circle cx="${a}" cy="280" r="${52 + 5 * Math.sin(t * 6)}" fill="${m}"/>`).join(''), { z: 1.14 + .05 * u })],
[6, 'mà không phải', (t, u) => HIE6('nha16d', t, u, { lo: 1.4, mieng: .5, nhin: [0, .1], ...N_(t) }, { z: 1.5 })],
[6, 'Hôm trên cầu', (t, u) => BAN5(t, u, { lo: 1, mieng: .2, nhin: [.4, .3] }, { lo: .8 })],
[6, 'Giờ thì anh', (t, u) => TA('nha16d', t, u, { lo: 1.3, nhin: [.3, .2], ...N_(t) })],
[6, 'Hai giây Bà', (t, u) => luoi + chuTo('2 giây', 480, 520, 150, '#ffb8a6') + chanDung('basen16', 1010, 450, 190) + sen16(1500, 380, 1.5)],
[6, 'Bó hoa sen', (t, u) => quay(960, 560, 1.05 + .05 * u, `<rect x="-200" y="-200" width="2400" height="1500" fill="#5d6f78"/>` + boSen(960, 400, 1.7, 6)) + gocToi],
[6, 'Kể tới đâu', (t, u) => BAN5(t, u, { lo: 1.2, mieng: .4, nhin: [.4, .2] }, { lo: 1.4, mieng: .4, mi: .3 }, { z: 1.2, x: 920, y: 640 }, { tayP: [190, -70] })],
// 6
[7, 'Ngày thứ năm', (t, u) => bai16(t, u, D('thai16', 900, t, { ...AN9 }, { xoay: .3, nhin: [.3, 0] }, 1.36, 1035), { taxi: 0, xe_: 0 })],
[7, 'Anh Thái ra', (t, u) => xuong16(t, u, D('thai16', 520, t, {}, { xoay: .4, nhin: [.6, .1] }, 1.36, 1035), { mop: 0 })],
[7, 'Cửa mới đèn', (t, u) => luoi + oto16(960, 860, 1.6) + p(`M${520 + 900 * u},250l-90,560`, 'none', '#fff', 26, 'opacity=".45"') + gocToi],
[7, 'Anh vừa nổ', (t, u) => xe16(t, u, { nhin: [.5, .4] }, { dung: 1, dt_: 2 })],
[7, 'Có khách gần', (t, u) => cuoc16(t, u, { gio: '13:20', don: 'Cách 300 mét', den: 'Bến xe', tien_: '64.000 đ', nen: 'luc' })],
[7, 'Ngón tay anh', (t, u) => ngapNut6(t, u, 'thai16', 'NHẬN CUỐC', '#e8743b')],
[7, 'Rồi anh nhìn', (t, u) => TA('xe16', t, u, { nhin: [.7, .4], lo: .6 })],
[7, 'Bông sen của', (t, u) => quay(960, 540, 1.05 + .06 * u, `<rect x="-200" y="-200" width="2400" height="1500" fill="#a98a62"/>` + hop(160, 90, 1600, 960, '#b8986e', 90, 12) + [420, 960, 1500].map(a => p(`M${a},110V1030`, 'none', '#9c7d56', 8)).join('') + g('translate(1120,430) rotate(68)', sen16(0, 0, 1.9, 1))) + gocToi],
[7, 'Anh tắt máy', (t, u) => tatDt6(t, u, 'thai16', 'Có khách')],
[7, 'Trong xe yên', (t, u) => TA('xe16', t, u, { nhin: [0, -.1], lo: .3, mi: .1, mieng: -.1 })],
[7, 'Anh lái về', (t, u) => duong16(t, u, { x0: 500, x1: 1200 })],
[7, 'đi bộ vào', (t, u) => cua16(t, u, DIBO('thai16', 300 + 460 * u, t, {}, { xoay: .5 }, 1.3, 1035))],
[7, 'Hai giờ chiều', (t, u) => khau16(t, u, { nhin: [-.6, -.1], mi: 0, lo: .5, mieng: .2 }, D('thai16', 560, t, {}, { xoay: .4, nhin: [.5, .2] }, 1.36, 1035), { xap_: 5, tranh: 1, khau: 0 })],
[7, 'Anh đặt chìa', (t, u) => quay(960, 560, 1.05 + .05 * u, R9 + '1700" fill="#d9c49a"/>' + aoMuaXap(700, 1060, 4, 2.2) + aoMuaXap(1300, 1060, 4, 2.2) + g(`translate(1000,${700 - 160 * (1 - kep(u * 2.4))})`, `<circle cx="-70" r="52" fill="none" stroke="${L}" stroke-width="26"/><circle cx="-70" r="52" fill="none" stroke="#c9d3d7" stroke-width="12"/>` + hop(-20, -60, 210, 120, '#2b3238', 34, 10) + `<circle cx="60" r="24" fill="#c9d3d7"/>`)) + gocToi],
[7, 'Bán xe đi', (t, u) => TA('nha16', t, u, { mieng: -.5, lo: .2, nhin: [.3, .1], ...N_(t) }, { z: 1.46 })],
];
const TAP = taoTap({ so: 5, ten: 'Năm ngày ở nhà', tenTap: 'NGHỈ LÀ LỖ · TẬP 5', moTen: 'Anh Thái', CANH, ket: ['HẾT TẬP 5', 'TẬP 6: GHẾ SAU'], GHEP2: ['bức tranh', 'ngôi nhà', 'ô tô', 'con bé', 'bình thường', 'chạy khách', 'mười sáu tiếng', 'ngủ gật', 'lan can', 'lan can cầu', 'năm ngày', 'một năm rưỡi', 'ngày thứ nhất', 'ngày thứ ba', 'ngày thứ năm', 'đêm thứ tư', 'trở mình', 'máy khâu', 'đồng hồ', 'mười hai giờ', 'bóng đèn', 'áo mưa', 'ngang ngực', 'gia công', 'tháng tư', 'ngân hàng', 'tăng lãi', 'tài khoản', 'cô giáo', 'ngập ngừng', 'dây giày', 'lễ phép', 'hai tay', 'ở lại', 'nhận xét', 'tài xế', 'mẩu phấn', 'mảnh vải', 'mười một triệu', 'mười triệu', 'hai mươi mốt', 'một giờ', 'chở gạch', 'làm thuê', 'bốn trăm triệu', 'chị Hiên', 'anh Thái', 'cả xóm', 'im lặng', 'một đêm nào đó', 'bà cụ', 'hoa sen', 'quệt nhẹ', 'nắm tay', 'bóng loáng', 'nổ máy', 'điện thoại', 'ba trăm mét', 'thói quen', 'ghế bên', 'bông sen', 'màn hình', 'yên tĩnh', 'lạ thường', 'hai giờ chiều', 'chìa khóa', 'bán xe'] });
const TIENG = [];
const khung = TAP.khung, HET = TAP.HET;
