// Lần cuối, tập 2: Khách hàng uy tín
const PBH = (t, u, day = 1, z = 1) => banGo('#c8b48a', '#b7a274') + g(`translate(960,480) scale(${z + .05 * u})`, PB(0, 0, -4, 'CHO HUY', 2.3, '#f3e3c0', day)) + gocToi;
const CUA2 = (t, u, b = {}, h = {}, o = {}, ob = {}) => cua16(t, u, D7('bao17', 640, t, ob, { xoay: .4, nhin: [.5, 0], ...b }) + D7('huy17m', 1080, t, {}, { xoay: -.4, nhin: [-.5, .2], lo: .8, ...h }), { dem: 1, ...o });
const LICH2 = (t, u, k) => bang9([['Tháng tư', '5 triệu', k('Tháng tư')], ['Tháng năm', '5 triệu', k('tháng năm')], ['Tháng sáu', '5 triệu', k('tháng sáu')], ['Tháng bảy', '5 triệu', k('tháng bảy')]], 130);
const GIU = { 'Bên trong là': [0, 3] };   // góc được phép: chữ sẫm chỉ đọc được trên nền sáng
const CANH = [
[1, 'Đầu tháng nào', (t, u) => nh9(t, u, [[-60, ['Người gửi: Huy', 'Con gửi mẹ ạ'], 1, '#fff', DEN, 42]], { so: '+ 5.000.000 đ', gio: '08:00' })],
[1, 'Bà khoe với', (t, u) => cho17(t, u, { mieng: -.9, ...N_(t) }, D('k16b', 1480, t, {}, { xoay: -.5, mieng: -.6 }, 1.25, 1035) + D('basen16', 420, t, {}, { xoay: .5, mieng: -.6 }, 1.2, 1035))],
[1, 'Thằng Huy nhà', (t, u) => CU17('ngoai17', t, u, { mieng: -.8, lo: 0, ...N_(t) })],
[1, 'Chỉ có một', (t, u) => QV(t, u, 'pho', 'k16b', 'cuc17', { mieng: -.6, nhin: [-.2, .4] }, { tayT: [-60, -50], tayP: [60, -50] }, { k: 7 })],
[1, 'Năm triệu ấy', (t, u) => haiSo(t, 1, 'Mẹ nhận', '5 triệu', H(t, 1, 'là tiền Huy', .2) || .01, 'Tiền ấy là', 'tiền vay', KEM, '#ffb8a6').replace(/font-size="130"/g, 'font-size="116"')],
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Ông Bảo sửa')), 1],
[2, 'Ông Bảo sửa', (t, u) => tho17(t, u)],
[2, 'bà Cúc bán', (t, u) => trangBanh6(t, u)],
[2, 'Tháng ba hai', (t, u) => soCan(t, u, '200.000.000 đ', { gach: 'rút 60.000.000 đ', so2: 'còn 140.000.000 đ' })],
[2, 'Ông bảo lần', (t, u) => BA17('n17', t, u, { lo: .7, ...N_(t) })],
[2, 'Nhưng Huy còn', (t, u) => moi17(t, u, [['Nhắc nợ', -170, 1, 52, '#c8402c'], ['Khoản vay của anh', -80, 1, 42]], { gio: '21:32', ten: 'Vay Nhanh', m: '#5a4a9a', so: '35 TRIỆU' }).replace('VAY NGAY', 'TRẢ NỢ')],
// 2
[3, 'Trả xong sáu', (t, u) => moi17(t, u, [['CHÚC MỪNG', -200, 1, 58, '#c63d33'], ['Khách hàng uy tín', -110, 1, 46], ['Được vay tới', 10, 1, 42]], { gio: '21:40', so: '80 TRIỆU' })],
[3, 'Họ mời Huy', (t, u) => HU17('tro17', t, u, { lo: .5, nhin: [0, .5] })],
[3, 'Huy nhẩm rất', (t, u) => bang9([['Vay lại', '80 triệu', 1, KEM], ['Trả khoản đang giấu', '− 35', H(t, 3, 'Lấy ba mươi', .2), '#ffb8a6'], ['Nhập dép mùa hè', '45', H(t, 3, 'Còn bốn mươi', .2), '#9be0ac']], 190)],
[3, 'Bán hết là', (t, u) => HU17('tro17', t, u, { mieng: -.6, lo: 0, nhin: [.3, -.3] })],
[3, 'Nghe thì ổn', (t, u) => cuaSo6(t, u, D7('huy17', 700, t, { tayT: [-30, -70], tayP: [40, -70] }, { mieng: -.4, lo: .1, xoay: .5, nhin: [.6, -.1] }, 1.7, 1230), { mua: 0 })],
[3, 'Chỉ là chín', (t, u) => bang9([['Nợ', '95 triệu', 1, KEM], ['Bố mẹ trả đỡ', '− 60', H(t, 3, 'bố mẹ đã', .2), '#9be0ac'], ['Tuần sau, lại nợ', '80 triệu', H(t, 3, 'Mà ngay tuần', .3), '#ffb8a6']], 190)],
// 3
[4, 'Hè năm ấy', (t, u) => depMua(t, u)],
[4, 'Tới kỳ góp', (t, u) => viRong6(t, u, 'huy17m')],
[4, 'Huy lại mở', (t, u) => HT17(t, u, { lo: .8 }, { n: 6, z: 1.2, y: 660 }, 'huy17m')],
[4, 'Chỗ này cũng', (t, u) => moi17(t, u, [['Chào anh Huy!', -190, 1, 54, '#5a4a9a'], ['Khách hàng uy tín', -90, H(t, 4, 'Cũng gọi Huy', .2), 46]], { gio: '22:05', ten: 'Vay Nhanh', m: '#5a4a9a', so: H(t, 4, 'Lần này được', .1) > .5 ? '45 TRIỆU' : '' })],
[4, 'Từ đó Huy', (t, u) => luoi + g('translate(520,440)', hop(-240, -120, 480, 240, '#5a4a9a', 24, 9) + chu(0, 24, 'Chỗ này', 78, '#fff', 800, 'middle')) + g('translate(1400,440)', hop(-240, -120, 480, 240, '#c63d33', 24, 9) + chu(0, 24, 'Chỗ kia', 78, '#fff', 800, 'middle')) + p('M790,440H1100', 'none', '#ffd36a', 18, `stroke-dasharray="34 22" stroke-dashoffset="${-t * 90}"`) + p('M1100,400L1140,440L1100,480z', '#ffd36a', 'none', 0) + chu(960, 700, 'vay chỗ này, góp chỗ kia', 64, KEM, 700, 'middle')],
[4, 'Và mùng một', (t, u) => nh9(t, u, [[-60, ['Người nhận: Mẹ'], 1, '#fff', DEN, 44]], { so: '− 5.000.000 đ', soM: '#c8402c', gio: '07:55', nen: 'toi' })],
[4, 'Tháng tư tháng', (t, u) => LICH2(t, u, s => s === 'Tháng tư' ? 1 : H(t, 4, s, .2))],
[4, 'Hễ gửi muộn', (t, u) => HUM17('tro17', t, u, { lo: 1.3, nhin: [.5, 0], mieng: .4 })],
[4, 'Sợ bố gọi', (t, u) => goi17(t, u, 'Bố', 'đang gọi...', '08:20', 'bao17')],
[4, 'Bà Cúc thì', (t, u) => nha17(t, u, D7('cuc17', 760, t, { tayT: [-34, -86], tayP: [34, -86], gT: 1, gP: -1, vat: g('translate(0,-92) scale(.34)', PB(0, 0, 0, '')) }, { nhin: [0, .6], mieng: -.5 }, 1.26))],
[4, 'Bà bỏ vào', (t, u) => PBH(t, u)],
[4, 'Bà định để', (t, u) => CU17('n17', t, u, { mieng: -.7, lo: .1, nhin: [.3, -.3] })],
// 4
[5, 'Giữa tháng tám', (t, u) => chuong6(t, u, 'bao17')],
[5, 'Đầu dây bên', (t, u) => nha17(t, u, D7('bao17', 760, t, { ...nghe9, vat: g('translate(50,-262) rotate(12)', hop(-13, -40, 26, 80, '#c8503c', 8, 5)) }, { nhin: [.3, 0], lo: .3 }))],
[5, 'Bác ơi anh', (t, u) => mat('letan', 'cc17', t, u, { mieng: -.4, lo: .2, ...N_(t) })],
[5, 'Ông Bảo hỏi', (t, u) => BA17('n17', t, u, { lo: .8, ...N_(t), nhin: [.3, 0] })],
[5, 'Cô ấy đáp', (t, u) => moi17(t, u, [['Người thân', -170, 1, 50, XAM], ['Bố: ông Bảo', -80, 1, 58], ['số điện thoại nhà', -10, 1, 42]], { ten: 'Hồ sơ vay', m: '#5a4a9a' }).replace('VAY NGAY', 'GỌI')],
[5, 'Ông đặt máy', (t, u) => BA17('n17', t, u, { lo: 1, nhin: [0, .6], mieng: .3 })],
[5, 'Cái đồng hồ', (t, u) => banGo('#7d5636', '#6b482c') + g(`translate(960,480) scale(${1.02 + .05 * u})`, `<circle r="290" fill="#c9d3d7" stroke="${L}" stroke-width="16"/>` + mat17(240, 70, 200) + hop(290, -44, 90, 88, '#ffd25e', 12, 11)) + gocToi],
[5, 'Tối đó Huy', (t, u) => nhaNgoai6(t, u, D7('huy17m', 990 + 60 * em(u * 1.3 - .3), t, {}, { lo: 1, nhin: [.3, .6], xoay: .3 }, 1.15, 985), { dem: 1, z: 1.2, x: 1010, y: 640 })],
[5, 'Tám mươi triệu', (t, u) => HUM17('n17d', t, u, { lo: 1.3, ...N_(t), nhin: [0, .4] })],
// 5
[6, 'Bà Cúc vào', (t, u) => AN17(t, u, [['bao17', 480, { lo: 1 }], ['cuc17', 1440, { lo: .8, nhin: [-.6, .4] }, { tayT: [-90, -56] }], ['huy17m', 960, { lo: 1, nhin: [.3, .6] }]], g('translate(1230,770) scale(.42)', PB(0, 0, -5, 'CHO HUY')), { dem: 1 })],
[6, 'Bên trong là', (t, u) => banGo('#c8b48a', '#b7a274') + g(`translate(960,460) scale(${1 + .05 * u})`, [0, 1, 2, 3].map(i => lan_(kep(u * 6 - i), g(`translate(${-520 + i * 340},${-40 + 30 * (i % 2)}) rotate(${-6 + i * 4})`, hop(-150, -80, 300, 160, '#8fb0a0', 6, 8) + hop(-150, -92, 300, 160, '#a9c8b8', 6, 8) + chu(0, 8, '5 triệu', 62, '#23405a', 800, 'middle')))).join('') + chu(0, 270, '4 tháng = 20 triệu', 92, '#7a3b2a', 800, 'middle')) + gocToi],
[6, 'Huy nhìn hai', (t, u) => PBH(t, u, 1, 1).replace(gocToi, '') + tayX(1390, 660 + 3 * S1(t * 11), 'huy17m', { k: 1.05, r: -10 }) + tayX(540, 690 + 3 * S1(t * 11 + 1), 'huy17m', { s: -1, k: 1.05, r: -10 }) + gocToi],
[6, 'trên phong bì', (t, u) => HUM17('n17d', t, u, { lo: 1.5, mieng: .5, nhin: [0, .7] })],
[6, 'Còn thiếu sáu', (t, u) => cotTut6(t, u, [['Lúc đầu', 200, '#5fae8a'], ['Sau lần một', 140, '#d9a23c'], ['Sau lần hai', 80, '#d8604c']])],
[6, 'Ông Bảo bắt', (t, u) => banTren6(['#5c4a3a', '#4d3d30', '#a5733f', '#8f6233'], g(`translate(900,${tron(300, 500, em(u * 2))}) rotate(4)`, hop(-230, -290, 460, 580, '#fdfaf0', 4, 9) + [0, 1, 2, 3, 4].map(i => p(`M-180,${-170 + i * 90}H180`, 'none', '#d0cbb8', 6)).join('')) + g(`translate(1180,560) rotate(24)`, hop(-12, -150, 24, 270, '#23405a', 8, 7) + p('M-12,120L0,154L12,120z', '#d9b04a', L, 6)) + tayX(980, tron(110, 320, em(u * 2)), 'bao17', { k: .95, r: -30 }) + tayX(tron(100, 520, em(u * 2 - .9)), 760, 'huy17m', { s: -1, k: .95, r: -8 }))],
[6, 'Tôi xin hứa', (t, u) => camKet(t, u, { ky: kep(u * 1.6) })],
[6, 'Ông đọc gấp', (t, u) => BA17('n17d', t, u, { lo: .4, nhin: [0, .7] })],
[6, 'cho vào ngăn', (t, u) => quay(960, 540, 1.03 + .05 * u, '<rect x="-300" y="-300" width="2600" height="1800" fill="#8f5530"/>' + hop(260, 180, 1400, 760, '#5a3420', 10, 13) + rang17(480, 380, 70, 10) + rang17(660, 700, 50, 30, '#b9c4c9') + [0, 1, 2].map(i => `<circle cx="${1400 - i * 30}" cy="${330 + i * 190}" r="${72 - i * 8}" fill="none" stroke="#b9c4c9" stroke-width="9"/><circle cx="${1400 - i * 30}" cy="${330 + i * 190}" r="${44 - i * 6}" fill="none" stroke="#b9c4c9" stroke-width="8"/>`).join('') + g(`translate(960,${540 - 200 * (1 - kep(u * 2.4))}) rotate(-7)`, hop(-240, -150, 480, 300, '#fdfaf0', 4, 9) + p('M0,-150V150', 'none', '#d9d2c0', 6) + chu(0, 16, 'CAM KẾT', 74, '#23405a', 800, 'middle'))) + gocToi],
[6, 'Rồi ông nói', (t, u) => QV(t, u, 'n17d', 'huy17m', 'bao17', { gian: .5, lo: .3, ...N_(t) }, { tayT: [-40, -20], tayP: [80, -60], gP: 1 }, { k: 6, nd: '' })],
[6, 'Bố nói thật', (t, u) => BA17('n17d', t, u, { gian: .6, lo: .3, ...N_(t) }, { z: 1.46 })],
[6, 'Ra tới cửa', (t, u) => CUA2(t, u, { ...N_(t) }, {}, { z: 1.06 })],
[6, 'Còn nữa không', (t, u) => BA17('n17d', t, u, { lo: .9, ...N_(t), nhin: [.4, .1] })],
// 6
[7, 'Lần này Huy', (t, u) => HUM17('n17d', t, u, { lo: 1.1, noi: .3 * kep(u * 3), nhin: [-.4, .2] })],
[7, 'Còn bốn mươi', (t, u) => luoi + lan_(1, chuTo('còn 45 triệu nữa', 960, 420, 150, '#ffb8a6')) + chu(960, 560, 'câu chưa nói ra', 62, KEM, 700, 'middle')],
[7, 'Nhưng Huy thấy', (t, u) => cua16(t, u, D7('bao17', 900, t, { tayT: [-150, -196], gT: 1 }, { lo: 1, mi: .4, xoay: .2, nhin: [.3, .5] }, 1.5, 1130), { dem: 1, z: 1.12, x: 930, y: 610 }) + lung('huy17m', 1560, 760, 1.3, t, -6)],
[7, 'Bàn tay cả', (t, u) => banGo('#7d5636', '#6b482c') + g(`translate(${960 + 3 * Math.sin(t * 23)},500) scale(${1 + .05 * u})`, p('M900,-60H260Q80,-120 -120,-90Q-320,-70 -330,-30Q-310,0 -160,-10Q-330,30 -320,66Q-290,90 -120,60Q-200,110 -170,136Q-60,150 120,120Q300,130 900,140z', '#bf8d66', L, 13) + p('M-120,-10H30M-90,60H50', 'none', '#855a40', 8) + rang17(-390, -30, 30, t * 5)) + gocToi],
[7, 'Hết rồi ạ', (t, u) => HUM17('n17d', t, u, { lo: 1, ...N_(t), nhin: [-.1, .5] })],
[7, 'Ông Bảo gật', (t, u) => BA17('n17d', t, u, { lo: .7, nhin: [.2, .5] })],
[7, 'Ông nhìn xuống', (t, u) => coTay(t, u, { tay: '#6d7280' })],
[7, 'Đêm ấy bà', (t, u) => GIUONG2(t, u, 'bao17', 'cuc17', { nhin: [0, -.5] }, { ...N_(t), nhin: [-.7, 0] })],
[7, 'Ông bảo tôi', (t, u) => BA17('n17d', t, u, { lo: .5, ...N_(t), nhin: [.5, -.2] })],
[7, 'Bà lắng tai', (t, u) => lacCan(t, u, { nen: '#8f8468' })],
[7, 'Ông nằm im', (t, u) => nguN('bao17', t, u, { lo: .9, nhin: [0, -.2], mi: .1 }, { chan: '#6d7a8a' })],
[7, 'Cái trên tường', (t, u) => nha17(t, u, sangLen(1290, 380, 520, '#cfe0f5', .22) + p(`M300,${930 + 4 * S1(t * 1.6)}Q700,850 1040,900T1760,900V1500H300z`, '#4a5a7a', L, 12) + p('M340,1010Q740,930 1080,980T1740,980', 'none', '#66779a', 9), { dem: 1, ban: 0, z: 1.42, x: 1120, y: 480 })],
];
const TAP = taoTap({ so: 2, ten: 'Khách hàng uy tín', tenTap: 'LẦN CUỐI · TẬP 2', moTen: 'Ông Bảo sửa', CANH, ket: ['TẬP 3', 'ĐỪNG NÓI VỚI BỐ'], GHEP2: ['đầu tháng', 'bà cúc', 'ông bảo', 'con trai', 'biết nghĩ', 'đi vay', 'đồng hồ', 'bánh cuốn', 'món nợ', 'dưỡng già', 'lần cuối', 'ba mươi lăm', 'uy tín', 'khách hàng', 'chỗ vay', 'mùa hè', 'bốn mươi lăm', 'tuần sau', 'kỳ góp', 'mùng một', 'tháng tư', 'tháng năm', 'tháng sáu', 'tháng bảy', 'gọi điện', 'hôm nọ', 'phong bì', 'hai chữ', 'cưới vợ', 'tháng tám', 'đổ chuông', 'đầu dây', 'giọng nữ', 'lịch sự', 'người thân', 'lên dây', 'vặn tiếp', 'cam kết', 'nắn nót', 'dây cót', 'ngăn kéo', 'khung cửa', 'bàn tay', 'bánh răng', 'hạt gạo', 'xoay xoay', 'dây đồng', 'lắng tai', 'trên tường'] });
const TIENG = [];
const khung = TAP.khung, HET = TAP.HET;
