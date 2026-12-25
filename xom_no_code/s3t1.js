// Việc nhẹ, tập 1: Mười sáu ngày. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const T1 = (t, u, d = {}, o = {}, n = 'phongtoi') => mat('thuy', n, t, u, { lo: .8, mieng: .1, nhin: [-.1, .1], nham: .15, ...d }, o);
const C1 = (t, u, d = {}, o = {}, n = 'phong') => mat('chithom', n, t, u, { lo: .7, mieng: .1, nhin: [.1, .1], nham: .15, ...d }, o);
const thuyWc = (t, d = {}, z = 1.25) => g(`translate(820,860) scale(${z})`, nguoi('thuy', { chan: 'xep', ...camNo, tho: Math.sin(t * 2.6), dau: { nhin: [0, .8], lo: 1.4, mieng: .5, mi: Math.max(.35, chop(t)), ...d } }));
const ngoiDt = (t, x = 900, d = {}) => ngoi('thuy', x, t, { ...camNo, dau: { nhin: [0, .8], lo: .6, mieng: .1, ...d } });
const toiPhong = (t, u, nd, o = {}) => phong(t, u, nd, { den: 0, phut: 1330, anh: [900, 780, 420], ...o });
const thomNgu = g('translate(1330,930)', p('M-250,40 Q-230,-60 -60,-70 H150 Q250,-60 250,40z', '#5a7f8c', L, 8) + p('M-60,-70 Q-40,0 -90,40M60,-72 Q80,0 40,40', 'none', '#42606b', 6) + `<ellipse cx="236" cy="-24" rx="66" ry="58" fill="#241a18" stroke="${L}" stroke-width="7"/>` + p('M280,-60 q60,30 30,96 q-36,-6 -50,-40z', '#241a18', L, 6) + hop(196, 26, 130, 34, '#d9d3c0', 14, 6));
const thuyNam = t => g('translate(640,960)', p('M-250,40 Q-230,-60 -60,-70 H150 Q250,-60 250,40z', '#a8763f', L, 8) + p('M-60,-70 Q-40,0 -90,40M60,-72 Q80,0 40,40', 'none', '#7d5530', 6) + hop(200, 30, 170, 36, '#d9d3c0', 14, 6) + g('translate(300,20) rotate(62) scale(.3)', dauNV('thuy', { nhin: [-.6, -.3], lo: 1.1, mieng: .2, mi: Math.max(.15, chop(t)) })));
const QN_1 = (t, u, nd, z = 1.08, gio = GIO.dem, x = 960, y = 600) => quay(x, y, z + .06 * u, quanNgoai(t, nd, { gio, den: gio === GIO.dem ? 1 : 0 }));
const taiKhoan = (t, so, k = 1, them = '') => man(t, 'luc', giaoDien('22:04', 'Tài khoản', '#1f7a56', chu(0, -210, 'Tiền chung hai chị em', 34, XAM, 700, 'middle') + tien(-110, so, DEN, 56) + them), { z: 1.1 });
const PHEP = (a, b) => luoi + a + b;
const CANH = [
// 1. Nhà vệ sinh dãy trọ
[1, 'Mười hai giờ', (t, u) => wcTro(t, u, sangLen(820, 740, 380, '#8fdcf2', .5) + thuyWc(t), { x: 960, y: 580 })],
[1, 'tay ôm điện', (t, u) => wcTro(t, u, sangLen(820, 740, 420, '#8fdcf2', .55) + thuyWc(t), { x: 840, y: 700, z: 1.5 })],
[1, 'Trên màn hình', (t, u) => NHAN(t, u, '00:04', [['b', -230, ['Em nạp nốt', '9 triệu nữa'], H(t, 1, 'Em nạp nốt'), '#fff', DEN, 44], ['b', -50, ['là rút được hết.'], H(t, 1, 'là rút được'), '#fff', DEN, 40]], { nen: 'toi' })],
[1, 'Ngoài cửa', (t, u) => wcTro(t, u, sangLen(820, 740, 300, '#8fdcf2', .3) + thuyWc(t, { nhin: [.7, 0], xoay: .6 }), { go: 1, x: 1240, y: 640, z: 1.3 })],
[1, 'Thúy ơi em', (t, u) => mat('chithom', 'phongtoi', t, u, { lo: 1.1, mieng: .1, noi: .6 * tieng_(t), nhin: [0, 0] }, { z: 1.38 })],
[1, 'Thúy bịt miệng', (t, u) => T1(t, u, { lo: 1.6, mieng: .2, nhin: [.6 * Math.sin(t), 0], nham: .02 }, { z: 1.46 }) + nhan('#4a5f8c', .6)],
[1, 'Trong một tháng', (t, u) => luoi + chanDung('thuy', 450, 460, 190, { lo: 1.4, mieng: .5, mi: Math.max(.2, chop(t)) }) + chu(1200, 330, 'đã chuyển đi', 66, KEM, 700, 'middle') + lan_(H(t, 1, 'ba mươi sáu'), chuTo('36 triệu', 1200, 540, 200, '#ffb8a6'))],
[1, 'Và chị cô', (t, u) => mat('chithom', 'phongtoi', t, u, { lo: .9, mieng: 0, nhin: [.2, .1] }, { z: 1.42 })],
// 1b. Giới thiệu
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Căn phòng')), 1],
[2, 'Căn phòng cuối', (t, u) => PHONGTRO(t, u, ngoi('chithom', 760, t, { dau: { xoay: .4, nhin: [.5, .1], mieng: -.5 } }) + ngoi('thuy', 1140, t, { dau: { xoay: -.4, nhin: [-.5, .1], mieng: -.6 } }) + mamCom(t, 950))],
[2, 'công nhân may', (t, u) => mayMat(t, u, 'thuy')],
[2, 'Thúy từng mất', (t, u) => luoi + chanDung('thuy', 520, 450, 190, { lo: .9, mieng: .3, mi: Math.max(.2, chop(t)) }) + g('translate(1270,430)', soHuiNho) + lan_(H(t, 2, 'tin người'), chu(1270, 740, 'mất hơn 11 triệu', 76, '#ffb8a6', 800, 'middle'))],
[2, 'Cô đã thề', (t, u) => T1(t, u, { lo: .2, mieng: 0, nhin: [0, 0] }, { z: 1.42 }, 'phong')],
[2, 'Vậy mà lần', (t, u) => QN_1(t, u, D('thuy', 960, t, { ...camNo }, { nhin: [0, .8], lo: .5 }, 1.18, 1010))],
// 2. Cái chum nước
[3, 'Tin nhắn ấy', (t, u) => dtTin(t, u, H(t, 3, 'Việc nhẹ'))],
[3, 'Thúy bấm vào', (t, u) => T1(t, u, { lo: .1, mieng: 0, nhin: [0, .5], nham: .4 }, { z: 1.4 }, 'quan') + nhan('#5f7196', .5)],
[3, 'Cô còn lạ', (t, u) => NEP(t, u, D('thuy', 760, t, { chan: 'an', tayT: [-50, -40], tayP: [50, -40] }, { xoay: .2, nhin: [.5, -.3], lo: .1, mieng: 0 }, 1.15, 1000) + banQuan(hop(800, 748, 90, 16, '#1a2430', 5, 5)), { quay: 0 }) + nhan('#5f7196', .5)],
[3, 'Ba hôm sau', (t, u) => man(t, 'cam', goiAi('khach', '19:20', 'Hàng xóm', H(t, 3, 'Mẹ cô ngã') ? '00:12' : 'Đang gọi…', H(t, 3, 'Mẹ cô ngã') ? songAm(t, 190, '#ffd36a') : nutGoi(230, 1 + .06 * Math.sin(t * 8)), { mieng: .3, lo: .9 }), { z: 1.1 })],
[3, 'Nhà vệ sinh', (t, u) => vuonMua(t, u, '', { z: 1.1 + .1 * u, x: tron(960, 1200, em(u)) })],
[3, 'bà cầm đèn', (t, u) => vuonMua(t, u, denPin(1000, 604, 6, 1) + D('met', 900, t, { tayP: [80, -96], gP: 1 }, { xoay: .4, nhin: [.6, .4], lo: .9 }, 1.02, 920), { z: 1.12 })],
[3, 'trượt chân', (t, u) => vuonMua(t, u, `<ellipse cx="620" cy="960" rx="190" ry="34" fill="#5d7486" stroke="${L}" stroke-width="5"/>` + denPin(620, 950, tron(-50, 14, em(kep(u * 3))), 1.3), { z: 1.45, x: 560, y: 790 })],
[3, 'Bà không gãy', (t, u) => mat('met', 'que', t, u, { lo: .8, mieng: -.2, nhin: [0, .1] })],
[3, 'Bà chỉ bảo', (t, u) => quay(960, 600, 1.16 + .08 * u, que(t, g('translate(930,790) scale(1.08)', nguoi('met', { chan: 'an', tho: Math.sin(t * 1.5), tayT: [-40, -46], ...goTai('met'), dau: { xoay: .3, nhin: [.3, 0], mieng: -.3, noi: tieng_(t), lo: .7, mi: Math.max(.2, chop(t)) } })))) + gocToi],
[3, 'Rồi bà nói', (t, u) => mat('met', 'que', t, u, { lo: .7, mieng: -.5, noi: .7 * dang(t, 3, 'từ nay tối', 'Thúy nghe câu'), nhin: [0, 0] }, { z: 1.44 })],
[3, 'Thúy nghe câu', (t, u) => T1(t, u, { lo: 1.4, mieng: .5, nhin: [0, .3], nham: .2 }, { z: 1.42 }, 'phong')],
[3, 'và không ăn', (t, u) => PHONGTRO(t, u, ngoi('chithom', 760, t, { dau: { xoay: .4, nhin: [.6, .1], lo: 1, mieng: .3 } }) + ngoi('thuy', 1140, t, { dau: { xoay: 0, nhin: [0, .8], lo: 1.3, mieng: .5 } }) + mamCom(t, 950))],
// 3. Mười sáu ngày
[4, 'Hai chị em', (t, u) => PHONGTRO(t, u, ngoi('chithom', 760, t, { dau: { xoay: .4, nhin: [.6, 0], lo: .4, noi: .6 * tieng_(t) } }) + ngoi('thuy', 1140, t, { dau: { xoay: -.4, nhin: [-.6, 0], lo: .6, mieng: 0 } }) + mamCom(t, 950))],
[4, 'một nhà vệ', (t, u) => quay(960 + 40 * u, 600, 1.08 + .06 * u, que(t, D('met', 700, t, {}, { xoay: .3, nhin: [.6, 0], lo: .2, mieng: -.5 }, 1, 960) + bat(noi(u, 0, .25), 1480, 860, nhaVs(0, 0, 1.05)))) + gocToi],
[4, 'Thợ xây ở', (t, u) => luoi + nhaVs(560, 720, 1.25) + chu(1260, 330, 'thợ báo giá', 66, KEM, 700, 'middle') + lan_(H(t, 4, 'hai mươi lăm'), chuTo('25 triệu', 1260, 520, 180))],
[4, 'Từ đầu năm', (t, u) => luoi + chanDung('chithom', 480, 300, 130, { mieng: -.3 }, 'Thơm') + chanDung('thuy', 1440, 300, 130, { mieng: -.3 }, 'Thúy') + chu(960, 320, 'tiền dành dụm', 60, KEM, 700, 'middle') + thanhGom(.68 * em(kep(u * 1.3)), 580) + lan_(H(t, 4, 'mười bảy triệu'), chu(730, 664, '17 triệu', 72, '#10202c', 800, 'middle'))],
[4, 'để chung trong', (t, u) => taiKhoan(t, '17.000.000 đ', 1, chu(0, -20, 'Chủ tài khoản: Thúy', 32, DEN, 700, 'middle'))],
[4, 'Muốn xây cho', (t, u) => luoi + nhaVs(960, 440, .72) + thanhGom(.68, 540) + chu(730, 624, 'có 17', 64, '#10202c', 800, 'middle') + lan_(H(t, 4, 'còn thiếu tám'), chu(1440, 624, 'thiếu 8', 64, '#ffb8a6', 800, 'middle') + chuTo('còn thiếu 8 triệu', 960, 800, 100, '#ffb8a6'))],
[4, 'Đúng tháng ấy', (t, u) => quay(960, 540, 1.02 + .05 * u, congXuong(t, D('chithom', 800, t, {}, { lo: .9, mieng: .3 }, 1.15, 1010) + D('thuy', 1110, t, {}, { lo: .9, mieng: .3 }, 1.15, 1010)))],
[4, 'cắt hết tăng', (t, u) => mayMat(t, u, 'chithom', { lo: .9, nhin: [.3, -.3], mieng: .4 }) + dau3(H(t, 4, 'cắt hết tăng', .3), 1400, 330, 1.1, 'HẾT CA')],
[4, 'Thơm tính đi', (t, u) => C1(t, u, { lo: .8, noi: .7 * dang(t, 4, 'chắc phải tới', 'Đêm đó'), nhin: [.1, .3] })],
[4, 'Đêm đó Thúy', (t, u) => toiPhong(t, u, thomNgu + thuyNam(t) + mua_(t, 0), { anh: null, z: 1.25, x: 1000, y: 820 })],
[4, 'Cô mở lại', (t, u) => dtTin(t, u, 1)],
[4, 'Tám triệu chia', (t, u) => luoi + chu(960, 340, '8.000.000 đ', 130, KEM, 800, 'middle') + lan_(H(t, 4, 'chia cho'), chu(960, 520, '÷ 500.000 đ mỗi ngày', 90, '#ffd36a', 800, 'middle'))],
[4, 'Mười sáu ngày', (t, u) => luoi + o16(i => noi(u, i * .03, i * .03 + .1)) + chu(960, 230, '16 ngày', 110, '#ffd36a', 800, 'middle')],
// 4. Ba câu hỏi
[5, 'Người nhắn tin', (t, u) => man(t, 'tim', giaoDien('21:40', 'Chị Ngân', TIMN, avatar('ngan', -90, 170, { mieng: -.9, lo: 0 }) + chu(0, 150, 'Ngân', 60, DEN, 800, 'middle') + chu(0, 200, 'Tuyển dụng', 34, XAM, 700, 'middle')), { z: 1.1 + .06 * u })],
[5, 'Thúy không khờ', (t, u) => T1(t, u, { lo: .2, mieng: 0, nhin: [0, .3] }, { z: 1.4 })],
[5, 'Cô nhớ ba', (t, u) => NEP(t, u, D('thuy', 700, t, { chan: 'an', tayT: [-50, -40], tayP: [50, -40] }, { xoay: .4, nhin: [.6, 0], lo: .4 }, 1.15, 1000) + banQuan() + D('thao', 1420, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: .4, noi: .5 * tieng_(t) }, 1.15, 1080), { quay: 0 }) + nhan('#e8c79a', .4)],
[5, 'Em muốn biết', (t, u) => NHAN(t, u, '21:43', [['a', -230, ['Em muốn biết', 'mặt chị.'], 1, null, null, 42]])],
[5, 'Chị Ngân gửi', (t, u) => luoi + g(`scale(${1 + .03 * u})`, theNV(960, 470, 1.5, -3))],
[5, 'Em muốn xem', (t, u) => NHAN(t, u, '21:45', [['a', -230, ['Em muốn xem', 'giấy tờ công ty.'], 1, null, null, 42]])],
[5, 'Có luôn dấu', (t, u) => luoi + g(`scale(${1 + .03 * u})`, giayPhep(960, 470, 1.12, 2))],
[5, 'Tiền thì ai', (t, u) => NHAN(t, u, '21:47', [['a', -250, ['Tiền thì ai', 'trả cho em?'], 1, null, null, 42], ['b', -70, ['Công ty chuyển', 'khoản, làm xong', 'là có.'], H(t, 5, 'Công ty chuyển'), '#fff', DEN, 42]])],
[5, 'Thúy hỏi thêm', (t, u) => toiPhong(t, u, thomNgu + ngoiDt(t, 760, { lo: .8 }), { anh: [760, 780, 420] })],
[5, 'Em có phải', (t, u) => NHAN(t, u, '21:50', [['a', -250, ['Em có phải nộp', 'đồng nào trước', 'không?'], 1, null, null, 42], ['b', 10, ['Không em ạ.'], H(t, 5, 'Không em ạ'), '#fff', DEN, 46]])],
[5, 'Ai bắt em', (t, u) => luoi + chanDung('ngan', 440, 440, 180, { mieng: -.8, lo: 0, mi: Math.max(.2, chop(t)) }, 'Ngân') + hop(740, 260, 960, 330, '#f3f4f1', 40, 10) + chu(1220, 400, 'Ai bắt em nộp tiền trước', 68, DEN, 800, 'middle') + lan_(H(t, 5, 'là lừa đảo'), chu(1220, 510, 'là lừa đảo đấy.', 76, '#c23f2c', 800, 'middle'))],
[5, 'Đọc tới câu', (t, u) => T1(t, u, { lo: tron(.9, .1, u), mieng: tron(.2, -.5, u), nhin: [0, .3], nham: .3 }, { z: 1.4 })],
[5, 'Kẻ lừa đảo', (t, u) => T1(t, u, { lo: .1, mieng: -.4, nhin: [.3, -.2], noi: .3 * tieng_(t) }, { z: 1.48 })],
// 5. Mười cái tim
[6, 'Việc đầu tiên', (t, u) => toiPhong(t, u, thomNgu + ngoiDt(t, 760, { lo: 0, mieng: -.4 }), { anh: [760, 780, 420] })],
[6, 'Chị Ngân gửi', (t, u) => luoi + [...Array(10)].map((_, i) => oVideo(i, 450 + (i % 5) * 255, 270 + Math.floor(i / 5) * 320, noi(u, i * .05, i * .05 + .12), 0)).join('')],
[6, 'Thúy chỉ cần', (t, u) => luoi + [...Array(10)].map((_, i) => { const a = i * .07, k = u > a; return oVideo(i, 450 + (i % 5) * 255, 270 + Math.floor(i / 5) * 320, 1, k, k ? Math.max(0, 1 - (u - a) * 9) : 0); }).join('')],
[6, 'Bảy phút', (t, u) => TINGN(t, H(t, 6, 'ting một'), '+100.000 đ')],
[6, 'Thúy ngồi nhìn', (t, u) => T1(t, u, { lo: .7, mieng: -.4, nhin: [0, .5], nham: .05 }, { z: 1.42 })],
[6, 'Ở xưởng để', (t, u) => mayMat(t, u, 'thuy')],
[6, 'cô phải ngồi', (t, u) => luoi + [['ở xưởng', 'hơn 3 tiếng', 1180, '#7a8fb0'], ['bấm tim', '7 phút', 60, '#e2475a']].map(([a, b, w, m], i) => chu(330, 300 + i * 260, a, 62, KEM, 700) + hop(330, 330 + i * 260, Math.max(20, w * em(kep(u * 2 - i * .4))), 110, m, 14, 9) + chu(i ? 420 : 380, 406 + i * 260, b, 62, '#fff', 800)).join('')],
[6, 'Tiền gửi từ', (t, u) => TINGN(t, 1, '+100.000 đ') + p('M826,622 q134,-14 268,0', 'none', DO, 8, `opacity="${H(t, 6, 'đàn ông lạ')}"`)],
[6, 'Thúy có thấy', (t, u) => T1(t, u, { lo: .8, mieng: .1, nhin: [.3, .1] })],
[6, 'Nhưng tiền thật', (t, u) => luoi + toTien(960, 450, -4 + 3 * u, M100, '100.000', 3) + lan_(H(t, 6, 'vẫn là tiền'), chu(960, 770, 'tiền thật', 90, '#8fd6a8', 800, 'middle'))],
// 6. Nửa cân thịt
[7, 'Chiều hôm sau', (t, u) => banGo('#8f6a45', '#775637') + g(`scale(${1 + .03 * u})`, thit(960, 480, 1.5)) + nhan('#fff0d2') + gocToi],
[7, 'Thơm nhìn miếng', (t, u) => C1(t, u, { lo: .5, mieng: 0, nhin: [.1, tron(.6, 0, em(kep(u * 2)))], noi: .6 * dang(t, 7, 'tiền đâu ra', 'Thúy định') })],
[7, 'Thúy định nói', (t, u) => T1(t, u, { lo: 1, mieng: .3, nhin: [.4, .2] }, {}, 'phong')],
[7, 'Nhưng cô biết', (t, u) => T1(t, u, { lo: 1.1, mieng: .1, nhin: [tron(.4, -.4, em(u)), .2] }, { z: 1.44 }, 'phong')],
[7, 'Nên cô bảo', (t, u) => T1(t, u, { lo: .6, mieng: -.4, noi: .7 * dang(t, 7, 'chuyền em được', 'Thơm mừng'), nhin: [0, .4] }, { x: 600 }, 'phong') + bat(H(t, 7, 'tăng ca'), 1390, 450, hop(-250, -90, 500, 180, '#fff', 40, 9) + chu(0, 26, 'tăng ca', 92, DEN, 800, 'middle'))],
[7, 'Thơm mừng ra', (t, u) => PHONGTRO(t, u, ngoi('chithom', 760, t, { tayP: [120, -60], dau: { xoay: .4, nhin: [.5, .3], mieng: -1, lo: 0 } }) + ngoi('thuy', 1140, t, { dau: { xoay: -.1, nhin: [0, .8], lo: 1, mieng: -.1 } }) + mamCom(t, 950))],
[7, 'Miếng thịt ấy', (t, u) => T1(t, u, { lo: 1.2, mieng: .1 + .2 * Math.sin(t * 5), nhin: [0, .5], nham: .2 }, { z: 1.46 }, 'phong')],
// 7. Hai trăm thành hai trăm sáu
[8, 'Ngày thứ tư', (t, u) => NHAN(t, u, '20:10', [['b', -250, ['Em làm tốt quá,', 'chị xin cho em lên', 'gói mua hàng.'], H(t, 8, 'em làm tốt'), '#fff', DEN, 40]])],
[8, 'Em chuyển hai', (t, u) => vongTien(t, [H(t, 8, 'chuyển hai trăm'), H(t, 8, 'hai trăm sáu')], '200.000 đ', '260.000 đ')],
[8, 'Thúy dừng tay', (t, u) => T1(t, u, { lo: .7, mieng: .2, nhin: [0, .3] })],
[8, 'Chị bảo không', (t, u) => NHAN(t, u, '20:12', [['a', -250, ['Chị bảo không phải', 'nộp tiền mà?'], 1, null, null, 37]])],
[8, 'Đây đâu phải', (t, u) => luoi + chanDung('ngan', 960, 420, 230, { mieng: -.9, lo: 0, noi: .5 * tieng_(t), mi: Math.max(.2, chop(t)) }, 'Ngân')],
[8, 'Đây là tiền', (t, u) => vongTien(t, [1, 1], 'tiền của em', 'về với em')],
[8, 'Không thích thì', (t, u) => NHAN(t, u, '20:14', [['b', -250, ['Không thích thì', 'em cứ bấm tim', 'tiếp.'], 1, '#fff', DEN, 42], ['b', -30, ['Chị không ép.'], H(t, 8, 'chị không ép'), '#fff', DEN, 48]])],
[8, 'Chính cái câu', (t, u) => T1(t, u, { lo: .3, mieng: -.3, nhin: [0, .2] }, { z: 1.42 })],
[8, 'Cô chuyển hai', (t, u) => man(t, 'luc', giaoDien('20:16', 'Chuyển tiền', '#1f7a56', chu(0, -170, 'Số tiền', 34, XAM, 700, 'middle') + tien(-80, '200.000 đ', DEN, 72) + nut(60, 'CHUYỂN', '#1f7a56')), { z: 1.1, ng: [40, tron(260, 110, em(kep(u * 2.4)))], nut: kep(u * 2.4 - 1) })],
[8, 'rồi nhìn đồng', (t, u) => luoi + (() => { const a = 2 * Math.PI * .95 * em(u); return `<circle cx="960" cy="450" r="260" fill="#f6f0dd" stroke="${L}" stroke-width="16"/>` + [...Array(12)].map((_, i) => g(`rotate(${i * 30} 960 450)`, p('M960,206V236', 'none', L, 10))).join('') + p(`M960,450 L${960 + 210 * Math.sin(a * 3)},${450 - 210 * Math.cos(a * 3)}`, 'none', DO, 10) + p('M960,450 L1060,390', 'none', L, 18) + `<circle cx="960" cy="450" r="18" fill="${L}"/>`; })()],
[8, 'Chưa tới ba', (t, u) => TINGN(t, H(t, 8, 'kêu ting'), '+260.000 đ', '20:19')],
// 8. Đúng năm trăm nghìn
[9, 'Ngày thứ năm', (t, u) => luoi + chu(960, 190, 'NGÀY THỨ NĂM', 70, CAT, 800, 'middle') + [['Ngày thứ năm', 'bấm tim', '+100.000'], ['lãi một trăm', 'đơn 500.000', '+150.000'], ['lãi hai trăm', 'đơn 800.000', '+250.000']].map(([c, a, b], i) => lan_(H(t, 9, c), chu(430, 340 + i * 130, a, 74, KEM, 700) + chu(1490, 340 + i * 130, b, 80, '#8fd6a8', 800, 'end'))).join('') + p('M430,660H1490', 'none', KEM, 6, `opacity="${H(t, 9, 'Cô cộng lại')}"`) + lan_(H(t, 9, 'đúng năm trăm'), chuTo('500.000 đ', 960, 790, 130, '#ffd36a'))],
[9, 'Y như tin', (t, u) => dtTin(t, u, 1)],
[9, 'Thúy ra ngoài', (t, u) => quay(960, 580, 1.1 + .05 * u, pho(t, 3300, GIO.dem, { bong: 1 }) + D('thuy', 960, t, { ...goTai('thuy') }, { nhin: [.2, -.2], lo: 0, mieng: -.9, noi: .6 * tieng_(t) }, 1.22, 960)) + gocToi],
[9, 'Đầu dây bên', (t, u) => quay(960, 600, 1.16 + .08 * u, que(t, g('translate(930,790) scale(1.08)', nguoi('met', { chan: 'an', tho: Math.sin(t * 1.5), tayT: [-40, -46], ...goTai('met'), dau: { xoay: .3, nhin: [.3, 0], mieng: -1, noi: .5 * tieng_(t), lo: 0, mi: Math.max(.2, chop(t)) } })))) + gocToi],
[9, 'Con bé này', (t, u) => mat('met', 'que', t, u, { lo: .1, mieng: -1, noi: .7 * tieng_(t), nhin: [0, 0] }, { z: 1.44 })],
// 9. Câu của Thơm
[10, 'Lúc quay vào', (t, u) => PHONGTRO(t, u, ngoi('chithom', 960, t, { ...camNo, dau: { nhin: [0, .8], lo: .9, mieng: .1 } }))],
[10, 'Thơm không mắng', (t, u) => C1(t, u, { lo: .6, mieng: 0, nhin: [.2, 0] }, { z: 1.4 })],
[10, 'Người ta trả', (t, u) => C1(t, u, { lo: .7, noi: .7 * tieng_(t), nhin: [.2, 0] }, { x: 600 }) + bat(H(t, 10, 'người ta được'), 1390, 460, chuTo('được cái gì?', 0, 0, 120, '#ffd36a'))],
[10, 'Thúy mở lịch', (t, u) => gdLS(t, [['Hôm nay', '+1.050.000 đ', noi(u, 0, .1)], ['Hôm nay', '+650.000 đ', noi(u, .1, .2)], ['Hôm qua', '+260.000 đ', noi(u, .2, .3)], ['Thứ ba', '+100.000 đ', noi(u, .3, .4)]])],
[10, 'Em rút được', (t, u) => T1(t, u, { lo: .5, noi: .8 * tieng_(t), nhin: [-.3, 0] }, {}, 'phong')],
[10, 'Chị hỏi khác', (t, u) => C1(t, u, { lo: .7, noi: .6 * tieng_(t), nhin: [.1, 0], nham: .05 }, { z: 1.5 })],
[10, 'Thúy không trả', (t, u) => T1(t, u, { lo: 1.1, mieng: .3, nhin: [tron(-.3, .5, em(u)), .3] }, { z: 1.4 }, 'phong')],
[10, 'Cô giận vì', (t, u) => PHONGTRO(t, u, ngoi('chithom', 720, t, { dau: { xoay: .4, nhin: [.6, 0], lo: .9, mieng: .2 } }) + ngoi('thuy', 1180, t, { dau: { xoay: .5, nhin: [.6, .2], lo: .5, mieng: .5 } }))],
[10, 'Thôi mai em', (t, u) => T1(t, u, { lo: .5, noi: .7 * tieng_(t), nhin: [.5, .3], xoay: .3 }, { z: 1.44 }, 'phong')],
// 10. Tiền chung
[11, 'Mười giờ đêm', (t, u) => toiPhong(t, u, thomNgu + ngoiDt(t, 760), { anh: [760, 780, 420] })],
[11, 'Chị Ngân nhắn', (t, u) => NHAN(t, u, '22:02', [['b', -250, ['Tối nay có đơn', '1 triệu,', 'lãi 400 nghìn.'], H(t, 11, 'tối nay có'), '#fff', DEN, 42], ['b', -30, ['Chỉ còn 1 suất.', 'Chị giữ cho em', '10 phút.'], H(t, 11, 'Chỉ còn một'), '#fff', DEN, 42]])],
[11, 'Tiền riêng của', (t, u) => T1(t, u, { lo: 1, mieng: .2, nhin: [0, .5] })],
[11, 'Chỉ còn mười', (t, u) => taiKhoan(t, '17.000.000 đ')],
[11, 'Cô nhìn sang', (t, u) => phong(t, u, thomNgu + ngoiDt(t, 700, { xoay: .6, nhin: [.8, .2], lo: 1.1 }), { den: 0, phut: 1330, anh: [700, 780, 360], x: 1080, y: 760, z: 1.4 })],
[11, 'Mượn ba phút', (t, u) => T1(t, u, { lo: 1.1, mieng: .1, noi: .4 * tieng_(t), nhin: [0, .4] }, { z: 1.46 })],
[11, 'Thúy bấm chuyển', (t, u) => man(t, 'luc', giaoDien('22:09', 'Chuyển tiền', '#1f7a56', chu(0, -170, 'Số tiền', 34, XAM, 700, 'middle') + tien(-80, '1.000.000 đ', DEN, 60) + nut(60, 'CHUYỂN', '#1f7a56')), { z: 1.12, ng: [40, tron(260, 110, em(kep(u * 2.4)))], nut: kep(u * 2.4 - 1) })],
[11, 'Năm ngày qua', (t, u) => luoi + chu(960, 250, '5 ngày, tiền lãi', 72, KEM, 700, 'middle') + chuTo('960.000 đ', 960, 460, 180, '#8fd6a8') + lan_(H(t, 11, 'chưa tới một'), chu(960, 640, 'chưa tới 1 triệu', 76, KEM, 700, 'middle'))],
[11, 'Đó là câu', (t, u) => C1(t, u, { lo: .7, mieng: 0, nhin: [0, 0] }, { z: 1.44 })],
[11, 'Họ bỏ ra', (t, u) => luoi + chanDung('ngan', 420, 440, 150, { mieng: -.9, lo: 0, mi: Math.max(.2, chop(t)) }, 'Ngân') + chanDung('thuy', 1500, 440, 150, { mieng: -.2, lo: .3, mi: Math.max(.2, chop(t)) }, 'Thúy') + p('M610,440H1300M1270,410l44,30l-44,30', 'none', KEM, 9) + chu(960, 390, '960.000 đ', 72, '#8fd6a8', 800, 'middle') + lan_(H(t, 11, 'để mua'), chuTo('mua lòng tin', 960, 730, 130, '#ffb8a6'))],
[11, 'Ba phút trôi', (t, u) => man(t, 'toi', `<rect x="-230" y="-450" width="460" height="900" fill="#0f1a20"/>` + chu(0, -160, H(t, 11, 'Rồi năm phút') ? '22:14' : '22:12', 150, '#dfeaf0', 800, 'middle') + lan_(H(t, 11, 'Điện thoại không'), chu(0, -40, 'Không có thông báo', 36, XAM, 700, 'middle')), { z: 1.08 + .1 * u })],
[11, 'Tới phút thứ', (t, u) => T1(t, u, { lo: 1.3, mieng: .4, nhin: [0, .5], nham: .04 }, { z: 1.48 }) + nhan('#8fdcf2', .3 * H(t, 11, 'màn hình sáng'))],
[11, 'Chúc mừng em', (t, u) => NHAN(t, u, '22:19', [['b', -270, ['Chúc mừng em!', 'Em trúng ĐƠN ĐÔI.'], 1, '#fff', DEN, 38], ['b', -110, ['Em nạp thêm', '3 triệu nữa,'], H(t, 11, 'Em nạp thêm'), '#ffe9bd', DEN, 46], ['b', 60, ['rồi rút cả hai', 'đơn một lần.'], H(t, 11, 'rồi rút cả'), '#fff', DEN, 42]], { z: 1.12 + .1 * u })],
];
const TAP = taoTap({ so: 1, ten: 'Mười sáu ngày', tenTap: 'VIỆC NHẸ · TẬP 1', moTen: 'Căn phòng', CANH, ket: ['TẬP SAU', 'ĐƠN ĐÔI'], GHEP2: ['chị ngân', 'chị thảo', 'nhà vệ sinh', 'vệ sinh', 'dãy trọ', 'việc nhẹ', 'tại nhà', 'tin nhắn', 'chum nước', 'đèn pin', 'hàng xóm', 'hai chị', 'chị em', 'mười sáu', 'mười bảy', 'hai mươi', 'ba mươi', 'tăng ca', 'xưởng may', 'thợ xây', 'giấy tờ', 'công ty', 'nhân viên', 'lừa đảo', 'bấm tim', 'chuyển khoản', 'tài khoản', 'đàn ông', 'hai trăm', 'năm trăm', 'tám trăm', 'ba chỉ', 'nửa cân', 'miếng thịt', 'tiền chung', 'lòng tin', 'đơn đôi', 'lịch sử', 'giao dịch', 'đồng hồ', 'câu hỏi', 'cái tim', 'cái video'], THE: [] });
const TIENG = [['go_cua', 1, 'gõ khẽ', 2], ['tram', 1, 'ba mươi sáu', -18], ['cham', 2, 'Vậy mà lần', -20], ['rung', 3, 'Tin nhắn ấy'], ['tut', 3, 'Ba hôm sau', 1], ['cham', 3, 'trượt chân', -14], ['tram', 3, 'Thúy nghe câu', -20], ['cham', 4, 'còn thiếu tám', -20], ['bup', 4, 'cắt hết tăng'], ['cham', 4, 'Mười sáu ngày', -18], ['ting', 5, 'Chị Ngân gửi', -30], ['ting', 5, 'Có luôn dấu', -30], ['ting', 5, 'Không em ạ', -30], ['ting', 6, 'ting một', -24], ['cham', 7, 'Nên cô bảo', -20], ['ting', 8, 'em làm tốt', -30], ['ting', 8, 'kêu ting', -24], ['bup', 9, 'lãi một trăm', 420], ['bup', 9, 'lãi hai trăm', 420], ['ting', 9, 'đúng năm trăm', -28], ['tram', 10, 'Chị hỏi khác', -20], ['ting', 11, 'tối nay có', -30], ['cham', 11, 'Thúy bấm chuyển', -16], ['tram', 11, 'để mua', -18], ['ting', 11, 'Chúc mừng em', -26], ['tram', 11, 'Em nạp thêm', -18]];
const khung = TAP.khung, HET = TAP.HET;
