// Nghỉ là lỗ, tập 4: Hai giây
const CAI4 = (t, u, a = {}, b = {}, o = {}, oa = {}, ob = {}) => haiVC(t, u, a, b, '', { dem: 1, ta: 'thai16m', ...o }, oa, ob);
const khanUot = (x, y, k = 1) => g(`translate(${x},${y}) rotate(-6) scale(${k})`, hop(-150, -84, 300, 168, '#f4f7f7', 14, 8) + p('M-150,-20H150M-150,34H150', 'none', '#d9e2e4', 5) + [-118, -96, 96, 118].map(a => p(`M${a},-80V80`, 'none', '#5fa8c4', 9)).join('') + p('M-150,34Q0,50 150,34V70Q150,84 136,84H-136Q-150,84 -150,70z', '#e3ebec', L, 7) + [[-90, 120], [10, 134], [96, 116]].map(([a, b]) => p(`M${a},${b}q-12,18 0,26q12,-8 0,-26z`, '#8fd0e6', L, 4)).join(''));
const dongLai = (t, u, dm = {}, o = {}) => xe16(t, u, { nhin: [0, .1], ...dm }, { ai: 'thai16m', dem: 1, ...o });
const SAU4 = (t, u, a = {}, b = {}) => bai16(t, u, D('sau16', 760, t, {}, { xoay: .3, nhin: [.5, .1], ...a }, 1.3, 1035) + D('thai16m', 1140, t, {}, { xoay: -.3, nhin: [-.5, .1], ...b }, 1.36, 1035), { xe_: 0 });
const senRoi = [[-520, 120, 40], [-240, 210, -30], [220, 190, 70], [520, 130, -50], [40, 240, 100]].map(([a, b, r]) => g(`translate(${a},${b}) rotate(${r})`, sen16(0, 0, .75))).join('');
const nenGhe = `<rect x="-200" y="-200" width="2400" height="1500" fill="#5d6f78"/>` + [0, 1, 2, 3].map(i => p(`M${200 + i * 520},-200V1300`, 'none', '#4d5e67', 14)).join('');
const HOA4 = (t, u, k = 1) => quay(960, 560, 1.06 + .05 * u, nenGhe + g('translate(960,440)', senRoi + (k ? sen16(-60, -60, 1.1) : ''))) + gocToi;
const NOI_ = [[/phongN\('(\w+)'/, 'pho'], [/(bai16|cua16|SAU2)[\s\S]*dem: 1|COGAO/, 'dem'], [/bai16|SAU2|cua16/, 'pho'], [/dem: 0/, 'nha16'], [/HAI1|TOI2|VC6|KH5|BAN5|(khau16|nha16|NHA5)[\s\S]*dem: 1/, 'nha16d'], [/khau16|nha16|NHA5/, 'nha16'], [/QT6/, 'congso'], [/show16|SHOW1/, 'congso'], [/kho16/, 'xuong'], [/sk16/, 'tiec'], [/hLang16|VIEN3|vien11/, 'congso']];
const CANH = [
[1, 'Bốn giờ năm', (t, u) => cau16(t, u, { x0: 200, x1: 700 })],
[1, 'Chiếc ô tô', (t, u) => quay(960, 540, 1.02 + .05 * u, S_('#22304a', '#4a4258', p('M-500,820H2500V1500H-500z', '#2b333c', L, 10) + [0, 1, 2, 3, 4].map(i => hop(((i * 620 - t * 900) % 3100 + 3100) % 3100 - 500, 960, 260, 22, '#e8dfc0', 6, 0)).join(''))) + oto16(960, 900, 1.35, t * 340, { den: 1 }) + gocToi],
[1, 'Người lái xe', (t, u) => dongLai(t, u, { mi: .55, lo: .3 }, { sau: [['basen16', 1220, .74]] })],
[1, 'Nhưng hai mắt', (t, u) => TAM6('xe16d', t, u, { mi: 1, lo: 0, mieng: 0 })],
[1, 'Và ghế sau', (t, u) => BSE6('xe16d', t, u, { nhin: [-.5, 0], lo: .4 })],
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Người ngủ gật')), 1],
[2, 'Người ngủ gật', (t, u) => bai16(t, u, D('thai16m', 960, t, {}, {}, 1.36, 1035))],
[2, 'Để biết vì', (t, u) => LUNG1(t, u, phongN('dem', 9, t), 'thai16', '', { x: 1180, y: 780, z: 1.25 })],
[2, 'thì quay lại', (t, u) => haiSo(t, 1, 'Quay lại', 'tháng 4', H(t, 2, 'lúc anh nhận', .2) || .01, 'Có tin nhắn của', 'ngân hàng', KEM, '#ffb8a6')],
// 2
[3, 'Tin nhắn báo', (t, u) => nh9(t, u, [[-60, ['Số tiền phải trả', 'kỳ tháng 4'], 1, '#fff', DEN, 42]], { so: H(t, 3, 'Chín triệu một', .2) ? '9.100.000 đ' : '' })],
[3, 'Anh Thái tưởng', (t, u) => TA('bai16', t, u, { mi: 0, lo: .8, mieng: .3, nhin: [0, .5] })],
[3, 'Mọi tháng chỉ', (t, u) => haiSo(t, 1, 'Mọi tháng', '7,2 triệu', 1, 'Tháng này', '9,1 triệu', KEM, '#ffb8a6')],
[3, 'Anh gọi lên', (t, u) => bai16(t, u, D('thai16', 900, t, { ...AN9 }, { xoay: .3, nhin: [.3, -.1], lo: .7, ...N_(t) }, 1.36, 1035))],
[3, 'Người ta giải', (t, u) => TA('bai16', t, u, { lo: .8, mieng: .1, nhin: [.3, -.2] })],
[3, 'Lãi chín phần', (t, u) => haiSo(t, 1, 'Năm đầu', '9%', H(t, 3, 'Bây giờ là', .2) || .01, 'Bây giờ', '17%', '#9be0ac', '#ffb8a6')],
[3, 'Trong hợp đồng', (t, u) => TA('bai16', t, u, { lo: 1.1, mieng: .4, nhin: [0, 0] }, { z: 1.46 })],
[3, 'Anh lôi hợp', (t, u) => hopDong(t, u, { tieu: 'HỢP ĐỒNG VAY MUA XE', dong: [['Năm đầu', '9%', H(t, 3, 'Có thật', .2)], ['Từ năm sau', 'theo thị trường', H(t, 3, 'Có thật', .3)]], trang: 'trang 11 / 14' })],
[3, 'Chị Hiên cộng', (t, u) => khau16(t, u, { mieng: .2, lo: .8 }, '', { dem: 1, z: 1.3, x: 1250, y: 620, khau: 0 })],
[3, 'Mỗi ngày cái', (t, u) => dongHo16(t, u, H(t, 3, 'Nó ăn ba', .2) ? '360.000 đ' : '300.000 đ', 'mỗi ngày')],
// 3
[4, 'Mà khách thì', (t, u) => bai16(t, u, '', { taxi: 0, xe_: 1 })],
[4, 'Hồi trước cả', (t, u) => haiSo(t, 1, 'Hồi trước', '4 xe', H(t, 4, 'Giờ là mười', .2) || .01, 'Giờ', '11 xe', KEM, '#ffb8a6')],
[4, 'Có những người', (t, u) => quangCao(t, u)],
[4, 'Muốn được bằng', (t, u) => dongHo16(t, u, '16 tiếng', 'mỗi ngày')],
[4, 'anh phải chạy', (t, u) => haiSo(t, 1, 'Năm ngoái', '14 tiếng', 1, 'Bây giờ', '16 tiếng', KEM, '#ffb8a6')],
[4, 'Một đêm chị', (t, u) => CAI4(t, u, {}, { lo: .8, ...N_(t) })],
[4, 'Anh Thái gắt', (t, u) => TAM6('nha16d', t, u, { gian: 1, lo: 0, mieng: .8 })],
[4, 'Bán thì được', (t, u) => TAM6('nha16d', t, u, { gian: .8, lo: .2, ...N_(t) }, { z: 1.46 })],
[4, 'Một trăm năm', (t, u) => bang9([['Để dành 10 năm', '150 triệu', 1], ['Bán bây giờ', 'mất trắng', H(t, 4, 'bán bây giờ', .2), '#ffb8a6']], 330)],
[4, 'Em muốn mất', (t, u) => TAM6('nha16d', t, u, { gian: .9, lo: .3, ...N_(t) })],
[4, 'Chị bảo em', (t, u) => HIE6('nha16d', t, u, { lo: .9, ...N_(t), mieng: .1 })],
[4, 'Anh không trả', (t, u) => nha16(t, u, D('hien16', 1080, t, {}, { xoay: -.6, nhin: [-.7, 0], lo: 1 }, 1.27, 1035) + DIBO('thai16m', 700 - 460 * u, t, {}, { xoay: -.8, gian: .5 }, 1.36, 1035), { dem: 1 })],
[4, 'Mười một rưỡi', (t, u) => bai16(t, u, D('thai16m', 960, t, {}, { xoay: .4, nhin: [.5, 0], gian: .3 }, 1.36, 1035), { dem: 1 })],
[4, 'Với anh lúc', (t, u) => TAM6('xe16d', t, u, { gian: .3, lo: .3, mieng: .1 })],
[4, 'Mà nghỉ là', (t, u) => chu15([['NGHỈ LÀ LỖ', 1, '#ffb8a6', 200]])],
// 4
[5, 'Luật quy định', (t, u) => bang9([['Lái liền', 'tối đa 4 tiếng', 1, '#ffd36a']], 420)],
[5, 'Cứ gần bốn', (t, u) => luoi + p('M200,480H1720', 'none', '#49616c', 26, 'stroke-linecap="round"') + [0, 1, 2].map(i => lan_(kep(u * 5 - i), hop(200 + i * 520, 420, 400, 120, '#ffb8a6', 14, 9) + chu(400 + i * 520, 500, '4 tiếng', 62, DEN, 800, 'middle') + (i < 2 ? chu(660 + i * 520, 640, 'nghỉ 15 phút', 46, '#9be0ac', 700, 'middle') : ''))).join('')],
[5, 'Luật tính từng', (t, u) => bai16(t, u, D('thai16m', 900, t, { tayP: [54, -262], gP: 1 }, { mi: .8, lo: .5 }, 1.36, 1035), { dem: 1 })],
[5, 'Nhưng hai con', (t, u) => TAM6('bai16', t, u, { mi: .45 + .3 * Math.sin(t * 1.6), lo: .4 }, { z: 1.5 })],
[5, 'Anh có đủ', (t, u) => xe16(t, u, { mi: .3 }, { ai: 'thai16m', khan: 1 })],
[5, 'Một cái khăn', (t, u) => banGo('#3f4a50', '#333d43') + khanUot(960, 470, 2.6 + .1 * u) + gocToi],
[5, 'Kẹo gừng thật', (t, u) => banGo('#3f4a50', '#333d43') + [[-300, 0, -14], [0, -60, 8], [300, 20, 20]].map(([a, b, r]) => g(`translate(${960 + a},${480 + b}) rotate(${r}) scale(${1.4 + .05 * u})`, p('M-70,0L-120,-40V40zM70,0L120,-40V40z', '#f0c14a', L, 8) + hop(-72, -40, 144, 80, '#e8a33b', 30, 9) + chu(0, 14, 'GỪNG', 40, '#7a3f1a', 800, 'middle'))).join('') + gocToi],
[5, 'Mở toang cửa', (t, u) => dongLai(t, u, { mi: .55, mieng: .3 }, { khan: 1 }) + [0, 1, 2, 3].map(i => p(`M${(t * 900 + i * 520) % 2300 - 300},${260 + i * 130}q120,-30 260,0`, 'none', '#d8eef4', 9, 'opacity=".5" stroke-linecap="round"')).join('')],
[5, 'Chú Sáu nhìn', (t, u) => SA('bai16', t, u, { mieng: .1, nhin: [.5, .4], lo: .6 })],
[5, 'Chú không cười', (t, u) => SAU4(t, u, { lo: .8, mieng: .1 }, { lo: .3 })],
[5, 'Chú bảo hồi', (t, u) => SA('bai16', t, u, { lo: 1, mieng: .1, ...N_(t) }, { z: 1.48 })],
[5, 'Giờ thì bãi', (t, u) => bai16(t, u, D('sau16', 760, t, {}, { lo: 1, nhin: [-.5, .1], mieng: .1 }, 1.3, 1035), { xe_: 0, n: 0 })],
[5, 'Anh Thái dạ', (t, u) => TAM6('bai16', t, u, { nhin: [0, .7], lo: .6, mieng: 0 })],
[5, 'Cả tuần sau', (t, u) => bai16(t, u, p('M330,1010L430,850H900L960,1010', 'none', '#e8e2cc', 10, 'opacity=".7"') + g('translate(610,985) scale(1.25)', p('M-50,0L-40,-70M50,0L40,-70M-22,-10L-20,-70M22,-10L20,-70', 'none', '#7a2f2a', 11) + hop(-52, -84, 104, 20, '#c8443a', 8, 7) + p('M-40,-84L-46,-168H46L40,-84', '#d8564a', L, 7)) + DIBO('thai16m', 1330 - 190 * u, t, {}, { xoay: -.6, nhin: [-.5, .3] }, .92, 930), { dem: 1, taxi: 0, xe_: 0, n: 1, z: 1.14, x: 900, y: 620 })],
// 5
[6, 'Rồi tới cái', (t, u) => duong16(t, u, { dem: 1, ng: 2 })],
[6, 'Anh đã chạy', (t, u) => luoi + chu(560, 380, 'từ sáng', 60, KEM, 700, 'middle') + chuTo('hôm trước', 560, 540, 120, '#ffd36a') + p(`M880,500H${900 + 160 * em(kep(u * 2))}`, 'none', '#ffd36a', 18) + chu(1370, 380, 'tới', 60, KEM, 700, 'middle') + chuTo('4 rưỡi sáng', 1370, 540, 120, '#ffb8a6')],
[6, 'Bốn rưỡi sáng', (t, u) => cuoc16(t, u, { gio: '04:30', don: 'Ngõ hoa sen', den: 'Chợ sớm', tien_: '46.000 đ', nen: 'toi' })],
[6, 'Khách là một', (t, u) => duong16(t, u, { dem: 1, x0: 520, x1: 520, chay: 0, ng: 0, truoc: g('translate(0,0)', D('basen16', 1300, t, { tayT: [-40, -80], tayP: [40, -80] }, { xoay: -.5, nhin: [-.5, 0], mieng: -.4 }, 1.16, 1040) + boSen(1300, 740, .72, 8)) })],
[6, 'Bà lên xe', (t, u) => dongLai(t, u, { mi: .5, mieng: .1 }, { sau: [['basen16', 1220, .74, { ...N_(t) }]], sen_: 1 })],
[6, 'Rồi bà thấy', (t, u) => TAM6('xe16d', t, u, { mi: .6 + .2 * Math.sin(t * 2), mieng: .1 }, { goc: 3 })],
[6, 'Rồi không thấy', (t, u) => BSE6('xe16d', t, u, { lo: 1, mieng: .2, nhin: [-.6, 0] })],
[6, 'Xe lên cầu', (t, u) => `<rect width="1920" height="1080" fill="#1d3a4a"/>` + [0, 1, 2, 3, 4, 5].map(i => p(`M${(i * 420 + t * 30) % 2300 - 200},${90 + (i % 3) * 420}q60,-24 120,0t120,0`, 'none', '#35596b', 8)).join('') + hop(-40, 330, 2000, 420, '#4a525b', 0, 14) + [0, 1, 2, 3, 4, 5].map(i => hop(((i * 380 - t * 500) % 2280 + 2280) % 2280 - 300, 528, 190, 18, '#e8dfc0', 6, 0)).join('') + hop(700 + 120 * u, 570, 400, 150, '#f7f8f8', 50, 12) + hop(800 + 120 * u, 588, 190, 114, '#33505c', 26, 8) + gocToi],
[6, 'Ở nhà giờ', (t, u) => TAM6('xe16d', t, u, { mi: .85, lo: 0, mieng: 0 }, { goc: 6 })],
[6, 'Anh thấy con', (t, u) => cua16(t, u, G6(960, t, BOI, { mieng: -.7 }, .95, 1000, 'gao16b'), { z: 1.1 }) + `<rect width="1920" height="1080" fill="#fff6d8" opacity=".28"/>`],
[6, 'Anh thấy rõ', (t, u) => GOB('nha16', t, u, { mieng: -.8 }) + `<rect width="1920" height="1080" fill="#fff6d8" opacity=".28"/>`],
[6, 'Bà cụ hét', (t, u) => BSE6('xe16d', t, u, { mi: 0, lo: 1.6, ...N_(t) }, { z: 1.5 })],
[6, 'Anh mở mắt', (t, u) => TAM6('xe16d', t, u, { mi: 0, lo: 1.6, mieng: .8 }, { z: 1.5 })],
[6, 'Lan can cầu', (t, u) => cau16(t, u, { x0: 900, x1: 1080, k: 1.2, lech: -6, z: 1.2, y: 700 })],
// 6
[7, 'Tiếng sắt cọ', (t, u) => quay(960, 560, 1.15 + .06 * u, hop(-300, -300, 2600, 1000, '#e9eceb', 0, 12) + p('M-300,360H2400', 'none', '#b9c4c9', 14) + hop(300, 420, 210, 44, '#aab4b8', 20, 10) + hop(-300, 640, 2600, 700, '#8b8f8c', 0, 14) + [...Array(12)].map((_, i) => p(`M${((i * 260 - t * 1500) % 3120 + 3120) % 3120 - 500},700l-120,30`, 'none', '#6d716e', 12)).join('')) + [...Array(16)].map((_, i) => { const q = (t * 2.6 + i * .0625) % 1; return `<circle cx="${1180 - 900 * q + 40 * Math.sin(i * 9)}" cy="${640 - 260 * q * Math.abs(Math.sin(i * 5)) + 240 * q * q}" r="${26 * (1 - q)}" fill="#ffd36a"/>`; }).join('') + gocToi],
[7, 'Rồi xe đứng', (t, u) => cau16(t, u, { x0: 1100, x1: 1100, lech: -5, dam: 1, chay: 0 })],
[7, 'Hoa sen rơi', (t, u) => HOA4(t, u)],
[7, 'Bà cụ ngồi', (t, u) => BSE6('xe16d', t, u, { lo: 1.4, mieng: .4, nhin: [.1 * Math.sin(t * 20), .2] })],
[7, 'Anh Thái quay', (t, u) => TAM6('xe16d', t, u, { mi: 0, lo: 1.6, ...N_(t) }, { z: 1.46 })],
[7, 'Bà cụ nhìn', (t, u) => cau16(t, u, { x0: 620, x1: 620, k: .85, dam: 1, chay: 0, ng: 0, nd: D('basen16', 1180, t, {}, { xoay: .3, nhin: [.5, -.1], lo: .6 }, 1.16, 1040) + D('thai16m', 1520, t, {}, { xoay: -.4, nhin: [-.5, .4], lo: 1.3, mieng: .4 }, 1.32, 1040) })],
[7, 'Bà chỉ hỏi', (t, u) => BSE6('cau16', t, u, { lo: .7, ...N_(t), mieng: .1, nhin: [.3, 0] })],
[7, 'Dạ bảy tuổi', (t, u) => TAM6('cau16', t, u, { lo: 1.4, mieng: .5, nhin: [-.2, .5], ...N_(t) })],
[7, 'Bà nhặt một', (t, u) => banGo('#6b5140', '#5a4335') + sen16(900, 420 - 60 * em(kep(u * 1.5)), 1.7) + tayX(1210, 640 - 60 * em(kep(u * 1.5)), 'basen16', { k: 1.2, r: -6 }) + gocToi],
[7, 'Thế thì về', (t, u) => BSE6('cau16', t, u, { lo: .5, mieng: 0, ...N_(t) }, { z: 1.48 })],
[7, 'Rồi bà ôm', (t, u) => cau16(t, u, { x0: 420, x1: 420, k: .85, dam: 1, chay: 0, ng: 0, nd: DIBO('basen16', 1100 + 420 * u, t, { tayT: [-40, -80], tayP: [40, -80] }, { xoay: .8, nhin: [.6, 0] }, 1.16, 1040) + boSen(1100 + 420 * u, 740, .72, 8), sang: .8 })],
[7, 'Đèn trước vỡ', (t, u) => xuong16(t, u)],
[7, 'Xưởng sửa xe', (t, u) => bang9([['Hẹn lấy xe', 'sau 5 ngày', 1]], 420)],
[7, 'Năm ngày Anh', (t, u) => xuong16(t, u, D('thai16m', 560, t, {}, { xoay: .4, nhin: [.5, .2], lo: .8, mieng: .2 }, 1.36, 1035))],
[7, 'Năm ngày một', (t, u) => chu15([['5 × 360.000 đ', 1, KEM, 140], ['= 1,8 triệu', 1, '#ffb8a6', 190]])],
];
const TAP = taoTap({ so: 4, ten: 'Hai giây', tenTap: 'NGHỈ LÀ LỖ · TẬP 4', moTen: 'Anh Thái', CANH, ket: ['HẾT TẬP 4', 'TẬP 5: NĂM NGÀY Ở NHÀ'], GHEP2: ['cây cầu', 'đúng làn', 'vô lăng', 'hai giây', 'ngủ gật', 'chạy khách', 'tin nhắn', 'ngân hàng', 'tháng tư', 'bảy triệu', 'nhẹ nhàng', 'năm đầu tiên', 'thị trường', 'hợp đồng', 'mười bảy phần trăm', 'trang mười một', 'chị Hiên', 'anh Thái', 'bãi gửi', 'quảng cáo', 'mười sáu tiếng', 'năm ngoái', 'mất trắng', 'để dành', 'chìa khóa', 'mười một rưỡi', 'cãi nhau', 'chở khách', 'bốn tiếng', 'mười lăm phút', 'từng chặng', 'con mắt', 'cộng dồn', 'khăn mặt', 'bảng điều khiển', 'kẹo gừng', 'cửa kính', 'chú Sáu', 'cái khăn', 'cùng bãi', 'tháng chín', 'bốn rưỡi', 'bà cụ', 'bó sen', 'chợ sớm', 'đồ bơi', 'bộ đồ bơi vàng', 'lan can', 'mũi xe', 'tay lái', 'bê tông', 'hoa sen', 'ghế sau', 'thành ghế', 'bông sen', 'ghế trước', 'sàn xe', 'đèn trước', 'móp vào', 'sửa xe', 'năm ngày', 'một triệu tám', 'ba trăm sáu', 'con bé'] });
const TIENG = [];
const khung = TAP.khung, HET = TAP.HET;
