// Việc nhẹ, tập 3: Một thao tác sai. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const T1 = (t, u, d = {}, o = {}, n = 'phongtoi') => mat('thuy', n, t, u, { lo: .8, mieng: .1, nhin: [-.1, .1], nham: .15, ...d }, o);
const C1 = (t, u, d = {}, o = {}, n = 'phong') => mat('chithom', n, t, u, { lo: .7, mieng: .1, nhin: [.1, .1], nham: .15, ...d }, o);
const TH = (t, u, d = {}, o = {}) => mat('thao', 'quan', t, u, { lo: .5, mieng: 0, nhin: [.1, .1], nham: .15, ...d }, o);
const buocDi = t => { const a = Math.sin(t * 6), b = Math.max(0, Math.cos(t * 6)), c = Math.max(0, -Math.cos(t * 6)); return { chanT: [-20 + 46 * a, 218 - 22 * b], chanP: [20 - 46 * a, 218 - 22 * c], tayT: [-70 - 16 * a, -26], tayP: [70 - 16 * a, -26] }; };
const ngoiDt = (t, x = 900, d = {}) => ngoi('thuy', x, t, { ...camNo, dau: { nhin: [0, .8], lo: .6, mieng: .1, ...d } });
const toiPhong = (t, u, nd, o = {}) => phong(t, u, nd, { den: 0, phut: 1350, anh: [900, 780, 420], ...o });
const thomNgu = g('translate(1330,930)', p('M-250,40 Q-230,-60 -60,-70 H150 Q250,-60 250,40z', '#5a7f8c', L, 8) + p('M-60,-70 Q-40,0 -90,40M60,-72 Q80,0 40,40', 'none', '#42606b', 6) + `<ellipse cx="236" cy="-24" rx="66" ry="58" fill="#241a18" stroke="${L}" stroke-width="7"/>` + p('M280,-60 q60,30 30,96 q-36,-6 -50,-40z', '#241a18', L, 6) + hop(196, 26, 130, 34, '#d9d3c0', 14, 6));
const thuyNam = t => g('translate(640,960)', p('M-250,40 Q-230,-60 -60,-70 H150 Q250,-60 250,40z', '#a8763f', L, 8) + p('M-60,-70 Q-40,0 -90,40M60,-72 Q80,0 40,40', 'none', '#7d5530', 6) + hop(200, 30, 170, 36, '#d9d3c0', 14, 6) + g('translate(300,20) rotate(62) scale(.3)', dauNV('thuy', { nhin: [-.6, -.3], lo: 1.1, mieng: .2, mi: Math.max(.15, chop(t)) })));
const taiKhoan = (t, so, gio = '22:04', them = '', nh = 'Tiền chung hai chị em') => man(t, 'luc', giaoDien(gio, 'Tài khoản', '#1f7a56', chu(0, -210, nh, 34, XAM, 700, 'middle') + tien(-110, so, DEN, 56) + them), { z: 1.1 });
const chuyen = (t, u, so, gio) => man(t, 'luc', giaoDien(gio, 'Chuyển tiền', '#1f7a56', chu(0, -170, 'Số tiền', 34, XAM, 700, 'middle') + tien(-80, so, DEN, 60) + nut(60, 'CHUYỂN', '#1f7a56')), { z: 1.12, ng: [40, tron(260, 110, em(kep(u * 2.4)))], nut: kep(u * 2.4 - 1) });
const haiChi = (t, u, a = {}, b = {}, x = '') => PHONGTRO(t, u, ngoi('chithom', 740, t, { dau: { xoay: .4, nhin: [.6, 0], lo: .5, ...a } }) + ngoi('thuy', 1160, t, { dau: { xoay: -.4, nhin: [-.6, .1], lo: .7, ...b } }) + x);
const tho = (t, u, o = {}) => mat('tho', 'que', t, u, { lo: .3, mieng: 0, nhin: [0, 0], ...o }, { x: 960, z: 1.3 }) + apTai('tho', 960, 1.3 + .1 * u);
const MA_s3t3 = (ai, noi, t, u, d = {}, o = {}) => mat(ai, noi, t, u, { lo: .4, mieng: 0, nhin: [0, 0], nham: .15, ...d }, o);
const hang6 = (t, k = () => 1, y = 480) => SAU.map((ai, i) => lan_(k(i), chanDung(ai, 235 + i * 290, y, 118, { lo: .4, mi: Math.max(.25, chop(t + i)) }))).join('');
const nhaQue = (t, u, nd, z = 1.08) => quay(960 + 30 * u, 620, z + .06 * u, que(t, nd)) + gocToi;
const loiDo = (t, u, a, b, c) => man(t, 'do', giaoDien('20:44', 'ĐƠN ĐÔI', '#b5483c', hop(-206, -260, 412, 420, '#fff', 20, 5, '#d3392c') + ['RÚT TIỀN', 'KHÔNG', 'THÀNH CÔNG'].map((s, i) => lan_(a, chu(0, -170 + i * 58, s, 48, '#d3392c', 800, 'middle'))).join('') + lan_(b, chu(0, 40, 'Sai một thao tác.', 38, DEN, 700, 'middle')) + lan_(c, chu(0, 114, 'TẠM KHÓA', 50, '#d3392c', 800, 'middle'))), { z: 1.14 + .05 * u });
const NOI_ = [[/haiChi/, 'phong'], [/quanCom|NEP\(|nhaAn/, 'quan'], [/toiPhong|thomNgu/, 'phongtoi'], [/nhaQue|que\(/, 'que'], [/congXuong/, 'pho'], [/vanPhong/, 'congso']];
const DOI_ = [[/^(Đầu dây là|Người thợ cười)/, 'ngo11']];   // người thợ nghe máy buổi tối
const CANH = [
// 1. Câu nói dối
[1, 'Mẹ em đang', (t, u) => man(t, 'toi', nhanTin('22:48', 'Chị em chuyền may', '#3f5f7a', [['a', -250, ['Mẹ em đang', 'nằm viện.'], 1, null, null, 42], ['a', -90, ['Chị cho em mượn', 'ít tiền, cuối', 'tháng em gửi lại.'], H(t, 1, 'Chị cho em'), null, null, 38]]), { z: 1.1 + .05 * u, nen: '#1a242e' })],
[1, 'Thúy gõ xong', (t, u) => T1(t, u, { lo: 1.2, mieng: .2, nhin: [0, .5] }, { z: 1.42 })],
[1, 'rồi gửi cho', (t, u) => luoi + chanDung('thuy', 960, 250, 120, { lo: 1.2, mieng: .3 }, 'Thúy') + SAU.map((_, i) => lan_(noi(u, .05 + i * .08, .2 + i * .08), p(`M960,420 L${235 + i * 290},560`, 'none', '#5d7f90', 7))).join('') + hang6(t, i => noi(u, .05 + i * .08, .2 + i * .08), 670)],
[1, 'Mẹ cô đang', (t, u) => nhaQue(t, u, luongRau(900, 940) + D('met', 780, t, { tayP: [96, -70], gP: 1 }, { xoay: .4, nhin: [.6, .5], lo: 0, mieng: -.6 }, 1.06, 960) + binhTuoi(866, 726, t))],
[1, 'Cái cớ người', (t, u) => T1(t, u, { lo: 1, mieng: .1, nhin: [.3, .3] }, { z: 1.5 })],
[1, 'Cô học được', (t, u) => luoi + ['aphong', 'chanh', 'vy', 'ngan'].map((ai, i) => chanDung(ai, 420 + i * 360, 330, 140, { lo: i === 3 ? 0 : 1.2, mieng: i === 3 ? -.8 : .5 }, TENN[ai])).join('') + p('M960,520V600', 'none', '#ffb8a6', 10) + chanDung('thuy', 960, 710, 100, { lo: 1.2, mieng: .2 })],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Thúy là công')), 1],
[2, 'Thúy là công', (t, u) => mayMat(t, u, 'thuy')],
[2, 'ở trọ với', (t, u) => haiChi(t, u, { mieng: -.5, lo: .1 }, { mieng: -.5, lo: .1 }, mamCom(t, 950))],
[2, 'Hai chị em', (t, u) => luoi + chanDung('chithom', 480, 420, 130, { mieng: -.3 }, 'Thơm') + chanDung('thuy', 1440, 420, 130, { mieng: -.3 }, 'Thúy') + chu(960, 440, 'tiền dành dụm', 60, KEM, 700, 'middle') + thanhGom(.68 * em(kep(u * 1.3)), 650) + lan_(H(t, 2, 'mười bảy triệu'), chu(730, 734, '17 triệu', 72, '#10202c', 800, 'middle'))],
[2, 'để xây nhà', (t, u) => deDanh6(t, u, 'thuy', 'XÂY CHO MẸ')],
[2, 'Thúy giấu chị', (t, u) => toiPhong(t, u, thomNgu + ngoiDt(t, 760), { anh: [760, 780, 420] })],
[2, 'rồi nạp vào', (t, u) => luoi + chu(960, 250, 'tiền chung', 64, KEM, 700, 'middle') + thanhGom(.68 * (1 - em(kep(u * 1.5))), 330) + lan_(H(t, 2, 'hết cả mười'), chuTo('đã nạp 17 triệu', 960, 650, 150, '#ffb8a6'))],
[2, 'Trên trang web', (t, u) => webGia(t, u, '23.800.000 đ', { gio: '21:10' })],
[2, 'Nhưng lúc cô', (t, u) => loiDo(t, u, 1, H(t, 2, 'tài khoản bị'), H(t, 2, 'tài khoản bị'))],
// 2. Tiền bị treo
[3, 'Quay lại đúng', (t, u) => MA_s3t3('chithom', 'phong', t, u, { lo: .3 }, { z: 1.2 }) + apTai('chithom', 960, 1.2 + .1 * u)],
[3, 'Đầu dây là', (t, u) => tho(t, u, { noi: .5 * tieng_(t), lo: .4 })],
[3, 'Chị hỏi em', (t, u) => MA_s3t3('chithom', 'phong', t, u, { lo: .6, noi: .6 * dang(t, 3, 'sao anh ấy', 'Thúy úp'), nhin: [.1, 0] }, { z: 1.4 }) + apTai('chithom', 960, 1.4 + .1 * u)],
[3, 'Thúy úp điện', (t, u) => phong(t, u, ngoi('thuy', 960, t, { dau: { nhin: [.7, 0], lo: 1.3, mieng: .3 } }) + g('translate(1190,960) rotate(-8)', hop(-60, -16, 120, 26, '#11181f', 8, 5)), { den: 1, phut: 1272, z: 1.2 })],
[3, 'Trong đầu cô', (t, u) => loiDo(t, u, 1, 1, 1)],
[3, 'Thế là cô', (t, u) => T1(t, u, { lo: 1.1, mieng: .1, noi: .6 * dang(t, 3, 'Chắc em bấm', 'Tiền bị treo'), nhin: [.4, -.1] }, { z: 1.42 }, 'phong')],
[3, 'Tiền bị treo', (t, u) => T1(t, u, { lo: 1.2, mieng: .1, noi: .6 * tieng_(t), nhin: [-.3, .1] }, { z: 1.52 }, 'phong')],
[3, 'Thơm bảo vậy', (t, u) => MA_s3t3('chithom', 'phong', t, u, { lo: .5, noi: .6 * dang(t, 3, 'mai chị ra', 'Thúy vội') })],
[3, 'Thúy vội nói', (t, u) => QV(t, u, 'phong', 'chithom', 'thuy', { lo: 1.2, noi: .6 * dang(t, 3, 'để em đi', 'Thơm nghe') })],
[3, 'Thơm nghe có', (t, u) => MA_s3t3('chithom', 'phong', t, u, { lo: .2, noi: .5 * dang(t, 3, 'Anh thông cảm', 'Người thợ cười'), mieng: -.2 }, { z: 1.3 }) + apTai('chithom', 960, 1.3 + .1 * u)],
[3, 'Người thợ cười', (t, u) => tho(t, u, { mieng: -.8, lo: 0, noi: .6 * (t > T_(3, 'Cùng làng cả') ? tieng_(t) : 0) })],
// 3. Cái nhà vệ sinh cũ
[4, 'Sáng hôm sau', (t, u) => nhaQue(t, u, D('tho', 1160 - 260 * u, t, { ...buocDi(t), tayP: [70, -60], gP: 1, vat: buaTay(0) }, { xoay: .2, nhin: [.4, 0], mieng: -.4, lo: 0 }, 1.1, 980) + wcDo(1600, 850, .9))],
[4, 'Anh dỡ cái', (t, u) => LUNG1(t, u, nenNgoai(...NEN.que.slice(0, 3), 1, t), 'tho', wcDo(1330, 960, 2.1, u < .45), { x: 640, y: 780, z: 1.2 })],
[4, 'Rồi anh đào', (t, u) => nhaQue(t, u, mong(1300, 960, 0, 1.1 * em(kep(.3 + u * 2))) + D('tho', 830, t, { tayP: [74, -80 + 20 * Math.sin(t * 4)], gP: 1 }, { xoay: .4, nhin: [.6, .5] }, 1.15, 1000) + gach(480, 1000, 3, .8), 1.1)],
[4, 'Mẹ gọi lên', (t, u) => man(t, 'cam', goiAi('met', '11:20', 'Mẹ', '00:14', songAm(t, 190, '#ffd36a'), { mieng: -.9, lo: 0 }), { z: 1.1 })],
[4, 'Mẹ đi nhờ', (t, u) => nhaQue(t, u, mong(1330, 950, 0, .95) + D('met', 860, t, goTai('met'), { xoay: .2, nhin: [.3, 0], lo: 0, mieng: -.6, noi: .6 * tieng_(t) }, 1.1, 980))],
[4, 'Thúy nghe mà', (t, u) => mat('thuy', 'xuong', t, u, { lo: 1.4, mieng: .4, nhin: [.1, .3], nham: .15 }, { z: 1.36 }) + apTai('thuy', 960, 1.36 + .1 * u)],
[4, 'Cái cũ đã', (t, u) => luoi + g('translate(560,760)', wcDo(0, 0, 1.7)) + lan_(noi(u, .2, .4), p('M330,330L800,800M800,330L330,800', 'none', '#d3392c', 26)) + chu(560, 270, 'cái cũ', 76, KEM, 800, 'middle') + chu(1380, 270, 'cái mới', 76, KEM, 800, 'middle') + lan_(noi(u, .45, .65), chuTo('?', 1380, 680, 330, '#ffd36a'))],
[4, 'Còn tiền xây', (t, u) => webGia(t, u, '23.800.000 đ', { gio: '11:24', mau: '#8a979d', nutS: 'TẠM KHÓA', tt: 'Tài khoản tạm khóa' })],
// 4. Một dấu chấm
[5, 'Thúy nhắn hỏi', (t, u) => NHAN(t, u, '11:40', [['a', -250, ['Chị ơi, sao tài', 'khoản em bị', 'khóa ạ?'], 1, null, null, 40]])],
[5, 'Ngân gửi lại', (t, u) => bienLai(t, u, H(t, 5, 'khoanh đỏ một'))],
[5, 'Lúc chuyển tiền', (t, u) => NHAN(t, u, '11:46', [['b', -250, ['Lúc chuyển tiền,', 'em gõ thiếu một', 'dấu chấm.'], 1, '#fff', DEN, 40]])],
[5, 'Hệ thống tưởng', (t, u) => bonNguoi(t, () => 1, () => 0, 'KHÓA CẢ NHÓM')],
[5, 'Thúy soi đi', (t, u) => mat('thuy', 'xuong', t, u, { lo: 1, mieng: .1, nhin: [.3 * Math.sin(t * 2), .5], nham: .05 }, { z: 1.42 })],
[5, 'Đúng là thiếu', (t, u) => soiChu6(t, u, 'phần ghi chú', 'thiếu một dấu chấm')],
[5, 'Chẳng ai dặn', (t, u) => mat('thuy', 'xuong', t, u, { lo: 1.3, mieng: .4, nhin: [0, .3] }, { z: 1.5 })],
[5, 'Nhóm chat có', (t, u) => luoi + ['aphong', 'chanh', 'vy'].map((ai, i) => chanDung(ai, 460 + i * 500, 420, 170, { lo: .8 * H(t, 5, 'hôm nay đã'), mieng: H(t, 5, 'hôm nay đã') > .5 ? .6 : -.7, mi: Math.max(.3, chop(t + i)) }, TENN[ai])).join('')],
[5, 'Phong viết vì', (t, u) => NHOM(t, u, '12:02', [['aphong', -260, ['Vì em mà cả', 'nhóm mất tiền.'], 1, null, 40], ['chanh', -110, ['Con chị lấy gì', 'mua thuốc?'], H(t, 5, 'Hạnh viết'), null, 40]])],
[5, 'Vy chỉ gửi', (t, u) => NHOM(t, u, '12:03', [['vy', -230, ['Chị.'], H(t, 5, 'đúng một chữ'), null, 60]], { nen: 'toi' })],
[5, 'Rồi Ngân dỗ', (t, u) => NHAN(t, u, '12:05', [['b', -250, ['Em nạp 4 triệu', 'để sửa lỗi thôi.'], H(t, 5, 'Em nạp bốn'), '#fff', DEN, 40]])],
[5, 'Sửa xong bốn', (t, u) => luoi + chanDung('ngan', 960, 430, 230, { mieng: -.6, lo: .1, noi: .5 * tieng_(t), mi: Math.max(.2, chop(t)) }, 'Ngân')],
// 5. Ứng lương
[6, 'Thúy lên phòng', (t, u) => vanPhong(D('thuy', 620, t, {}, { xoay: .4, nhin: [.6, .1], lo: .9 }, 1.1, 1010) + D('ketoan', 1330, t, { chan: 'an', tayT: [-50, -40], tayP: [50, -40] }, { xoay: -.3, nhin: [-.5, 0], lo: .1 }, 1.1, 960) + g('translate(20,0)', banTruc()), '', 'KẾ TOÁN')],
[6, 'Chị kế toán', (t, u) => MA_s3t3('ketoan', 'congso', t, u, { lo: .5, noi: .6 * tieng_(t) })],
[6, 'Thúy đáp mẹ', (t, u) => mat('thuy', 'congso', t, u, { lo: .9, noi: .6 * dang(t, 6, 'mẹ em ốm', 'Mấy hôm'), nhin: [.3, .1] }, { z: 1.4 })],
[6, 'Mấy hôm trước', (t, u) => H(t, 6, 'Nhưng giờ bà') > .4 ? nhaQue(t, u, luongRau(900, 940) + D('met', 740, t, {}, { xoay: .2, lo: 0, mieng: -.6 }, 1.06, 960)) : tramXa(t, u, g('translate(960,700) scale(1.1)', nguoi('met', { chan: 'an', tayT: [-50, -40], tayP: [50, -40], dau: { lo: 1, mieng: .3, mi: Math.max(.45, chop(t)) } })))],
[6, 'Câu ấy trôi', (t, u) => mat('thuy', 'congso', t, u, { lo: 1.5, mieng: .3, nhin: [0, .2], nham: .05 }, { z: 1.54 })],
[6, 'Ra tới cổng', (t, u) => quay(960, 540, 1.02 + .05 * u, congXuong(t, D('thuy', 960, t, {}, { nhin: [.3, .2], lo: 1 }, 1.2, 1010)))],
[6, 'Gửi về cho', (t, u) => luoi + gach(620, 800, Math.max(1, Math.round(9 * em(kep(u * 1.4)))), 1.2) + chu(1420, 330, 'gửi cho thợ', 66, KEM, 700, 'middle') + chuTo('4 triệu', 1420, 510, 150, '#ffd36a') + chu(1420, 640, 'là có gạch xây', 66, '#8fd6a8', 800, 'middle')],
[6, 'Nhưng làm thế', (t, u) => haiDuong(t, 1, 1, [['gửi cho thợ', 58, KEM], ['có gạch xây', 66, '#8fd6a8'], ['mất 17 triệu', 66, '#ffb8a6', H(t, 6, 'mười bảy triệu')]], [['nạp sửa lỗi', 58, KEM], ['4 triệu', 84, '#ffd36a']])],
[6, 'Cô nạp bốn', (t, u) => chuyen(t, u, '4.000.000 đ', '17:20')],
[6, 'Màn hình hiện', (t, u) => dongDau6(t, u, ['LỖI ĐÃ ĐƯỢC SỬA', '27.800.000 đ'], '#1f7a56')],
[6, 'Thúy mừng phát', (t, u) => T1(t, u, { lo: 1, mieng: -.9, nhin: [0, .4], nham: .2 }, { z: 1.46 }, 'pho')],
[6, 'Dòng chữ đỏ', (t, u) => dongDau6(t, u, ['RÚT TIỀN', 'KHÔNG', 'THÀNH CÔNG'])],
// 6. Cái giá của việc dừng lại
[7, 'Ngân bảo sửa', (t, u) => NHAN(t, u, '17:31', [['b', -250, ['Giờ em phải', 'chứng minh mình', 'không cố ý.'], 1, '#fff', DEN, 40]])],
[7, 'Em nạp thêm', (t, u) => luoi + chu(960, 260, 'nạp thêm để chứng minh', 66, KEM, 700, 'middle') + chuTo('15 triệu', 960, 470, 200, '#ffb8a6') + lan_(H(t, 7, 'rồi trả lại'), chu(960, 650, 'rồi trả lại hết (Ngân hứa)', 66, '#8fd6a8', 700, 'middle'))],
[7, 'Mười lăm triệu là', (t, u) => luoi + p('M560,740H1360', 'none', KEM, 6) + cot(760, 740, 190, 185, '#4fc08a', em(kep(u * 2)), '6,5 triệu', 'một tháng lương', 50) + cot(1170, 740, 190, 430, DO, em(kep(u * 2 - .5)), '15 triệu', 'Ngân đòi', 50)],
[7, 'Cô thấy vô', (t, u) => T1(t, u, { lo: .8, mieng: .3, nhin: [-.2, .1] }, { z: 1.42 }, 'phong')],
[7, 'Cô gõ em', (t, u) => NHAN(t, u, '17:40', [['a', -200, [H(t, 7, 'và xóa đi') > .5 ? '…' : 'Em xin thôi'], 1, null, null, 50]])],
[7, 'Mấy hôm trước', (t, u) => luoi + chu(960, 210, 'dừng lại thì mất', 72, KEM, 800, 'middle') + p('M560,760H1360', 'none', KEM, 6) + cot(720, 760, 200, 300, '#c98a5a', em(kep(u * 3)), '17 triệu', 'hôm trước', 54) + cot(1200, 760, 200, 372, DO, H(t, 7, 'Bây giờ'), '21 triệu', 'bây giờ', 54)],
[7, 'Cứ mỗi lần', (t, u) => T1(t, u, { lo: 1.1, mieng: .2, nhin: [0, .5] }, { z: 1.48 })],
[7, 'Đêm ấy Thúy', (t, u) => toiPhong(t, u, thomNgu + ngoiDt(t, 760, { lo: 1 }), { anh: [760, 780, 420], z: 1.2 })],
[7, 'tới tin nhắn cũ', (t, u) => NHOM(t, u, '22:40', [['chanh', -240, ['Con chị', 'đang ốm.'], 1, '#ffe9bd', 44]], { nen: 'toi' })],
[7, 'Chính vì câu', (t, u) => luoi + chanDung('chanh', 520, 430, 160, { lo: 1.4, mieng: .6 }, 'Hạnh') + p('M720,430H1130', 'none', '#ffb8a6', 14, 'stroke-dasharray="34 20"') + chuTo('5 triệu', 1420, 480, 150, '#ffb8a6')],
[7, 'Thúy mở một', (t, u) => man(t, 'toi', nhanTin('22:47', 'Chị em chuyền may', '#3f5f7a', [['a', -200, [goPhim(t, T_(7, 'Cô gõ mẹ'), T_(7, 'Cô gõ mẹ') + 1.9, 'Mẹ em đang nằm viện.').slice(0, 11) || '…', goPhim(t, T_(7, 'Cô gõ mẹ'), T_(7, 'Cô gõ mẹ') + 1.9, 'Mẹ em đang nằm viện.').slice(11)], 1, null, null, 46]]), { z: 1.14 + .06 * u, nen: '#1a242e' })],
// 7. Phong bì của chị Loan
[8, 'Sáu người cùng', (t, u) => luoi + hang6(t, i => noi(u, i * .1, i * .1 + .2), 440)],
[8, 'Cả sáu đều', (t, u) => luoi + hang6(t, () => 1, 400) + SAU.slice(0, 5).map((_, i) => lan_(H(t, 8, 'mỗi người hai'), chu(235 + i * 290, 620, '2 triệu', 56, '#ffd36a', 800, 'middle'))).join('')],
[8, 'Người thứ sáu', (t, u) => mat('chiloan', 'xuong', t, u, { lo: .1, mieng: -.5, nhin: [.1, 0] }) + chu(960, 105, 'chị Loan', 70, '#fff', 800, 'middle', `stroke="${L}" stroke-width="12" paint-order="stroke"`)],
[8, 'Chị kéo Thúy', (t, u) => cauThang(t, u, D('chiloan', 700, t, { tayP: [96, -90], gP: 1, vat: phongBiT(100, -110, .5, -6) }, { xoay: .4, nhin: [.6, .1], lo: .4 }, 1.2, 1010) + D('thuy', 1110, t, { tayT: [-60, -70] }, { xoay: -.4, nhin: [-.5, .3], lo: 1.2 }, 1.2, 1010))],
[8, 'Năm triệu tiền', (t, u) => luoi + phongBiT(620, 480, 1.6, -5) + chuTo('5 triệu', 1290, 420, 160, '#ffd36a') + lan_(H(t, 8, 'đóng học cho'), chu(1290, 570, 'tiền học của con', 66, KEM, 700, 'middle'))],
[8, 'Thúy bảo để', (t, u) => mat('thuy', 'xuong', t, u, { lo: 1.2, noi: .6 * dang(t, 8, 'để em viết', 'Chị Loan gạt'), nhin: [-.3, 0] })],
[8, 'Chị Loan gạt', (t, u) => mat('chiloan', 'xuong', t, u, { lo: .3, mieng: -.2, noi: .6 * dang(t, 8, 'Giấy má gì', 'Mẹ em có'), nhin: [.2, 0] })],
[8, 'Mẹ em có', (t, u) => mat('chiloan', 'xuong', t, u, { lo: 1.1, noi: .6 * tieng_(t), nhin: [.1, 0] }, { z: 1.5 })],
[8, 'Thúy nhìn xuống', (t, u) => mat('thuy', 'xuong', t, u, { lo: 1.6, mieng: .4, noi: .5 * dang(t, 8, 'Dạ được', 'Rồi cô'), nhin: [0, .9], nham: .3 }, { z: 1.5 })],
[8, 'Rồi cô dặn', (t, u) => QV(t, u, 'xuong', 'chiloan', 'thuy', { lo: 1.2, noi: .5 * tieng_(t) })],
// 8. Thơm nói thật
[9, 'Thơm làm cùng', (t, u) => mayMat(t, u, 'chithom')],
[9, 'Trưa hôm sau', (t, u) => nhaAn(t, u, D('chiloan', 760, t, { tayT: [-40, -80], tayP: [40, -80], gT: 1, gP: -1, vat: khay(0, -84, .9) }, { xoay: .4, nhin: [.6, 0] }, 1.15, 1010) + D('chithom', 1160, t, { tayT: [-40, -80], tayP: [40, -80], gT: 1, gP: -1, vat: khay(0, -84, .9) }, { xoay: -.4, nhin: [-.6, 0], mieng: -.4 }, 1.15, 1010))],
[9, 'Chị giữ lời', (t, u) => mat('chiloan', 'quan', t, u, { lo: .6, noi: .6 * dang(t, 9, 'mẹ em sao', 'Thúy đứng'), nhin: [.3, 0] })],
[9, 'Thúy đứng cách', (t, u) => nhaAn(t, u, D('thuy', 960, t, { tayT: [-40, -80], tayP: [40, -80], gT: 1, gP: -1, vat: khay(0, -84, .9) }, { nhin: [-.5, 0], lo: 1.5, mieng: .5, mi: 1.1 }, 1.2, 1010), { z: 1.2 })],
[9, 'Thơm cười mẹ', (t, u) => mat('chithom', 'quan', t, u, { lo: 0, mieng: -.7, noi: .6 * dang(t, 9, 'Mẹ em khỏe', 'Chị Loan khựng'), nhin: [-.2, 0] })],
[9, 'Chị Loan khựng', (t, u) => mat('chiloan', 'quan', t, u, { lo: .9, mieng: .1, nhin: [.1, 0], nham: .05 }, { z: 1.44 })],
[9, 'Chị nhìn qua', (t, u) => nhaAn(t, u, D('thuy', 1500, t, { tayT: [-40, -80], tayP: [40, -80], gT: 1, gP: -1, vat: khay(0, -84, .9) }, { xoay: -.4, nhin: [-.6, 0], lo: 1.5, mieng: .5 }, .95, 900) + D('chiloan', 560, t, {}, { xoay: .5, nhin: [.8, 0], lo: .8 }, 1.25, 1050) + D('chithom', 960, t, {}, { xoay: -.4, nhin: [-.6, 0], mieng: -.5 }, 1.25, 1050))],
[9, 'Hai người nhìn', (t, u) => luoi + chanDung('chiloan', 560, 460, 240, { lo: .9, mieng: .1, xoay: .3, nhin: [.7, 0] }) + chanDung('thuy', 1360, 460, 240, { lo: 1.6, mieng: .5, xoay: -.3, nhin: [-.7, .1] })],
[9, 'Rồi chị bảo', (t, u) => mat('chiloan', 'quan', t, u, { lo: .5, mieng: -.1, noi: .5 * dang(t, 9, 'ừ thế thì', 'Lúc tan'), nhin: [-.2, 0] })],
[9, 'Lúc tan ca', (t, u) => quay(960, 540, 1.06 + .06 * u, congXuong(t, D('chiloan', 760, t, {}, { xoay: .4, nhin: [.6, 0], lo: .6, noi: .5 * (t > T_(9, 'Tháng chín') ? tieng_(t) : 0) }, 1.2, 1010) + D('thuy', 1160, t, {}, { xoay: -.1, nhin: [0, .8], lo: 1.5, mieng: .4 }, 1.2, 1010))) + nhan('#e8b98a', .4)],
[9, 'Tháng chín con', (t, u) => mat('thuy', 'pho', t, u, { lo: 1.6, mieng: .5, nhin: [0, .7], nham: .25 }, { z: 1.46 }) + nhan('#e8b98a', .4)],
// 9. Mười lăm triệu còn nguyên
[10, 'Tối ấy mười', (t, u) => taiKhoan(t, '15.000.000 đ', '20:10', '', 'Tiền mượn 6 người')],
[10, 'Trả lại cho', (t, u) => haiDuong(t, 1, H(t, 10, 'Gửi cho thợ'), [['trả 6 người', 76, KEM], ['vẫn kịp', 84, '#8fd6a8']], [['gửi cho thợ', 76, KEM], ['cũng kịp', 84, '#8fd6a8']])],
[10, 'Nhưng Thúy tính', (t, u) => T1(t, u, { lo: .7, mieng: 0, nhin: [0, .4] }, { z: 1.42 })],
[10, 'Nếu rút được', (t, u) => luoi + chanDung('thuy', 960, 260, 120, { lo: .2, mieng: -.4 }) + hang6(t, () => 1, 610) + SAU.map((_, i) => lan_(H(t, 10, 'cô sẽ trả'), chu(235 + i * 290, 800, 'trả đủ', 44, '#8fd6a8', 800, 'middle'))).join('')],
[10, 'và không ai', (t, u) => T1(t, u, { lo: .5, mieng: -.3, nhin: [.2, .1] }, { z: 1.52 })],
[10, 'Cô nạp hết', (t, u) => demTien6(t, u, 'thuy', 15)],
[10, 'Trên màn hình', (t, u) => soChay6(t, u, 'số dư trên trang web', 27800000, 42800000)],
[10, 'Ngân bảo cô', (t, u) => luoi + chu(960, 230, 'chờ', 110, KEM, 800, 'middle') + [...Array(14)].map((_, i) => { const x = 360 + (i % 7) * 200, y = 400 + Math.floor(i / 7) * 200, k = i < 7 ? noi(t, T_(10, 'Một tuần') + i * .08, T_(10, 'Một tuần') + i * .08 + .2) : noi(t, T_(10, 'rồi hai tuần') + (i - 7) * .08, T_(10, 'rồi hai tuần') + (i - 7) * .08 + .2); return bat(Math.max(.001, k), x, y, hop(-70, -76, 140, 152, '#f6f0dd', 12, 7) + hop(-70, -76, 140, 36, '#b5483c', 12, 7) + chu(0, 46, i + 1, 70, DEN, 800, 'middle')); }).join('')],
[10, 'Ở quê người', (t, u) => diDem6(t, u, 'tho', { lo: .8, mieng: .2, xoay: .3 }, ['#b9d3b4', '#d6c08e', '#8fb27a'])],
[10, 'Cái móng bỏ', (t, u) => nhaQue(t, u, mong(1000, 960, 1, 1.25), 1.28) + nhan('#8fa0c0', .6) + mua_(t)],
[10, 'Tối tối mẹ', (t, u) => vuonMua(t, u, denPin(1000, 604, 6, 1) + D('met', 900, t, { tayP: [80, -96], gP: 1 }, { xoay: .4, nhin: [.6, .4], lo: 1.1 }, 1.02, 920), { z: 1.12 })],
[10, 'Thơm hỏi chuyện', (t, u) => QV(t, u, 'phong', 'thuy', 'chithom', { lo: .5, noi: .5 * dang(t, 10, 'Thơm hỏi', 'Thúy đáp') }, {}, { tr: 0, k: 3 })],
// 10. Nhà vệ sinh dãy trọ
[11, 'Một đêm đã', (t, u) => man(t, 'toi', `<rect x="-230" y="-450" width="460" height="900" fill="#0f1a20"/>` + chu(0, -160, '00:04', 130, '#dfeaf0', 800, 'middle') + lan_(H(t, 11, 'điện thoại Thúy'), hop(-206, -70, 412, 110, '#f4f7f5', 22, 4) + chu(0, 2, 'Chị Ngân: 1 tin nhắn', 36, DEN, 800, 'middle')), { z: 1.08 + .08 * u })],
[11, 'Cô sợ chị', (t, u) => omDt6(t, u, 'thuy')],
[11, 'Ngân nhắn hồ', (t, u) => NHAN(t, u, '00:06', [['b', -260, ['Hồ sơ của em', 'duyệt rồi, chỉ', 'còn tiền thuế.'], 1, '#fff', DEN, 40], ['b', -60, ['Em nạp nốt 9 triệu', 'nữa, là rút', 'được hết.'], H(t, 11, 'Em nạp nốt'), '#fff', DEN, 38]], { nen: 'toi' })],
[11, 'Ngoài cửa Thơm', (t, u) => mat('chithom', 'phongtoi', t, u, { lo: .8, noi: .6 * dang(t, 11, 'Thúy ơi em', 'Thúy bịt'), nhin: [.1, 0] })],
[11, 'Thúy bịt miệng', (t, u) => wcTro(t, u, ngoi('thuy', 900, t, { tayT: [-20, -72], tayP: [8, -196], gP: -1, gT: 1, dau: { nhin: [.8, -.1], lo: 1.7, mieng: .1 } }), { go: 1, z: 1.3, x: 940, y: 640 })],
[11, 'Cô đã chuyển', (t, u) => luoi + [['17', 'tiền chung'], ['4', 'ứng lương'], ['15', 'mượn 6 người']].map(([a, b], i) => bat(noi(u, i * .12, i * .12 + .15), 420 + i * 540, 320, hop(-190, -110, 380, 220, '#7a3f4c', 24, 9) + chu(0, 10, a + ' triệu', 76, '#fff', 800, 'middle') + chu(0, 76, b, 42, KEM, 700, 'middle'))).join('') + lan_(H(t, 11, 'ba mươi sáu triệu'), chuTo('36 triệu', 960, 680, 190, '#ffb8a6'))],
[11, 'Giờ cô không', (t, u) => T1(t, u, { lo: 1.6, mieng: .5, nhin: [0, .4], nham: .2 }, { z: 1.46 })],
[11, 'Cô gõ em', (t, u) => NHAN(t, u, '00:22', [['a', -260, ['Em hết tiền', 'thật rồi.'], 1, null, null, 40], ['a', -110, ['Chị cho em xin lại', 'bao nhiêu cũng', 'được.'], H(t, 11, 'Chị cho em'), null, null, 38]], { nen: 'toi' }) + lan_(H(t, 11, 'Tin nhắn báo'), chu(1210, 640, 'đã xem', 54, '#a9c4cf', 700, 'start'))],
[11, 'Rồi Phong rời', (t, u) => roiNhom(t, u, [H(t, 11, 'Rồi Phong', .8), H(t, 11, 'Hạnh rời'), H(t, 11, 'Vy rời')])],
[11, 'Ảnh của Ngân', (t, u) => luoi + g('translate(960,440)', chanDung('ngan', 0, 0, 220, { mieng: -.8, lo: 0 })) + `<circle cx="960" cy="440" r="224" fill="#7d8990" opacity="${noi(u, .3, .7)}"/>` + chu(960, 760, 'Ngân', 60, XAM, 700, 'middle')],
[11, 'Trang web cũng', (t, u) => man(t, 'toi', giaoDien('00:33', 'Không tìm thấy trang', '#4a555c', p('M-70,-150 L70,-10M70,-150 L-70,-10', 'none', '#a9b4b9', 26) + chu(0, 90, 'Trang này không', 38, XAM, 700, 'middle') + chu(0, 138, 'còn tồn tại', 38, XAM, 700, 'middle')), { z: 1.14 + .05 * u })],
[11, 'Thúy nhắn riêng', (t, u) => man(t, 'toi', nhanTin('00:41', 'Vy', '#655d9c', [['a', -250, ['Em có lấy lại', 'được tiền học', 'phí không?'], H(t, 11, 'Em có lấy', .3), null, null, 42]]) + lan_(H(t, 11, 'Tin nhắn không'), chu(214, 0, '! Không gửi được', 34, '#d3392c', 800, 'end')), { z: 1.14 + .05 * u, nen: '#f3f6f7' })],
[11, 'Cô mở cửa', (t, u) => cuaMo(t, u, D('chithom', 960, t, { tayP: [60, -100], gP: -1, vat: g('translate(66,-110)', lyNuoc) }, { lo: 1, mieng: .1 }, 1.2, 1010))],
[11, 'Thúy bảo em', (t, u) => T1(t, u, { lo: 1.3, mieng: -.1, noi: .5 * dang(t, 11, 'em đau bụng', 'Ba giờ'), nhin: [.3, 0] }, { z: 1.42 })],
[11, 'Ba giờ sáng', (t, u) => phong(t, u, thomNgu + thuyNam(t) + lan_(H(t, 11, 'điện thoại lại'), g('translate(960,945)', hop(-50, -14, 100, 22, '#cfeaf4', 6, 5)) + sangLen(960, 900, 380, '#8fdcf2', .5)), { den: 0, phut: 180, z: 1.22, x: 1000, y: 820 })],
[11, 'Một số lạ', (t, u) => NHAN(t, u, '03:00', [['b', -260, ['Chào em, anh là', 'luật sư.'], H(t, 11, 'Chào em anh'), '#fff', DEN, 40], ['b', -110, ['Anh biết em vừa', 'mất 36 triệu.'], H(t, 11, 'Anh biết em'), '#fff', DEN, 40], ['b', 40, ['Anh lấy lại được', 'cho em.'], H(t, 11, 'Anh lấy lại'), '#ffe9bd', DEN, 40]], { nen: 'toi', ten: 'Số lạ' })],
[11, 'Chuyện này Thúy', (t, u) => T1(t, u, { lo: 1.5, mieng: .2, nhin: [0, .4], nham: .03 }, { z: 1.44 })],
[11, 'Vậy làm sao', (t, u) => phongLua(t, u, { sang: i => i === 0, z: 1.1 }) + chuTo('36 triệu', 960, 330, 170, '#ffb8a6')],
];
const TAP = taoTap({ so: 3, ten: 'Một thao tác sai', tenTap: 'VIỆC NHẸ · TẬP 3', moTen: 'Thúy là công', CANH, ket: ['TẬP SAU', 'NGƯỜI LẤY LẠI TIỀN'], GHEP2: ['chị loan', 'chị kế toán', 'kế toán', 'phòng kế toán', 'nhà ăn', 'phong bì', 'cầu thang', 'dấu chấm', 'khay cơm', 'thông cảm', 'ngân hàng', 'cùng làng', 'mái tôn', 'hàng xóm', 'chuyên cần', 'luật sư', 'đèn pin', 'nước mưa', 'con số', 'số lạ', 'rời nhóm', 'hồ sơ', 'nằm viện', 'chị ngân', 'chị thảo', 'chị hạnh', 'chị thơm', 'anh phong', 'nhà vệ sinh', 'vệ sinh', 'nhóm chat', 'đơn đôi', 'học phí', 'hai chị', 'chị em', 'mười bảy', 'hai mươi', 'thợ xây', 'xưởng may', 'tiền gốc', 'tiền lãi', 'tiền chung', 'tiền cọc', 'trạm xá', 'chủ hụi', 'bỏ trốn', 'bỏ chạy', 'hạ sốt', 'sinh viên', 'xe tải', 'tài khoản', 'thao tác', 'người đàn', 'đàn ông', 'đĩa cơm', 'trái tim', 'pháo hoa', 'căn phòng', 'dành dụm', 'triệu tám', 'cánh cửa', 'mái tóc', 'năm ngoái', 'đứa bé', 'đường dẫn', 'cả nhóm', 'ba lượt', 'lượt cuối', 'lượt hai', 'ngón tay'], THE: [] });
const TIENG = [['bup', 1, 'rồi gửi cho', -16], ['cham', 2, 'Nhưng lúc cô', -18], ['tram', 4, 'Cái cũ đã', -18], ['ting', 5, 'Ngân gửi lại', -30], ['ting', 5, 'Phong viết vì', -30], ['ting', 5, 'Hạnh viết', -30], ['ting', 5, 'đúng một chữ', -26], ['cham', 6, 'Cô nạp bốn', -16], ['tram', 6, 'Dòng chữ đỏ', -16], ['ting', 7, 'Ngân bảo sửa', -30], ['tram', 9, 'Hai người nhìn', -20], ['cham', 10, 'Cô nạp hết', -14], ['rung', 11, 'điện thoại Thúy', 1], ['go_cua', 11, 'Ngoài cửa Thơm', 3], ['tram', 11, 'Hạnh rời', -20], ['ting', 11, 'Chào em anh', -26], ['tram', 11, 'Vậy làm sao', -16]];
const khung = TAP.khung, HET = TAP.HET;
