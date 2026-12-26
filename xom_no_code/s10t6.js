// Hẹn ba năm, tập 6: Hẹn ba năm. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const TVS = (t, u, d = {}, o = {}) => TVN('ct13', t, u, d, o);
const TRON = { tv: 0, tl: 0, tu: 0, gi: 0, ban: 0, chieu: 1, vet: 1 };
const SAM = { tv: 1, tl: 1, tu: 1, gi: 1 };                                  // nhà đã sắm lại
const congX = (t, u, a, b = '') => xuongM13(t, u, a + b);
const goiTV = (t, u, a = {}, b = {}) => haiDau(t, u, 'nam13k', 'tuvan13', { lo: .8, mieng: .1, ...a }, { lo: .3, mieng: -.2, ...b }, [0, 0], ['#3d5a63', '#5f8f86']);
const TUONG3 = [['Lương ấy, đã trừ hết chưa?', 'Lương ấy đã', 330], ['Tiền đưa ai, giấy đâu?', 'Tiền đưa ai', 520], ['Xưởng hết việc, gọi số nào?', 'Xưởng hết việc', 710]];
const tuong3 = (t, u, het = 0, them = '') => tuongPhan(t, u, TUONG3.map(([s, c, y], i) => [s, het ? 1 : H(t, 9, c, 1.5) + .001, y, 104, i === 1 ? '#ffe08a' : '#fbfaf2']), { them });
const CANH = [
[1, 'Hồi tháng tư', (t, u) => tuan13(t, u, H(t, 1, 'khi xưởng chỉ', .3))],
[1, 'Thế hai ngày', (t, u) => mat('nam13x', 'xuong13', t, u, { mu: '#f4f8fa', lo: .9, mieng: .2, ...N_(t) })],
[1, 'Người ta bảo', (t, u) => tuan13(t, u, 1, 1)],
[1, 'Và cậu đã', (t, u) => mat('nam13x', 'xuong13', t, u, { mu: '#f4f8fa', lo: 1.2, mieng: .3, nhin: [.2, .5] }, { z: 1.5 })],
[1, 'Năm tháng sau', (t, u) => TVS(t, u, { mieng: -.4, ...N_(t) })],
[1, 'Câu trả lời', (t, u) => chu9([['42 triệu đồng', 1, '#ffd36a', 190]], 540)],
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Nam đi Nhật')), 1],
[2, 'Nam đi Nhật', (t, u) => bang9([['Vay ngân hàng', '150 triệu', 1, '#ffb8a6'], ['Môi giới, không giấy', '40 triệu', H(t, 2, 'đưa thêm môi', .3), '#ffb8a6']], 330)],
[2, 'Xưởng ít việc', (t, u) => gaSau(t, u, D('nam13k', 760, t, {}, { lo: 1.2, mieng: .3, xoay: .3, nhin: [.5, .1] }, 1.35, 1040) + vali13(590, 1035, 1))],
[2, 'Đêm ấy cả', (t, u) => goiHinh(t, u, nhaT(t, 0, AN9('thuan13n', 760, t, {}, { mieng: -1, lo: .2 }, 1.3, 980) + AN9('man13', 1090, t, {}, { mieng: -1, lo: .2 }, 1.25, 980) + AN9('ngoc13n', 1380, t, {}, { mieng: -1, lo: 0 }, 1.15, 980), { ...TRON, dem: 1, x: 1060, z: 1.2, y: 640 }), F_(m9('nam13k', {}), 'phong13', t, 0, { mieng: -1 }), { gio: '22:15', ten: 'Nhà' })],
[2, 'Và sáng hôm', (t, u) => soTay13(t, u, 1)],
// 2
[3, 'Người nghe máy', (t, u) => TVS(t, u, { mieng: -.6, lo: .1 })],
[3, 'Nam kể một', (t, u) => goiTV(t, u, N_(t))],
[3, 'hai ngày nghỉ', (t, u) => TVS(t, u, { lo: .5, mieng: 0, ...N_(t) })],
[3, 'Xưởng cho nghỉ', (t, u) => NAK('phong13', t, u, { lo: .7, mieng: .1, ...N_(t) })],
[3, 'Vậy thì theo', (t, u) => haiSo(t, 1, 'Xưởng cho nghỉ', 'vẫn phải trả', H(t, 3, 'ít nhất sáu', .3), 'Ít nhất', '60% lương', KEM, '#9be0ac')],
[3, 'Nam nhìn tờ', (t, u) => toLuong(t, u, { tren: '21.000.000', duoi: '11.000.000' })],
[3, 'Chị nói em', (t, u) => bang9([['1', 'giữ hết tờ lương', 1], ['2', 'ghi từng ngày nghỉ', H(t, 3, 'Ghi ra từng', .3)], ['3', 'xin chuyển xưởng', H(t, 3, 'em có thể', .3), '#9be0ac']], 270)],
[3, 'Chuyển đàng hoàng', (t, u) => TVS(t, u, { mieng: -.4, ...N_(t) }, { z: 1.46 })],
[3, 'Nam ghi từng', (t, u) => phong13(t, u, AN13('nam13k', 960, t, { tayT: [-34, -80], tayP: [30 + 10 * Math.sin(t * 5), -88], gT: 1, gP: -1, vat: hop(-54, -112, 108, 44, '#fdfaf0', 4, 6) }, { nhin: [0, .7], lo: .4 }, 1.5, 990), { luc_: 0, dem: 0 })],
[3, 'nếu người ta', (t, u) => mat('luc13k', 'toi13', t, u, { nham: .3, lo: 1.5, mieng: .5, nhin: [0, .4] })],
[3, 'Chị im một', (t, u) => TVS(t, u, { lo: 1.1, mieng: .2, ...(t > T_(3, 'Bảo bạn em') ? N_(t) : {}) })],
// 3
[4, 'Người của bên', (t, u) => congX(t, u, D('chu13', 700, t, { tayT: [-30, -84], tayP: [30, -84], gT: 1, gP: -1, vat: [0, 1, 2, 3].map(i => hop(-70 + 3 * Math.sin(t * 9), -100 - i * 26, 140, 26, ['#5b93a8', '#e8a33a', '#c8443a', '#6fa35c'][i], 4, 6)).join('') }, { lo: 1.1, mieng: .3, nhin: [0, .3] }, 1.35, 1040), D('tuvan13', 1260, t, {}, { xoay: -.3, nhin: [-.5, .2], lo: .3 }, 1.32, 1040))],
[4, 'Tính lại mỗi', (t, u) => phepTru(t, u, [['Lương ngày nghỉ', '14 triệu', 1], ['Được trả', '60%', H(t, 4, 'Sáu mươi phần', .3), '#9be0ac'], ['Số tháng', '× 5', H(t, 4, 'nhân năm tháng', .3)]], ['Tổng', '42 triệu', H(t, 4, 'là bốn mươi', .3)])],
[4, 'Ông không cãi', (t, u) => CHU13('xuong13', t, u, { lo: 1.2, mieng: .2, ...N_(t) })],
[4, 'Nhưng tôi sợ', (t, u) => CHU13('xuong13', t, u, { lo: 1.5, mieng: .4, khoc: .4, nhin: [0, .5], ...N_(t) }, { z: 1.46 })],
[4, 'Nam nghe phiên', (t, u) => NAK('xuong13', t, u, { lo: 1.2, mieng: .3 })],
[4, 'Hóa ra người', (t, u) => baMat(t, u, ['chu13', 'thuan13n', 'nam13k'], () => ({ lo: 1.1, mieng: .1, nhin: [0, .3] }), 'xuong13')],
[4, 'Xưởng chỉ còn', (t, u) => haiSo(t, 1, 'Phải trả', '42 triệu', H(t, 4, 'hai mươi mốt', .3), 'Trả nổi', '21 triệu', KEM, '#ffd36a')],
[4, 'Rồi xưởng đóng', (t, u) => congX(t, u, g('translate(960,740) scale(1.15)', nguoi('chu13', { nghieng: 20, tayT: [-30, 0], tayP: [40, 0], dau: { lo: 1.1, mi: .9, mieng: .1 } })), D('nam13k', 1420, t, {}, { xoay: -.4, nhin: [-.6, .2], lo: 1 }, 1.3, 1040))],
// 4
[5, 'Cũng tháng ấy', (t, u) => ngoaiDuong(t, u, DIBO('ngoc13', 700 + 180 * u, t, {}, { lo: .5 }, 1.2, 1000) + DIBO('thuan13t', 980 + 180 * u, t * .7, {}, { lo: 1.1, mieng: .3 }, 1.3, 1010))],
[5, 'Cô nhân viên', (t, u) => congTy13(t, u, D('nvct13', 960, t, {}, { lo: .4, nhin: [0, .6] }, 1.25, 1010) + banCT(960, 780) + D('thuan13t', 420, t, {}, { xoay: .4, nhin: [.6, .1], lo: .8 }, 1.3, 1080) + D('ngoc13', 1540, t, {}, { xoay: -.4, nhin: [-.6, .1], lo: .6 }, 1.2, 1080))],
[5, 'Bên cháu chỉ', (t, u) => mat('nvct13', 'ct13', t, u, { lo: .8, mieng: .1, xoay: .15 * Math.sin(t * 3), ...N_(t) })],
[5, 'Không có khoản', (t, u) => bang9([['Công ty đã thu', '120 triệu', 1], ['Tiền giữ chỗ', 'không có', H(t, 5, 'nào là tiền', .3), '#ff9a86']], 330)],
[5, 'Ông Thuận đứng', (t, u) => F_(m9('thuan13t', { nham: .2 }), 'ct13', t, u, { lo: 1.5, mieng: .5 })],
[5, 'Bốn mươi triệu', (t, u) => sanT(t, u, xeBG(1000, 1000, 1.3), { z: 1.1 })],
[5, 'Ngọc mở điện', (t, u) => tinC(t, u, [['b', -190, ['Cháu nhận đủ', '40 triệu', 'của hai bác rồi nhé'], H(t, 5, 'Cháu nhận đủ', .3)]], { nen: 'luc', z: 1.18 })],
[5, 'Công ty gọi', (t, u) => nhaT(t, u, AN9('cuong13', 1060, t, {}, { lo: 1.4, mieng: .4, nhin: [0, .7] }, 1.4, 980) + D('man13', 560, t, {}, { xoay: .4, nhin: [.6, .4], lo: .8 }, 1.3, 1030), { ...TRON, chieu: 0, dem: 1 })],
[5, 'Cháu chỉ được', (t, u) => CUO('nhaTd', t, u, { lo: 1.4, mieng: .4, nhin: [0, .5], ...N_(t) })],
[5, 'Bà Mận đặt', (t, u) => nhaT(t, u, g('translate(960,960) scale(1.7)', gheNhua(0, 0) + hop(-44, -82, 88, 12, '#fdfdf6', 2, 5)) + AN9('cuong13', 1330, t, {}, { lo: 1.4, mieng: .3, xoay: -.3, nhin: [-.5, .5] }, 1.4, 990) + D('man13', 560, t, {}, { xoay: .4, nhin: [.6, .4], lo: .5, ...(t > T_(5, 'Thì cháu cứ') ? N_(t) : {}) }, 1.35, 1040), { ...TRON, chieu: 0, dem: 1 })],
[5, 'Cường viết', (t, u) => giayNo(t, u, [['Tôi là Cường, có nhận', 1], ['40.000.000 đ tiền giữ chỗ.', 1], ['Trả ngay 15.000.000 đ.', H(t, 5, 'Trả ngay mười', .4)], ['Còn lại trả dần.', H(t, 5, 'còn lại trả', .4)]])],
[5, 'Sau ba lần', (t, u) => haiSo(t, 1, 'Đòi được', '25 triệu', H(t, 5, 'Mất mười lăm', .3), 'Mất', '15 triệu', '#9be0ac', '#ff9a86')],
[5, 'Nhưng cái tin', (t, u) => MAN('nhaTd', t, u, { lo: .4, mieng: -.6, nhin: [0, .5] })],
// 5
[6, 'Nam chờ gần', (t, u) => tuyet13(t, u, D('nam13k', 660, t, {}, { lo: .3, mieng: -.4 }, 1.32, 1060) + vali13(830, 1020, .9))],
[6, 'Vẫn làm đồ', (t, u) => tuyet13(t, u, DIBO('nam13k', 520 + 300 * u, t * .7, {}, { lo: .8, mieng: .2 }, 1.32, 1070))],
[6, 'Lương vẫn thế', (t, u) => haiSo(t, 1, 'Lương', '35 triệu', H(t, 6, 'Mỗi tháng gửi', .3), 'Gửi về', '17 triệu', KEM, '#9be0ac')],
[6, 'Khác một điều', (t, u) => goiHinh(t, u, phong13(t, 0, AN13('nam13k', 1010, t, {}, { mieng: -.9, lo: 0, nhin: [0, .1] }, 1.4, 990), { luc_: 0, mi: 0, dem: 0 }), F_(m9('man13', {}), 'nhaT', t, 0, { mieng: -.9 }), { ten: 'Nam' })],
[6, 'Còn anh Lực', (t, u) => vien11(t, u, giuong12(1240, 800, 1.1, t, { lo: 1, mieng: .1 }, 'luc13'))],
[6, 'rồi phải về', (t, u) => bayDi(t, u)],
[6, 'Nợ của anh', (t, u) => bang9([['Quay lại Nhật', 'không được', 1, '#ff9a86'], ['Lực còn nợ', 'hơn 100 triệu', H(t, 6, 'Nợ của anh', .3), '#ffb8a6']], 330)],
[6, 'Hôm về anh', (t, u) => anhLuc13(t, u)],
[6, 'Anh nhắn đúng', (t, u) => tinT(t, u, [['b', -190, ['Nghèo, nhưng nó biết', 'anh là ai rồi.'], H(t, 6, 'Nghèo nhưng nó', .3)]], { ten: 'Anh Lực', gio: '20:41', nen: 'tim', z: 1.16 })],
// 6
[7, 'Tháng mười đúng', (t, u) => lichN(t, u, '3 năm', 'THÁNG 10').replace('font-size="400"', 'font-size="155"')],
[7, 'Năm giờ sáng', (t, u) => banGo('#6b4a38', '#5a3d2e') + g(`translate(1240,500) scale(1.5)`, `<circle r="92" fill="#b9c2c6" stroke="${L}" stroke-width="10"/><circle cy="-14" r="24" fill="${L}"/>` + p('M-14,0H14L20,52H-20z', L, L, 4)) + g(`translate(${660 + 170 * em(kep(u * 1.6))},420) scale(2.1)`, chiaKhoa13(0, 0)) + gocToi],
[7, 'Bà Mận đang', (t, u) => bepT(t, u, D('man13', 760, t, { tayT: [-120, -118], gT: -1 }, { doi: 1, xoay: .4, nhin: [.6, 0], lo: .8, mieng: -.1 }, 1.3, 1030), { dem: 1 })],
[7, 'Nam đứng ở', (t, u) => cuaVao(t, u, D('nam13v', 940, t, {}, { mieng: -.8, lo: .3 }, 1.35, 1030) + vali13(1130, 1030, .95))],
[7, 'Cậu giơ cái', (t, u) => cuaVao(t, u, D('nam13v', 940, t, { tayP: [104, -210], gP: -1, vat: g('translate(118,-236) rotate(-60) scale(.36)', chiaKhoa13(0, 0)) }, { mieng: -1, lo: .3, ...(t > T_(7, 'Con không phải') ? N_(t) : {}) }, 1.45, 1060) + vali13(1140, 1040, .95))],
[7, 'Khoản vay đã', (t, u) => haiSo(t, 1, 'Khoản vay', 'trả xong', H(t, 7, 'Nhưng bà Mận', .3), 'Sổ đỏ', 'chưa lấy', '#9be0ac', '#ffd36a')],
[7, 'Bà bảo đã', (t, u) => MAN('nhaT', t, u, { mieng: -.7, lo: .4, ...N_(t) })],
[7, 'Sáng ấy ở', (t, u) => nganHang(t, u, D('nvct13', 1010, t, { tayT: [-86, -100], gT: 1, vat: soDo13(-104, -122, .22, -6) }, { mieng: -.7, xoay: -.3, nhin: [-.5, .2] }, 1.2, 1000) + D('man13', 380, t, {}, { xoay: .4, nhin: [.6, .1], mieng: -.6, lo: .8 }, 1.3, 1090) + D('nam13v', 620, t, {}, { xoay: .4, nhin: [.6, .1], mieng: -.7 }, 1.32, 1090), { z: 1.05 })],
[7, 'Bà Mận vuốt', (t, u) => canSoDo(t, u)],
// 7
[8, 'Về nhà ông', (t, u) => tuongPhan(t, u, DONG35(1, 1, 1), { mo: .5 })],
[8, 'Hai bố con', (t, u) => bepT(t, u, AN13('thuan13', 860, t, {}, { xoay: .3, nhin: [.5, .1], mieng: -.2 }, 1.4, 985) + AN13('nam13v', 1300, t, { tayT: [-34, -80], tayP: [30 + 8 * Math.sin(t * 5), -86], gT: 1, gP: -1, vat: hop(-50, -110, 100, 40, '#fdfaf0', 4, 6) }, { xoay: -.3, nhin: [-.3, .6] }, 1.4, 985), { phan: 1 })],
[8, 'Ba năm Nam', (t, u) => bang9([['Ba năm gửi về', 'hơn 500 triệu', 1], ['Ngân hàng, chữa lưng, nợ', 'đã trả', H(t, 8, 'Trả ngân hàng', .3), '#ffb8a6'], ['Ngọc học, ăn uống', 'ba năm', H(t, 8, 'nuôi Ngọc học', .3), '#ffb8a6'], ['Còn lại', '190 triệu', H(t, 8, 'Còn lại một', .3), '#9be0ac']], 170)],
[8, 'Đúng bằng số', (t, u) => haiSo(t, 1, 'Còn lại', '190 triệu', H(t, 8, 'số tiền bỏ', .3), 'Bỏ ra lúc đi', '190 triệu')],
[8, 'Ông Thuận xóa', (t, u) => tuongPhan(t, u, [['1.260 triệu', 1, 330, 130, H(t, 8, 'viết con số', .3) > .5 ? '#97a081' : '#d9d2a0'], ['190 triệu', H(t, 8, 'viết con số', .9), 640, 240, '#ffe08a']].filter(x => x[1] > .02))],
[8, 'Ông lùi lại', (t, u) => THN('nhaT', t, u, { lo: .2, mieng: -.7, nhin: [.3, -.3] })],
[8, 'Ngoài sân có', (t, u) => sanT(t, u, xeBG(1060, 1000, 1.2).replace(/#4f8f8a/g, '#8a7f6a').replace(/#76b5ae/g, '#a89c84') + g('translate(800,712)', nguoi('ngoc13', { chanT: [-24, 86], chanP: [22, 86], tayT: [-30, -80], tayP: [30, -80], gT: 1, gP: -1, vat: hop(-52, -110, 104, 40, '#fdfaf0', 4, 6), dau: { nhin: [0, .7], lo: .1, mieng: -.4, mi: Math.max(.2, chop(t)) } })))],
[8, 'Con bé vừa', (t, u) => NGO('pho', t, u, { mieng: -1, lo: 0 })],
// 8
[9, 'Tối ấy cả', (t, u) => sanT(t, u, D('lien', 460, t, {}, { mieng: -.8 }, 1.15, 1000) + D('thao', 690, t, {}, { mieng: -.7 }, 1.15, 1000) + D('nam13v', 960, t, {}, { mieng: -.7, ...N_(t) }, 1.25, 1010) + D('dung11', 1220, t, {}, { mieng: -.8 }, 1.18, 1000) + D('lua', 1440, t, {}, { mieng: -.8 }, 1.1, 1000), { dem: 1, cua_: 1 })],
[9, 'Cậu kể thật', (t, u) => NAV('nhaTd', t, u, { mieng: -.6, lo: .6, ...N_(t) })],
[9, 'Cô Liên cười', (t, u) => mat('lien', 'nhaTd', t, u, { mieng: -1, lo: .2, khoc: .5, ...N_(t) })],
[9, 'Lúc vãn khách', (t, u) => nhaT(t, u, D('tn13', 1180, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: .6, ...N_(t) }, 1.3, 1030) + D('nam13v', 760, t, {}, { xoay: .3, nhin: [.5, 0], lo: .3 }, 1.32, 1030), { ...SAM, gi: 0, dem: 1 })],
[9, 'Nam không bảo', (t, u) => NAV('nhaTd', t, u, { lo: .7, mieng: 0, nhin: [.3, 0] })],
[9, 'Cậu lấy viên', (t, u) => bepT(t, u, D('nam13v', 860, t, { tayP: [114, -232], gP: 1 }, { xoay: .4, nhin: [.6, -.4] }, 1.35, 1040), { dem: 1, dong: ' ' })],
[9, 'Lương ấy đã', (t, u) => tuong3(t, u)],
[9, 'Em hỏi được', (t, u) => NAV('nhaTd', t, u, { lo: .5, mieng: -.3, ...N_(t) })],
[9, 'Cậu kia chụp', (t, u) => tuong3(t, u, 1, g('translate(960,560)', hop(-880, -400, 1760, 740, 'none', 40, 14, '#11181f') + p('M-820,-330v-20h70M820,-330v-20h-70M-820,270v20h70M820,270v20h-70', 'none', '#fff', 10)))],
[9, 'Nam nhìn theo', (t, u) => sanT(t, u, DIBO('tn13', 1240 + 260 * u, t, {}, {}, 1.2, 1000) + D('nam13v', 640, t, {}, { xoay: .4, nhin: [.6, 0], mieng: -.5, lo: .3 }, 1.32, 1030), { dem: 1, cua_: 1 })],
[9, 'Mà nếu đi', (t, u) => mat('nam13v', 'xomd', t, u, { mieng: -.7, lo: .3, ...N_(t) }, { z: 1.46 })],
];
const TAP = taoTap({ so: 6, ten: 'Hẹn ba năm', tenTap: 'HẸN BA NĂM · TẬP CUỐI', moTen: 'Nam đi Nhật', CANH, ket: ['XÓM NỢ · HẸN BA NĂM', 'HẾT'], GHEP2: ['câu hỏi', 'tiếng Việt', 'điện thoại', 'đáng giá', 'sổ đỏ', 'môi giới', 'giấy tờ', 'làm chui', 'nghe máy', 'miền Trung', 'ngắt lời', 'phần trăm', 'tờ lương', 'đàng hoàng', 'bên tư vấn', 'ông chủ', 'run run', 'phiên dịch', 'cúi chào', 'đóng cửa', 'đai lưng', 'nhân viên', 'giữ chỗ', 'ba gác', 'tin nhắn', 'cúi gằm', 'duy nhất', 'trả dần', 'phía bắc', 'đồ ăn', 'đầu gối', 'chủ nhật', 'đi viện', 'về nước', 'bó bột', 'đứa bé', 'chìa khóa', 'nhóm bếp', 'gọi cửa', 'khoản vay', 'ngân hàng', 'viên phấn', 'tường bếp', 'làn khói', 'chữa lưng', 'hàng xóm', 'ăn uống', 'con số', 'thùng xe', 'học bài', 'sư phạm', 'phong bì', 'nước mắt', 'vãn khách', 'thanh niên', 'đầu xóm', 'phép nhân', 'bức tường', 'cả phòng', 'tư vấn', 'từng ngày'] });
const TIENG = [['sot_giay', 5, 'Cường viết'], ['ting', 6, 'Nghèo nhưng nó', -17]];
const khung = TAP.khung, HET = TAP.HET;
