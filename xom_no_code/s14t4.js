// Lần cuối, tập 4: Nửa viên thuốc
const TET4 = (t, u, nd, o = {}) => nha17(t, u, nd, { dh: 0, tet: 1, ...o });
const BAN4 = (t, u, h = {}, b = {}, c = {}, do_ = '', o = {}) => AN17(t, u, [['bao17', 1180, b], ['cuc17c', 1480, c], ['ha17t', 560, h]], do_ || (banhC4(860, 790) + p('M650,798l18,-22h130l-12,22z', '#fdfaf0', L, 5)), { dh: 0, tet: 1, x: 940, ...o });
const banhC4 = (x, y, k = 1) => g(`translate(${x},${y}) scale(${k})`, `<ellipse rx="96" ry="22" fill="#fff" stroke="${L}" stroke-width="6"/>` + hop(-58, -64, 116, 58, '#4f7f42', 8, 6) + p('M0,-64V-6M-58,-36H58', 'none', '#e6dca0', 7));
const KHACH4 = (t, u, a = {}, b = {}, bo = {}, me = {}, o = {}) => AN17(t, u, [['toi17', 420, { xoay: .4, mieng: -.3, ...a }], ['toj17', 700, { xoay: .4, mieng: -.1, ...b }], ['bao17', 1180, { lo: 1, ...bo }], ['cuc17c', 1480, { lo: 1.2, ...me }]], coc4(520) + coc4(800) + p('M930,798l18,-22h150l-12,22z', '#fdfaf0', L, 5), { dh: 0, ...o });
const coc4 = x => p(`M${x - 24},752H${x + 24}L${x + 18},794H${x - 18}z`, '#fff', L, 6) + p(`M${x - 20},764H${x + 20}`, 'none', '#7fa04a', 7);
const BAME4 = (t, u, b = {}, c = {}, o = {}) => cap17(t, u, ['bao17', { lo: .9, ...b }], ['cuc17c', { lo: 1, ...c }], { dh: 0, may: 0, ...o });
const CANH = [
[1, 'Mùng hai Tết', (t, u) => cua16(t, u, DIBO('ha17t', 420 + 300 * u, t, {}, { xoay: .5, mieng: -.5 }, 1.27, 1035))],
[1, 'Chị mở ngăn', (t, u) => TET4(t, u, D7('ha17t', 760, t, { tayP: [120, -60] }, { nhin: [.4, .7] }, 1.27) + tuG(980, 985, 1.5))],
[1, 'và thấy hộp', (t, u) => hopThuocx(t, u, {})],
[1, 'Viên nào cũng', (t, u) => beThuoc6(t, u, 'cuc17c')],
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Hà là con')), 1],
[2, 'Hà là con', (t, u) => quay(960, 540, 1.03 + .05 * u, phongN('congso', 2, t) + D('ha17', 960, t, { chan: 'an', tayT: [-70, -40 + 5 * S1(t * 9)], tayP: [70, -40 + 5 * S1(t * 8 + 1)], gT: 1, gP: -1 }, { mieng: -.3, nhin: [0, .5] }, 1.7, 1250) + g('translate(0,110) scale(1)', hop(-200, 800, 2400, 60, '#a5733f', 0, 11)) + g('translate(960,900)', p('M-250,0L-210,-170H210L250,0z', '#59646c', L, 11) + hop(-300, -6, 600, 26, '#8a969c', 8, 9)) + g('translate(1480,905)', [0, 1, 2, 3].map(i => hop(-140, -40 - i * 34, 280, 34, ['#fdfaf0', '#c8a04a', '#fdfaf0', '#4f7f98'][i], 3, 7)).join(''))) + gocToi],
[2, 'Chị làm kế', (t, u) => mayTinh(t, u, '30.000.000', { nho: 'kế toán' })],
[2, 'Vì ít khi', (t, u) => HAT17('n17', t, u, { lo: .4, nhin: [.3, .2] })],
[2, 'Em trai chị', (t, u) => HU17('tro17', t, u, { lo: 1, nhin: [0, .5] })],
[2, 'Cả ba lần', (t, u) => bang9([['Lần một', '60 triệu', 1], ['Lần hai', '80 triệu', 1], ['Lần ba', '90 triệu', 1, '#ffb8a6']], 190)],
// 2
[3, 'Chị cầm hộp', (t, u) => TET4(t, u, D7('ha17t', 620, t, { tayT: [-20, -90], tayP: [24, -90], gT: 1, gP: -1, vat: hop(-54, -122, 108, 56, '#5f9fb0', 6, 5) }, { xoay: .4, nhin: [.5, .2], lo: .7 }, 1.27) + D7('cuc17c', 1010, t, {}, { xoay: -.4, nhin: [-.4, .3], mieng: -.5 }, 1.26))],
[3, 'Bà Cúc cười', (t, u) => CUC17('n17', t, u, { mieng: -.7, lo: .3, ...N_(t) })],
[3, 'Để dành ra', (t, u) => deDanh6(t, u, 'cuc17c', 'TIỀN THUỐC', { m: '#8f7aa0', d: '#7e6a8e' })],
[3, 'Để dành cho', (t, u) => HAT17('n17', t, u, { lo: .9, ...N_(t), nhin: [.4, .1] })],
[3, 'Bà không đáp', (t, u) => CUC17('n17', t, u, { lo: .9, nhin: [-.6, .5] })],
[3, 'Đôi bông tai', (t, u) => taiCan(t, u, { choi: 1 })],
[3, 'Rồi chị ngẩng', (t, u) => LUNG1(t, u, '<rect x="-300" y="-300" width="2600" height="1800" fill="#ecd9ac"/><rect x="-300" y="700" width="2600" height="900" fill="#a9bfa0"/>', 'ha17t', vet17(1310, 60, 1.3) + hop(180, 110, 420, 360, '#bfe6f2', 4, 14, '#8a5a34') + p('M390,110V470M180,290H600', 'none', '#8a5a34', 10), { x: 800, r: 10 })],
[3, 'Trên tường một', (t, u) => vetCan(t, u)],
[3, 'Cái đồng hồ', (t, u) => lacCan(t, u)],
[3, 'Hồi bé chị', (t, u) => nha17(t, u, G6(760, t, { tayP: [96, -190], gP: 1 }, { mieng: -.9, nhin: [-.4, 0] }, 1.05, 1035, 'be17') + G6(480, t, {}, { xoay: .4, nhin: [.6, -.4], mieng: -.6 }, 1, 1035))],
[3, 'Chị hỏi giọng', (t, u) => HAT17('n17', t, u, { lo: 1.4, ...N_(t), nhin: [.4, .1] }, { z: 1.46 })],
// 3
[4, 'Chị Hà làm', (t, u) => viet6(t, u, 'ha17t', ['120', '+ 45', '+ 45'])],
[4, 'Sổ tiết kiệm', (t, u) => cong17(t, u, 'Trong một năm', [['Sổ tiết kiệm', '120 triệu', 1], ['Bông tai, nhẫn', '45 triệu', H(t, 4, 'Bông tai và', .2)], ['Đồng hồ, máy tiện', '45 triệu', H(t, 4, 'Đồng hồ và', .2)], ['Tất cả', '210 triệu', H(t, 4, 'Hai trăm mười', .2), '#c8402c']], { khoanh: H(t, 4, 'Trong đúng một', .8) })],
[4, 'Chị đẩy tờ', (t, u) => BAN4(t, u, { lo: .9, nhin: [.5, .1], ...N_(t) }, { lo: 1, nhin: [-.4, .7] }, { lo: 1.1, nhin: [-.5, .6] })],
[4, 'Thế nó có', (t, u) => HAT17('n17', t, u, { lo: 1, ...N_(t), nhin: [.4, .1] })],
[4, 'Ông Bảo nói', (t, u) => BA17('n17', t, u, { lo: 1.1, ...N_(t), nhin: [-.4, .4] })],
[4, 'Chị Hà cười', (t, u) => HAT17('n17', t, u, { lo: 1.4, mieng: -.4, mi: .3, nhin: [0, .4] }, { z: 1.46 }) + khoc4(t)],
[4, 'Năm con sửa', (t, u) => nha17(t, u, D7('bao17', 640, t, {}, { xoay: .3, mieng: .3, ...N_(t) }) + D7('ha17', 1020, t, {}, { xoay: -.3, lo: .6, nhin: [-.5, .3] }, 1.27))],
[4, 'Con không trách', (t, u) => HAT17('n17', t, u, { lo: 1.1, ...N_(t), nhin: [.3, .3] })],
[4, 'Nhưng hóa ra', (t, u) => QV(t, u, 'n17', 'ha17t', 'bao17', { lo: 1.3, nhin: [-.1, .8] }, { tayT: [-40, -20], tayP: [40, -20] }, { k: 4, tr: 0 })],
[4, 'nên con không', (t, u) => HAT17('n17', t, u, { lo: 1.6, ...N_(t), nhin: [.4, .1] }, { z: 1.5 }) + khoc4(t)],
// 4
[5, 'Đúng lúc ấy', (t, u) => LUNG1(t, u, '<rect x="-300" y="-300" width="2600" height="1800" fill="#e6cda0"/>' + hop(500, -60, 920, 1300, '#8a5a3a', 6, 18, '#5a3a24') + hop(1010, -20, 370, 1260, '#6b4530', 4, 12) + hop(540, -20, 420, 1260, '#ffe9b8', 0, 9) + sangLen(740, 400, 600, '#fff3cf', .6), 'huy17m', D('cuc17c', 740, t, { chan: 'an' }, { lo: 1.1, xoay: .5, nhin: [.6, .2] }, .95, 900), { x: 1130, y: 760, z: 1.35, r: -8 })],
[5, 'Trông Huy như', (t, u) => HUM17('ngoai17', t, u, { lo: 1.2, mi: .4, nhin: [0, .5] })],
[5, 'Hai trăm triệu', (t, u) => chu17([['VAY 200 TRIỆU', 1, '#ffb8a6', 160], ['quần áo trẻ con bán Tết', H(t, 5, 'Huy dồn cả', .2), KEM, 86]])],
[5, 'Xe chở hàng', (t, u) => xeTai6(t, u, 15, 28, 'Chạp')],
[5, 'Chẳng còn ai', (t, u) => tro17(t, u, D7('huy17m', 960, t, {}, { lo: 1.4, nhin: [-.5, .1] }), { thung: 1, dem: 0 })],
[5, 'Bây giờ hai', (t, u) => thungDay6(t, u, 32, 'thùng váy hoa')],
[5, 'Còn tiền lãi', (t, u) => chu17([['TIỀN LÃI', 1, KEM, 90], ['1 triệu mỗi ngày', H(t, 5, 'mỗi ngày một', .2), '#ffb8a6', 150]])],
[5, 'Huy chưa kịp', (t, u) => QV(t, u, 'ngoai17', 'huy17m', 'ha17t', { lo: .7, gian: .2 }, { tayP: [90, -90], gP: 1, vat: ' ' }, { k: 6 })],
[5, 'Đi ngang qua', (t, u) => cua16(t, u, D7('huy17m', 760, t, {}, { xoay: -.3, nhin: [-.5, .1], lo: 1.1 }) + D7('ha17t', 480, t, {}, { xoay: -.3, nhin: [-.4, .1], lo: .6 }, 1.27), { z: 1.2, x: 700, y: 600 })],
[5, 'Em nhìn hộp', (t, u) => HAT17('ngoai17', t, u, { lo: .8, gian: .3, ...N_(t), nhin: [.3, 0] }, { z: 1.46 })],
// 5
[6, 'Cuối tháng hai', (t, u) => ngo6(t, u, DIBO('toi17', 800, t, {}, { xoay: 0, nhin: [0, 0], lo: 0 }, .8 + .5 * u, 880 + 150 * u) + DIBO('toj17', 1130, t + .5, {}, { xoay: 0, nhin: [0, 0], lo: 0 }, .8 + .5 * u, 885 + 150 * u))],
[6, 'Họ không quát', (t, u) => KHACH4(t, u)],
[6, 'rồi đặt một', (t, u) => hopDong(t, u, { tieu: 'GIẤY VAY TIỀN', dong: [['Số tiền', '200.000.000 đ', 1, '#c8402c'], ['Người vay', 'Huy', 1]], ky: 1, trang: '' })],
[6, 'Con bác vay', (t, u) => mat('toi17', 'n17', t, u, { mieng: -.4, lo: 0, nhin: [.4, 0], ...N_(t) })],
[6, 'Tuần sau là', (t, u) => banTren6(['#8a4a3a', '#743c2f', '#a5733f', '#8f6233'], g('translate(900,480) rotate(-5)', hop(-300, -260, 600, 540, '#fdfaf0', 4, 9) + chu(0, -160, 'GIẤY VAY', 72, '#a8323a', 800, 'middle') + chu(0, -20, '200 triệu', 100, '#c8402c', 800, 'middle') + chu(0, 90, 'hạn: tuần sau', 60, DEN, 800, 'middle')) + chenTren6(400, 300, 1) + chenTren6(400, 640, 0) + tayX(1190, 560 - 26 * Math.max(0, S1(t * 6)), 'toi17', { k: 1, r: -8 }))],
[6, 'Nhà đẹp nhỉ', (t, u) => mat('toj17', 'n17', t, u, { mieng: -.7, lo: 0, nhin: [.3, -.5], ...N_(t) })],
[6, 'Họ về rồi', (t, u) => LUNG1(t, u, phongN('n17', 1, t) + hop(-200, 640, 2400, 60, '#a5733f', 0, 11), 'bao17', [420, 1460].map(x => g(`translate(${x},560) scale(1.5)`, p('M-34,-50H34L26,50H-26z', '#fff', L, 7) + p('M-29,-30H29', 'none', '#7fa04a', 7))).join('') + p('M1130,630l40,-46h330l-34,46z', '#fdfaf0', L, 8), { x: 860, y: 760, r: 4 })],
[6, 'Bà Cúc cầm', (t, u) => bep17(t, u, D7('cuc17c', 900, t, { tayT: [-26, -60], tayP: [30 + 6 * Math.sin(t * 5), -62], gT: 1, gP: -1, chan: 'an', vat: g('translate(2,-66)', p('M-24,-30H24L18,14H-18z', '#fff', L, 5)) }, { nhin: [0, .8], lo: 1.2 }, 1.26, 1070) + chau10(900, 960, 1.3, t), { noi_: 0 })],
[6, 'Trong sổ còn', (t, u) => soCan(t, u, '80.000.000 đ')],
[6, 'Trong nhà chẳng', (t, u) => nha17(t, u, '', { dh: 0, may: 0 })],
[6, 'Trừ chính căn', (t, u) => nhaNgoai6(t, u, '', { dem: 1, z: 1.06 })],
[6, 'Ông nói bán', (t, u) => BA17('n17d', t, u, { lo: 1.3, ...N_(t), nhin: [.3, .2] }, { z: 1.46 })],
[6, 'Bà Cúc nhìn', (t, u) => bep17(t, u, D7('cuc17c', 900, t, {}, { xoay: .4, nhin: [.6, -.1], lo: 1.2 }, 1.26), { dem: 1 })],
[6, 'Bà hỏi rất', (t, u) => BAME4(t, u, { nhin: [.4, .3] }, { ...N_(t) }, { dem: 1 })],
[6, 'Thế rồi mình', (t, u) => CUC17('n17d', t, u, { lo: 1.6, ...N_(t), nhin: [-.4, .1] }, { z: 1.46 })],
];
const TAP = taoTap({ so: 4, ten: 'Nửa viên thuốc', tenTap: 'LẦN CUỐI · TẬP 4', moTen: 'Hà là con', CANH, ket: ['TẬP 5', 'CÒN NỮA KHÔNG'], GHEP2: ['mùng hai', 'chị hà', 'bố mẹ', 'ngăn tủ', 'cái kéo', 'hộp thuốc', 'huyết áp', 'bẻ đôi', 'món nợ', 'con gái', 'ông bảo', 'bà cúc', 'kế toán', 'nhà riêng', 'em trai', 'cười xòa', 'nửa viên', 'để dành', 'bông tai', 'cọng chổi', 'vết trắng', 'đồng hồ', 'bằng tuổi', 'giấy bút', 'tiết kiệm', 'bốn mươi lăm', 'máy tiện', 'tờ giấy', 'bánh chưng', 'khá lên', 'nước mắt', 'sửa nhà', 'dưỡng già', 'không trách', 'hóa ra', 'ốm dậy', 'quần áo', 'trẻ con', 'chở hàng', 'tháng chạp', 'váy hoa', 'phòng trọ', 'tiền lãi', 'xách túi', 'đầu ngõ', 'đàn ông', 'quát tháo', 'chén trà', 'hết hẹn', 'nhúc nhích', 'căn nhà', 'bán nhà', 'tráng bánh', 'tuần sau'] });
const TIENG = [];
const khung = TAP.khung, HET = TAP.HET;
