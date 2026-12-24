// Lãi thật, tập 1: Cái bàn nâng. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const KD = (t, u, d = {}, o = {}) => mat('khoa', 'dem', t, u, { lo: .7, mieng: .1, nhin: [0, .5], nham: .1, ...d }, { sl: .4, ...o });
const TI = (t, u, d = {}, o = {}) => mat('tien', 'tiemdt', t, u, { lo: -.1, mieng: -.7, nhin: [.1, 0], nham: .15, ...d }, o);
const DU = (n, t, u, d = {}, o = {}) => mat('dung', n, t, u, { lo: .2, mieng: -.4, nhin: [.1, .1], nham: .15, ...d }, o);
const gara = (t, u, nd, { z = 1.1, x = 960, y = 640, som = 0 } = {}) => quay(x, y, z + .06 * u, tiem(t, nd) + (som ? '<rect x="-400" y="-400" width="2800" height="2000" fill="#1c3350" opacity=".42"/>' : '')) + gocToi;
const haiNguoiKhieng = (t, x) => DIBO('m2', x - 330, t, { tayT: [40, -96], tayP: [70, -96] }, { xoay: .4 }, 1.15, 1000) + banNang(x, 900, .95, .1) + DIBO('m5', x + 330, t + .3, { tayT: [-70, -96], tayP: [-40, -96] }, { xoay: .4 }, 1.15, 1000);
const lamCoi = (t, x = 760, d = {}, y = 950) => g(`translate(${x},${y}) scale(1.12)`, nguoi('lam', { chan: 'coi', tayT: [70, -76], tayP: [104, -50 + 8 * Math.sin(t * 5)], nghieng: 8, tho: Math.sin(t * 1.8), dau: { xoay: .5, nhin: [.6, .7], lo: .3, mieng: 0, mi: Math.max(.25, chop(t)), ...d } }));
const xeDuoi = (t, x = 1130, y = 966) => g(`translate(${x},${y}) scale(1.35)`, xe(t));
const ungTien = (t, u, gio) => man(t, 'luc', giaoDien(gio, 'Ngân hàng', '#1f7a56', bong(-206, -240, 412, ['Tiền đã về'], '#d7efe0', '#1f7a56', noi(u, .1, .25), 46) + lan_(noi(u, .25, .4), tien(-70, u && gio === '10:12' ? '+2.000.000 đ' : '+16.000.000 đ', '#1f7a56', 54))), { z: 1.12 + .05 * u });
const CONGIA = [['Sáng hôm sau', '4.200.000 đ'], ['Sang ngày thứ', '6.000.000 đ'], ['Ngày thứ năm', '9.000.000 đ']];
const quanXom = (t, u, a, b, da = {}, db = {}, o = {}) => NEP(t, u, D(a, 700, t, { chan: 'an', tayT: [-50, -40], tayP: [50, -40] }, { xoay: .4, nhin: [.6, 0], lo: .1, mieng: -.4, ...da }, 1.15, 1000) + banQuan(dia(880, 756, .5)) + D(b, 1420, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: 0, mieng: -.5, ...db }, 1.15, 1080), { quay: 0, ...o });
const haiSo = (t, k1, a, b, k2, c, d, m1 = KEM, m2 = '#ffd36a') => luoi + lan_(k1, chu(560, 300, a, 62, KEM, 700, 'middle') + chuTo(b, 560, 480, 130, m1)) + lan_(k2, chu(1360, 300, c, 62, KEM, 700, 'middle') + chuTo(d, 1360, 480, 130, m2));
const phoDung = (t, x, G_, nd, u, z = 1.12) => quay(960, 640, z + .05 * u, pho(t, x, G_, { y: 890, nguoiXe: '', bong: 0 }) + nd) + gocToi;
const CANH = [
// 1. Năm giờ sáng
[1, 'Năm giờ sáng', (t, u) => gara(t, u, haiNguoiKhieng(t, 760 + 260 * u) + D('lam', 1560, t, {}, { xoay: -.4, nhin: [-.6, .1], lo: .8, mieng: .1 }, 1.15, 1000), { som: 1 })],
[1, 'Họ trả sáu', (t, u) => luoi + banNang(960, 560, 1, .5) + lan_(noi(u, .02, .12), chu(390, 330, 'bán lại', 58, KEM, 700, 'middle') + chuTo('6 triệu', 390, 470, 120, '#ffb8a6')) + lan_(H(t, 1, 'Năm tháng trước', .3), chu(1530, 330, 'lúc mua', 58, KEM, 700, 'middle') + chuTo('15 triệu', 1530, 470, 120, '#ffd36a'))],
[1, 'Chú Lâm đứng', (t, u) => gara(t, u, D('lam', 860, t, { tayP: [34, -40], gP: 1 }, { xoay: .5, nhin: [.7, 0], lo: .9, mieng: .2 }, 1.3, 1040), { som: 1, z: 1.24 })],
[1, 'Con trai chú', (t, u) => gara(t, u, D('khoa', 960, t, { tayT: [16, -90], tayP: [44, -40], gT: 1, vat: p(`M${30 + 10 * Math.sin(t * 3)},-140L${70 + 30 * Math.sin(t * 3)},206`, 'none', '#b98c4d', 13) + g(`translate(${70 + 30 * Math.sin(t * 3)},206)`, p('M-14,-10L-46,44H50L16,-10z', '#c9a24a', L, 6)) }, { nhin: [.1, .9], lo: 1.4, mieng: .4, nham: .3 }, 1.2, 1010), { som: 1 })],
[1, 'Chú không mắng', (t, u) => LA('tiemxe', t, u, { lo: .8, noi: .6 * dang(t, 1, 'còn nợ bà', 'Khoa đáp'), mieng: .1, nhin: [-.2, .1] }, { z: 1.4 })],
[1, 'Khoa đáp một', (t, u) => luoi + chanDung('khoa', 480, 440, 180, { lo: 1.4, mieng: .5, nhin: [0, .7], mi: Math.max(.35, chop(t)) }, 'Khoa') + lan_(H(t, 1, 'một trăm hai', .3), chu(1260, 290, 'nợ bà con trong xóm', 58, KEM, 700, 'middle') + chuTo('120 triệu', 1260, 490, 180, '#ffb8a6'))],
[1, 'Số tiền ấy', (t, u) => KH('tiemxe', t, u, { lo: 1.4, mieng: .4, nhin: [0, .3 - .3 * u] }, { z: 1.5 })],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Căn nhà đầu')), 1],
[2, 'Căn nhà đầu', (t, u) => gara(t, u, xeDuoi(t) + lamCoi(t, 790))],
[2, 'Khoa ở cùng', (t, u) => nhaLam(t, u, ngoi('lam', 740, t, { dau: { xoay: .3, nhin: [.5, .1], lo: 0, mieng: -.4 } }) + ngoi('khoa', 1180, t, { dau: { xoay: -.3, nhin: [-.5, .1], lo: 0, mieng: -.5 } }) + mamCom(t, 960))],
[2, 'làm thuê cho', (t, u) => tiemDT(t, u, oBan('khoa', 700, t) + oBan('tien', 1360, t, { lo: 0, mieng: -.4 }))],
[2, 'Chuyện của anh', (t, u) => luoi + lan_(noi(u, .05, .2), chanDung('lam', 560, 440, 180, { lo: .8, mieng: .2 }, 'cái lưng đau')) + lan_(H(t, 2, 'một lần thắng', .3), chanDung('khoa', 1360, 440, 180, { lo: -.1, mieng: -.8 }, 'một lần thắng'))],
// 2. Cái lưng
[3, 'Quay lại năm', (t, u) => luoi + chu(960, 330, 'quay lại năm tháng trước', 66, KEM, 700, 'middle') + chuTo('THÁNG BA', 960, 540, 170, '#ffd36a')],
[3, 'Chú Lâm sửa', (t, u) => gara(t, u, xeDuoi(t) + lamCoi(t, 790), { z: 1.2 })],
[3, 'Ba mươi năm ngồi', (t, u) => gara(t, u, xeDuoi(t, 1230) + lamCoi(t, 900, { lo: .6, mieng: .2 }), { z: 1.5, x: 1000, y: 760 })],
[3, 'Tối hôm ấy', (t, u) => gara(t, u, xeDuoi(t, 1150) + lamCoi(t, 800) + D('dung', 1580, t, {}, { xoay: -.4, nhin: [-.6, .4], lo: .3 }, 1.15, 1000), { som: .6 })],
[3, 'Sửa xong thì', (t, u) => LA('tiemxe', t, u, { lo: 1.4, mieng: .8, nham: .45, nhin: [0, .5] }, { z: 1.44, goc: 5 })],
[3, 'Khoa phải xốc', (t, u) => gara(t, u, xeDuoi(t, 1450) + g(`translate(0,${40 * (1 - em(u))})`, D('lam', 900, t, { nghieng: 14 * (1 - u) }, { nhin: [.1, .6], lo: 1.4, mieng: .7 }, 1.2, 1020)) + D('khoa', 700, t, { tayP: [120, -120], gP: -1 }, { xoay: .5, nhin: [.7, .2], lo: 1.3, mieng: .3 }, 1.25, 1020), { som: .6, z: 1.2 })],
[3, 'Bác sĩ dặn', (t, u) => luoi + g(`translate(960,430) scale(${1 + .05 * u})`, hop(-400, -330, 800, 640, '#fbf8ee', 8, 10) + chu(0, -230, 'DẶN CỦA BÁC SĨ', 58, XANHL, 800, 'middle') + p('M-330,-190H330', 'none', '#c9ccc4', 5) + lan_(H(t, 3, 'từ nay chú', .3), chu(0, -40, 'KHÔNG', 96, '#d3392c', 800, 'middle') + chu(0, 90, 'CÚI NGƯỜI', 96, DEN, 800, 'middle')))],
[3, 'Chú Lâm cười', (t, u) => LA('tiemxe', t, u, { lo: .2, mieng: -.8, noi: .6 * dang(t, 3, 'Không cúi thì', 'Có một thứ') }, { z: 1.4 })],
[3, 'Có một thứ', (t, u) => luoi + xeTrenBan(t, 960, 850, 1.25, 0) + lan_(H(t, 3, 'cái bàn nâng', .3), chuTo('BÀN NÂNG XE', 960, 230, 110, '#ffd36a'))],
[3, 'Dắt xe lên', (t, u) => luoi + xeTrenBan(t, 880, 880, 1.25, em(H(t, 3, 'cả chiếc xe', 1.4))) + D('tho', 1420, t, { tayT: [-110, -110], gT: 1 }, { xoay: -.4, nhin: [-.6, .3], lo: 0 }, 1.25, 900)],
[3, 'Khoa thấy một', (t, u) => mat('khoa', 'tiemxe', t, u, { lo: .1, mieng: -.2, nhin: [.5, .1] }, { x: 1300, z: 1.24 })],
[3, 'Mười lăm triệu', (t, u) => luoi + chuTo('15 triệu', 960, 330, 200, '#ffd36a') + lan_(H(t, 3, 'mới dành được', .3), hop(360, 520, 1200, 90, '#1c2f3b', 20, 8) + hop(360, 520, 1200 / 3 * em(H(t, 3, 'mới dành được', 1)), 90, '#2fa36b', 20, 8) + chu(560, 700, 'Khoa có 5 triệu', 56, '#8fd6a8', 800, 'middle'))],
[3, 'Lương anh trừ', (t, u) => luoi + [...Array(10)].map((_, i) => lan_(H(t, 3, 'mỗi tháng để', .3), g(`translate(${420 + (i % 5) * 270},${330 + Math.floor(i / 5) * 230})`, hop(-105, -90, 210, 180, '#f4ead6', 12, 7) + hop(-105, -90, 210, 50, '#c2503f', 12, 7) + chu(0, 40, '+1 triệu', 44, DEN, 800, 'middle')))).join('') + lan_(H(t, 3, 'còn mười tháng', .3), chu(960, 790, 'còn 10 tháng nữa', 76, '#ffd36a', 800, 'middle'))],
// 3. Không có ai lừa
[4, 'Bàn bên cạnh', (t, u) => tiemDT(t, u, oBan('khoa', 700, t) + oBan('tien', 1280, t, { nhin: [-.4, 0], lo: -.1, mieng: -.8 }))],
[4, 'Dạo ấy Tiến', (t, u) => tiemDT(t, u, oBan('khoa', 640, t, { nhin: [.6, 0] }) + oBan('tien', 1280, t, { nhin: [0, 0], lo: -.2, mieng: -1 }), { truoc: [0, 1, 2, 3].map(i => lan_(noi(u, .1 + i * .1, .2 + i * .1), g(`translate(${820 + i * 90},786) scale(1.1)`, p('M-26,-86L-18,0H18L26,-86z', ['#d9a87a', '#c7a0cf', '#e6b86a', '#b98f6a'][i], L, 5) + hop(-31, -98, 62, 15, '#fff', 5, 5) + p('M6,-98L18,-140', 'none', '#c2503f', 7)))).join('') })],
[4, 'Hỏi ra thì', (t, u) => TI(t, u, { noi: .5 * tieng_(t) }, { z: 1.38 })],
[4, 'Khoa không tin', (t, u) => KH('tiemdt', t, u, { lo: -.5, mieng: .3, nhin: [.5, 0], nham: .3 }, { z: 1.42 })],
[4, 'Trong xóm vừa', (t, u) => luoi + chanDung('thuy', 560, 440, 180, { lo: 1.3, mieng: .4 }, 'Thúy') + lan_(H(t, 4, 'mất ba mươi', .3), chuTo('36 triệu', 1300, 420, 170, '#ffb8a6') + chu(1300, 560, 'mất vì “việc nhẹ”', 64, KEM, 700, 'middle'))],
[4, 'Ai khoe tiền', (t, u) => mat('khoa', 'tiemdt', t, u, { lo: -.4, mieng: .2, nhin: [-.4, .1] }, { x: 700, z: 1.26 })],
[4, 'Anh hỏi thẳng', (t, u) => tiemDT(t, u, oBan('khoa', 740, t, { xoay: .4, nhin: [.6, 0], noi: .6 * tieng_(t), lo: -.2 }) + oBan('tien', 1240, t, { xoay: -.4, nhin: [-.6, 0], mieng: -.5 }), { z: 1.24 })],
[4, 'Tiến bấm ngay', (t, u) => man(t, 'tim', giaoDien('10:09', 'Rút tiền', '#4c4078', chu(0, -190, 'Số tiền rút', 36, XAM, 700, 'middle') + tien(-100, '2.000.000 đ', DEN, 56) + nut(60, 'RÚT', '#4c4078')), { z: 1.12, ng: [40, tron(260, 110, em(kep(u * 2.2)))], nut: kep(u * 2.2 - 1) })],
[4, 'Mấy phút sau', (t, u) => ungTien(t, u, '10:12')],
[4, 'Khoa về đọc', (t, u) => trongDem(t, u, ngoi('khoa', 960, t, { ...camNo, dau: { nhin: [0, .8], lo: -.1, mieng: .1 } }))],
[4, 'Không có thầy', (t, u) => luoi + [['Không có thầy', 'không có “thầy”'], ['Không có nhóm', 'không có nhóm kín'], ['Không ai bắt', 'không ai bắt nộp thêm']].map(([c, s], i) => lan_(H(t, 4, c, .3), hop(420, 190 + i * 190, 1080, 130, '#2b5668', 26, 8) + p(`M470,${254 + i * 190}l24,28l46,-56`, 'none', '#8fd6a8', 14) + chu(1000, 278 + i * 190, s, 66, KEM, 800, 'middle'))).join('')],
[4, 'Anh đem hỏi', (t, u) => gara(t, u, xeDuoi(t, 1230) + lamCoi(t, 890, { noi: .5 * dang(t, 4, 'bố chỉ biết', 'Khoa thấy mình') }) + D('khoa', 520, t, {}, { xoay: .5, nhin: [.7, .4], lo: .1, mieng: -.2 }, 1.15, 1000))],
[4, 'Khoa thấy mình', (t, u) => KH('nhalam', t, u, { lo: -.1, mieng: -.4, nhin: [0, 0] }, { z: 1.4 })],
[4, 'Anh chỉ quên', (t, u) => luoi + chanDung('khoa', 960, 370, 180, { lo: .1, mieng: -.2, mi: Math.max(.25, chop(t)) }) + lan_(H(t, 4, 'Không ai lừa mình', .3), chu(960, 660, 'không ai lừa mình', 78, '#8fd6a8', 800, 'middle')) + lan_(H(t, 4, 'không có nghĩa', .3), chu(960, 770, 'không có nghĩa là không mất', 78, '#ffb8a6', 800, 'middle'))],
// 4. Năm triệu
[5, 'Khoa bỏ vào', (t, u) => man(t, 'toi', giaoDien('21:30', 'Mua', '#23405a', chu(0, -190, 'Số tiền', 36, XAM, 700, 'middle') + tien(-100, '5.000.000 đ', DEN, 56) + nut(60, 'MUA', '#23405a')), { z: 1.12, ng: [40, tron(260, 110, em(kep(u * 1.8)))], nut: kep(u * 1.8 - 1) })],
[5, 'Anh tự dặn', (t, u) => KD(t, u, { lo: .8, noi: .4 * tieng_(t) }, { z: 1.42 })],
[5, 'Sáng hôm sau', (t, u) => manGia(t, u, '06:20', '4.200.000 đ', [.7, .74, .6, .64, .45, .5, .32, .2], 0, { ve: em(kep(u * 1.6)) })],
[5, 'Cả ngày hôm', (t, u) => tiemDT(t, u, oBan('khoa', 960, t, { lo: 1.2, mieng: .4, mohoi: (t * .5) % 1 }) + oBan('tien', 1500, t), { z: 1.26 })],
[5, 'lắp ngược một', (t, u) => banGo('#8fa9b0', '#7c969d') + g(`translate(960,500) rotate(180) scale(${1.1 + .05 * u})`, hop(-190, -330, 380, 660, '#11181f', 40, 9) + hop(-168, -306, 336, 612, '#8fdcf2', 24) + chu(0, -160, '09:15', 84, '#fff', 800, 'middle') + chu(0, 30, 'Xin chào', 56, '#fff', 700, 'middle')) + bannTay(1240, 760, -34, 'khoa') + nhan('#eef6fa') + gocToi],
[5, 'Sang ngày thứ', (t, u) => manGia(t, u, '12:05', '6.000.000 đ', GIA9.slice(0, 7), 1, { ve: em(kep(u * 1.8)) })],
[5, 'Ngày thứ năm', (t, u) => manGia(t, u, '07:10', '9.000.000 đ', GIA9.slice(0, 9), 1, { ve: .8 + .2 * em(kep(u * 1.8)), z: 1.16 })],
[5, 'Khoa ngồi nhìn', (t, u) => KH('tiemdt', t, u, { lo: .1, mieng: 0, nhin: [.1, .6] }, { z: 1.44 })],
[5, 'Đứng sửa máy', (t, u) => haiSo(t, H(t, 5, 'anh được bảy', .3), 'đứng làm cả tháng', '7 triệu', H(t, 5, 'anh được ba', .3), 'hai hôm, chẳng làm gì', '3 triệu')],
// 5. Ngón tay
[6, 'Đêm thứ chín', (t, u) => trongDem(t, u, ngoi('khoa', 960, t, { ...camNo, dau: { nhin: [0, .8], lo: .3, mieng: 0 } }))],
[6, 'Mười lăm triệu', (t, u) => manGia(t, u, '23:40', '15.000.000 đ', GIA9.slice(0, 10), 1, { ve: .85 + .15 * u, ban: 1 })],
[6, 'Anh đặt ngón', (t, u) => manGia(t, u, '23:41', '15.000.000 đ', GIA9.slice(0, 10), 1, { ban: 1, ng: [30, tron(420, 300, em(kep(u * 1.6))) + 3 * Math.sin(t * 9)], z: 1.18 })],
[6, 'Biết đâu mai', (t, u) => KD(t, u, { lo: .2, mieng: .1, noi: .35 * tieng_(t) }, { z: 1.5 })],
[6, 'Mười lăm triệu rưỡi', (t, u) => { const k = H(t, 6, 'Rồi mười sáu', .3); return manGia(t, u, '23:58', k > .5 ? '16.000.000 đ' : '15.500.000 đ', GIA9, 1, { ve: .93 + .07 * k, ban: 1, z: 1.14 }); }],
[6, 'Phòng bên bố', (t, u) => quay(960, 600, 1.1 + .05 * u, '<rect x="-400" y="-400" width="2800" height="2000" fill="#2b3b4a"/>' + hop(1250, 120, 330, 280, '#1b2c44', 4, 14) + p('M1415,120V400M1250,260H1580', 'none', L, 9) + `<circle cx="1330" cy="190" r="34" fill="#dfe6d0"/>` + hop(330, 700, 1260, 150, '#6d4b36', 10, 9) + hop(360, 610, 1200, 110, '#c9c2ae', 26, 8) + hop(400, 560, 260, 90, '#e9e2cc', 34, 7) + g('translate(560,560) rotate(-84) scale(.5)', dauNV('lam', { mi: 1, lo: 1.3, mieng: .5 })) + p(`M700,640 Q760,${510 + 5 * Math.sin(t * 2)} 960,${524 + 5 * Math.sin(t * 2)} T1500,600 L1540,720H700z`, '#4f7488', L, 8) + '<rect x="-400" y="-400" width="2800" height="2000" fill="#0b1830" opacity=".38"/>') + gocToi],
[6, 'Khoa nhắm mắt', (t, u) => manGia(t, u, '00:02', '16.000.000 đ', GIA9, 1, { ban: 1, ng: [30, tron(400, 262, em(kep(u * 2.2)))], nut_: kep(u * 2.2 - 1), z: 1.2 })],
[6, 'Sáng ra mười', (t, u) => ungTien(t, u, '08:03')],
[6, 'Tiền thật rút', (t, u) => KH('nhalam', t, u, { lo: -.2, mieng: -.9, nhin: [0, .1] }, { z: 1.42 })],
// 6. Bấm nút
[7, 'Cái bàn nâng', (t, u) => gara(t, u, banNang(1000, 950, 1.15, .05) + DIBO('lam', tron(560, 700, u), t * .7, {}, { xoay: .5, nhin: [.6, .5], lo: 0, mieng: -.2 }, 1.15, 1000) + D('khoa', 1560, t, {}, { xoay: -.4, nhin: [-.6, .2], lo: -.1, mieng: -.7 }, 1.15, 1000))],
[7, 'Anh Dũng dắt', (t, u) => gara(t, u, xeTrenBan(t, 960 - 60 * (1 - em(u)), 950, 1.15, 0, 1) + D('dung', 1400, t, { tayT: [-96, -110], gT: 1 }, { xoay: -.4, nhin: [-.6, .2], mieng: -.6 }, 1.15, 1000) + D('lam', 520, t, {}, { xoay: .4, nhin: [.6, .3], mieng: -.3 }, 1.15, 1000))],
[7, 'Khoa đưa cho', (t, u) => nutNang(t, u, kep(u * 1.4))],
[7, 'Chiếc xe từ', (t, u) => gara(t, u, xeTrenBan(t, 960, 960, 1.2, em(kep(u * 1.15))) + D('lam', 500, t, {}, { xoay: .4, nhin: [.6, .4 - .4 * u], mieng: -.4 }, 1.2, 1010), { z: 1.14 })],
[7, 'Chú Lâm bước', (t, u) => gara(t, u, xeTrenBan(t, 1080, 960, 1.2, 1) + D('lam', 700, t, { tayT: [60, -120], tayP: [112, -112 + 8 * Math.sin(t * 5)], gT: -1 }, { xoay: .5, nhin: [.7, .3], lo: 0, mieng: -.5 }, 1.25, 1010), { z: 1.2 })],
[7, 'Ba mươi năm nay', (t, u) => LA('tiemxe', t, u, { lo: .1, mieng: -.8, nhin: [.2, .1] }, { z: 1.46 })],
[7, 'Chú không khen', (t, u) => gara(t, u, xeTrenBan(t, 1450, 960, 1, 1) + D('khoa', 1030, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: 0, mieng: -.7 }, 1.25, 1020) + D('lam', 760, t, H(t, 7, 'mới vỗ vai', .4) > .5 ? { tayP: [136, -170 + 10 * Math.sin(t * 6)], gP: -1 } : { tayT: [-14 + 8 * Math.sin(t * 6), -96], tayP: [22, -96], gT: 1, gP: -1, vat: p('M-30,-120 L40,-112 L30,-60 L-36,-70z', '#c9a24a', L, 6) }, { xoay: .4, nhin: [.6, 0], lo: .1, mieng: -.5 }, 1.25, 1020), { z: 1.24 })],
[7, 'Tới tối trước', (t, u) => gara(t, u, xeTrenBan(t, 560, 960, 1, 1) + [0, 1, 2].map(i => lan_(noi(u, .05 + i * .15, .15 + i * .15), g(`translate(${980 + i * 290},${960 + i * 14}) scale(1.05)`, xe(t, 0)))).join(''), { som: .6 })],
[7, 'Đêm ấy phòng', (t, u) => KD(t, u, { lo: 0, mieng: -.7, nham: .55, nhin: [-.3, 0] }, { z: 1.38 })],
// 7. Câu hỏi của bố
[8, 'Bữa cơm hôm', (t, u) => nhaLam(t, u, ngoi('lam', 740, t, { dau: { xoay: .4, nhin: [.6, 0], lo: 0, mieng: -.1, noi: .5 * dang(t, 8, 'Tiền đâu ra', 'Khoa kể thật') } }) + ngoi('khoa', 1180, t, { dau: { xoay: -.4, nhin: [-.6, 0], mieng: -.4 } }) + mamCom(t, 960))],
[8, 'Khoa kể thật', (t, u) => KH('nhalam', t, u, { lo: 0, mieng: -.5, noi: .6 * tieng_(t), nhin: [-.3, 0] }, { z: 1.38 })],
[8, 'Chú nhai xong', (t, u) => LA('nhalam', t, u, { lo: .1, mieng: 0, noi: .6 * dang(t, 8, 'Thế đồng ấy', 'Khoa nghĩ một'), nhin: [.3, 0] }, { z: 1.42 })],
[8, 'Khoa nghĩ một', (t, u) => mat('khoa', 'nhalam', t, u, { lo: .3, mieng: 0, noi: .6 * dang(t, 8, 'Để bán lại', 'Chú gật'), nhin: [-.2, -.3 + .3 * H(t, 8, 'Để bán lại')] }, { x: 1260, z: 1.26 })],
[8, 'Chú gật đầu', (t, u) => nhaLam(t, u, ngoi('lam', 760, t, { tayP: [130, -70], gP: 1, dau: { xoay: .4, nhin: [.6, .4], lo: 0, mieng: -.4 } }) + ngoi('khoa', 1160, t, { dau: { xoay: -.4, nhin: [-.5, .5], mieng: -.4 } }) + mamCom(t, 960), { z: 1.24, y: 680 })],
[8, 'Rồi chú hỏi', (t, u) => luoi + (() => { const N = ['khoa', 'm3', 'dung', 'm5', null], k = [noi(u, .05, .12), noi(u, .14, .22), noi(u, .24, .32), noi(u, .34, .42), H(t, 8, 'thì bán cho', .4)]; return N.map((a, i) => lan_(k[i], (a ? chanDung(a, 260 + i * 350, 420, 120, { lo: 0, mieng: -.4 }) : `<circle cx="1660" cy="420" r="120" fill="#3a2530" stroke="#ffb8a6" stroke-width="8"/>` + chu(1660, 480, '?', 170, '#ffb8a6', 800, 'middle')) + (i ? p(`M${64 + i * 350},420h52m-22,-20l24,20l-24,20`, 'none', '#ffd36a', 10) : ''))).join('') + lan_(k[4], chu(960, 720, 'người mua sau cùng, bán cho ai?', 76, KEM, 800, 'middle')); })()],
[8, 'Khoa bật cười', (t, u) => KH('nhalam', t, u, { lo: -.2, mieng: -1, noi: .5 * tieng_(t), nhin: [-.2, 0] }, { z: 1.44 })],
[8, 'Nhưng tối ấy', (t, u) => KD(t, u, { lo: .5, mieng: .1, nhin: [.2, -.5], nham: .05 }, { z: 1.4 })],
// 8. Sáu triệu
[9, 'Đúng ra chuyện', (t, u) => gara(t, u, xeTrenBan(t, 1080, 960, 1.2, 1) + D('lam', 700, t, { tayT: [60, -120], tayP: [112, -112 + 8 * Math.sin(t * 5)], gT: -1 }, { xoay: .5, nhin: [.7, .3], lo: 0, mieng: -.6 }, 1.2, 1010))],
[9, 'Nhưng ba hôm', (t, u) => tiemDT(t, u, oBan('khoa', 960, t, { lo: .1 }, camNo) + oBan('tien', 1500, t), { z: 1.3 })],
[9, 'Giá vẫn lên', (t, u) => manGia(t, u, '15:22', '22.000.000 đ', [.1, .16, .3, .28, .5, .62, .6, .8, .98], 1, { ve: em(kep(u * 1.5)), phu: 'Nếu chưa bán', z: 1.14 })],
[9, 'Mười sáu với', (t, u) => haiSo(t, 1, 'đã bán', '16 triệu', H(t, 9, 'hai mươi hai triệu', .1) || noi(u, .1, .2), 'giá bây giờ', '22 triệu') + lan_(H(t, 9, 'lãi mười một', .3), chu(960, 730, 'lãi 11 triệu', 80, '#8fd6a8', 800, 'middle'))],
[9, 'Vậy mà suốt', (t, u) => KH('tiemdt', t, u, { lo: 1.2, mieng: .5, nhin: [0, .5] }, { z: 1.46 }) + lan_(H(t, 9, 'mất sáu triệu', .3), chuTo('mất 6 triệu?', 1460, 330, 100, '#ffb8a6'))],
[9, 'Cuối tuần anh', (t, u) => man(t, 'toi', giaoDien('22:15', 'Mua', '#23405a', chu(0, -190, 'Số tiền', 36, XAM, 700, 'middle') + tien(-100, '1.000.000 đ', DEN, 56) + nut(60, 'MUA', '#23405a')), { z: 1.14, ng: [40, tron(260, 110, em(kep(u * 1.7)))], nut: kep(u * 1.7 - 1) })],
[9, 'Một triệu thôi', (t, u) => KD(t, u, { lo: .1, mieng: -.4 }, { z: 1.46 })],
// 9. Tiếng đồn
[10, 'Ở quán cơm', (t, u) => quanXom(t, u, 'dung', 'thao', { noi: .5 * tieng_(t) })],
[10, 'Thằng Khoa con', (t, u) => mat('dung', 'quan', t, u, { lo: -.2, mieng: -.8, noi: .7 * tieng_(t), nhin: [.2, 0] }, { z: 1.4 })],
[10, 'Chị Thảo hỏi', (t, u) => quanXom(t, u, 'khoa', 'thao', { lo: 0, mieng: -.4 }, { noi: .6 * tieng_(t) }, { z: 1.1 })],
[10, 'Cô Liên bán', (t, u) => mat('lien', 'quan', t, u, { lo: -.3, mieng: -.2, nhin: [.4, 0], nham: .02 }, { z: 1.4 })],
[10, 'Ông Vượng ngồi', (t, u) => mat('vuong', 'quan', t, u, { lo: -.1, mieng: .1, noi: .6 * dang(t, 10, 'Thế cháu có', 'Khoa cười'), nhin: [-.3, 0] }, { x: 1240, z: 1.3 })],
[10, 'Khoa cười cháu', (t, u) => KH('quan', t, u, { lo: 0, mieng: -.8, noi: .5 * dang(t, 10, 'cháu không chắc', 'Cả quán lại'), nhin: [.2, 0] }, { z: 1.4 })],
[10, 'Cả quán lại', (t, u) => luoi + ['dung', 'lien', 'thao', 'm3', 'm5'].map((a, i) => { const r = i * Math.PI * 2 / 5 - Math.PI / 2; return lan_(noi(u, i * .08, i * .08 + .12), chanDung(a, 960 + 560 * Math.cos(r), 450 + 285 * Math.sin(r), 96, { lo: -.2, mieng: -.9, mi: Math.max(.2, chop(t + i)) })); }).join('') + chanDung('khoa', 960, 450, 150, { lo: 0, mieng: -.7 })],
[10, 'Ra đường người', (t, u) => phoDung(t, 9000, GIO.ngay, DIBO('khoa', 860, t, {}, { lo: -.1, mieng: -.7, xoay: .3 }, 1.15, 985) + D('m2', 1300, t, { tayT: [-90, -190], gT: 1 }, { xoay: -.4, nhin: [-.6, 0], mieng: -.8 }, 1.15, 985) + D('m3', 520, t, {}, { xoay: .4, nhin: [.6, 0], mieng: -.6 }, 1.1, 985), u)],
[10, 'Người hai mươi', (t, u) => KH('pho', t, u, { lo: 0, mieng: -.6, nhin: [0, -.1] }, { z: 1.44 })],
[10, 'Anh có kể', (t, u) => luoi + chanDung('khoa', 520, 440, 180, { lo: .3, mieng: 0, noi: .5 * tieng_(t) }, 'Khoa') + lan_(H(t, 10, 'mất tám trăm', .3), chu(1260, 400, 'hôm đầu mất', 40, '#8fa7b3', 700, 'middle') + chu(1260, 460, '800 nghìn', 48, '#8fa7b3', 800, 'middle')) + lan_(H(t, 10, 'không ai nhớ', .3), chuTo('chín ngày, lãi 11 triệu', 1260, 680, 82, '#ffd36a'))],
// 10. Phong bì
[11, 'Tối chủ nhật', (t, u) => gara(t, u, xeTrenBan(t, 620, 960, 1, 0) + D('khoa', 960, t, {}, { xoay: .4, nhin: [.6, 0], lo: 0 }, 1.2, 1010) + D('dung', 1400, t, { tayT: [-40, -96], tayP: [30, -96], gT: 1, gP: -1, vat: phongBi(0, -100, .3) }, { xoay: -.4, nhin: [-.6, 0], lo: .2, mieng: -.3 }, 1.2, 1010), { som: .6 })],
[11, 'Trong đó là', (t, u) => luoi + phongBi(560, 480, 1.4, em(kep(u * 1.6))) + lan_(H(t, 11, 'mười hai triệu', .3), chuTo('12 triệu', 1320, 330, 150, '#ffd36a')) + lan_(H(t, 11, 'Xe mới hai', .3), chu(1320, 520, 'xe mới 22 triệu', 64, KEM, 700, 'middle')) + lan_(H(t, 11, 'còn thiếu mười', .3), chu(1320, 640, 'còn thiếu 10', 78, '#ffb8a6', 800, 'middle'))],
[11, 'Anh bảo em', (t, u) => DU('tiemxe', t, u, { lo: .6, noi: .6 * tieng_(t), nhin: [-.3, 0] }, { z: 1.42 })],
[11, 'Khoa lắc đầu', (t, u) => KH('tiemxe', t, u, { xoay: .5 * Math.sin(t * 5) * (1 - kep(u * 2)), lo: .8, noi: .6 * dang(t, 11, 'Em không dám', 'Anh Dũng đẩy'), nhin: [.3, 0] }, { z: 1.4 })],
[11, 'Anh Dũng đẩy', (t, u) => banGo('#8f6a45', '#775637') + phongBi(tron(1300, 780, em(kep(u * 1.6))), 480, 1.15) + bannTay(tron(1620, 1100, em(kep(u * 1.6))), 620, -40, 'dung') + bannTay(400, 700, 30, 'khoa') + nhan('#fff0d2') + gocToi],
[11, 'Lỗ thì anh', (t, u) => DU('tiemxe', t, u, { lo: .3, mieng: -.3, noi: .6 * tieng_(t), nhin: [-.1, 0], nham: .04 }, { z: 1.5 })],
[11, 'Khoa nhìn cái', (t, u) => gara(t, u, xeTrenBan(t, 1150, 960, 1.15, 0) + D('khoa', 640, t, {}, { xoay: .5, nhin: [.7, .3], lo: .3 }, 1.25, 1020), { som: .6, z: 1.16 })],
[11, 'Rồi anh nhìn', (t, u) => phoDung(t, 5200, GIO.dem, g('translate(980,960) scale(1.9)', xe(t, 0)), u, 1.2)],
[11, 'Anh nghĩ mình', (t, u) => KH('tiemxe', t, u, { lo: .2, mieng: -.4, nhin: [0, .2] }, { z: 1.46 })],
[11, 'Anh cầm lấy', (t, u) => banGo('#8f6a45', '#775637') + phongBi(tron(960, 860, em(kep(u * 2))), tron(480, 560, em(kep(u * 2))), 1.2) + bannTay(tron(420, 700, em(kep(u * 2.4))), tron(860, 640, em(kep(u * 2.4))), 24, 'khoa') + nhan('#fff0d2') + gocToi],
[11, 'Mấy tháng sau', (t, u) => luoi + chanDung('khoa', 480, 430, 180, { lo: .8, mieng: .1, nhin: [.5, 0] }, 'Khoa') + chanDung('dung', 1440, 430, 180, { lo: .5, mieng: .1, nhin: [-.5, 0] }, 'Anh Dũng') + chu(960, 440, '“Lỗ thì anh chịu”', 58, '#ffd36a', 800, 'middle') + lan_(H(t, 11, 'Nhưng mỗi người', .3), p('M960,520V800', 'none', '#ffb8a6', 9, 'stroke-dasharray="22 18"'))],
];
const TAP = taoTap({ so: 1, ten: 'Cái bàn nâng', tenTap: 'LÃI THẬT · TẬP 1', moTen: 'Căn nhà đầu', CANH, ket: ['TẬP SAU', 'GIỮ HỘ'], GHEP2: ['bàn nâng', 'chú lâm', 'anh dũng', 'xe ôm', 'tiền ảo', 'năm triệu', 'tài khoản', 'phong bì', 'điện thoại', 'màn hình', 'chị thảo', 'cô liên', 'ông vượng', 'sau cùng', 'nút bán', 'mười lăm', 'hai mươi', 'bác sĩ'] });
const TIENG = [['cham', 1, 'Họ trả sáu', -20], ['tram', 1, 'một trăm hai', -18], ['cham', 3, 'cái bàn nâng', -20], ['cham', 4, 'Tiến bấm ngay', -18], ['ting', 4, 'Mấy phút sau', -28], ['cham', 5, 'Khoa bỏ vào', -16], ['tram', 5, 'Sáng hôm sau', -20], ['cham', 6, 'bấm bán hết', -14], ['ting', 6, 'Sáng ra mười', -26], ['cham', 7, 'cái nút bấm', -16], ['tram', 8, 'thì bán cho', -20], ['cham', 9, 'mua lại', -18], ['cham', 11, 'Anh cầm lấy', -18]];
const khung = TAP.khung, HET = TAP.HET;
