// Việc nhẹ, tập 2: Đơn đôi. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const T1 = (t, u, d = {}, o = {}, n = 'phongtoi') => mat('thuy', n, t, u, { lo: .8, mieng: .1, nhin: [-.1, .1], nham: .15, ...d }, o);
const C1 = (t, u, d = {}, o = {}, n = 'phong') => mat('chithom', n, t, u, { lo: .7, mieng: .1, nhin: [.1, .1], nham: .15, ...d }, o);
const TH = (t, u, d = {}, o = {}) => mat('thao', 'quan', t, u, { lo: .5, mieng: 0, nhin: [.1, .1], nham: .15, ...d }, o);
const ngoiDt = (t, x = 900, d = {}) => ngoi('thuy', x, t, { ...camNo, dau: { nhin: [0, .8], lo: .6, mieng: .1, ...d } });
const toiPhong = (t, u, nd, o = {}) => phong(t, u, nd, { den: 0, phut: 1350, anh: [900, 780, 420], ...o });
const thomNgu = g('translate(1330,930)', p('M-250,40 Q-230,-60 -60,-70 H150 Q250,-60 250,40z', '#5a7f8c', L, 8) + p('M-60,-70 Q-40,0 -90,40M60,-72 Q80,0 40,40', 'none', '#42606b', 6) + `<ellipse cx="236" cy="-24" rx="66" ry="58" fill="#241a18" stroke="${L}" stroke-width="7"/>` + p('M280,-60 q60,30 30,96 q-36,-6 -50,-40z', '#241a18', L, 6) + hop(196, 26, 130, 34, '#d9d3c0', 14, 6));
const thuyNam = t => g('translate(640,960)', p('M-250,40 Q-230,-60 -60,-70 H150 Q250,-60 250,40z', '#a8763f', L, 8) + p('M-60,-70 Q-40,0 -90,40M60,-72 Q80,0 40,40', 'none', '#7d5530', 6) + hop(200, 30, 170, 36, '#d9d3c0', 14, 6) + g('translate(300,20) rotate(62) scale(.3)', dauNV('thuy', { nhin: [-.6, -.3], lo: 1.1, mieng: .2, mi: Math.max(.15, chop(t)) })));
const taiKhoan = (t, so, gio = '22:04', them = '') => man(t, 'luc', giaoDien(gio, 'Tài khoản', '#1f7a56', chu(0, -210, 'Tiền chung hai chị em', 34, XAM, 700, 'middle') + tien(-110, so, DEN, 56) + them), { z: 1.1 });
const chuyen = (t, u, so, gio) => man(t, 'luc', giaoDien(gio, 'Chuyển tiền', '#1f7a56', chu(0, -170, 'Số tiền', 34, XAM, 700, 'middle') + tien(-80, so, DEN, 60) + nut(60, 'CHUYỂN', '#1f7a56')), { z: 1.12, ng: [40, tron(260, 110, em(kep(u * 2.4)))], nut: kep(u * 2.4 - 1) });
const haiChi = (t, u, a = {}, b = {}, x = '') => PHONGTRO(t, u, ngoi('chithom', 740, t, { dau: { xoay: .4, nhin: [.6, 0], lo: .5, ...a } }) + ngoi('thuy', 1160, t, { dau: { xoay: -.4, nhin: [-.6, .1], lo: .7, ...b } }) + x);
const trua = (t, u, d = {}, tay = {}, z = 1.15) => quay(960, 620, z + .06 * u, xuong(t, D('thuy', 720, t, { chan: 'an', ...camNo, ...tay }, { nhin: [0, .8], lo: .7, ...d }, 1.15, 1010) + g('translate(0,20)', banQuan(dia(900, 750, .5))), 0)) + gocToi;
const quanCom = (t, u, dT = {}, dC = {}, tayC = {}) => NEP(t, u, D('thuy', 700, t, { chan: 'an', tayT: [-50, -40], tayP: [50, -40] }, { xoay: .4, nhin: [.6, 0], lo: .8, ...dT }, 1.15, 1000) + banQuan(dia(880, 756, .5)) + D('thao', 1420, t, tayC, { xoay: -.4, nhin: [-.6, 0], lo: .5, ...dC }, 1.15, 1080), { quay: 0 });
const tho = (t, u, o = {}) => mat('tho', 'que', t, u, { lo: .3, mieng: 0, nhin: [0, 0], ...o }, { x: 960, z: 1.3 }) + apTai('tho', 960, 1.3 + .1 * u);
const vayQuanh = (t, k) => ['aphong', 'chanh', 'vy'].map((ai, i) => lan_(k(i), chanDung(ai, [400, 960, 1520][i], 430, 170, { lo: 1.4, mieng: .7, noi: .4 * tieng_(t + i), mi: Math.max(.25, chop(t + i)), nhin: [0, .3] }, ['Phong', 'Hạnh', 'Vy'][i]))).join('');
const NOI_ = [[/haiChi/, 'phong'], [/quanCom|NEP\(|nhaAn/, 'quan'], [/toiPhong|thomNgu/, 'phongtoi'], [/nhaQue|que\(/, 'que'], [/congXuong/, 'pho'], [/vanPhong/, 'congso']];
const SANG_ = /^(Sáng hôm sau|Thúy đáp nghỉ)/;
const DOI_ = [[/^(Sao lại vừa|Thơm gọi vọng|Sao người ta)/, 'ngo11'], [/^Vy nhắn/, 'nhame']];   // ngoài trời buổi tối; Vy nhắn lúc trưa
const CANH = [
// 1. Ba người khóc
[1, 'Trong nhóm chat', (t, u) => bonNguoi(t, i => noi(u, i * .12, i * .12 + .2), () => 0, 'NHÓM ĐƠN ĐÔI')],
[1, 'Đêm nay ba', (t, u) => luoi + vayQuanh(t, i => noi(u, i * .15, i * .15 + .2)) + chanDung('thuy', 960, 770, 100, { lo: 1.2, mieng: .4 })],
[1, 'Chị Thúy ơi', (t, u) => NHOM(t, u, '20:41', [['vy', -250, ['Chị Thúy ơi,', 'chị bỏ là em mất', 'tiền học phí.'], 1]], { nen: 'toi' })],
[1, 'Thúy ơi con', (t, u) => NHOM(t, u, '20:41', [['vy', -270, ['Chị Thúy ơi…'], 1, null, 34], ['chanh', -140, ['Thúy ơi, con chị', 'đang ốm.'], 1]], { nen: 'toi' })],
[1, 'Em gái đi', (t, u) => NHOM(t, u, '20:42', [['chanh', -270, ['Con chị đang ốm.'], 1, null, 34], ['aphong', -140, ['Em gái, đi tới', 'đây rồi, đừng bỏ', 'anh em.'], 1]], { nen: 'toi' })],
[1, 'Thúy đọc từng', (t, u) => T1(t, u, { lo: 1.6, mieng: .6, nhin: [0, .5], nham: .3 }, { z: 1.44 })],
[1, 'Có một điều', (t, u) => T1(t, u, { lo: 1.4, mieng: .4, nhin: [.2, .2] }, { z: 1.52 })],
[1, 'Ba người ấy', (t, u) => phongLua(t, u, { sang: i => i < 3, z: 1.05 + .08 * u })],
// 1b. Giới thiệu
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Thúy là công')), 1],
[2, 'Thúy là công', (t, u) => mayMat(t, u, 'thuy')],
[2, 'ở trọ với', (t, u) => haiChi(t, u, { mieng: -.5, lo: .1 }, { mieng: -.5, lo: .1 }, mamCom(t, 950))],
[2, 'Hai chị em', (t, u) => luoi + chanDung('chithom', 480, 300, 130, { mieng: -.3 }, 'Thơm') + chanDung('thuy', 1440, 300, 130, { mieng: -.3 }, 'Thúy') + chu(960, 320, 'tiền dành dụm', 60, KEM, 700, 'middle') + thanhGom(.68 * em(kep(u * 1.3)), 580) + lan_(H(t, 2, 'mười bảy triệu'), chu(730, 664, '17 triệu', 72, '#10202c', 800, 'middle'))],
[2, 'để xây nhà', (t, u) => viet6(t, u, 'chithom', ['Việc phải làm:', 'xây nhà vệ sinh', 'cho mẹ'])],
[2, 'Tiền còn thiếu', (t, u) => toiPhong(t, u, thomNgu + ngoiDt(t, 760), { anh: [760, 780, 420] })],
[2, 'Năm ngày đầu', (t, u) => TINGN(t, 1, '+260.000 đ', '20:19')],
[2, 'Tới đêm thứ', (t, u) => chuyen(t, u, '1.000.000 đ', '22:09')],
[2, 'Lần này tiền', (t, u) => man(t, 'toi', `<rect x="-230" y="-450" width="460" height="900" fill="#0f1a20"/>` + chu(0, -160, '22:19', 150, '#dfeaf0', 800, 'middle') + chu(0, -40, 'Không có thông báo', 36, XAM, 700, 'middle'), { z: 1.08 + .1 * u })],
// 2. Ba triệu để cứu một triệu
[3, 'Đêm ấy người', (t, u) => NHAN(t, u, '22:19', [['b', -250, ['Em trúng', 'ĐƠN ĐÔI rồi.'], H(t, 3, 'Em trúng'), '#fff', DEN, 44], ['b', -90, ['Đơn này phải đặt', 'hai lần mới xong.'], H(t, 3, 'Đơn này phải'), '#fff', DEN, 38]])],
[3, 'Em nạp thêm', (t, u) => luoi + chu(960, 250, 'đã chuyển 1 triệu', 72, KEM, 700, 'middle') + chuTo('nạp thêm 3 triệu', 960, 460, 150, '#ffb8a6') + lan_(H(t, 3, 'là rút được'), chu(960, 640, 'rồi rút cả hai', 72, '#8fd6a8', 700, 'middle'))],
[3, 'Thúy bảo em', (t, u) => NHAN(t, u, '22:21', [['a', -250, ['Em không làm', 'nữa. Chị trả lại', 'em 1 triệu thôi.'], 1, null, null, 40]])],
[3, 'Ngân gửi một', (t, u) => NHAN(t, u, '22:21', [['b', -190, [':)'], 1, '#fff', DEN, 110]])],
[3, 'Đơn đang dở', (t, u) => NHAN(t, u, '22:22', [['b', -250, ['Đơn đang dở,', 'chị muốn trả', 'cũng không trả', 'được, em ạ.'], 1, '#fff', DEN, 42]])],
[3, 'Thúy ngồi trong', (t, u) => toiPhong(t, u, thomNgu + ngoiDt(t, 760, { lo: 1.2 }), { anh: [760, 780, 420], z: 1.2 })],
[3, 'Dừng bây giờ', (t, u) => haiDuong(t, 1, H(t, 3, 'Nạp thêm thì'), [['DỪNG', 76, '#fff'], ['mất 1 triệu', 72, '#ffb8a6']], [['NẠP THÊM', 76, '#fff'], ['lấy lại được hết', 66, '#8fd6a8'], ['(Ngân hứa)', 48, KEM]])],
[3, 'Cô không còn', (t, u) => T1(t, u, { lo: 1, mieng: .2, nhin: [0, .3] }, { z: 1.42 })],
[3, 'Cô chỉ muốn', (t, u) => phong(t, u, thomNgu + ngoiDt(t, 700, { xoay: .6, nhin: [.8, .2], lo: 1.1 }), { den: 0, phut: 1350, anh: [700, 780, 360], x: 1080, y: 760, z: 1.4 })],
[3, 'Cô chuyển ba', (t, u) => duaTien6(t, u, 'thuy', 'ngan', '3 triệu')],
// 3. Nhóm bốn người
[4, 'Tiền vẫn không', (t, u) => T1(t, u, { lo: 1.2, mieng: .3, nhin: [0, .5], nham: .05 }, { z: 1.44 })],
[4, 'Thay vào đó', (t, u) => man(t, 'tim', giaoDien('23:10', 'Nhóm đơn đôi (4)', '#3f6b66', hop(-190, -240, 380, 56, '#d5dde0', 28) + chu(0, -202, 'Ngân đã thêm Thúy', 30, XAM, 700, 'middle') + lan_(H(t, 4, 'đã có sẵn'), [['aphong', -120], ['chanh', 0], ['vy', 120]].map(([ai, x]) => g(`translate(${x},-80)`, canNV_o(ai, 50)) + chu(x, 6, TENN[ai], 32, DEN, 800, 'middle')).join(''))), { z: 1.12 + .06 * u })],
[4, 'Anh Phong lái', (t, u) => mat('aphong', 'pho', t, u, { lo: 0, mieng: -.7, nhin: [0, 0] }) + chu(960, 200, 'Phong · lái xe tải', 70, '#fff', 800, 'middle', `stroke="${L}" stroke-width="12" paint-order="stroke"`)],
[4, 'Chị Hạnh ở', (t, u) => mat('chanh', 'phong', t, u, { lo: .1, mieng: -.6, nhin: [0, 0] }) + chu(960, 105, 'Hạnh · nuôi con nhỏ', 70, '#fff', 800, 'middle', `stroke="${L}" stroke-width="12" paint-order="stroke"`)],
[4, 'Vy là sinh', (t, u) => mat('vy', 'congso', t, u, { lo: 0, mieng: -.8, nhin: [0, 0] }) + chu(960, 105, 'Vy · sinh viên', 70, '#fff', 800, 'middle', `stroke="${L}" stroke-width="12" paint-order="stroke"`)],
[4, 'Ai cũng chào', (t, u) => NHOM(t, u, '23:12', [['aphong', -270, ['Chào em gái!'], 1], ['chanh', -150, ['Chị cũng vừa', 'trúng đơn đôi nè.'], noi(u, .15, .3)], ['vy', 30, ['Em cũng vậy!'], noi(u, .45, .6)]])],
[4, 'Lúc này Ngân', (t, u) => luoi + chanDung('ngan', 960, 430, 230, { mieng: -.6, lo: .1, noi: .5 * tieng_(t), mi: Math.max(.2, chop(t)) }, 'Ngân')],
[4, 'Đơn đôi thì', (t, u) => bonNguoi(t, () => 1, i => Math.floor(3.2 * noi(t, T_(4, 'Cả nhóm phải'), T_(4, 'rồi bốn người'))), 'cả nhóm phải xong 3 lượt')],
[4, 'rồi bốn người', (t, u) => dongDau6(t, u, ['ĐỦ 4 NGƯỜI', 'ĐỦ 3 LƯỢT', 'MỚI ĐƯỢC RÚT'], '#23405a')],
[4, 'Em vừa xong', (t, u) => bonNguoi(t, () => 1, () => 1, 'em vừa xong lượt 1')],
[4, 'Ngân gửi thêm', (t, u) => NHAN(t, u, '23:20', [['b', -250, ['Em vào đây xem', 'tiền của em nhé.'], 1, '#fff', DEN, 40], ['b', -90, ['đơn-đôi-phát-lộc'], noi(u, .3, .45), '#d9ecff', '#1f5fa8', 36]])],
[4, 'Thúy bấm vào', (t, u) => webGia(t, u, '5.600.000 đ', { gio: '23:21' })],
[4, 'Bốn triệu tiền', (t, u) => luoi + chu(960, 260, 'gốc 4.000.000 đ', 92, KEM, 800, 'middle') + lan_(H(t, 4, 'cộng với tiền'), chu(960, 420, '+ lãi 1.600.000 đ', 92, '#8fd6a8', 800, 'middle') + p('M560,480H1360', 'none', KEM, 7) + chuTo('5.600.000 đ', 960, 660, 150, '#8fd6a8'))],
[4, 'Con số ấy', (t, u) => phongLua(t, u, { sang: i => i === 3, z: 1.12 }) + chuTo('5.600.000 đ'.slice(0, Math.floor(1 + 12 * u)), 960, 330, 130, '#8fd6a8')],
[4, 'Nhưng nửa đêm', (t, u) => T1(t, u, { lo: .7, mieng: -.2, nhin: [0, .4] }, { z: 1.44 }) + nhan('#bfe8cc', .3)],
// 4. Người bỏ chạy
[5, 'Sáng hôm sau', (t, u) => mat('chithom', 'phong', t, u, { lo: .5, mieng: 0, noi: .6 * dang(t, 5, 'em nghỉ cái', 'Thúy đáp'), nhin: [.1, 0] })],
[5, 'Thúy đáp nghỉ', (t, u) => T1(t, u, { lo: .7, mieng: -.1, noi: .6 * dang(t, 5, 'nghỉ rồi', 'Cô cũng định'), nhin: [.4, .2] }, {}, 'phong')],
[5, 'Giờ ăn trưa', (t, u) => trua(t, u)],
[5, 'Mỗi người năm', (t, u) => NHOM(t, u, '11:42', [['ngan', -260, ['LƯỢT 2', 'Mỗi người', '5 triệu.'], 1, '#ffe9bd', 44]])],
[5, 'Thúy nhắn em', (t, u) => NHOM(t, u, '11:44', [['thuy', -260, ['Em xin dừng.'], 1], ['thuy', -140, ['Em chỉ lấy lại', 'tiền gốc thôi.'], H(t, 5, 'em chỉ lấy')]])],
[5, 'Không ai mắng', (t, u) => mat('thuy', 'xuong', t, u, { lo: 1, nhin: [0, .6] })],
[5, 'Vy nhắn trước', (t, u) => mat('vy', 'phongtoi', t, u, { lo: 1.5, mieng: .5, noi: .3 * tieng_(t), nhin: [0, .2] })],
[5, 'Chị ơi em', (t, u) => NHOM(t, u, '11:45', [['vy', -270, ['Chị ơi, em lỡ nộp', 'tiền học phí', 'vào rồi,'], 1], ['vy', -60, ['chị dừng là cả', 'nhóm bị hủy.'], H(t, 5, 'chị dừng là')]])],
[5, 'Chị Hạnh gửi', (t, u) => NHOM(t, u, '11:46', []) + ''],
[5, 'Thúy buông đũa', (t, u) => mat('thuy', 'xuong', t, u, { lo: 1.4, mieng: .4, nhin: [0, .5] })],
[5, 'Năm ngoái cả', (t, u) => luoi + g('translate(560,430)', soHuiNho) + chanDung('hau', 1240, 420, 190, { lo: .2, mieng: 0, mi: Math.max(.2, chop(t)) }, 'chủ hụi') + dau3(H(t, 5, 'bỏ trốn', .3), 1240, 720, .9, 'BỎ TRỐN') + nhan('#e8c79a', .35)],
[5, 'Thúy cũng mất', (t, u) => mat('thuy', 'pho', t, u, { lo: 1.5, mieng: .6, nhin: [0, .2] }) + nhan('#e8c79a', .5)],
[5, 'Cô nhớ như', (t, u) => quay(960, 560, 1.05 + .08 * u, cuaCuon(t, D('lua', 480, t, {}, { lo: 1.4, mieng: .7, nhin: [.4, 0] }, 1.05, 980) + D('dung', 760, t, {}, { lo: 1.2, mieng: .5, nhin: [.2, 0] }, 1.1, 1000) + D('thuy', 1160, t, {}, { lo: 1.5, mieng: .7, nhin: [-.2, 0] }, 1.1, 1000) + D('lien', 1440, t, {}, { lo: 1.4, mieng: .7, nhin: [-.4, 0] }, 1.05, 980))) + nhan('#e8c79a', .5)],
[5, 'Cô có thể', (t, u) => mat('thuy', 'xuong', t, u, { lo: 1, mieng: .1, nhin: [.3, .1] }, { z: 1.42 })],
[5, 'Nhưng cô không', (t, u) => mat('thuy', 'xuong', t, u, { lo: 1.5, mieng: .5, nhin: [0, .3] }, { z: 1.52 })],
[5, 'Thúy chuyển năm', (t, u) => demTien6(t, u, 'thuy', 5)],
// 5. Mẹ ra trạm xá
[6, 'Chiều hôm ấy', (t, u) => man(t, 'cam', goiAi('khach', '17:05', 'Hàng xóm', '00:08', songAm(t, 190, '#ffd36a'), { mieng: .3, lo: .9 }), { z: 1.1 })],
[6, 'Mẹ sốt phải', (t, u) => tramXa(t, u, g('translate(960,700) scale(1.1)', nguoi('met', { chan: 'an', tayT: [-50, -40], tayP: [50, -40], tho: Math.sin(t * 1.6), dau: { lo: 1.1, mieng: .4, mi: Math.max(.45, chop(t)), nhin: [0, .3] } })))],
[6, 'Người ta hỏi', (t, u) => mat('letan', 'congso', t, u, { lo: .5, noi: .6 * tieng_(t), nhin: [.1, 0] }) + ''],
[6, 'Bà nói thật', (t, u) => mat('met', 'congso', t, u, { lo: .9, mieng: 0, nhin: [0, .3], nham: .3 })],
[6, 'Nhà vệ sinh', (t, u) => vuonMua(t, u, '', { z: 1.1 + .1 * u, x: tron(960, 1200, em(u)) })],
[6, 'tôi sợ đêm', (t, u) => vuonMua(t, u, denPin(1000, 604, 6, 1) + D('met', 900, t, { tayP: [80, -96], gP: 1 }, { xoay: .4, nhin: [.6, .4], lo: 1.1 }, 1.02, 920), { z: 1.12 })],
[6, 'Thơm nghe mà', (t, u) => C1(t, u, { lo: 1.4, mieng: .5, nhin: [0, .2], nham: .25 }, { z: 1.42 })],
[6, 'Cô gọi ngay', (t, u) => PHONGTRO(t, u, ngoi('chithom', 960, t, { ...goTai('chithom'), dau: { nhin: [.2, 0], lo: .8, noi: .6 * tieng_(t) } }))],
[6, 'Không đợi tới', (t, u) => C1(t, u, { lo: .4, noi: .7 * tieng_(t), nhin: [.1, 0] }, { z: 1.4 })],
[6, 'Mình trả trước', (t, u) => luoi + nhaVs(430, 700, 1.05) + chu(1220, 250, 'trả trước', 62, KEM, 700, 'middle') + chuTo('17 triệu', 1220, 390, 130, '#8fd6a8') + lan_(H(t, 6, 'còn thiếu tám'), chu(1220, 560, 'trả dần', 62, KEM, 700, 'middle') + chuTo('8 triệu', 1220, 700, 130, '#ffd36a'))],
[6, 'Trước mắt thợ', (t, u) => luoi + gach(560, 760, 5, 1.15) + chu(1290, 330, 'tiền cọc mua gạch', 64, KEM, 700, 'middle') + chuTo('5 triệu', 1290, 520, 170, '#ffd36a')],
[6, 'Tiền trong máy', (t, u) => haiChi(t, u, { noi: .6 * tieng_(t), mieng: -.2 }, { lo: 1.1, mieng: .2 })],
[6, 'Thúy gật đầu', (t, u) => T1(t, u, { lo: 1.3, mieng: -.2, nhin: [.2, .3 + .3 * Math.sin(t * 5) * (u < .5)], nham: .05 }, { z: 1.42 }, 'phong') + nhan('#8fb0d8', .5 * u)],
[6, 'Mười bảy triệu ấy', (t, u) => luoi + [['1 triệu', 0], ['3 triệu', 1], ['5 triệu', 2]].map(([s, i]) => bat(noi(u, .1 + i * .13, .2 + i * .13), 480 + i * 480, 330, hop(-190, -90, 380, 180, '#7a3f4c', 24, 9) + chu(0, 28, s, 78, '#fff', 800, 'middle'))).join('') + lan_(H(t, 6, 'chuyển đi chín'), chuTo('đã đi 9 triệu', 960, 650, 150, '#ffb8a6'))],
[6, 'Trong máy chỉ', (t, u) => huTien6(t, u, 'XÂY CHO MẸ', 1, .47, 'còn 8 triệu')],
// 6. Vì sao Thúy giữ tiền
[7, 'Đêm đó Thúy', (t, u) => haiChi(t, u, { nhin: [0, .6], xoay: 0 }, { lo: 1.1, noi: .4 * dang(t, 7, 'chị ơi', 'Thơm quay'), nhin: [-.6, 0] })],
[7, 'Thơm quay lại', (t, u) => C1(t, u, { lo: .5, mieng: -.1, noi: .6 * dang(t, 7, 'sao thế', 'Thúy hỏi vòng'), nhin: [.2, 0], xoay: .2 })],
[7, 'Thúy hỏi vòng', (t, u) => T1(t, u, { lo: 1, noi: .6 * dang(t, 7, 'Sao hồi trước', 'Thơm cười'), nhin: [-.3, .1] }, {}, 'phong')],
[7, 'Thơm cười', (t, u) => C1(t, u, { lo: 0, mieng: -.8, nhin: [.1, 0] }, { z: 1.4 })],
[7, 'Hồi vỡ hụi', (t, u) => phong(t, u, ngoi('thuy', 960, t, { dau: { nhin: [0, .7], lo: 1.6, mieng: .7, mi: .6 } }), { den: 0, phut: 1300, z: 1.25 }) + nhan('#e8c79a', .5)],
[7, 'Chị nghĩ chẳng', (t, u) => C1(t, u, { lo: .2, mieng: -.6, noi: .6 * tieng_(t), nhin: [0, 0] }, { z: 1.5 })],
[7, 'Thế là Thúy', (t, u) => T1(t, u, { lo: 1.6, mieng: .5, nhin: [.3, .5], nham: .3 }, { z: 1.46 }, 'phong')],
[7, 'Cô chỉ bảo', (t, u) => haiChi(t, u, { mieng: -.4, lo: .1 }, { lo: 1, noi: .5 * dang(t, 7, 'chị ngủ đi', 'Rồi cô'), mieng: -.2 })],
[7, 'Rồi cô nằm', (t, u) => toiPhong(t, u, thomNgu + thuyNam(t), { anh: null, z: 1.25, x: 1000, y: 820 })],
[7, 'Còn tám triệu', (t, u) => luoi + thanhGom(.9 * em(kep(u * 1.6)), 360) + chu(760, 444, 'còn 8 triệu', 68, '#10202c', 800, 'middle') + lan_(H(t, 7, 'vẫn đủ tiền'), g('translate(260,0)', hop(0, 540, 790, 120, '#ffd36a', 60, 9)) + chu(650, 624, 'cọc 5 triệu', 68, '#10202c', 800, 'middle') + chu(1300, 624, 'vẫn đủ', 76, '#8fd6a8', 800, 'middle'))],
[7, 'Mai trả cọc', (t, u) => T1(t, u, { lo: .7, mieng: -.2, nhin: [0, -.2] }, { z: 1.42 })],
// 7. Quán cơm chị Thảo
[8, 'Tối hôm sau', (t, u) => quay(960, 540, 1.02 + .05 * u, congXuong(t, D('thuy', 960, t, { ...camNo }, { nhin: [0, .8], lo: .9 }, 1.2, 1010))) + nhan('#7f8fc0', .55)],
[8, 'Tám triệu hạn', (t, u) => NHOM(t, u, '18:35', [['ngan', -260, ['LƯỢT CUỐI', '8 triệu.', 'Hạn chót 21:00.'], 1, '#ffe9bd', 40]])],
[8, 'Đúng bằng số', (t, u) => luoi + chu(500, 330, 'nhóm đòi', 64, KEM, 700, 'middle') + chuTo('8 triệu', 500, 510, 150, '#ffb8a6') + dau_(960, 500, '=', noi(u, .2, .35), 160) + chu(1420, 330, 'trong máy còn', 64, KEM, 700, 'middle') + chuTo('8 triệu', 1420, 510, 150, '#8fd6a8')],
[8, 'Sao lại vừa', (t, u) => T1(t, u, { lo: .9, mieng: .2, nhin: [.3, -.1] }, { z: 1.42 }, 'pho') + nhan('#7f8fc0', .6)],
[8, 'Vì mấy hôm', (t, u) => NHAN(t, u, '21:05', [['b', -250, ['Nhà em dành dụm', 'được bao nhiêu', 'rồi?'], H(t, 8, 'nhà em dành'), '#fff', DEN, 40], ['a', -10, ['Dạ, 17 triệu.'], H(t, 8, 'Và Thúy đã'), null, null, 42]])],
[8, 'Thúy ghé quán', (t, u) => quanCom(t, u, { nhin: [.2, .7], lo: 1, xoay: .1 })],
[8, 'Chị Thảo cũng', (t, u) => TH(t, u, { lo: .7, mieng: 0 })],
[8, 'Thúy hỏi chị', (t, u) => mat('thuy', 'quan', t, u, { lo: 1, mieng: .1, noi: .5 * tieng_(t), nhin: [.4, .1] })],
[8, 'Nó muốn rút', (t, u) => vongTien(t, [H(t, 8, 'nạp thêm vào'), 0], 'nạp thêm', '')],
[8, 'Chị Thảo ngừng', (t, u) => quanCom(t, u, { nhin: [.6, 0], lo: 1.1 }, { lo: .8, nhin: [-.6, .1] }, { tayT: [-90, -80], gT: 1 })],
[8, 'Tiền của mình', (t, u) => TH(t, u, { lo: .6, noi: .7 * tieng_(t), nhin: [-.1, 0] }, { z: 1.42 })],
[8, 'thì nó không', (t, u) => luoi + chuTo('Tiền của mình', 960, 270, 96, KEM) + chuTo('muốn lấy ra mà phải đưa thêm vào', 960, 440, 84, '#ffd36a') + lan_(H(t, 8, 'không còn là'), chuTo('không còn là của mình', 960, 660, 124, '#ffb8a6'))],
[8, 'Bảo bạn em', (t, u) => TH(t, u, { lo: .7, noi: .7 * tieng_(t), nhin: [0, 0] }, { z: 1.5 })],
[8, 'Rồi chị nhìn', (t, u) => TH(t, u, { lo: .8, mieng: 0, noi: .5 * dang(t, 8, 'Bạn em tên', 'Thúy đặt'), nhin: [-.2, 0] }, { z: 1.56 })],
[8, 'Thúy đặt tiền', (t, u) => { const k = em(kep(u * 2)); return quay(960, 540, 1.04 + .05 * u, banGo('#b8553f', '#9c4433') + dia(560, 470, 1) + g(`translate(${tron(1500, 1130, k)},${tron(760, 590, k)}) scale(1.5)`, toTien(0, 0, -6, '#d98a94', '50.000', 1)) + tayX(tron(1560, u > .7 ? 1190 + 900 * (u - .7) : 1190, k), tron(790, 620, k), 'thuy', { k: .95, r: 14 })) + gocToi; }],
[8, 'đứng dậy đi', (t, u) => NEP(t, u, banQuan(dia(880, 756, .5) + g('translate(600,748) scale(.6)', toTien(0, 0, -6, '#d98a94', '50.000', 1))) + D('thao', 1420, t, {}, { xoay: -.5, nhin: [-.8, 0], lo: .9, mieng: .2 }, 1.15, 1080) + g(`translate(${tron(420, 40, u)},0) scale(-1,1)`, DIBO('thuy', 0, t, {}, { nhin: [.4, .4], lo: 1.2 }, 1.15, 1040)), { quay: 0 })],
[8, 'Đĩa cơm còn', (t, u) => banGo() + g(`translate(960,520) scale(${2.1 + .1 * u}) translate(-960,-520)`, dia(960, 520, 1.1)) + gocToi],
// 8. Hai con đường
[9, 'Tám rưỡi tối', (t, u) => quay(960, 600, 1.06 + .08 * u, nenN('san14d', 0, t) + sanN(mSan('san14d'), 860) + g('translate(960,868) scale(1.3)', nguoi('chithom', { chan: 'coi', tayT: [-34 + 10 * Math.sin(t * 5), 62], tayP: [34 + 10 * Math.sin(t * 5), 62], tho: Math.sin(t * 2.5), dau: { mi: Math.max(.3, chop(t)), nhin: [0, .9], lo: .3 } })) + chau14(960, 985, 1.4, t)) + gocToi],
[9, 'Thúy ngồi trong', (t, u) => phong(t, u, ngoiDt(t, 960, { lo: 1.1 }), { den: 1, phut: 1230, z: 1.2 })],
[9, 'Một là chuyển', (t, u) => haiDuong(t, 1, 0, [['chuyển cho thợ', 58, KEM], ['5 triệu', 100, '#ffd36a']], [])],
[9, 'Mẹ sẽ có', (t, u) => quay(960 + 40 * u, 600, 1.08 + .06 * u, que(t, D('met', 700, t, {}, { xoay: .3, nhin: [.6, 0], lo: 0, mieng: -.9 }, 1, 960) + nhaVs(1480, 860, 1.05))) + gocToi],
[9, 'Nhưng chín triệu', (t, u) => QV(t, u, 'phong', 'thuy', 'chithom', { lo: 1, mieng: .2 }, {}, { k: 5 })],
[9, 'Hai là nạp', (t, u) => haiDuong(t, 1, 1, [['chuyển cho thợ', 58, KEM], ['5 triệu', 100, '#ffd36a'], ['mất 9 triệu', 66, '#ffb8a6'], ['nói thật với chị', 58, KEM]], [['nạp cho nhóm', 58, KEM], ['8 triệu', 100, '#ffd36a']])],
[9, 'Ngân hứa chín', (t, u) => webGia(t, u, '23.800.000 đ', { gio: '20:36', tt: 'Sau khi đủ 3 lượt', mau: '#8a979d', them: '' })],
[9, 'Trả cọc xong', (t, u) => luoi + nhaVs(560, 760, 1.35) + chu(1310, 320, 'đủ tiền xây', 84, '#8fd6a8', 800, 'middle') + lan_(H(t, 9, 'Và chị Thơm'), chanDung('chithom', 1310, 520, 120, { mieng: -.5 }) + chu(1310, 730, 'không bao giờ biết', 66, '#ffb8a6', 800, 'middle'))],
[9, 'Nhóm chat nhảy', (t, u) => NHOM(t, u, '20:41', [['aphong', -270, ['Anh nạp rồi!'], 1], ['chanh', -150, ['Chị nạp rồi.'], noi(u, .2, .35)], ['vy', -30, ['Em cũng xong rồi.'], noi(u, .45, .6)]])],
[9, 'Chỉ còn mỗi', (t, u) => bonNguoi(t, () => 1, i => i < 3 ? 3 : 2, 'chỉ còn Thúy')],
[9, 'Chị ơi em', (t, u) => xemDt6(t, u, 'thuy', ['Chị ơi', 'em xin chị', 'cứu chị với'], { nen: 'phong', k: 1 })],
// 9. Em đang chuyển đây
[10, 'Chín giờ kém', (t, u) => man(t, 'toi', `<rect x="-230" y="-450" width="460" height="900" fill="#0f1a20"/>` + chu(0, -110, '20:55', 150, '#dfeaf0', 800, 'middle'), { z: 1.08 + .1 * u })],
[10, 'Thơm gọi vọng', (t, u) => mat('chithom', 'pho', t, u, { lo: .2, mieng: -.2, noi: .7 * tieng_(t), nhin: [-.4, -.1], xoay: -.2 }) + nhan('#7f8fc0', .55)],
[10, 'Thúy nhìn ngón', (t, u) => man(t, 'luc', giaoDien('20:56', 'Chuyển tiền', '#1f7a56', chu(0, -170, 'Số tiền', 34, XAM, 700, 'middle') + tien(-80, '8.000.000 đ', DEN, 60) + nut(60, 'CHUYỂN', '#1f7a56')), { z: 1.2, ng: [40 + 3 * Math.sin(t * 17), 190 + 3 * Math.cos(t * 13)] })],
[10, 'Em đang chuyển', (t, u) => T1(t, u, { lo: 1.3, mieng: .1, noi: .5 * tieng_(t), nhin: [0, .5], nham: .05 }, { z: 1.52 }, 'phong')],
[10, 'Cô bấm', (t, u) => bamNut6(t, u, 'thuy', 'CHUYỂN', '#1f7a56', '8.000.000 đ')],
[10, 'Nhưng không phải', (t, u) => luoi + chu(960, 240, '8 triệu', 110, '#ffd36a', 800, 'middle') + chanDung('tho', 480, 560, 150, { lo: .3 }, 'thợ xây') + p('M700,560H1130', 'none', '#3a5566', 12, 'stroke-dasharray="26 20"') + dau3(noi(u, .15, .35), 480, 560, .7, 'KHÔNG') + chanDung('ngan', 1440, 560, 150, { mieng: -.9 }, 'Ngân') + p('M1040,290 Q1330,300 1420,400', 'none', '#ffd36a', 14) + p('M1392,372 l34,40 l14,-52z', '#ffd36a', 'none', 0)],
[10, 'Nhóm chat nổ', (t, u) => NHOM(t, u, '20:57', [['aphong', -260, ['ĐỦ RỒI!!!'], H(t, 10, 'Phong gửi'), null, 50], ['chanh', -110, ['Thương em quá.'], H(t, 10, 'Hạnh gửi')]]) + lan_(H(t, 10, 'Phong gửi'), phaoHoa(t, 400, 330, '#ffd36a') + phaoHoa(t + .4, 1530, 420, '#ff8f7a')) + lan_(H(t, 10, 'Hạnh gửi'), timH(1500, 700, 1.6 + .1 * Math.sin(t * 6)) + timH(420, 720, 1.2 + .1 * Math.sin(t * 6 + 1)))],
[10, 'Vy viết em', (t, u) => NHOM(t, u, '20:58', [['vy', -250, ['Em cảm ơn chị,', 'cả đời em không', 'quên chị.'], 1, null, 40]])],
[10, 'Ở một căn', (t, u) => phongLua(t, u, { sang: () => 1, z: 1.05 })],
[10, 'một người đàn', (t, u) => phongLua(t, u, { ng: 1, cam: t < T_(10, 'đặt chiếc điện') + .9 ? 'vy' : null, z: 1.12 })],
[10, 'Anh ta cầm', (t, u) => bonDt6(t, u, 'galua', ['Phong', 'Hạnh', 'Vy', 'Ngân'])],
[10, 'Bốn cái tên', (t, u) => luoi + ['aphong', 'chanh', 'vy', 'ngan'].map((ai, i) => chanDung(ai, 420 + i * 360, 270, 120, { mieng: -.3 }, TENN[ai]) + lan_(H(t, 10, 'chỉ có một'), p(`M${420 + i * 360},440 L960,600`, 'none', '#ffb8a6', 7))).join('') + lan_(H(t, 10, 'chỉ có một'), chanDung('galua', 960, 700, 130, { mieng: -.3, lo: 0 }))],
// 10. Chưa thấy tiền
[11, 'Chín giờ mười', (t, u) => webGia(t, u, H(t, 11, 'hai mươi ba') ? '23.800.000 đ' : '12.600.000 đ', { gio: '21:10' })],
[11, 'Thúy bấm rút', (t, u) => omDt6(t, u, 'thuy')],
[11, 'Tay cô run', (t, u) => T1(t, u, { lo: .9, mieng: -.8, nhin: [0, .4], nham: .1 }, { z: 1.46 }, 'phong')],
[11, 'Vòng tròn quay', (t, u) => man(t, 'luc', giaoDien('21:11', 'ĐƠN ĐÔI', '#b5483c', chu(0, -190, 'Đang rút tiền…', 40, DEN, 700, 'middle') + vongQuay(t, -40, 70)), { z: 1.16 + .06 * u })],
[11, 'Rồi một dòng', (t, u) => man(t, 'do', giaoDien('21:12', 'ĐƠN ĐÔI', '#b5483c', hop(-206, -260, 412, 420, '#fff', 20, 5, '#d3392c') + ['RÚT TIỀN', 'KHÔNG', 'THÀNH CÔNG'].map((s, i) => lan_(H(t, 11, 'chữ đỏ hiện'), chu(0, -190 + i * 52, s, 44, '#d3392c', 800, 'middle'))).join('') + lan_(H(t, 11, 'Bạn đã làm'), chu(0, -14, 'Bạn đã làm sai', 38, DEN, 700, 'middle') + chu(0, 34, 'một thao tác.', 38, DEN, 700, 'middle')) + lan_(H(t, 11, 'Tài khoản tạm'), chu(0, 114, 'TẠM KHÓA', 50, '#d3392c', 800, 'middle'))), { z: 1.16 + .04 * u })],
[11, 'Cửa phòng mở', (t, u) => mat('chithom', 'phong', t, u, { lo: .3, mieng: 0, nhin: [.2, 0] }, { z: 1.2 }) + apTai('chithom', 960, 1.2 + .1 * u)],
[11, 'Thúy này thợ', (t, u) => mat('chithom', 'phong', t, u, { lo: .4, noi: .6 * tieng_(t), nhin: [.1, 0] }, { z: 1.3 }) + apTai('chithom', 960, 1.3 + .1 * u)],
[11, 'Sao người ta', (t, u) => tho(t, u, { lo: .6, mieng: .1, nhin: [.3, 0] })],
[11, 'Thúy mở tài', (t, u) => T1(t, u, { lo: 1.7, mieng: .5, nhin: [0, .5], nham: .03 }, { z: 1.5 }, 'phong')],
[11, 'Mười bảy triệu', (t, u) => taiKhoan(t, H(t, 11, 'không còn một') ? '0 đ' : '17.000.000 đ', '21:14')],
];
CANH.find(c => c[1] === 'Chị Hạnh gửi')[2] = (t, u) => NHOM(t, u, '11:46', [['chanh', -270, ['Con chị…'], 1]]).replace('</svg>', '</svg>') + g(`translate(960,604) scale(${1.05 + .05 * u})`, hop(-230, -190, 460, 380, '#fff', 14, 9) + hop(-206, -166, 412, 300, '#e7d3b0', 6, 5) + `<ellipse cy="60" rx="190" ry="70" fill="#8fb0c8"/>` + g('translate(0,60) scale(.62)', dauBe(t)));
function dauBe(t) { return `<circle cy="-120" r="150" fill="#f0c4a0" stroke="${L}" stroke-width="12"/>` + p('M-120,-210 Q0,-330 120,-210 Q40,-250 0,-246 Q-60,-250 -120,-210z', '#3a2620', L, 9) + hop(-80, -218, 160, 60, '#8fd0ea', 14, 8) + p('M-86,-110 q26,20 52,0M34,-110 q26,20 52,0', 'none', L, 11) + p('M-30,-36 q30,-24 60,0', 'none', L, 10) + `<circle cx="-96" cy="-64" r="26" fill="#e88f80" opacity=".7"/><circle cx="96" cy="-64" r="26" fill="#e88f80" opacity=".7"/>`; }
const TAP = taoTap({ so: 2, ten: 'Đơn đôi', tenTap: 'VIỆC NHẸ · TẬP 2', moTen: 'Thúy là công', CANH, ket: ['TẬP SAU', 'MỘT THAO TÁC SAI'], GHEP2: ['chị ngân', 'chị thảo', 'chị hạnh', 'chị thơm', 'anh phong', 'nhà vệ sinh', 'vệ sinh', 'nhóm chat', 'đơn đôi', 'học phí', 'hai chị', 'chị em', 'mười bảy', 'hai mươi', 'thợ xây', 'xưởng may', 'tiền gốc', 'tiền lãi', 'tiền chung', 'tiền cọc', 'trạm xá', 'chủ hụi', 'bỏ trốn', 'bỏ chạy', 'hạ sốt', 'sinh viên', 'xe tải', 'tài khoản', 'thao tác', 'người đàn', 'đàn ông', 'đĩa cơm', 'trái tim', 'pháo hoa', 'căn phòng', 'dành dụm', 'triệu tám', 'cánh cửa', 'mái tóc', 'năm ngoái', 'đứa bé', 'đường dẫn', 'cả nhóm', 'ba lượt', 'lượt cuối', 'lượt hai', 'ngón tay'], THE: [] });
const TIENG = [['ting', 1, 'Chị Thúy ơi', -30], ['ting', 1, 'Thúy ơi con', -30], ['ting', 1, 'Em gái đi', -30], ['tram', 1, 'Ba người ấy', -16], ['cham', 2, 'Lần này tiền', -20], ['ting', 3, 'Em trúng', -30], ['cham', 3, 'Cô chuyển ba', -16], ['ting', 4, 'Thay vào đó', -30], ['ting', 4, 'Ai cũng chào', -30], ['ting', 5, 'Mỗi người năm', -28], ['ting', 5, 'Chị ơi em', -30], ['ting', 5, 'Chị Hạnh gửi', -30], ['tram', 5, 'bỏ trốn', -18], ['cham', 5, 'Thúy chuyển năm', -16], ['tut', 6, 'Chiều hôm ấy', 1], ['tram', 6, 'Trong máy chỉ', -18], ['ting', 8, 'Tám triệu hạn', -28], ['tram', 8, 'không còn là', -18], ['ting', 9, 'Nhóm chat nhảy', -30], ['ting', 9, 'Chỉ còn mỗi', -30], ['cham', 10, 'Tám triệu đi', -14], ['ting', 10, 'Phong gửi', -28], ['ting', 10, 'Vy viết em', -30], ['tram', 10, 'chỉ có một', -14], ['ting', 11, 'hai mươi ba', -28], ['tram', 11, 'Rút tiền không', -14], ['tram', 11, 'không còn một', -14]];
const khung = TAP.khung, HET = TAP.HET;
