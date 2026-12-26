// Nghỉ là lỗ, tập 6: Ghế sau
const toGia = (x, y, k = 1, r = -3) => g(`translate(${x},${y}) rotate(${r}) scale(${k})`, hop(-250, -120, 500, 240, '#fffdf4', 4, 9) + chu(0, -30, 'BÁN XE', 84, '#c8402c', 800, 'middle') + chu(0, 66, '340 TRIỆU', 80, DEN, 800, 'middle'));
const bai6 = (t, u, nd = '', o = {}) => bai16(t, u, [180, 620, 1060, 1500].map((a, i) => oto16(a + 60, 940, .7, 0, { m: ['#f4f6f7', '#d9c25a', '#6f8fae', '#c65a4a'][i] }) + g(`translate(${a + 84},842)`, `<circle r="15" fill="#e8743b" stroke="${L}" stroke-width="4"/>`)).join('') + nd, { n: 5, taxi: 0, xe_: 0, ...o }).replace('GỬI Ô TÔ', 'XE CŨ');
const QT6 = (t, u, a = {}, b = {}) => bai6(t, u, D('thai16', 760, t, {}, { xoay: .4, nhin: [.5, .1], ...a }, 1.36, 1045) + D('quang16', 1140, t, {}, { xoay: -.4, nhin: [-.5, .1], ...b }, 1.28, 1045));
const VC6 = (t, u, a = {}, b = {}, o = {}) => haiVC(t, u, a, b, '', { dem: 1, tranh: 1, ...o });
const GS6 = (t, u, d = {}, o = {}, z = 1.15) => quay(960, 640, z + .05 * u, R9 + '1700" fill="#d5cbb4"/>' + hop(1180, -60, 640, 420, '#6b5a48', 60, 12) + hop(1200, -40, 600, 380, '#f6c08a', 50, 8) + hop(60, 380, 1800, 900, '#b39367', 70, 12) + p('M960,400V1200', 'none', '#8f724c', 9) + G6(960, t, { chan: 'an', ...o }, { ...d }, 1.45, 1180) + p('M1060,640L860,1010', 'none', L, 34) + p('M1060,640L860,1010', 'none', '#5b6468', 21) + (o.tren || '')) + gocToi;
const to10 = (x, y, k = 1, r = 0) => g(`translate(${x},${y}) rotate(${r}) scale(${k})`, hop(-120, -56, 240, 112, '#e2cf8e', 6, 7, '#7a6a34') + chu(0, 22, '10.000', 62, '#6a5a24', 800, 'middle'));
const BIEN6 = (t, u, nd, o = {}) => bien16(t, u, nd, o);
const NO6 = { vat: [-46, 46].map(a => p(`M${a},-206l-26,-15v30zM${a},-206l26,-15v30z`, '#fff3b0', L, 4)).join('') };
const NAM6 = (t, d = {}) => g('translate(1000,985) rotate(-86) scale(1.24)', nguoi('thai16v', { tayT: [-60, -30], tayP: [60, -30], dau: { mi: 1, mieng: -.4, ...d } }));
const XM6 = (t, u, d = {}, o = {}, z = 1.04, x = 960, y = 640) => { const W = 2520, s = -((t * 130) % W); return quay(x, y, z + .05 * u, S_('#f6c79a', '#fdeccb', g(`translate(${s.toFixed(1)},0)`, [...Array(12)].map((_, i) => hop(-420 + i * 420, 340 + 60 * (i % 2), 330, 520, ['#e3b98a', '#cfd8c2', '#d9c0b4'][i % 3], 4, 8) + hop(-350 + i * 420, 470 + 60 * (i % 2), 90, 100, '#f7e6b8', 3, 6) + hop(-220 + i * 420, 470 + 60 * (i % 2), 90, 100, '#f7e6b8', 3, 6) + hop(-70 + i * 420, 640, 24, 210, '#8a6a4a', 0, 6) + `<circle cx="${-58 + i * 420}" cy="580" r="92" fill="#8fb070" stroke="${L}" stroke-width="8"/>`).join('')) + p('M-500,840H2500V1700H-500z', '#8b9298', L, 8) + p('M-500,985H2500', 'none', '#f3eed8', 9, `stroke-dasharray="120 90" stroke-dashoffset="${(t * 260 % 210).toFixed(0)}"`)) + xm16(960, 1000, 1.02, t, o)) + gocToi; };
const NOI_ = [[/phongN\('(\w+)'/, 'pho'], [/(bai16|cua16|SAU2)[\s\S]*dem: 1|COGAO/, 'dem'], [/bai16|SAU2|cua16/, 'pho'], [/dem: 0/, 'nha16'], [/HAI1|TOI2|VC6|KH5|BAN5|(khau16|nha16|NHA5)[\s\S]*dem: 1/, 'nha16d'], [/khau16|nha16|NHA5/, 'nha16'], [/QT6/, 'pho'], [/show16|SHOW1/, 'congso'], [/kho16/, 'xuong'], [/sk16/, 'tiec'], [/hLang16|VIEN3|vien11/, 'congso']];
const CANH = [
[1, 'Có một chiếc', (t, u) => bai16(t, u, toGia(1460, 800, .42, 0), { taxi: 0 })],
[1, 'Bán xe ba', (t, u) => luoi + toGia(960, 440, 2 + .08 * u)],
[1, 'Mười tám tháng', (t, u) => haiSo(t, 1, '18 tháng trước', '500 triệu', 1, 'Bây giờ', '340 triệu', KEM, '#ffb8a6')],
[1, 'Từ đó tới', (t, u) => soChay6(t, u, 'đã chạy hơn', 0, 100000, { dv: ' km' })],
[1, 'Nhưng nó còn', (t, u) => luoi + oto16(560 + 260 * u, 760, .9, t * 340) + chuTo('một chuyến nữa', 960, 330, 130, '#ffd36a')],
[1, 'Chuyến này đã', (t, u) => GO('nha16', t, u, { mieng: -.6, nhin: [.3, -.4] })],
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Anh Thái vay')), 1],
[2, 'Anh Thái vay', (t, u) => luoi + chanDung('thai16', 560, 460, 210, { lo: .4 }) + chu(1290, 340, 'vay mua ô tô', 64, KEM, 700, 'middle') + chuTo('400 triệu', 1290, 530, 170, '#ffb8a6')],
[2, 'Càng chạy càng', (t, u) => TAM6('xe16', t, u, { mi: .5, lo: .4 })],
[2, 'tới khi ngủ', (t, u) => cau16(t, u, { x0: 1100, x1: 1100, lech: -5, dam: 1, chay: 0 })],
[2, 'Bây giờ anh', (t, u) => bai16(t, u, D('thai16', 860, t, {}, { lo: .3 }, 1.36, 1035), { taxi: 0 })],
[2, 'Và anh còn', (t, u) => cua16(t, u, G6(960, t, { ...BOI, tayT: [-60, -70], tayP: [60, -70], gT: 1, gP: -1, vat: BOI.vat + g('translate(0,-50) scale(.6)', phao16(0, 0)) }, { mieng: -.3 }, .95, 1000, 'gao16b'))],
// 2
[3, 'Người đầu tiên', (t, u) => QUG6('show16', t, u, { mieng: -.2 })],
[3, 'Quang dẫn anh', (t, u) => bai6(t, u, DIBO('quang16', 960 + 260 * u, t, {}, {}, 1.28, 1045) + DIBO('thai16', 600 + 260 * u, t, {}, {}, 1.36, 1045))],
[3, 'Ở đó có', (t, u) => bai6(t, u, '', { z: 1.12, y: 760 })],
[3, 'xe nào cũng có', (t, u) => luoi + oto16(960, 860, 2.1) + g(`translate(1130,470) scale(${1.1 + .1 * u})`, `<circle r="62" fill="#e8743b" stroke="${L}" stroke-width="10"/>` + p('M-28,8L-6,28L30,-22', 'none', '#fff', 14))],
[3, 'Quang nói nhỏ', (t, u) => QT6(t, u, {}, { ...N_(t), lo: .5 })],
[3, 'Năm ngoái em', (t, u) => haiSo(t, 1, 'Bán cho người chạy xe', '70 xe', H(t, 3, 'Hai mươi chín', .2) || .01, 'Đã quay về đây', '29 xe', KEM, '#ffb8a6')],
[3, 'Anh Thái hỏi', (t, u) => TA('bai16', t, u, { lo: .8, ...N_(t), nhin: [.4, 0] })],
[3, 'Quang nhìn xuống', (t, u) => QUG6('bai16', t, u, { lo: .8, mieng: .1, nhin: [0, .7] })],
[3, 'Em nói ba', (t, u) => QUG6('bai16', t, u, { lo: .9, nhin: [-.2, .4], ...N_(t) }, { z: 1.46 })],
[3, 'Chỉ là anh', (t, u) => QT6(t, u, { lo: .5 }, { lo: .8, ...N_(t), nhin: [-.3, .4] })],
[3, 'Anh Thái cũng', (t, u) => TA('bai16', t, u, { lo: .7, mieng: .1, nhin: [0, .4] })],
[3, 'Hôm ấy vợ', (t, u) => haiVC(t, u, { mieng: -.9 }, { ...N_(t), lo: .5 }, '', { dem: 1 }) + `<rect width="1920" height="1080" fill="#e8c48a" opacity=".22"/>`],
[3, 'Chính anh là', (t, u) => TA('bai16', t, u, { lo: 1.1, mieng: .3, nhin: [0, .3] }, { z: 1.48 })],
// 3
[4, 'Có người trả', (t, u) => bai16(t, u, D('k16c', 700, t, {}, { xoay: .4, nhin: [.6, .1], mieng: -.3 }, 1.3, 1035) + D('thai16', 1010, t, {}, { xoay: -.3, nhin: [-.5, 0] }, 1.36, 1035), { taxi: 0 })],
[4, 'Người ấy mua', (t, u) => mat('k16c', 'bai16', t, u, { mieng: -.4, ...N_(t) })],
[4, 'Hẹn thứ hai', (t, u) => bang9([['Bán được', '340 triệu', 1, '#9be0ac'], ['Hẹn ở ngân hàng', 'thứ hai', 1]], 330)],
[4, 'Chị Hiên tính', (t, u) => VC6(t, u, { nhin: [.4, .4] }, { nhin: [-.1, .7] }, { may: 0 })],
[4, 'Bán được ba', (t, u) => vai16(t, u, [['Bán xe', '340 triệu', 1], ['Trả ngân hàng', '− 325 triệu', H(t, 4, 'Trả ngân hàng', .2), '#ffb8a6'], ['Phí trả trước hạn', '− 10 triệu', H(t, 4, 'Phí trả nợ', .2), '#ffb8a6'], ['Còn', '5 triệu', H(t, 4, 'Còn năm triệu', .2), '#ffd36a']])],
[4, 'Mười năm để', (t, u) => haiSo(t, 1, 'Để dành 10 năm', '150 triệu', H(t, 4, 'Một năm rưỡi', .2) || .01, 'Sau 1 năm rưỡi', '5 triệu', KEM, '#ffb8a6')],
[4, 'Hai vợ chồng', (t, u) => VC6(t, u, { nhin: [.2, .7], lo: 1, mieng: .3 }, { nhin: [-.2, .7], lo: .9, mieng: .2 })],
[4, 'Rồi chị Hiên', (t, u) => vai16(t, u, [['Còn', '5 triệu', Math.max(.01, 1 - kep(u * 1.6)), '#ffd36a']]) + g(`translate(${500 + 1100 * kep(u * 1.6)},${470 + 60 * Math.sin(u * 14)}) rotate(-20)`, p('M-90,-60Q0,-90 90,-50L110,60Q0,96 -100,60z', '#e6b48c', L, 10) + p('M80,-50Q240,-70 420,10L400,130Q240,70 100,60z', '#e6b48c', L, 10) + p('M-90,-20H-20M-96,14H-24', 'none', '#b97f5a', 6))],
[4, 'Hết nợ rồi', (t, u) => HIE6('nha16d', t, u, { mieng: -.6, lo: .1, nhin: [-.4, 0], ...N_(t) })],
[4, 'Tối nay anh', (t, u) => VC6(t, u, { mieng: -.4, lo: .3 }, { mieng: -.6, ...N_(t) })],
// 4
[5, 'Thứ hai mới', (t, u) => luoi + lan_(1, hop(500, 190, 920, 600, '#fffaf0', 24, 14) + hop(500, 190, 920, 170, '#d8402c', 24, 14) + chu(960, 312, 'CÒN MỘT NGÀY', 92, '#fff', 800, 'middle') + chu(960, 620, 'Chủ nhật', 190, DEN, 800, 'middle'))],
[5, 'Năm giờ sáng', (t, u) => bai16(t, u, D('thai16m', 960, t, {}, { lo: .4 }, 1.36, 1035), { dem: 1 })],
[5, 'Hôm nay anh', (t, u) => cua16(t, u, BE16(t, 860, { mieng: -.4 }, { mi: .9, mieng: 0 }, 'thai16v', 'gao16'), { dem: 1 })],
[5, 'Con bé còn', (t, u) => GO('nha16d', t, u, { mi: .8, mieng: .1 }, { goc: 8 })],
[5, 'Nhưng thấy cửa', (t, u) => GO('nha16', t, u, { mi: 0, mieng: -.9, nhin: [.4, 0] })],
[5, 'Nó trèo vào', (t, u) => GS6(t, u, { mieng: -.6 })],
[5, 'Rồi nó mở', (t, u) => quay(960, 540, 1.05 + .05 * u, R9 + '1700" fill="#b39367"/>' + p('M960,-200V1300', 'none', '#8f724c', 9) + to10(960, 480 - 170 * kep(u * 1.8), 2.2, -4) + viNho(960, 640, 2.8)) + gocToi],
[5, 'Anh Thái hỏi', (t, u) => TAV('xe16', t, u, { mieng: -.2, nhin: [.4, .1], ...N_(t) })],
[5, 'Con trả tiền', (t, u) => GS6(t, u, { mieng: -.4, nhin: [-.2, -.2], ...N_(t) }, { tayP: [104, -150], gP: 1, tren: to10(1190, 622, .8, -8) })],
[5, 'Hôm trước đi', (t, u) => GO('xe16', t, u, { mieng: -.2, nhin: [-.2, -.2], ...N_(t) })],
[5, 'Anh Thái quay', (t, u) => TAV('xe16', t, u, { nhin: [-.8, 0], xoay: -.4, lo: 1.5, mieng: .5, mi: .3 })],
[5, 'Rồi anh cầm', (t, u) => tatDt6(t, u, 'thai16', 'Tài xế')],
[5, 'Anh gấp tờ', (t, u) => quay(960, 540, 1.05 + .05 * u, R9 + '1700" fill="#b39367"/>' + p('M960,-200V1300', 'none', '#8f724c', 9) + g(`translate(0,${330 * kep(u * 1.6)})`, g('translate(960,300) scale(2)', hop(-70, -50, 140, 100, '#e2cf8e', 6, 7, '#7a6a34') + p('M0,-46V46', 'none', '#7a6a34', 5))) + viNho(960, 640, 2.8)) + gocToi],
[5, 'Xe này hôm', (t, u) => TAV('xe16', t, u, { mieng: -.4, nhin: [.4, .1], ...N_(t) }, { z: 1.46 })],
[5, 'Hôm nay chở', (t, u) => luoi + chanDung('gao16', 960, 420, 250, { mieng: -1, mi: .1 }) + chuTo('Hôm nay chở con', 960, 830, 120, '#ffd36a')],
// 5
[6, 'Một trăm hai', (t, u) => ngoaiDuong(t, u, oto16(500 + 900 * u, 960, 1.05, t * 500))],
[6, 'Cứ thấy cái', (t, u) => xe16(t, u, { mieng: -.5 }, { ai: 'thai16v', dt_: 3, sau: [['hien16b', 1140, .74, { mieng: -.5 }], ['gao16b', 1450, .7, { mieng: -.7, ...N_(t) }]] })],
[6, 'Tới nơi con', (t, u) => LUNG1(t, u, BIEN6(t, u, ''), 'gao16b', '', { x: 960, y: 820, z: 1 })],
[6, 'Bộ đồ bơi', (t, u) => BIEN6(t, u, G6(900, t, NO6, { mieng: -.2, nhin: [.4, 0] }, 1, 1000, 'gao16b'), { z: 1.5, x: 900, y: 760 })],
[6, 'Nó nhìn ra', (t, u) => GOB('bien16', t, u, { mi: 0, mieng: .1, nhin: [.5, -.1], ...N_(t) })],
[6, 'Sao nó không', (t, u) => BIEN6(t, u, '', { z: 1.16, y: 470 })],
[6, 'Nó chạy ra', (t, u) => BIEN6(t, u, MADI(960 + 320 * Math.sin(u * 6.28), t * 1.6, { ...NO6, tayT: [-130, -150], tayP: [130, -150], gT: -1, gP: 1 }, { mieng: .9, mom: 1 }, .95, 1000, 'gao16b'))],
[6, 'Chị Hiên xắn', (t, u) => BIEN6(t, u, D('hien16b', 760, t, { tayP: [70, -20], vat: g('translate(80,0) scale(.5)', hop(-60, 0, 120, 40, '#c8503c', 18, 9)) }, { mieng: -1 }, 1.27, 1000) + G6(1180, t, { ...NO6, tayT: [-130, -170], tayP: [130, -170], gT: -1, gP: 1 }, { mieng: -1 }, .92, 1000, 'gao16b'))],
[6, 'Lâu lắm rồi', (t, u) => HNB('bien16', t, u, { mieng: -1.1, mi: .3 })],
[6, 'Anh Thái nằm', (t, u) => BIEN6(t, u, NAM6(t, { mi: .1, nhin: [0, -.4] }), { z: 1.12, y: 700 })],
[6, 'Hôm ấy cái', (t, u) => dongHo16(t, u, '360.000 đ', 'vẫn đủ một ngày')],
[6, 'Nhưng trong đầu', (t, u) => dongHo16(t, u, 'đứng im', '', 1)],
[6, 'Anh ngủ một', (t, u) => BIEN6(t, u, '') + chanDung('thai16v', 960, 470, 260, { mi: 1, mieng: -.3 })],
[6, 'Lúc anh mở', (t, u) => BIEN6(t, u, NAM6(t, { mi: .15 }) + G6(470, t, { dai: 60, chanT: [-34, 112], chanP: [34, 112], ...NO6, tayP: [128, -30], gP: 1 }, { nhin: [.4, .5], mieng: -.6 }, .95, 960, 'gao16b') + g('translate(668,752) rotate(14)', p('M-120,20Q0,-30 120,20Q0,50 -120,20zM-60,6Q-54,-66 0,-66T60,6Q0,24 -60,6z', '#f0d79a', L, 8)))],
// 6
[7, 'Sáng thứ hai', (t, u) => bai16(t, u, D('thai16', 700, t, { tayP: [104, -86], gP: 1, vat: g('translate(112,-96) scale(.34)', hop(-20, -60, 160, 120, '#2b3238', 34, 14)) }, { xoay: .4, nhin: [.5, .1], mieng: -.3 }, 1.36, 1035) + D('k16c', 1040, t, {}, { xoay: -.4, nhin: [-.5, .1], mieng: -.5 }, 1.3, 1035), { taxi: 0 })],
[7, 'Người mua lái', (t, u) => duong16(t, u, { x0: 700, x1: 1900 })],
[7, 'Gạo vẫy tay', (t, u) => cua16(t, u, D('thai16', 700, t, {}, { xoay: .4, nhin: [.6, 0], mieng: -.2 }, 1.36, 1035) + G6(1040, t, { tayP: [110 + 20 * Math.sin(t * 9), -260], gP: 1 }, { mieng: -.7, nhin: [.6, 0] }, .95, 1035))],
[7, 'Chiều anh tới', (t, u) => kho16(t, u, D('thai16', 420, t, {}, { xoay: .4, nhin: [.5, .2], lo: .4 }, 1.34, 1035) + D('toai16', 760, t, { tayT: [-96, -80], gT: -1, vat: hop(-160, -116, 100, 72, '#f3ead0', 4, 5) }, { xoay: -.4, nhin: [-.5, .2] }, 1.32, 1035))],
[7, 'Lương thì vẫn', (t, u) => TO('kho16', t, u, { mieng: -.2, ...N_(t) })],
[7, 'Cuối năm con', (t, u) => sk16(t, u, G6(960, t, {}, { mieng: -.8 }, 1, 1000, 'gao16b') + luaDoi(960, 420, 1))],
[7, 'Mỗi sáng chú', (t, u) => bai16(t, u, D('sau16', 760, t, { chanT: [-150 + 30 * Math.sin(t * 5), 190], cT: 1 }, { xoay: -.4, nhin: [-.6, .5] }, 1.3, 1035), { xe_: 0 })],
[7, 'Chú rót cho', (t, u) => bai16(t, u, D('sau16', 760, t, {}, { xoay: .3, nhin: [.5, .1], mieng: -.7, ...N_(t) }, 1.3, 1035) + D('thai16', 1140, t, { tayT: [-34, -96], gT: 1, vat: g('translate(-40,-110) scale(.42)', p('M-70,-60H70L54,40H-54z', '#c9d3d7', L, 12) + p('M-60,-54H60', 'none', '#a9742c', 14)) }, { xoay: -.3, nhin: [-.5, .1], mieng: -.6 }, 1.36, 1035), { xe_: 0 })],
[7, 'Năm giờ chiều', (t, u) => truong9(t, u, D('thai16', 760, t, {}, { xoay: .3, nhin: [.5, .1], mieng: -.5 }, 1.32, 1035) + MADI(1260 - 220 * u, t, {}, { mieng: -.9 }, .9, 1035, 'gao16'), 0)],
[7, 'Lần này cô', (t, u) => CG16('nha16', t, u, { mieng: -.6 })],
[7, 'Gạo ngồi phía', (t, u) => XM6(t, u)],
[7, 'Từ trường về', (t, u) => luoi + chu(960, 330, 'từ trường về nhà', 70, KEM, 700, 'middle') + chuTo('15 phút', 960, 560, 200, '#ffd36a')],
[7, 'Đi được nửa', (t, u) => GO('pho', t, u, { mi: .5, mieng: -.3, nhin: [-.3, 0], mu: '#ffd35c' }, { goc: 9 })],
[7, 'Bố ơi đi', (t, u) => luoi + chanDung('gao16', 560, 470, 230, { mi: .3, mieng: -.4 }) + chuTo('“Đi chậm thôi”', 1310, 510, 105, '#ffd36a')],
[7, 'Con chưa muốn', (t, u) => XM6(t, u, {}, { dau_: { mi: .7 } }, 1.02)],
];
const TAP = taoTap({ so: 6, ten: 'Ghế sau', tenTap: 'NGHỈ LÀ LỖ · TẬP 6', moTen: 'Anh Thái', CANH, ket: ['HẾT CHUYỆN', 'NGHỈ LÀ LỖ'], GHEP2: ['ô tô', 'tờ giấy', 'ba trăm bốn mươi triệu', 'năm trăm triệu', 'mười tám tháng', 'một trăm nghìn', 'cây số', 'chạy khách', 'bốn trăm triệu', 'ngủ gật', 'con gái', 'ra biển', 'phía sau', 'vết dán', 'ứng dụng', 'bảy mươi xe', 'hai mươi chín', 'ba mươi triệu', 'nói nhỏ', 'anh Thái', 'chị Hiên', 'bố mẹ', 'khám bệnh', 'ngân hàng', 'thứ hai', 'tiền gốc', 'trả nợ', 'trước hạn', 'mười triệu', 'năm triệu', 'để dành', 'một năm rưỡi', 'vợ chồng', 'vệt phấn', 'hết nợ', 'chủ nhật', 'năm giờ sáng', 'ngái ngủ', 'ghế sau', 'dây an toàn', 'ngay ngắn', 'cái ví', 'mười nghìn', 'đi viện', 'cửa kính', 'điện thoại', 'tờ tiền', 'cái hồ', 'đồ bơi', 'bộ đồ bơi vàng', 'cái nơ', 'bờ bên kia', 'xắn quần', 'xách dép', 'thành tiếng', 'đồng hồ', 'tiếng sóng', 'cái mũ', 'che nắng', 'chìa khóa', 'vẫy tay', 'kho gạch', 'ông Toại', 'quyển sổ', 'văn nghệ', 'chú Sáu', 'cái lốp', 'nắp trà', 'năm giờ chiều', 'xe máy', 'cô giáo', 'ôm bụng', 'mười lăm phút', 'nửa đường', 'lưng áo', 'con bé'] });
const TIENG = [];
const khung = TAP.khung, HET = TAP.HET;
