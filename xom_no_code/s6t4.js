// Ký hộ, tập 4: Một cái tên. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const demDen = (t, u, a, b) => ngay9(t, u, String(Math.round(tron(a, b, em(kep(u * 1.5))))));
const nhom4 = (t, u, k2, o = {}) => luoi + [['NHÓM 1', 'trả đúng hẹn', '#8fd6a8', 1], ['NHÓM 2', 'nợ cần chú ý', '#ffb8a6', k2]].map(([a, b, m, k], i) => lan_(k, hop(290, 190 + i * 330, 1340, 270, '#143240', 28, 9) + chu(360, 355 + i * 330, a, 104, m, 800) + chu(1560, 350 + i * 330, b, 64, KEM, 700, 'end'))).join('') + (o.x !== undefined ? g(`translate(1010,${tron(325, 655, o.x)})`, canNV_o('duyen', 86) + `<circle r="86" fill="none" stroke="${CAT}" stroke-width="8"/>`) : '');
const doc12 = (t, u, tr, dong) => hopDong(t, u, { dong, trang: `trang ${tr} / 12`, tieu: 'HỢP ĐỒNG VAY' });
const hanh4 = (t, u, nd, o = {}) => nen9(R9 + '1330" fill="#b5c4c4"/>' + [0, 1, 2].map(i => hop(150 + i * 620, 200, 330, 640, '#7d9396', 4, 11) + hop(200 + i * 620, 260, 230, 240, '#dcebee', 4, 8) + `<circle cx="${440 + i * 620}" cy="560" r="14" fill="${L}"/>`).join('') + p('M-500,840H2500V1700H-500z', '#98a29e', L, 8) + nd, o.x || 960, 590, o.z || 1.08, u);
const xomNgo = (t, u, den) => quay(960, 600, 1.05 + .05 * u, R9 + '1500" fill="#101c2c"/>' + [...Array(18)].map((_, i) => `<circle cx="${ngau(i) * 1900}" cy="${ngau(i + 20) * 300}" r="3.5" fill="#dfe9ee" opacity=".6"/>`).join('') + [0, 1, 2, 3, 4].map(i => hop(-220 + i * 480, 300 + 40 * (i % 2), 420, 560, '#25343f', 0, 9) + p(`M${-250 + i * 480},${304 + 40 * (i % 2)}L${-200 + i * 480},${210 + 40 * (i % 2)}H${180 + i * 480}L${230 + i * 480},${304 + 40 * (i % 2)}z`, '#3a2a2c', L, 8) + hop(-130 + i * 480, 440 + 40 * (i % 2), 120, 130, '#1a2632', 0, 7)).join('') + p('M-500,860H2500V1700H-500z', '#2f3840', L, 8) + xeTai9(960, 990, 0, 1.15, den) + (den ? sangLen(960 + 325 * 1.15, 990 - 250 * 1.15, 300, '#ffdf90', .6) : '')) + gocToi;
const DEM_ = /^(Bác thương các|Duyên đứng chắn|Anh ra xe|Chị hỏi anh|Mà em không)/
const CANH = [
// 1
[1, 'Cô nhân viên', (t, u) => nganHang(t, u, NGK('thanh', 480, t, { lo: .5 }) + NGK('duyen', 790, t, { lo: .8, nhin: [.3, .5] }), { sau: ngan3(t, 'conv', { nv: { lo: 1, mieng: .2, noi: .3 * tieng_(t) } }) })],
[1, 'Hồ sơ vay', (t, u) => NN('nganhang', t, u, { lo: 1.1, mieng: .2, noi: .5 * tieng_(t), nhin: [-.3, .1] }, { x: 1000, z: 1.42 })],
[1, 'Thành hỏi thiếu', (t, u) => TN('nganhang', t, u, { lo: .7, mieng: .1, noi: .5 * dang(t, 1, 'thiếu giấy tờ', 'Cô lắc đầu'), nhin: [.4, 0] }, { x: 880, z: 1.44 })],
[1, 'Cô lắc đầu', (t, u) => NN('nganhang', t, u, { xoay: .4 * Math.sin(t * 5) * Math.exp(-3 * u), lo: .9, mieng: .2, noi: .4 * dang(t, 1, 'Giấy tờ đủ', 'Nhưng tháng này'), nhin: [-.3, .1] }, { x: 1020, z: 1.42 })],
[1, 'Nhưng tháng này', (t, u) => manNH(t, u, [['Khách hàng', 'Duyên', 1], ['Trả chậm', '13 ngày', H(t, 1, 'trả chậm mười', .3), '#c0392b']])],
[1, 'Thành cười bảo', (t, u) => TN('nganhang', t, u, { lo: .2, mieng: -.8, noi: .5 * dang(t, 1, 'chắc em nhầm', 'Rồi anh quay'), nhin: [.3, 0] }, { x: 900, z: 1.42 })],
[1, 'Rồi anh quay', (t, u) => TN('nganhang', t, u, { lo: 1, mieng: .2, xoay: .4 * kep(u * 2), nhin: [.5 * kep(u * 2), .1] }, { x: 900, z: 1.5 })],
[1, 'Duyên không cười', (t, u) => DN('nganhang', t, u, { lo: 1.3, mieng: .5, nhin: [0, .9], nham: .32 }, { x: 960, z: 1.46 })],
[1, 'Chị đang nhìn', (t, u) => quay(960, 540, 1.04 + .05 * u, R9 + '2200" fill="#a9b3b0"/>' + [0, 1, 2, 3].map(i => p(`M-500,${100 + i * 300}H2500M${200 + i * 520},-500V1600`, 'none', '#94a09c', 6)).join('') + [-1, 1].map(d => g(`translate(${960 + d * 170},560) rotate(${d * 5})`, hop(-90, -460, 180, 260, '#30363f', 20, 11) + p('M-96,-210H96Q120,60 70,180Q0,230 -70,180Q-120,60 -96,-210z', '#3f4a54', L, 12) + p('M-66,-60H66M-72,0H72M-70,60H70', 'none', '#cfd8da', 11))).join('')) + gocToi],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Duyên đứng tên')), 1],
[2, 'Duyên đứng tên', (t, u) => hopDong(t, u, { dong: [['Người vay', 'Duyên', 1], ['Số tiền', '120 triệu', H(t, 2, 'một trăm hai', .3)]], ky: 1 })],
[2, 'Quán đóng cửa', (t, u) => quanTS(t, u, '', { mo: 0, to_: 1, z: 1.12, y: 640 })],
[2, 'Tháng mười một', (t, u) => mat('duyen', 'pho', t, u, { lo: -.7, mieng: .4, nhin: [.2, 0], nham: .06 }, { x: 1000, z: 1.42 })],
[2, 'để ngân hàng', (t, u) => luoi + chanDung('caunv', 520, 460, 230, { mieng: 0, mi: chop(t) }, 'Ngân hàng') + chanDung('quy', 1400, 460, 230, { lo: 1, mieng: .3, mi: chop(t + 1) }, 'Quý') + p('M780,460H1110', 'none', '#ffd36a', 18) + p('M1080,420l44,40l-44,40', 'none', '#ffd36a', 18)],
// 2
[3, 'Nhưng ngân hàng', (t, u) => luoi + chanDung('caunv', 520, 460, 230, { mieng: 0, mi: chop(t) }, 'Ngân hàng') + chanDung('quy', 1400, 460, 230, { lo: 1, mieng: .3, mi: chop(t + 1) }, 'Quý') + g('translate(945,460)', p('M-80,-80L80,80M80,-80L-80,80', 'none', '#e2553f', 34))],
[3, 'Ngày quá hạn', (t, u) => man(t, 'toi', giaoDien('08:00', 'Ngân hàng', '#1f7a56', bong(-212, -250, 424, ['Ngày thứ nhất:', 'nhắn cho Duyên'], '#e8f3ee', DEN, 1, 44) + bong(-212, -60, 424, ['Ngày thứ ba:', 'gọi cho Duyên'], '#f8d9d2', '#a33c2c', H(t, 3, 'Ngày thứ ba', .3), 44)), { z: 1.16 + .05 * u })],
[3, 'Chị đọc rõ', (t, u) => sieuThi(t, u, D('duyen', 1010, t, nghe9, { nhin: [-.3, .2], lo: -.2, mieng: .1, noi: .5 * tieng_(t) }, 1.5, 1060) + bangTen9(1044, 523))],
[3, 'Người ta cảm', (t, u) => nganHang(t, u, '', { sau: D('caunv', 900, t, { chan: 'an', ...nghe9, tayT: [-40, -20 + 6 * Math.sin(t * 7)] }, { nhin: [-.2, .7], mieng: -.2 }, 1.45, 1070), z: 1.12 })],
[3, 'Rồi hôm sau', (t, u) => man(t, 'luc', goiAi('caunv', '09:10', 'Ngân hàng', 'Cuộc gọi đến', g('translate(0,300)', nutGoi(0, 1 + .06 * Math.sin(t * 8))), { mieng: 0 }), { z: 1.14 })],
[3, 'Có hôm họ', (t, u) => phong12(t, u, AN9('thanh', 760, t, { tayP: [40, -84] }, { xoay: .3, nhin: [.5, 0], noi: .4 * dang(t, 3, 'ai gọi mà', 'Duyên gắp cho') }, 1.35) + AN9('duyen', 1140, t, { ...camDt }, { nhin: [0, .7], lo: .9 }, 1.35) + g('translate(950,1020) scale(.6)', mamGa9(0, 0, 1, 0)), { z: 1.16 })],
[3, 'Duyên gắp cho', (t, u) => DN('tro12', t, u, { lo: .6, mieng: -.4, noi: .5 * dang(t, 3, 'quảng cáo ấy', 'Ngày thứ bảy'), nhin: [-.4, .3] }, { x: 1020, z: 1.42 })],
[3, 'Ngày thứ bảy', (t, u) => tin9(t, u, [['b', -280, ['Chị ơi, em xin chị.'], H(t, 3, 'Chị ơi em', .3), 0, 0, 38], ['b', -190, ['Chị đóng giúp em', 'trước đi, đừng để', 'quá hạn.'], H(t, 3, 'Chị đóng giúp', .3), 0, 0, 40], ['b', 10, ['Em bị một lần rồi,', 'em biết nó thế nào.'], H(t, 3, 'Em bị một', .3), '#fff3cf', 0, 40]], { gio: '21:44', z: 1.18 })],
[3, 'Duyên đọc cười', (t, u) => DN('tro12', t, u, { lo: -.3, mieng: -.4, nhin: [.1, .5] }, { x: 960, z: 1.44 })],
[3, 'Chị nghĩ nó', (t, u) => DN('tro12', t, u, { lo: -.5, mieng: .3, nhin: [.5, 0] }, { x: 960, z: 1.56 })],
[3, 'Đó là câu', (t, u) => chu9([['“EM BIẾT', 1, KEM, 140], ['NÓ THẾ NÀO”', 1, KEM, 140]], 440)],
// 3
[4, 'Ngân hàng xếp', (t, u) => nhom4(t, u, H(t, 4, 'Chậm từ khoảng', .3))],
[4, 'Hôm rơi xuống', (t, u) => demDen(t, u, 7, 10)],
[4, 'Duyên vẫn đi', (t, u) => sieuThi(t, u, D('duyen', 1010, t, { tayT: [-60, -70], tayP: [56, -70], gT: 1, gP: -1 }, { nhin: [-.4, .1], mieng: -.8 }, 1.5, 1060) + bangTen9(1044, 523) + D('coxoi', 330, t, {}, { xoay: .4, nhin: [.5, 0], mieng: -.5 }, 1.3, 1110))],
[4, 'vẫn mua mớ', (t, u) => phoDung(t, 5200, GIO.chieu || GIO.ngay, D('duyen', 960, t, { tayP: [96, -40], gP: -1, vat: g('translate(108,-10)', p('M-34,0L-28,90H28L34,0z', '#e8e2cf', L, 6) + p('M-20,0Q-50,-60 -10,-70M0,0Q0,-80 20,-84M18,0Q50,-50 44,-66', 'none', '#5f9448', 15)) }, { nhin: [.2, .1], mieng: -.4 }, 1.4, 1010), u)],
[4, 'Chỉ có một', (t, u) => manNH(t, u, [['Khách hàng', 'Duyên', 1], ['Nhóm nợ', noi(u, .3, .31) ? '2, cần chú ý' : '1', 1, noi(u, .3, .31) ? '#c0392b' : '#1f7a56']])],
[4, 'Từ hôm ấy', (t, u) => luoi + chanDung('duyen', 960, 330, 190, { lo: .8, mieng: .2, mi: chop(t) }) + [0, 1, 2, 3].map(i => lan_(noi(u, .1 + i * .12, .2 + i * .12), g(`translate(${330 + i * 420},760)`, hop(-150, -90, 300, 170, '#2f6b74', 14, 9) + chu(0, 14, 'NGÂN HÀNG', 42, '#fff', 800, 'middle')) + p(`M${330 + i * 420},660L${840 + i * 80},${520 + 20 * Math.abs(i - 1.5)}`, 'none', '#ffb8a6', 8, 'stroke-dasharray="20 16"'))).join('')],
[4, 'Cùng tối ấy', (t, u) => phong12(t, u, D('thanh', 640, t, { tayP: [80 + 20 * Math.sin(t * 5), -50], gP: -1 }, { xoay: .4, nhin: [.5, .7], mieng: -.3 }, 1.3, 1010), { noi_: noi9(1010, 1010, 1.3), z: 1.12 })],
[4, 'Anh lấy tay', (t, u) => phong12(t, u, D('thanh', 600, t, { tayP: [100, -70], gP: -1 }, { xoay: .4, nhin: [.5, .6], mieng: -.7 }, 1.3, 1010), { noi_: noi9(1010, 1010, 1.3, 7 * Math.sin(t * 2.2)), z: 1.22, y: 640 })],
// 4
[5, 'Ngày thứ mười', (t, u) => sieuThi(t, u, D('duyen', 1010, t, nghe9, { nhin: [-.4, .4], lo: 1, mieng: .3 }, 1.5, 1060) + bangTen9(1044, 523) + D('khach', 330, t, {}, { xoay: .4, nhin: [.5, 0] }, 1.35, 1110))],
[5, 'Trong hợp đồng', (t, u) => hopDong(t, u, { dong: [['Bên vay', 'Duyên', 1]], ky: H(t, 5, 'và một chữ', .5) })],
[5, 'Giờ nghỉ trưa', (t, u) => phong12(t, u, D('duyen', 1010, t, { tayT: [-40, -60 + 14 * Math.sin(t * 6)], tayP: [40, -60 - 14 * Math.sin(t * 6)], gT: 1, gP: -1 }, { nhin: [0, .9], lo: .9, mieng: .4 }, 1.3, 1040) + hop(780, 830, 460, 260, '#7d5636', 6, 10) + hop(810, 800, 400, 60, '#4d3524', 4, 9) + hop(880, 772, 170, 50, '#fdfaf0', 3, 6), { z: 1.14 })],
[5, 'lôi bản hợp', (t, u) => hopDong(t, u, { trang: 'trang 1 / 12' })],
[5, 'Chị đọc hết', (t, u) => doc12(t, u, 3, [['Bên vay', 'Duyên', 1], ['Người trả nợ', 'Duyên', H(t, 5, 'Người trả nợ', .3)], ['Nếu trả chậm', 'Duyên chịu', H(t, 5, 'Nếu trả chậm', .3), '#b5402f']])],
[5, 'Chị lật tới', (t, u) => banGo('#8f6a45', '#775637') + g('translate(960,520) rotate(-1.5)', hop(-460, -430, 960, 900, '#e4ddc8', 4, 6) + hop(-480, -450, 960, 900, '#fdfaf0', 4, 8) + [...Array(11)].map((_, i) => p(`M-410,${-370 + i * 70}H${[410, 380, 410, 330][i % 4]}`, 'none', '#c9cfcf', 16)).join('') + (() => { const c = (t * 1.6) % 1, q = Math.cos(c * Math.PI) * (Math.floor(t * 1.6) % 2 ? -1 : 1); return p(`M-480,-450H${(480 * q).toFixed(0)}L${(480 * q + 60 * (1 - Math.abs(q))).toFixed(0)},430L-480,450z`, '#f4efdf', L, 7); })()) + gocToi],
[5, 'Không có Suốt', (t, u) => luoi + g('translate(960,470)', hop(-520, -200, 1040, 400, '#fdfaf0', 10, 10) + chu(-440, 40, 'Quý', 170, '#c9cfcf', 800, 'start') + chu(440, 30, 'không có', 96, '#b5402f', 800, 'end'))],
[5, 'không ai biết', (t, u) => DN('tro12', t, u, { lo: 1.4, mieng: .5, nhin: [0, .5], nham: 0 }, { x: 960, z: 1.52 })],
[5, 'Chiều ấy chị', (t, u) => mayATM(t, H(t, 5, 'Thêm hơn một', .01) ? '4.420.000' : '4.300.000')],
[5, 'Chị thở phào', (t, u) => DN('pho', t, u, { lo: .2, mieng: -.4, nhin: [0, -.2], nham: .3 }, { x: 960, z: 1.42 })],
[5, 'Chị còn định', (t, u) => DN('pho', t, u, { lo: .1, mieng: -.7, nhin: [.4, .1] }, { x: 960, z: 1.52 })],
// 5
[6, 'Hai hôm sau', (t, u) => nganHang(t, u, NGK('thanh', 480, t, { lo: .9, nhin: [.3, 0] }) + NGK('duyen', 790, t, { lo: 1.2, nhin: [.3, .2], mieng: .3 }), { sau: ngan3(t, 'conv', { nv: { lo: .9, noi: .3 * tieng_(t) } }) })],
[6, 'Chị vội bảo', (t, u) => DN('nganhang', t, u, { lo: 1.2, mieng: .3, noi: .7 * dang(t, 6, 'em ơi chị', 'Cô gật đầu'), nhin: [.4, 0], nham: 0 }, { x: 900, z: 1.46 })],
[6, 'Cô gật đầu', (t, u) => NN('nganhang', t, u, { lo: .8, mieng: .1, noi: .5 * dang(t, 6, 'Dạ em thấy', 'Nhưng lần chậm'), nhin: [-.3, .1] }, { x: 1020, z: 1.42 })],
[6, 'Nhưng lần chậm', (t, u) => manNH(t, u, [['Đã trả', 'đủ', 1, '#1f7a56'], ['Lần trả chậm', 'vẫn còn ghi', 1, '#c0392b'], ['Vay mua nhà', 'phải chờ', H(t, 6, 'bên em phải', .3), '#c0392b']])],
[6, 'Chờ bao lâu', (t, u) => DN('nganhang', t, u, { lo: 1.3, mieng: .3, noi: .5 * tieng_(t), nhin: [.4, .1], nham: 0 }, { x: 900, z: 1.5 })],
[6, 'Dạ thường là', (t, u) => chu9([['KHOẢNG', H(t, 6, 'khoảng một năm', .2), KEM, 158], ['MỘT NĂM', H(t, 6, 'khoảng một năm', .3), '#ffb8a6', 158]], 430) + lan_(1 - H(t, 6, 'khoảng một năm', .2), chanDung('conv', 960, 470, 260, { lo: .9, noi: .4 * tieng_(t), mi: chop(t) }))],
[6, 'Duyên bỗng nhớ', (t, u) => DN('nganhang', t, u, { lo: 1, mieng: .3, nhin: [-.4, -.4] }, { x: 960, z: 1.44 })],
[6, 'Có cái điện', (t, u) => luoi + chanDung('quy', 560, 470, 270, { lo: 1, mieng: .4, noi: .4 * tieng_(t), mi: chop(t) }, 'hồi đầu xuân') + lan_(H(t, 6, 'nhớ dai thế', .3), chuTo('“nhớ dai”', 1330, 520, 170, '#ffb8a6'))],
[6, 'Hồi ấy chị', (t, u) => DN('nganhang', t, u, { lo: 1.2, mieng: .5, nhin: [0, .6], nham: .3 }, { x: 960, z: 1.52 })],
// 6
[7, 'Ra tới hành', (t, u) => hanh4(t, u, D('thanh', 760, t, {}, { xoay: .3, nhin: [.5, .1], lo: .8, noi: .4 * dang(t, 7, 'Nhà mình có', 'Duyên nói em') }, 1.35, 1010) + D('duyen', 1130, t, {}, { xoay: -.1, nhin: [0, .8], lo: 1.1, mieng: .3 }, 1.35, 1010))],
[7, 'Sao em không', (t, u) => TN('hanhlang', t, u, { lo: .9, mieng: .2, noi: .4 * tieng_(t), nhin: [.4, .1] }, { x: 880, z: 1.46 })],
[7, 'Duyên nói em', (t, u) => DN('hanhlang', t, u, { lo: .5, mieng: .4, noi: .5 * dang(t, 7, 'em muốn nó', 'Thành nhìn vợ'), nhin: [-.3, .3] }, { x: 1040, z: 1.46 })],
[7, 'Thành nhìn vợ', (t, u) => TN('hanhlang', t, u, { lo: 1, mieng: .2, noi: .4 * dang(t, 7, 'Trong giấy làm', 'Chị bật khóc'), nhin: [.4, .1], nham: .1 }, { x: 900, z: 1.56 })],
[7, 'Chị bật khóc', (t, u) => DN('hanhlang', t, u, { lo: 1.5, mieng: .7, noi: .5 * dang(t, 7, 'Em xin lỗi', 'Anh đưa cho'), nham: .45, nhin: [-.2, .5] }, { x: 960, z: 1.48 }) + le(960, 1.5, t)],
[7, 'Anh đưa cho', (t, u) => hanh4(t, u, D('thanh', 780, t, { tayP: [104, -120], gP: -1, vat: g('translate(118,-112)', p('M-30,-24L30,-30L36,24L-26,30z', '#dfe9f2', L, 5)) }, { xoay: .3, nhin: [.5, .2], lo: .9 }, 1.35, 1010) + D('duyen', 1130, t, { tayT: [-50, -100], gT: 1 }, { nhin: [-.2, .7], lo: 1.4, mieng: .6, nham: .4 }, 1.35, 1010), { z: 1.18 })],
[7, 'Suốt đường về', (t, u) => buongLai(t, u, { lo: .6, nhin: [0, 0] }, { lo: 1.3, mieng: .5, nhin: [-.6, 0] })],
[7, 'Duyên ước gì', (t, u) => DN('cabinn', t, u, { lo: 1.3, mieng: .5, nhin: [-.5, 0], nham: .2 }, { x: 1000, z: 1.5 })],
// 7
[8, 'Còn sáu ngày', (t, u) => ngay9(t, u, '6', 'CÒN LẠI')],
[8, 'Hai vợ chồng', (t, u) => duongXe(t, u, 0, { x0: 560, x1: 1220 })],
[8, 'Nơi nào cũng', (t, u) => baMat(t, u, ['somi', 'ketoan', 'caunv'], (i, x) => ({ lo: .8, mieng: .2, xoay: .4 * Math.sin(t * 5 - i * 1.3) * (u > .45 + i * .12 ? Math.exp(-4 * (u - .45 - i * .12)) : 0) }), 'nganhang')],
[8, 'Thành hỏi hay', (t, u) => TN('nganhang', t, u, { lo: .7, mieng: .1, noi: .5 * dang(t, 8, 'hay để một', 'Người ta tính'), nhin: [.4, 0] }, { x: 880, z: 1.44 })],
[8, 'Người ta tính', (t, u) => bang9([['Cần vay', '400 triệu', 1], ['Riêng lương anh', 'không đủ', H(t, 8, 'riêng lương lái', .3), '#ffb8a6'], ['Hồ sơ của vợ', 'vẫn xem', H(t, 8, 'Mà vay mua', .3), '#ffb8a6']], 220)],
[8, 'Hồi tháng ba', (t, u) => nganHang(t, u, NGK('quy2', 640, t, { lo: 1, mieng: .3 }), { sau: ngan3(t, 'conv', { nv: { xoay: -.4 + .4 * Math.sin(t * 4), lo: .7 } }) }) + '<rect width="1920" height="1080" fill="#c9a15a" opacity=".2"/>'],
[8, 'Tối cuối cùng', (t, u) => canHo(t, u, D('bacu', 1250, t, { tayT: [-70, -80], gT: 1 }, { xoay: -.3, nhin: [-.4, .1], lo: 1.1, mieng: .4 }, 1.2, 1010) + D('duyen', 1010, t, { tayP: [76, -80], gP: -1 }, { xoay: .3, nhin: [.4, .1], lo: 1.2, mieng: .4 }, 1.25, 1010) + D('thanh', 700, t, {}, { xoay: .3, nhin: [.4, .2], lo: .8 }, 1.25, 1010)) + '<rect width="1920" height="1080" fill="#101c38" opacity=".34"/>'],
[8, 'Bác thương các', (t, u) => CU('canho', t, u, { lo: 1.4, mieng: .4, noi: .5 * tieng_(t), nhin: [-.3, .1], nham: .28 }, { x: 1000, z: 1.46 })],
[8, 'Trên khung cửa', (t, u) => canHo(t, u, D('thanh', 1520, t, { tayT: [-136, -130], gT: 1 }, { xoay: -.4, nhin: [-.5, .3], lo: 1, mieng: .2 }, 1.2, 900), { z: 1.6, x: 1290, y: 520 }) + '<rect width="1920" height="1080" fill="#101c38" opacity=".34"/>'],
[8, 'Mồng một tháng', (t, u) => canHo(t, u, '', { z: 1.12 }) + '<rect width="1920" height="1080" fill="#3a4654" opacity=".4"/>'],
[8, 'Ba mươi triệu', (t, u) => chu9([['– 30 TRIỆU', 1, '#ffb8a6', 250]], 560)],
[8, 'Tháng ba Thành', (t, u) => TN('cabinn', t, u, { lo: .4, mieng: .1, noi: .5 * dang(t, 8, 'hay là mình', 'Giờ thì mất'), nhin: [.3, 0] }, { x: 900, z: 1.42 })],
[8, 'Giờ thì mất', (t, u) => haiSo(t, 1, 'mất đúng', '30 triệu', H(t, 8, 'Mà nợ vẫn', .3), 'nợ', 'còn nguyên', '#ffb8a6', '#ffb8a6')],
// 8
[9, 'Tối ấy Thành', (t, u) => phong12(t, u, D('thanh', 620, t, { tayP: [90, -60 + 10 * Math.sin(t * 3)], tayT: [20, -50], gP: -1 }, { xoay: .4, nhin: [.5, .7], lo: .7, mieng: .1 }, 1.3, 1010), { noi_: noi9(1010, 1010, 1.3, 0, 1), z: 1.14 })],
[9, 'Rồi anh lấy', (t, u) => phong12(t, u, D('thanh', 900, t, { tayT: [-40, -90], tayP: [40, -90], gT: 1, gP: -1, vat: hop(-80, -150, 160, 100, '#dfe3dc', 34, 7) }, { nhin: [.2, .3], lo: .7, mieng: .1 }, 1.4, 1040), { z: 1.16 })],
[9, 'Duyên đứng chắn', (t, u) => DN('tro12', t, u, { lo: 1.2, mieng: .4, noi: .5 * dang(t, 9, 'Anh đi đâu', 'Anh ra xe'), nhin: [-.3, 0], nham: 0 }, { x: 1020, z: 1.44 })],
[9, 'Anh ra xe', (t, u) => TN('tro12', t, u, { lo: .6, mieng: .1, noi: .4 * tieng_(t), nhin: [.4, .4], nham: .2 }, { x: 880, z: 1.44 })],
[9, 'Chị hỏi anh', (t, u) => DN('tro12', t, u, { lo: 1.1, mieng: .3, noi: .5 * tieng_(t), nhin: [-.4, 0] }, { x: 1040, z: 1.48 })],
[9, 'Thành lắc đầu', (t, u) => TN('tro12', t, u, { xoay: .3 * Math.sin(t * 5) * Math.exp(-3 * u), lo: .8, mieng: .1, noi: .4 * dang(t, 9, 'Giúp em mình', 'Anh giận là'), nhin: [.3, .1] }, { x: 900, z: 1.48 })],
[9, 'Anh giận là', (t, u) => giuong9(t, u, { d: { lo: -.2, mi: .1, nhin: [0, -.4] }, dt_: 0, z: 1.1 })],
[9, 'Mà em không', (t, u) => TN('tro12', t, u, { lo: 1.1, mieng: .3, noi: .4 * tieng_(t), nhin: [.3, .1], nham: .12 }, { x: 960, z: 1.6 })],
[9, 'Ngoài đầu ngõ', (t, u) => xomNgo(t, u, t < T_(9, 'rồi tắt') + .2 ? 1 : 0)],
[9, 'Duyên ngồi một', (t, u) => phong12(t, u, AN9('duyen', 960, t, {}, { lo: 1.1, mieng: .4, nhin: [0, .6] }, 1.2), { z: 1.02, toi: .6 })],
[9, 'Lần đầu tiên', (t, u) => phong12(t, u, AN9('duyen', 960, t, {}, { lo: 1.1, mieng: .4, nhin: [.5, 0] }, .8, 930), { z: .92, toi: .7 })],
[9, 'Chị nhìn tấm', (t, u) => anhXe0(t, u, 1.2)],
[9, 'Rồi chị nhắn', (t, u) => tin9(t, u, [['a', -270, ['Thứ bảy này', 'con về.'], H(t, 9, 'Thứ bảy này', .3), 0, 0, 44], ['a', -110, ['Lần này, con hỏi', 'cho ra lẽ.'], H(t, 9, 'Lần này con', .3), '#f8d9d2', '#a33c2c', 44]], { ten: 'Mẹ', gio: '22:30', m: '#6b4f7a', z: 1.2 })],
];
const TAP = taoTap({ so: 4, ten: 'Một cái tên', tenTap: 'KÝ HỘ · TẬP 4', moTen: 'để ngân hàng', CANH, ket: ['TẬP 5', 'ĐÔI BÔNG TAI'], GHEP2: ['siêu thị', 'thu ngân', 'ngân hàng', 'nhân viên', 'trà sữa', 'hồ sơ', 'quá hạn', 'trả chậm', 'hợp đồng', 'chữ ký', 'em trai', 'chú ý', 'cửa sổ', 'giấy ráp', 'cái nôi', 'hộp bánh', 'hành lang', 'khăn tay', 'bà cụ', 'vạch chì', 'cầu thang', 'tiền cọc', 'hạn cọc', 'buồng lái', 'đầu ngõ', 'mồng một', 'mồng mười', 'bốn trăm', 'một trăm', 'hai mươi', 'ba mươi', 'mười hai', 'mười ba', 'mười một', 'mét vuông', 'vải bạt', 'quảng cáo'] });
const TIENG = [['ting', 3, 'Ngày quá hạn', -20], ['rung', 3, 'Rồi hôm sau'], ['rung', 3, 'Có hôm họ', -28], ['ting', 3, 'Ngày thứ bảy', -20], ['cham', 1, 'Rồi anh quay', -17], ['tram', 3, 'Và chị không', -18], ['tram', 4, 'Chỉ có một', -16], ['rung', 5, 'Ngày thứ mười'], ['cham', 5, 'Không có Suốt', -16], ['tram', 6, 'khoảng một năm', -16], ['cham', 8, 'Ba mươi triệu', -15], ['tut', 9, 'rồi tắt', -26], ['tram', 9, 'Mà em không', -18]];
const khung = TAP.khung, HET = TAP.HET;
