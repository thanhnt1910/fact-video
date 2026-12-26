// Nghỉ là lỗ, tập 2: Tiền qua tay
const TOI2 = (t, u, a = {}, b = {}, o = {}, oa = {}, ob = {}) => haiVC(t, u, a, b, '', { dem: 1, ...o }, oa, ob);
const SAU2 = (t, u, a = {}, b = {}, oa = {}, ob = {}, nd = '') => bai16(t, u, D('sau16', 760, t, oa, { xoay: .3, nhin: [.5, .1], ...a }, 1.3, 1035) + D('thai16', 1140, t, ob, { xoay: -.3, nhin: [-.5, .1], ...b }, 1.36, 1035) + nd, { xe_: 0 });
const napTra = (x, y, k = 1, t = 0) => g(`translate(${x},${y}) scale(${k})`, p('M-70,-60H70L54,40H-54z', '#c9d3d7', L, 8) + `<ellipse cy="-60" rx="70" ry="16" fill="#a9742c" stroke="${L}" stroke-width="7"/>` + [-20, 20].map((a, i) => p(`M${a},-86q${12 * Math.sin(t * 2 + i)},-34 0,-66`, 'none', '#fff', 7, 'opacity=".6"')).join(''));
const NAP = { tayP: [70, -96], gP: -1, vat: g('translate(84,-104) scale(.42)', p('M-70,-60H70L54,40H-54z', '#c9d3d7', L, 12) + p('M-60,-54H60', 'none', '#a9742c', 14)) };
const anTrua = (t, u) => xe16(t, u, { nhin: [.1, .6], mieng: .2 * Math.sin(t * 8) }, { dung: 1, nd: g('translate(870,900)', comNho(0, 0, 1.3)) });
const VAIKQ = (t, u, k) => vai16(t, u, k, {});
const CUA2 = (t, u, nd, o = {}) => cua16(t, u, nd, o);
const NOI_ = [[/phongN\('(\w+)'/, 'pho'], [/(bai16|cua16|SAU2)[\s\S]*dem: 1|COGAO/, 'dem'], [/bai16|SAU2|cua16/, 'pho'], [/dem: 0/, 'nha16'], [/HAI1|TOI2|VC6|KH5|BAN5|(khau16|nha16|NHA5)[\s\S]*dem: 1/, 'nha16d'], [/khau16|nha16|NHA5/, 'nha16'], [/show16|SHOW1/, 'congso'], [/kho16/, 'xuong'], [/sk16/, 'tiec'], [/hLang16|VIEN3|vien11/, 'congso']];
// Gạo nằm sấp tập bơi: người nằm ngang, bụng sát nền, mặt ngẩng lên, tay sải, chân đạp luân phiên
const boiSap = t => { const d = Math.sin(t * 7), v = '#f2c52e', s = Math.sin(t * 3.4), nd = '#efc4a0', tay = (a, x) => [[L, 50], [nd, 34]].map(([m, r]) => p(`M1085,${880 + x}Q1170,${900 - 50 * a} 1290,${936 - 70 * Math.max(0, a)}`, 'none', m, r, 'stroke-linecap="round"')).join(''), chan = a => [[L, 62], [v, 46]].map(([m, r]) => p(`M790,905Q700,${905 - 14 * a} 590,${922 - 46 * Math.max(0, a)}`, 'none', m, r, 'stroke-linecap="round"')).join('') + `<circle cx="566" cy="${922 - 50 * Math.max(0, a)}" r="25" fill="${nd}" stroke="${L}" stroke-width="8"/>`; return p('M540,968H1330', 'none', '#00000033', 28, 'stroke-linecap="round"') + tay(-s, -14) + chan(-d) + p('M770,872Q900,826 1050,838Q1120,846 1118,890Q1110,944 1040,946L800,946Q742,932 770,872z', v, L, 9) + chan(d) + g(`translate(1128,${842 + 4 * s}) rotate(${4 * s}) scale(.42)`, dauNV('gao16b', { mieng: -.8, mi: .1, nhin: [.5, 0], xoay: .3 })) + tay(s, 10); };
const CANH = [
[1, 'Cuối tháng anh', (t, u) => TOI2(t, u, { nhin: [.5, .3], mieng: -.8 }, { nhin: [-.5, .3] }, {}, { tayP: [110, -110], gP: 1, vat: hop(96, -170, 50, 86, '#1b2a33', 8, 6) + hop(102, -162, 38, 70, '#cfeaf2', 4) })],
[1, 'Ba mươi mốt', (t, u) => thu16(t, u, '31.000.000 đ', { gio: '21:40' })],
[1, 'Cả đời anh', (t, u) => TA('nha16d', t, u, { mi: 0, mieng: -.8, nhin: [.2, .2] })],
[1, 'Chị Hiên xem', (t, u) => nha16(t, u, DIBO('hien16', 700 + 400 * u, t, {}, { xoay: .7 }, 1.27, 1035) + D('thai16', 420, t, CAM16, { xoay: .4, nhin: [.6, 0], mieng: -.6 }, 1.36, 1035), { dem: 1 })],
[1, 'Chị bảo để', (t, u) => banGo('#b38a60', '#9b744e') + g(`translate(960,470) rotate(-18) scale(${3.4 + .3 * u})`, hop(-70, -20, 140, 40, '#f6f4ee', 10, 6) + p('M-50,-8H30', 'none', '#d9d5c8', 5)) + gocToi],
[1, 'xem trong này', (t, u) => HIE6('nha16d', t, u, { ...N_(t), mieng: -.1, nhin: [-.3, 0] })],
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Anh Thái bỏ')), 1],
[2, 'Anh Thái bỏ', (t, u) => kho16(t, u, D('thai16', 520, t, {}, {}, 1.36, 1035))],
[2, 'vay ngân hàng', (t, u) => bang9([['Vay mua ô tô', '400 triệu', 1, '#ffb8a6'], ['Quảng cáo nói', '30 triệu / tháng', H(t, 2, 'Người ta bảo', .3), '#ffd36a']], 330)],
[2, 'Và tháng đầu', (t, u) => TA('xe16', t, u, { mieng: -.8 })],
// 2
[3, 'Có điều để', (t, u) => haiSo(t, 1, 'Ra khỏi nhà', '5:00', H(t, 3, 'Bảy giờ tối', .2) || .01, 'Về tới nhà', '19:00')],
[3, 'Mười bốn tiếng', (t, u) => bang9([['Mỗi ngày', '14 tiếng', 1], ['Mỗi tháng', '30 ngày', H(t, 3, 'ba mươi ngày', .2)], ['Ngày nghỉ', '0', H(t, 3, 'không nghỉ ngày', .2), '#ffb8a6']], 280)],
[3, 'Khách trả một', (t, u) => bang9([['Khách trả', '100.000 đ', 1], ['Máy giữ lại', 'khoảng 35.000 đ', H(t, 3, 'máy giữ lại', .2), '#ffb8a6'], ['Anh nhận', '65.000 đ', H(t, 3, 'còn anh nhận', .2), '#9be0ac']], 280)],
[3, 'Có hôm giờ', (t, u) => duong16(t, u, { ng: 2, x0: 500, x1: 1100 })],
[3, 'Vì sao thì', (t, u) => TA('xe16', t, u, { nhin: [.2, -.5], mieng: .1 })],
[3, 'Anh ăn trưa', (t, u) => anTrua(t, u)],
[3, 'Anh thuộc hết', (t, u) => ngoaiDuong(t, u, hop(1180, 330, 560, 90, '#d8402c', 6, 11) + hop(1230, 420, 40, 420, '#e6ebec', 0, 9) + hop(1650, 420, 40, 420, '#e6ebec', 0, 9) + chu(1460, 396, 'XĂNG', 72, '#fff', 800, 'middle') + hop(1400, 600, 130, 240, '#e8743b', 8, 10) + hop(1420, 630, 90, 70, '#dfeaf0', 4, 6) + oto16(760, 960, 1))],
[3, 'Nhưng anh vui', (t, u) => xe16(t, u, { mieng: -.6 }, { sau: [['k16d', 1240, .78, { ...N_(t), mieng: -.2 }]] })],
[3, 'chạy xe này', (t, u) => mat('k16d', 'xe16', t, u, { ...N_(t), mieng: -.2 })],
[3, 'Anh trả lời', (t, u) => TA('xe16', t, u, { mieng: -1, ...N_(t) }, { z: 1.44 })],
// 3
[4, 'Ở bãi gửi', (t, u) => bai16(t, u, D('sau16', 860, t, {}, {}, 1.3, 1035))],
[4, 'lái taxi hai', (t, u) => SA('bai16', t, u, { mieng: -.3 })],
[4, 'Sáng nào chú', (t, u) => bai16(t, u, D('sau16', 760, t, { chanT: [-150 + 30 * Math.sin(t * 5), 190], cT: 1 }, { xoay: -.4, nhin: [-.6, .5] }, 1.3, 1035), { xe_: 0 })],
[4, 'Rồi chú rót', (t, u) => banGo('#8f6a45', '#775637') + g(`translate(760,820) scale(${2 + .1 * u})`, hop(-60, -250, 120, 250, '#c8503c', 16, 7) + hop(-60, -150, 120, 40, '#e9d6a8', 0, 5) + hop(-40, -284, 80, 40, '#59646c', 6, 6)) + napTra(1240, 760, 2, t) + gocToi],
[4, 'mời anh Thái', (t, u) => SAU2(t, u, { mieng: -.4 }, { mieng: -.5 }, NAP)],
[4, 'Một ngày cái', (t, u) => SA('bai16', t, u, { ...N_(t), mieng: -.1 })],
[4, 'Anh Thái đáp', (t, u) => TA('bai16', t, u, { ...N_(t), mieng: -.2 })],
[4, 'Chú Sáu lắc', (t, u) => SA('bai16', t, u, { mieng: 0, nhin: [.4 * Math.sin(t * 4), 0] }, { goc: 3 * Math.sin(t * 4) })],
[4, 'Tao hỏi lúc', (t, u) => QV(t, u, 'pho', 'thai16', 'sau16', { xoay: -.2, nhin: [-.6, 0], mieng: .2 })],
[4, 'Anh ngớ ra', (t, u) => TA('bai16', t, u, { mi: 0, mieng: .3, ...N_(t) }, { z: 1.46 })],
[4, 'Chú Sáu cười', (t, u) => SAU2(t, u, { mieng: -.8, ...N_(t) }, { mieng: .1 }, NAP)],
// 4
[5, 'Thế là tối', (t, u) => haiVC(t, u, { nhin: [.4, .4] }, { nhin: [-.1, .7] }, banBep(p('M720,800L760,770H1180L1210,800z', '#23262c', L, 7) + hop(1120, 762, 46, 14, '#f6f4ee', 5, 4)), { dem: 1, may: 0 })],
[5, 'Ba mươi mốt', (t, u) => VAIKQ(t, u, [['Nhận về', '31 triệu', 1], ['Xăng', '− 8 triệu', H(t, 5, 'Trừ xăng', .2)], ['Ăn uống, rửa xe', '− 2 triệu', H(t, 5, 'Trừ ăn', .2)], ['Còn', '21 triệu', H(t, 5, 'Còn hai mươi', .2), '#9be0ac']])],
[5, 'Trả ngân hàng', (t, u) => VAIKQ(t, u, [['Trả ngân hàng', '7,2 triệu', 1], ['Gửi xe', '0,8 triệu', H(t, 5, 'Gửi xe tám', .2)], ['Bảo hiểm, bảo dưỡng', '1 triệu', H(t, 5, 'Bảo hiểm với', .2)], ['Cộng lại', '9 triệu', H(t, 5, 'Cộng lại chín', .2), '#ffb8a6']])],
[5, 'Hai mươi mốt trừ', (t, u) => VAIKQ(t, u, [['Còn', '21 triệu', 1], ['Cái xe', '− 9 triệu', 1, '#ffb8a6'], ['Nhà mình', '12 triệu', H(t, 5, 'còn mười hai', .2) || .01, '#9be0ac']])],
[5, 'Anh Thái nhìn', (t, u) => TA('nha16d', t, u, { lo: 1, mieng: .3, nhin: [0, .6] })],
[5, 'Lương cũ của', (t, u) => haiSo(t, 1, 'Lương cũ, 8 tiếng', '11 triệu', 1, 'Chạy xe, 14 tiếng', '12 triệu')],
[5, 'Anh nói Tại', (t, u) => TA('nha16d', t, u, { lo: .4, mieng: -.2, ...N_(t) }, { z: 1.46 })],
[5, 'Chị Hiên không', (t, u) => HIE6('nha16d', t, u, { lo: .7, mieng: .1, nhin: [0, .5] })],
[5, 'Chị chỉ gạch', (t, u) => VAIKQ(t, u, [['Cái xe, một tháng', '9 triệu', 1, '#ffb8a6'], ['Chia', '30 ngày', H(t, 5, 'rồi chia', .2)], ['Mỗi ngày', '300 nghìn', H(t, 5, 'Ba trăm nghìn', .2), '#ffd36a']])],
[5, 'Chị bảo Mỗi', (t, u) => HIE6('nha16d', t, u, { lo: .8, mieng: 0, ...N_(t) }, { z: 1.48 })],
[5, 'Kể cả hôm', (t, u) => bai16(t, u, '', { dem: 1, taxi: 0, z: 1.25, x: 1300, y: 760 })],
[5, 'Anh Thái chợt', (t, u) => TOI2(t, u, { mi: 0, mieng: .3, nhin: [.2, -.2] }, { lo: .6 })],
// 5
[6, 'Từ hôm ấy', (t, u) => dongHo16(t, u, '300.000 đ', 'mỗi ngày, kể cả ngủ')],
[6, 'Ngồi ăn bát', (t, u) => phong6(t, u, '#e6d2a6', '#b98f6c', hop(300, 200, 360, 260, '#bfe6f2', 4, 11, '#8a5a34') + chu(1300, 330, 'PHỞ', 130, '#c8503c', 800, 'middle'), D('thai16', 960, t, { chan: 'an', tayT: [-50, -40], tayP: [20, -100 + 14 * Math.sin(t * 7)], gP: 1 }, { nhin: [0, .5] }, 1.36, 1090) + banBep(batCom(960, 800, 1.7)))],
[6, 'Anh kể cho', (t, u) => SAU2(t, u, { mieng: 0 }, { lo: .7, ...N_(t) })],
[6, 'Chú bảo ai', (t, u) => SA('bai16', t, u, { mieng: -.5, ...N_(t) })],
[6, 'Tiền thì chạy', (t, u) => SA('bai16', t, u, { lo: .8, mieng: .1, ...N_(t) }, { z: 1.5 })],
[6, 'Nhưng buồn ngủ', (t, u) => chu15([['Buồn ngủ', 1, KEM, 150], ['thì phải dừng', 1, '#ffd36a', 150]])],
[6, 'Tao thấy nhiều', (t, u) => SA('bai16', t, u, { lo: 1.1, mieng: .3, nhin: [-.4, .3] }, { z: 1.5 })],
[6, 'Anh vâng', (t, u) => TA('bai16', t, u, { mieng: -.3, nhin: [0, .6 * kep(u * 2)], ...N_(t) })],
[6, 'vì máy vừa', (t, u) => cuoc16(t, u, { gio: '05:12', don: 'Ngõ 14', den: 'Bến xe', tien_: '72.000 đ', nen: 'luc' })],
[6, 'Tháng sáu chị', (t, u) => khau16(t, u, { mieng: -.5 }, g('translate(1150,830) rotate(-8)', p('M-90,-10Q0,-40 90,-10L70,50H-70z', '#ffd23f', L, 7)))],
[6, 'Màu vàng có', (t, u) => nha16(t, u, G6(960, t, { ...BOI, tayT: [-110, -120], tayP: [110, -120], gT: -1, gP: 1 }, { mieng: -1 }, 1.05, 1035, 'gao16b'), { z: 1.14, y: 660 })],
[6, 'Con bé mặc', (t, u) => nha16(t, u, D('hien16', 1240, t, {}, { xoay: -.3, nhin: [-.5, .5], mieng: -.6 }, 1.27, 1035) + MADI(360 + 460 * u, t, BOI, { mieng: -.9 }, .92, 1035, 'gao16b'), { may: 0 })],
[6, 'nằm sấp xuống', (t, u) => nha16(t, u, boiSap(t), { may: 0, z: 1.2, y: 720 })],
[6, 'Nó hỏi bao', (t, u) => GOB('nha16', t, u, { mieng: -.4, nhin: [.3, -.5], ...N_(t) })],
// 6
[7, 'Từ xóm ra', (t, u) => luoi + p('M300,720C600,420 900,820 1200,520S1560,420 1640,360', 'none', '#5d7f90', 24) + p('M300,720C600,420 900,820 1200,520S1560,420 1640,360', 'none', '#ffd36a', 10, `pathLength="100" stroke-dasharray="100" stroke-dashoffset="${100 - 100 * kep(u * 1.6)}"`) + `<circle cx="300" cy="720" r="28" fill="#ffb8a6" stroke="${L}" stroke-width="8"/><circle cx="1640" cy="360" r="28" fill="#7fc4d8" stroke="${L}" stroke-width="8"/>` + chu(300, 810, 'Xóm Nợ', 60, KEM, 800, 'middle') + chu(1640, 300, 'Biển', 70, '#9fd8ea', 800, 'middle') + chuTo('120 km', 960, 330, 130, '#ffd36a')],
[7, 'Đêm ấy anh', (t, u) => TA('nha16d', t, u, { nhin: [.1, -.6], lo: .6 })],
[7, 'Tiền xăng cả', (t, u) => bang9([['Xăng đi về', '300.000 đ', 1], ['Ăn uống', '500.000 đ', H(t, 7, 'Ăn uống năm', .2)], ['Tiền chạy bị mất', '700.000 đ', H(t, 7, 'Nghỉ một ngày', .2)], ['Cộng', '1,5 triệu', H(t, 7, 'Cộng lại là', .2), '#ffb8a6']], 190)],
[7, 'Mà hôm ấy', (t, u) => dongHo16(t, u, '+ 300.000 đ', 'cái xe vẫn đòi')],
[7, 'Hồi còn đi', (t, u) => haiSo(t, 1, 'Đi làm thuê', 'có chủ nhật', H(t, 7, 'Giờ có ô', .2) || .01, 'Tự làm chủ', 'có ô tô', '#9be0ac', '#ffd36a')],
[7, 'thì anh không', (t, u) => TAM6('nha16d', t, u, { lo: 1, mieng: .4, nhin: [-.3, .3] })],
[7, 'Sáng chủ nhật', (t, u) => cua16(t, u, G6(960, t, { ...BOI, tayT: [-60, -70], tayP: [60, -70], gT: 1, gP: -1, vat: BOI.vat + g('translate(0,-50) scale(.6)', phao16(0, 0)) }, { mieng: -.9 }, .95, 1000, 'gao16b'))],
[7, 'tay ôm cái', (t, u) => GOB('nha16', t, u, { mieng: -.9, nhin: [.4, -.2] })],
[7, 'Anh Thái ngồi', (t, u) => cua16(t, u, D('thai16', 700, t, { chan: 'xep', tayP: [188 + 12 * Math.sin(t * 3), -262], gP: 1 }, { xoay: .4, nhin: [.6, 0], lo: .6 }, 1.36, 1115) + G6(1000, t, { vat: BOI.vat }, { nhin: [-.5, -.1], mieng: -.2 }, .95, 1035, 'gao16b'))],
[7, 'Tuần sau nhé', (t, u) => TA('nha16', t, u, { lo: .9, mieng: -.1, ...N_(t) }, { z: 1.46 })],
[7, 'Con bé nhìn', (t, u) => cua16(t, u, G6(960, t, { ...BOI, tayT: [-60, -70], tayP: [60, -70], gT: 1, gP: -1, vat: BOI.vat + g('translate(0,-50) scale(.6)', phao16(0, 0)) }, { mieng: .2, nhin: [-.8, 0], lo: .3 }, .95, 1000, 'gao16b') + DIBO('thai16', 460 - 380 * u, t, {}, { xoay: -.8, nhin: [-.6, 0] }, 1.3, 1035))],
[7, 'Rồi nó hỏi', (t, u) => cua16(t, u, D('hien16', 1130, t, {}, { xoay: -.3, nhin: [-.5, .6], lo: .9, mieng: .3 }, 1.27, 1000) + G6(840, t, { vat: BOI.vat }, { nhin: [.6, -.4], ...N_(t) }, .95, 1000, 'gao16b'))],
[7, 'Tuần sau là', (t, u) => GOB('nha16', t, u, { mieng: -.1, nhin: [.4, -.5], ...N_(t) }, { z: 1.5 })],
];
const TAP = taoTap({ so: 2, ten: 'Tiền qua tay', tenTap: 'NGHỈ LÀ LỖ · TẬP 2', moTen: 'Anh Thái', CANH, ket: ['HẾT TẬP 2', 'TẬP 3: KHÁCH TÊN HIÊN'], GHEP2: ['ba mươi mốt triệu', 'ba mươi triệu', 'phấn thợ may', 'phấn may', 'xe tải', 'ô tô', 'chạy khách', 'mười bốn tiếng', 'ngày nào', 'giờ cao điểm', 'cây xăng', 'đi vệ sinh', 'làm chủ', 'bãi gửi xe', 'chú Sáu', 'anh Thái', 'chị Hiên', 'bình ra', 'cái nắp', 'nắp trà', 'cái lốp', 'đứng im', 'mảnh vải', 'vải đen', 'ngân hàng', 'bảo hiểm', 'bảo dưỡng', 'gạch chân', 'ba trăm nghìn', 'bảy trăm', 'đồng hồ', 'bát phở', 'buồn ngủ', 'bộ đồ bơi', 'đồ bơi', 'vải thừa', 'màu vàng', 'nền gạch', 'đi biển', 'cây số', 'tiền xăng', 'chủ nhật', 'cái phao', 'xoa đầu', 'đầu ngõ', 'tuần sau', 'mấy lần ngủ', 'làm thuê', 'con gái'] });
const TIENG = [];
const khung = TAP.khung, HET = TAP.HET;
