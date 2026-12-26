// Việc nhẹ, tập 5: Tài khoản của Thúy. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const T1 = (t, u, d = {}, o = {}, n = 'phongtoi') => mat('thuy', n, t, u, { lo: .8, mieng: .1, nhin: [-.1, .1], nham: .15, ...d }, o);
const C1 = (t, u, d = {}, o = {}, n = 'phong') => mat('chithom', n, t, u, { lo: .7, mieng: .1, nhin: [.1, .1], nham: .15, ...d }, o);
const TH = (t, u, d = {}, o = {}) => mat('thao', 'quan', t, u, { lo: .5, mieng: 0, nhin: [.1, .1], nham: .15, ...d }, o);
const ngoiDt = (t, x = 900, d = {}) => ngoi('thuy', x, t, { ...camNo, dau: { nhin: [0, .8], lo: .6, mieng: .1, ...d } });
const toiPhong = (t, u, nd, o = {}) => phong(t, u, nd, { den: 0, phut: 1350, anh: [900, 780, 420], ...o });
const thomNgu = g('translate(1330,930)', p('M-250,40 Q-230,-60 -60,-70 H150 Q250,-60 250,40z', '#5a7f8c', L, 8) + p('M-60,-70 Q-40,0 -90,40M60,-72 Q80,0 40,40', 'none', '#42606b', 6) + `<ellipse cx="236" cy="-24" rx="66" ry="58" fill="#241a18" stroke="${L}" stroke-width="7"/>` + p('M280,-60 q60,30 30,96 q-36,-6 -50,-40z', '#241a18', L, 6) + hop(196, 26, 130, 34, '#d9d3c0', 14, 6));
const thuyNam = t => g('translate(640,960)', p('M-250,40 Q-230,-60 -60,-70 H150 Q250,-60 250,40z', '#a8763f', L, 8) + p('M-60,-70 Q-40,0 -90,40M60,-72 Q80,0 40,40', 'none', '#7d5530', 6) + hop(200, 30, 170, 36, '#d9d3c0', 14, 6) + g('translate(300,20) rotate(62) scale(.3)', dauNV('thuy', { nhin: [-.6, -.3], lo: 1.1, mieng: .2, mi: Math.max(.15, chop(t)) })));
const taiKhoan = (t, so, gio = '22:04', them = '', nh = 'Tiền chung hai chị em') => man(t, 'luc', giaoDien(gio, 'Tài khoản', '#1f7a56', chu(0, -210, nh, 34, XAM, 700, 'middle') + tien(-110, so, DEN, 56) + them), { z: 1.1 });
const chuyen = (t, u, so, gio) => man(t, 'luc', giaoDien(gio, 'Chuyển tiền', '#1f7a56', chu(0, -170, 'Số tiền', 34, XAM, 700, 'middle') + tien(-80, so, DEN, 60) + nut(60, 'CHUYỂN', '#1f7a56')), { z: 1.12, ng: [40, tron(260, 110, em(kep(u * 2.4)))], nut: kep(u * 2.4 - 1) });
const haiChi = (t, u, a = {}, b = {}, x = '') => PHONGTRO(t, u, ngoi('chithom', 740, t, { dau: { xoay: .4, nhin: [.6, 0], lo: .5, ...a } }) + ngoi('thuy', 1160, t, { dau: { xoay: -.4, nhin: [-.6, .1], lo: .7, ...b } }) + x);
const tho = (t, u, o = {}) => mat('tho', 'que', t, u, { lo: .3, mieng: 0, nhin: [0, 0], ...o }, { x: 960, z: 1.3 }) + apTai('tho', 960, 1.3 + .1 * u);
const MA_s3t5 = (ai, noi, t, u, d = {}, o = {}) => mat(ai, noi, t, u, { lo: .4, mieng: 0, nhin: [0, 0], nham: .15, ...d }, o);
const hang6 = (t, k = () => 1, y = 480) => SAU.map((ai, i) => lan_(k(i), chanDung(ai, 235 + i * 290, y, 118, { lo: .4, mi: Math.max(.25, chop(t + i)) }))).join('');
const nhaQue = (t, u, nd, z = 1.08) => quay(960 + 30 * u, 620, z + .06 * u, que(t, nd)) + gocToi;
const loiDo = (t, u, a, b, c) => man(t, 'do', giaoDien('20:44', 'ĐƠN ĐÔI', '#b5483c', hop(-206, -260, 412, 420, '#fff', 20, 5, '#d3392c') + ['RÚT TIỀN', 'KHÔNG', 'THÀNH CÔNG'].map((s, i) => lan_(a, chu(0, -170 + i * 58, s, 48, '#d3392c', 800, 'middle'))).join('') + lan_(b, chu(0, 40, 'Sai một thao tác.', 38, DEN, 700, 'middle')) + lan_(c, chu(0, 114, 'TẠM KHÓA', 50, '#d3392c', 800, 'middle'))), { z: 1.14 + .05 * u });
const buocDi = t => { const a = Math.sin(t * 6), b = Math.max(0, Math.cos(t * 6)), c = Math.max(0, -Math.cos(t * 6)); return { chanT: [-20 + 46 * a, 218 - 22 * b], chanP: [20 - 46 * a, 218 - 22 * c], tayT: [-70 - 16 * a, -26], tayP: [70 - 16 * a, -26] }; };
const bonLua = (t, u) => phongLua(t, u, { ng: 1, cam: ['ngan', 'aphong', 'chanh', 'vy'][Math.min(3, Math.floor(u * 4))], sang: () => 1, z: 1.05 });
// lời hứa của "luật sư": tiền từ nhiều người, qua tài khoản của Thúy, rồi chia lại
const duongTien = (t, k1, k2, k3) => luoi + lan_(k1, [0, 1, 2, 3].map(i => `<circle cx="330" cy="${200 + i * 165}" r="62" fill="#2b5668" stroke="${CAT}" stroke-width="6"/>` + p(`M330,${182 + i * 165}m-24,0a24,24 0 1 0 48,0a24,24 0 1 0 -48,0M${288},${242 + i * 165}q42,-50 84,0`, 'none', CAT, 7)).join('')) + lan_(k2, [0, 1, 2, 3].map(i => p(`M410,${200 + i * 165}L790,450`, 'none', '#ffd36a', 7, 'stroke-dasharray="26 18"')).join('') + chanDung('thuy', 940, 450, 130, { lo: .3, mieng: -.2 }, 'Thúy')) + lan_(k3, [0, 1, 2].map(i => p(`M1090,450L1440,${260 + i * 190}`, 'none', '#8fd6a8', 7, 'stroke-dasharray="26 18"') + chu(1470, 280 + i * 190, 'trả lại', 60, '#8fd6a8', 800)).join(''));
const soTen = (t, u) => luoi + chanDung('thuy', 560, 440, 200, { lo: .2, mieng: -.4, mi: Math.max(.2, chop(t)) }) + lan_(H(t, 9, 'Anh ta lấy cái'), chu(1260, 270, 'chủ tài khoản', 66, KEM, 700, 'middle') + chuTo('THÚY', 1260, 540, 230, '#ffb8a6')) + (H(t, 9, 'Anh ta lấy cái') > .02 ? '' : chu(1260, 440, 'không lấy tiền', 80, KEM, 800, 'middle'));
const nhomKhac = (t, u) => man(t, 'tim', giaoDien('22:03', 'Nhóm đơn đôi (4)', '#3f6b66', [['Chị ơi, em xin', 'chị.'], ['Hương ơi, đừng', 'bỏ anh em.'], ['Con em đang', 'ốm chị ạ.']].map((d, i) => lan_(noi(u, .1 + i * .22, .25 + i * .22), `<circle cx="-186" cy="${-222 + i * 150}" r="30" fill="${['#8f86c8', '#c98a3a', '#d98a94'][i]}" stroke="${L}" stroke-width="5"/>` + bong(-146, -262 + i * 150, 350, d, '#fff', DEN, 1, 40))).join('')), { z: 1.12 + .05 * u });
const Q1 = (t, u, d = {}, o = {}) => mat('galua', 'phongtoi', t, u, { lo: 0, mieng: -.2, nhin: [0, .3], nham: .25, ...d }, o);
const VYC = (t, u, gio, L_, o = {}) => man(t, 'tim', nhanTin(gio, 'Số lạ', '#655d9c', L_), { z: 1.08 + .06 * u, nen: '#f3f6f7', ...o });
const trongLua = (t, u, cam, o = {}) => phongLua(t, u, { ng: 1, cam, sang: () => 0, z: 1.08, ...o });
const congCA = (t, u, nd, o = {}) => quay(o.x || 960, 600, (o.z || 1.05) + .06 * u, truSo(t, nd)) + gocToi;
const HG_s3t5 = (t, u, d = {}, o = {}) => mat('huong', 'bep', t, u, { lo: .9, mieng: .2, nhin: [.1, .1], nham: .15, ...d }, o);
const TX = (t, u, d = {}, o = {}) => mat('thuy', 'xuong', t, u, { lo: .8, mieng: .1, nhin: [-.2, .1], nham: .15, ...d }, o) + apTai('thuy', 960, (o.z || 1.34) + .1 * u);
const TB = (t, u, d = {}, o = {}) => mat('thuy', 'dem', t, u, { lo: .8, mieng: .1, nhin: [-.2, .1], nham: .15, ...d }, o) + apTai('thuy', 960, (o.z || 1.34) + .1 * u);
const NHB = [['#8f86c8', 'Vy'], ['#c98a3a', 'Phong'], ['#d98a94', 'Hạnh']];
const thuyKho = (t, d = {}) => D('thuy', 900, t, { ...goTai('thuy') }, { nhin: [-.3, .2], lo: 1.2, mieng: .3, ...d }, 1.35, 1090);
const hangNo = (t, k1, k2, k3) => luoi + chuTo('36 triệu', 960, 210, 150, '#ffd36a') + [[k1, 'trả nợ sáu người'], [k2, 'xây nhà vệ sinh cho mẹ'], [k3, 'Thơm không bao giờ biết']].map(([k, s], i) => bat(k, 960, 390 + i * 135, hop(-460, -54, 920, 108, ['#2f6f8a', '#3f7a5c', '#7a3f4c'][i], 24, 8) + chu(0, 20, s, 56, '#fff', 800, 'middle'))).join('');
const muoiNgay = (t, u) => luoi + chu(960, 190, 'mười ngày', 80, KEM, 800, 'middle') + [...Array(10)].map((_, i) => { const k = noi(u, i * .07, i * .07 + .15), x = 300 + (i % 5) * 330, y = 350 + Math.floor(i / 5) * 250; return lan_(k, `<circle cx="${x}" cy="${y}" r="88" fill="#2b5668" stroke="${CAT}" stroke-width="7"/>` + p(`M${x},${y - 28}m-32,0a32,32 0 1 0 64,0a32,32 0 1 0 -64,0M${x - 58},${y + 56}q58,-66 116,0`, 'none', CAT, 9)); }).join('');
const baGia = (t, k) => luoi + ['vy', 'aphong', 'chanh'].map((ai, i) => g('', chanDung(ai, 420 + i * 540, 420, 170, { lo: 1, mieng: .3, mi: Math.max(.25, chop(t + i)) }, TENN[ai])) + `<circle cx="${420 + i * 540}" cy="420" r="174" fill="#7d8990" opacity="${.88 * k}"/>`).join('') + lan_(k, chu(960, 740, 'không có thật', 76, '#ffb8a6', 800, 'middle'));
const NOI_ = [[/haiChi|PT\(/, 'phong'], [/quanCom|NEP\(|nhaAn/, 'quan'], [/toiPhong|thomNgu/, 'phongtoi'], [/nhaQue|que\(/, 'que'], [/congXuong/, 'pho'], [/vanPhong/, 'congso']];
const CANH = [
// 1. Cuộc gọi buổi trưa
[1, 'Đồ lừa đảo', (t, u) => mat('huong', 'bep', t, u, { lo: 1.3, noi: .8 * tieng_(t), nhin: [.2, 0], nham: .1 }, { z: 1.46 }) + apTai('huong', 960, 1.46 + .1 * u) + le(960, 1.46 + .1 * u, t)],
[1, 'Giờ nghỉ trưa', (t, u) => sauKho(t, u, thuyKho(t))],
[1, 'Đầu dây là', (t, u) => haiDau(t, u, 'thuy', 'huong', { lo: 1.2, mieng: .3 }, { lo: 1.3 }, [0, .7 * tieng_(t)])],
[1, 'Thúy muốn nói', (t, u) => TX(t, u, { lo: 1.3, mieng: .4 }, { z: 1.42 })],
[1, 'Nhưng tiền của', (t, u) => man(t, 'toi', giaoDien('12:05', 'Chuyển tiền thành công', '#1f7a56', chu(0, -216, 'Người nhận', 38, XAM, 700, 'middle') + lan_(H(t, 1, 'đứng tên cô', .3), chu(0, -84, 'THÚY', 100, '#d3392c', 800, 'middle'))), { z: 1.16 + .08 * u })],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Thúy là công')), 1],
[2, 'Thúy là công', (t, u) => mat('thuy', 'xuong', t, u, { lo: .3, mieng: -.2, nhin: [-.1, 0] }, { x: 1330, z: 1.2 })],
[2, 'ở trọ với', (t, u) => haiChi(t, u, { mieng: -.4, lo: .1 }, { mieng: -.2, lo: .4 }, mamCom(t, 950))],
[2, 'Cô nhận việc', (t, u) => luoi + chanDung('thuy', 520, 460, 170, { lo: 1.4, mieng: .5 }, 'Thúy') + lan_(H(t, 2, 'rồi bị lừa'), chu(1280, 330, 'bị lừa mất', 64, KEM, 700, 'middle') + chuTo('36 triệu', 1280, 510, 180, '#ffb8a6'))],
[2, 'Chị cô vẫn', (t, u) => C1(t, u, { lo: .3, mieng: -.2 })],
[2, 'Sau đó một', (t, u) => luoi + chanDung('quang', 960, 430, 230, { lo: 0, mieng: -.6, mi: Math.max(.2, chop(t)) }, 'Luật sư Quang')],
[2, 'Anh ta nhờ', (t, u) => luoi + p('M560,440H1360', 'none', '#ffd36a', 10, 'stroke-dasharray="28 20"') + `<circle cx="360" cy="440" r="120" fill="#2b5668" stroke="${CAT}" stroke-width="7"/>` + p('M360,400m-44,0a44,44 0 1 0 88,0a44,44 0 1 0 -88,0M280,518q80,-92 160,0', 'none', CAT, 11) + chanDung('thuy', 960, 440, 150, { lo: .4 }, 'Thúy') + lan_(H(t, 2, 'rồi chuyển tiếp'), chanDung('quang', 1560, 440, 130, { lo: 0, mieng: -.6 }, 'Quang')) + xapTien(640 + 60 * Math.sin(t * 1.5), 330, M500, '500.000', 4, .5, 1) ],
[2, 'Thúy đã chuyển', (t, u) => chuyen(t, .3 + .3 * u, '3.000.000 đ', '21:42')],
[2, 'Tới lần thứ', (t, u) => T1(t, u, { lo: 1.5, mieng: .5, nhin: [0, .4], nham: .05 }, { z: 1.46 })],
[2, 'đó là tiền', (t, u) => luoi + [0, 1, 2, 3, 4].map(i => chanDung(['huong', 'na', 'dung', 'noi', 'thuy'][i], 280 + i * 340, 440, 130, { lo: 1.1, mieng: .4, mi: Math.max(.25, chop(t + i)) })).join('') + chu(960, 730, 'những người đang bị lừa', 72, '#ffb8a6', 800, 'middle')],
// 2. Trả lại cho ai
[3, 'Quay lại đêm', (t, u) => toiPhong(t, u, thomNgu + ngoiDt(t, 760, { lo: 1.1 }), { anh: [760, 780, 420], z: 1.2, phut: 1330 })],
[3, 'Trong máy Thúy', (t, u) => taiKhoan(t, '5.500.000 đ', '22:10', chu(0, 0, 'có 5 triệu của Hương', 38, '#d3392c', 800, 'middle'), 'Tài khoản của Thúy')],
[3, 'Quang giục cô', (t, u) => LQ(t, u, '22:11', [['b', -240, ['Sao chưa chuyển,', 'em?'], 1, '#fff', DEN, 42]], { ten: 'Quang' })],
[3, 'Thúy mở lại', (t, u) => tienVao(t, u, '22:12', '3.000.000 đ', H(t, 3, 'Cũng là Hương', .2) > .5 ? 'HƯƠNG' : '. . .', [], 1, 0)],
[3, 'Vậy là ba', (t, u) => T1(t, u, { lo: 1.7, mieng: .6, nhin: [0, .3], nham: .1 }, { z: 1.52 })],
[3, 'chính tay cô', (t, u) => duaTien6(t, u, 'thuy', 'quang', '3 triệu')],
[3, 'Cô muốn trả', (t, u) => luoi + chanDung('thuy', 480, 440, 160, { lo: .8 }, 'Thúy') + chanDung('huong', 1440, 440, 160, { lo: .4 }, 'Hương') + p('M680,440H1220M1180,400L1226,440L1180,480', 'none', '#8fd6a8', 12) + chu(950, 380, '5 triệu', 70, '#ffd36a', 800, 'middle')],
[3, 'Nhưng Hương vẫn', (t, u) => NHH(t, u, '22:14', [['#8f86c8', -255, ['Chị Hương ơi,', 'cố lên chị!'], noi(u, .02, .1)], ['', -115, ['Chị nạp xong', 'lượt hai rồi.'], noi(u, .14, .24), 38, '', 1], ['', 25, ['Mai chị nạp', 'tiếp nhé.'], H(t, 3, 'thì mai chị', .3), 38, '#ffe9bd', 1]])],
[3, 'Phải làm cho', (t, u) => T1(t, u, { lo: .6, mieng: 0, nhin: [.2, -.1] }, { z: 1.44 })],
// 3. Mười nghìn đồng
[4, 'Thúy không có', (t, u) => man(t, 'luc', giaoDien('22:20', 'Người gửi', '#1f7a56', chu(-200, -190, 'Tên', 32, XAM, 700) + chu(-200, -136, 'HƯƠNG', 54, DEN, 800) + chu(-200, -64, 'Số điện thoại', 32, XAM, 700) + chu(-200, -10, 'không có', 48, '#d3392c', 800) + lan_(H(t, 4, 'Cô chỉ có'), chu(-200, 62, 'Số tài khoản', 32, XAM, 700) + chu(-200, 118, '•••• •••• 27', 52, '#1f8a56', 800))), { z: 1.12 + .05 * u })],
[4, 'Cô nghĩ ra', (t, u) => T1(t, u, { lo: .2, mieng: -.1, nhin: [.3, -.3], nham: .02 }, { z: 1.46 })],
[4, 'Cô chuyển cho', (t, u) => chuyen10(t, u, [])],
[4, 'Ở phần ghi', (t, u) => chuyen10(t, u, [['LỪA ĐẢO ĐẤY', H(t, 4, 'Lừa đảo đấy', .8)], ['CHỊ ĐỪNG NẠP NỮA', H(t, 4, 'chị đừng nạp', .8)], ['GỌI CHO EM', H(t, 4, 'gọi cho em', .7)], ['09•• ••• •18', H(t, 4, 'Kèm theo là', .8)]])],
[4, 'Cả tháng nay', (t, u) => bienLai(t, u, 1)],
[4, 'Đây là lần', (t, u) => chuyen10(t, u, [['LỪA ĐẢO ĐẤY', 1], ['CHỊ ĐỪNG NẠP NỮA', 1], ['GỌI CHO EM', 1], ['09•• ••• •18', 1]], 1)],
[4, 'Nửa tiếng Rồi', (t, u) => toiPhong(t, u, thomNgu + ngoiDt(t, 760, { lo: 1 }), { anh: [760, 780, 420], z: 1.3, phut: 1350 + 55 * u })],
// 4. Người ôm tiền bỏ trốn
[5, 'Hương có đọc', (t, u) => mat('huong', 'phongtoi', t, u, { lo: 1.3, mieng: .4, nhin: [0, .5], nham: .05 }, { z: 1.4 })],
[5, 'Chị chụp màn', (t, u) => NHH(t, u, '22:40', [['', -262, ['Lừa đảo đấy,', 'chị đừng', 'nạp nữa.'], noi(u, .05, .2), 38, '', 1], ['', -70, ['Thế này là sao?'], H(t, 5, 'thế này là', .3), 42, '', 1]])],
[5, 'Nhóm ấy có', (t, u) => luoi + chanDung('huong', 300, 400, 140, { lo: 1 }, 'Hương') + lan_(H(t, 5, 'Hương là người'), chu(300, 660, 'người thật', 54, '#8fd6a8', 800, 'middle')) + ['vy', 'aphong', 'chanh'].map((ai, i) => chanDung(ai, 780 + i * 390, 400, 140, { lo: .5, mi: Math.max(.25, chop(t + i)) }, TENN[ai])).join('')],
[5, 'Ba người còn', (t, u) => bonLua(t, u)],
[5, 'Anh ta cầm', (t, u) => motDt6(t, u, 'quang', 'Hạnh', 1)],
[5, 'Cô Thúy này', (t, u) => NHH(t, u, '22:43', [['#d98a94', -255, ['Cô Thúy này giữ', 'tiền cho công ty.'], 1, 36], ['#d98a94', -110, ['Cô ta định ôm', 'tiền bỏ trốn', 'đấy chị ạ.'], H(t, 5, 'Giờ cô ta', .3), 38, '#f3c4bb']])],
[5, 'Hương run cả', (t, u) => mat('huong', 'phongtoi', t, u, { lo: 1.7, mieng: .6, nhin: [.1, .2], nham: .05 }, { z: 1.48 })],
[5, 'Trong số tiền', (t, u) => luoi + chu(560, 330, 'lượt một', 60, KEM, 700, 'middle') + chuTo('3 triệu', 560, 470, 120, '#ffd36a') + chu(960, 460, '+', 120, KEM, 800, 'middle') + chu(1360, 330, 'lượt hai', 60, KEM, 700, 'middle') + chuTo('5 triệu', 1360, 470, 120, '#ffd36a') + lan_(H(t, 5, 'tám triệu của'), chuTo('8 triệu', 960, 700, 150, '#ffb8a6'))],
[5, 'Còn Thúy không', (t, u) => T1(t, u, { lo: .7, mieng: .1, nhin: [0, .4] }, { z: 1.42 })],
[5, 'Năm ngoái cô', (t, u) => luoi + chanDung('hau', 960, 400, 220, { lo: 0, mieng: -.6 }, 'bà chủ hụi') + lan_(H(t, 5, 'ôm tiền bỏ'), chu(960, 760, 'ôm tiền bỏ trốn', 80, '#ffb8a6', 800, 'middle'))],
// 5. Ba mươi sáu triệu
[6, 'Quang đổi sang', (t, u) => trongLua(t, u, 'quang', { z: 1.16 })],
[6, 'Em báo cho', (t, u) => LQ(t, u, '23:40', [['b', -250, ['Em báo cho Hương,', 'anh biết rồi.'], 1, '#fff', DEN, 38], ['b', -100, ['Anh không trách.'], H(t, 6, 'Anh không trách', .3), '#fff', DEN, 40]], { ten: 'Quang' })],
[6, 'Rồi anh ta', (t, u) => Q1(t, u, { mieng: -.5, nhin: [0, .1] }, { z: 1.46 })],
[6, 'Tiền của em', (t, u) => LQ(t, u, '23:42', [['b', -270, ['Tiền của em, anh', 'đang giữ.'], 1, '#fff', DEN, 38], ['b', -130, ['Nhận tiền cho anh', 'thêm 10 ngày.'], H(t, 6, 'Em nhận tiền', .3), '#fff', DEN, 38], ['b', 10, ['Anh trả lại em', 'đủ 36 triệu.'], H(t, 6, 'anh trả lại', .3), '#ffe9bd', DEN, 40]], { ten: 'Quang' })],
[6, 'Có thể anh', (t, u) => T1(t, u, { lo: .9, mieng: .1, nhin: [.3, -.1] }, { z: 1.42 })],
[6, 'Trả hết cho', (t, u) => hangNo(t, H(t, 6, 'Trả hết cho', .3), H(t, 6, 'Xây xong nhà'), H(t, 6, 'chị Thơm sẽ'))],
[6, 'Mười ngày Mỗi', (t, u) => muoiNgay(t, u)],
[6, 'Tháng trước Thúy', (t, u) => baGia(t, H(t, 6, 'không có thật', .5))],
[6, 'Bây giờ có', (t, u) => luoi + chanDung('huong', 620, 440, 200, { lo: 1.2, mieng: .4, mi: Math.max(.2, chop(t)) }, 'Hương') + lan_(H(t, 6, 'có một người'), chu(1290, 400, 'người thật', 90, '#8fd6a8', 800, 'middle')) + lan_(H(t, 6, 'và cô đang'), chuTo('5 triệu', 1290, 590, 130, '#ffd36a'))],
[6, 'Cô gõ một', (t, u) => LQ(t, u, '23:48', [['a', -190, ['Không.'], H(t, 6, 'Cô gõ một', .4), null, null, 72]], { ten: 'Quang' })],
// 6. Tám giờ tối mai
[7, 'Quang trả lời', (t, u) => Q1(t, u, { mieng: .4, nhin: [0, .3] }, { z: 1.42 })],
[7, 'Vậy tám giờ', (t, u) => LQ(t, u, '23:49', [['b', -260, ['8 giờ tối mai, anh', 'gửi cho chị gái', 'em.'], 1, '#f3c4bb', DEN, 38], ['b', -70, ['Từng khoản em', 'nhận, em chuyển.'], H(t, 7, 'Từng khoản em', .3), '#fff', DEN, 38]], { ten: 'Quang' })],
[7, 'Anh ta có', (t, u) => luoi + g(`translate(960,450) rotate(-1.5) scale(${1 + .05 * u})`, hop(-430, -380, 860, 760, '#fbf8ee', 6, 10) + chu(0, -280, 'HỒ SƠ LẤY LẠI TIỀN', 60, XANHL, 800, 'middle') + [['Họ tên', 'Thúy'], ['Số tiền', '36.000.000 đ']].map(([a, b], i) => chu(-360, -160 + i * 100, a, 46, XAM, 700) + chu(360, -160 + i * 100, b, 50, DEN, 800, 'end') + p(`M-360,${-136 + i * 100}H360`, 'none', '#c9ccc4', 5)).join('') + hop(-390, 60, 780, 190, '#ffe39a', 12, 6) + chu(-360, 130, 'Người thân', 46, DEN, 700) + lan_(H(t, 7, 'chính Thúy đã'), chu(360, 130, 'Thơm, chị gái', 52, '#d3392c', 800, 'end') + chu(360, 210, '09•• ••• •55', 52, '#d3392c', 800, 'end')))],
[7, 'Thơm nằm ngay', (t, u) => toiPhong(t, u, thomNgu + ngoi('thuy', 760, t, { dau: { xoay: .5, nhin: [.8, .3], lo: 1.1, mieng: .2 } }), { anh: [760, 780, 380], z: 1.22, phut: 1435 })],
[7, 'Nhưng Thúy lại', (t, u) => T1(t, u, { lo: 1.2, mieng: .3, nhin: [-.3, .5], nham: .25 }, { z: 1.48 })],
// 7. Kẻ lừa nào chẳng nói thế
[8, 'Trưa hôm sau', (t, u) => sauKho(t, u, D('thuy', 760, t, nghe9, { nhin: [.4, .1], lo: 1, xoay: .2, mieng: .1 }, 2, 1330), 1.3, 1060)],
[8, 'Thúy đợi chị', (t, u) => TX(t, u, { lo: 1, noi: .6 * dang(t, 8, 'em cũng bị', 'Hương cười') }, { z: 1.36 })],
[8, 'Hương cười nhạt', (t, u) => HAIO6(t, u, 'thuy', 'huong', { lo: 1.1, mieng: .3 }, { lo: .4, mieng: -.2, noi: .7 * dang(t, 8, 'Kẻ lừa nào', 'Thúy hiểu') }, 'xuong', 'quan', goTai('thuy'), goTai('huong'))],
[8, 'Thúy hiểu có', (t, u) => TX(t, u, { lo: .7, mieng: .1, nhin: [.2, .3] }, { z: 1.46 })],
[8, 'Trong nhóm của', (t, u) => LUNG1(t, u, phongN('xuong', 3, t), 'thuy', chanDung('huong', 1400, 380, 210, { lo: .7, mieng: .1, mi: Math.max(.2, chop(t)) }, 'Hương'), { x: 620, y: 770, z: 1.35 })],
[8, 'Đầu dây bên', (t, u) => mat('huong', 'bep', t, u, { lo: 1.3, mieng: .3, nhin: [0, 0], nham: .02 }, { z: 1.46 }) + apTai('huong', 960, 1.46 + .1 * u)],
[8, 'Có phải có', (t, u) => luoi + ['vy', 'aphong', 'chanh'].map((ai, i) => lan_([1, H(t, 8, 'Có phải có', .3), H(t, 8, 'Có phải chị', .3)][i], chanDung(ai, 420 + i * 540, 380, 170, { lo: 1, mieng: .3, mi: Math.max(.25, chop(t + i)) }, TENN[ai]) + chu(420 + i * 540, 700, ['tiền học phí', 'lái xe tải', 'con đang ốm'][i], 56, KEM, 800, 'middle'))).join('')],
[8, 'Mãi sau Hương', (t, u) => HG_s3t5(t, u, { lo: 1.5, noi: .6 * dang(t, 8, 'Sao cô biết', 'Sao cô biết') + .6 * H(t, 8, 'Sao cô biết') * tieng_(t), nham: .05 }, { z: 1.5 }) + apTai('huong', 960, 1.5 + .1 * u)],
// 8. Đoán trúng
[9, 'Thúy nói chiều', (t, u) => TX(t, u, { lo: .3, noi: .6 * tieng_(t), nhin: [-.1, 0] }, { z: 1.4 })],
[9, 'Số tiền sẽ', (t, u) => luoi + [['số còn lại', 520], ['lượt ba', 1400]].map(([s, x], i) => lan_(i ? H(t, 9, 'vừa khít', .3) : 1, chu(x, 280, s, 66, KEM, 700, 'middle') + hop(x - 260, 340, 520, 200, i ? '#7a3f4c' : '#2f6f8a', 26, 10) + chu(x, 480, '? ? ?', 110, '#fff', 800, 'middle'))).join('') + lan_(H(t, 9, 'vừa khít'), chu(960, 480, '=', 150, '#ffd36a', 800, 'middle')) + lan_(H(t, 9, 'vì họ đã'), chu(960, 720, 'vì họ đã hỏi từ trước', 66, '#ffb8a6', 800, 'middle'))],
[9, 'Chị nạp xong', (t, u) => luoi + chu(960, 300, 'rồi họ sẽ bảo', 66, KEM, 700, 'middle') + lan_(H(t, 9, 'họ sẽ bảo', .3), chuTo('thiếu một dấu chấm', 960, 500, 140, '#ffb8a6'))],
[9, 'Hương cúp máy', (t, u) => man(t, 'toi', giaoDien('12:18', 'Số lạ', '#46586a', `<circle cy="-130" r="86" fill="#cfd8da"/>` + p('M-28,-146a28,28 0 1 0 56,0a28,28 0 1 0 -56,0M-52,-84q52,-56 104,0', 'none', '#7d8990', 12) + chu(0, 40, 'Đã kết thúc', 48, '#d3392c', 800, 'middle')), { z: 1.12 + .05 * u })],
[9, 'Sáu giờ chiều', (t, u) => man(t, 'cam', goiAi('huong', '18:00', 'Hương', '00:05', songAm(t, 190, '#ffd36a'), { mieng: .5, lo: 1.5 }), { z: 1.1 })],
[9, 'Họ vừa báo', (t, u) => haiThe(t, 1, H(t, 9, 'Tôi còn đúng'), [['lượt ba', 58, KEM], ['6 triệu', 100, '#ffb8a6']], [['chị còn', 58, KEM], ['6 triệu', 100, '#ffd36a']], 'huong')],
[9, 'Chị kể tám', (t, u) => HG_s3t5(t, u, { lo: 1.5, noi: .5 * tieng_(t), nhin: [-.1, .4], nham: .3 }, { z: 1.42 }) + apTai('huong', 960, 1.42 + .1 * u) + le(960, 1.42 + .1 * u, t)],
[9, 'Anh ấy chưa', (t, u) => luoi + chanDung('huong', 560, 430, 170, { lo: 1.3, mieng: .5 }, 'Hương') + p('M760,430H1160', 'none', '#ffb8a6', 10, 'stroke-dasharray="28 18"') + chanDung('dung', 1360, 430, 170, { lo: 0, mieng: -.4 }, 'chồng chị')],
[9, 'Thúy đáp dạ', (t, u) => TB(t, u, { lo: 1.3, noi: .5 * dang(t, 9, 'dạ em hiểu', 'Trên đời'), nhin: [-.1, .3], nham: .2 }, { z: 1.42 })],
[9, 'Trên đời này', (t, u) => luoi + chanDung('huong', 480, 340, 130, { lo: 1.2 }, 'Hương') + p('M640,340H1240', 'none', '#ffb8a6', 9, 'stroke-dasharray="26 18"') + chanDung('dung', 1400, 340, 130, { lo: 0, mieng: -.4 }, 'chồng') + chanDung('thuy', 480, 690, 130, { lo: 1.2 }, 'Thúy') + p('M640,690H1240', 'none', '#ffb8a6', 9, 'stroke-dasharray="26 18"') + chanDung('chithom', 1400, 690, 130, { lo: .2, mieng: -.4 }, 'Thơm')],
// 9. Cái tên trong đơn
[10, 'Hương bảo tôi', (t, u) => quay(960, 600, 1.05 + .06 * u, truSo(t, D('huong', 760 + 180 * u, t, { ...buocDi(t) }, { xoay: .3, nhin: [.5, 0], lo: 1.1, mieng: .3 }, 1.25, 1090), 1)) + gocToi],
[10, 'Thúy nói chị', (t, u) => TB(t, u, { lo: .8, noi: .6 * tieng_(t) }, { z: 1.4 })],
[10, 'Còn ba triệu', (t, u) => luoi + chu(520, 300, 'còn nguyên', 60, KEM, 700, 'middle') + chuTo('5 triệu', 520, 470, 130, '#8fd6a8') + chu(1400, 300, 'lỡ chuyển mất', 60, KEM, 700, 'middle') + chuTo('3 triệu', 1400, 470, 130, '#ffb8a6') + lan_(H(t, 10, 'Em sẽ trả'), chu(960, 720, '“Em sẽ trả chị.”', 84, '#ffd36a', 800, 'middle'))],
[10, 'Hương im lặng', (t, u) => mat('huong', 'phong', t, u, { lo: 1, mieng: .1, noi: .6 * dang(t, 10, 'Tôi tin cô', 'Nhưng trong') }) + apTai('huong', 960, 1.34 + .1 * u)],
[10, 'Nhưng trong đơn', (t, u) => donTB(t, u, H(t, 10, 'phải ghi tên', .5))],
[10, 'Thúy nhắm mắt', (t, u) => TB(t, u, { lo: 1.2, mieng: .1, nham: 1, noi: .5 * dang(t, 10, 'chị cứ ghi', 'Rồi cô') }, { z: 1.5 })],
[10, 'Rồi cô gọi', (t, u) => man(t, 'luc', giaoDien('18:50', 'Đang gọi', '#1f7a56', `<circle cy="-130" r="${92 + 5 * Math.sin(t * 5)}" fill="#cfeadb" stroke="#1f7a56" stroke-width="7"/>` + p('M-44,-92V-150M-15,-92V-150M15,-92V-150M44,-92V-150M-62,-86H62M-62,-156L0,-192L62,-156z', '#1f7a56', '#1f7a56', 9) + chu(0, 34, 'TỔNG ĐÀI', 50, DEN, 800, 'middle') + chu(0, 92, 'NGÂN HÀNG', 50, DEN, 800, 'middle')), { z: 1.12 + .05 * u })],
[10, 'xin khóa tài', (t, u) => oKhoa(t, H(t, 10, 'khóa tài khoản', .3))],
[10, 'Từ giờ không', (t, u) => TB(t, u, { lo: .5, mieng: -.1, nhin: [.1, 0] }, { z: 1.42 })],
[10, 'Tháng trước kẻ', (t, u) => haiThe(t, 1, H(t, 10, 'Lần này cô'), [['kẻ lừa khóa', 60, KEM], ['để lấy tiền', 84, '#ffb8a6']], [['Thúy khóa', 60, KEM], ['để giữ tiền', 84, '#8fd6a8']], 'thuy', '#7a3f4c', '#2f6b4c')],
// 10. Bảy giờ rưỡi
[11, 'Hơn bảy rưỡi', (t, u) => hemToi(t, u, D('thuy', 520 + 620 * u, t, { ...buocDi(t * 1.7) }, { xoay: .5, nhin: [.7, 0], lo: 1.5, mieng: .5 }, 1.3, 1060))],
[11, 'Quang hẹn tám', (t, u) => luoi + dongHo(960, 440, 260, 1172 + 4 * u) + chu(960, 800, 'hẹn: 8 giờ', 70, KEM, 800, 'middle')],
[11, 'Suốt quãng đường', (t, u) => mat('thuy', 'dem', t, u, { lo: 1.4, noi: .6 * dang(t, 11, 'Chị ơi em', 'Cô đẩy cửa'), nhin: [.3, 0], nham: .1 }, { z: 1.4 })],
[11, 'Cô đẩy cửa', (t, u) => PT(t, u, 1177, ngoi('chithom', 960, t, { dau: { nhin: [0, .7], lo: 1.3, mieng: .4 } }) + mamCom(t, 690).replace(/opacity="[^"]*"/g, 'opacity="0"') + g('translate(1290,905) rotate(8)', hop(-52, -14, 104, 24, '#11181f', 6, 5) + hop(-46, -20, 92, 12, '#cfeaf4', 4)) + sangLen(1290, 890, 260, '#8fdcf2', .45))],
[11, 'Quang hẹn tám giờ Nhưng', (t, u) => luoi + chu(560, 300, 'hẹn', 70, KEM, 700, 'middle') + chuTo('20:00', 560, 480, 160, KEM) + lan_(H(t, 11, 'gửi từ bảy'), chu(1360, 300, 'đã gửi', 70, KEM, 700, 'middle') + chuTo('19:30', 1360, 480, 160, '#ffb8a6'))],
[11, 'Kẻ lừa thì', (t, u) => Q1(t, u, { mieng: -.8, nhin: [.1, .1] }, { z: 1.5 })],
[11, 'Thơm ngẩng lên', (t, u) => C1(t, u, { lo: 1.7, mieng: .5, nhin: [0, -.1], nham: .2 }, { z: 1.46 }) + le(960, 1.46 + .1 * u, t)],
[11, 'Chị xoay màn', (t, u) => man(t, 'do', giaoDien('19:30', 'Số lạ', '#46586a', lan_(H(t, 11, 'Trên đó là', .3), hop(-206, -262, 412, 170, '#fff', 16, 5, '#cfd8da') + chu(0, -218, 'Chủ tài khoản', 32, XAM, 700, 'middle') + chu(0, -114, 'THÚY', 82, DEN, 800, 'middle')) + bong(-206, -70, 400, ['Em gái chị là', 'kẻ lừa đảo.'], '#f3c4bb', DEN, H(t, 11, 'Em gái chị', .3), 48)), { z: 1.14 + .06 * u })],
[11, 'Thơm hỏi Thúy', (t, u) => C1(t, u, { lo: 1.6, noi: .6 * tieng_(t), nhin: [.2, 0], nham: .15 }, { z: 1.52 })],
[11, 'Đêm nay không', (t, u) => PT(t, u, 1179, ngoi('chithom', 700, t, { dau: { xoay: .4, nhin: [.7, -.2], lo: 1.3, mieng: .3 } }) + D('thuy', 1260, t, {}, { xoay: -.4, nhin: [-.6, .3], lo: 1.4, mieng: .4 }, 1.15, 980))],
[11, 'Thúy sẽ trả', (t, u) => T1(t, u, { lo: 1.4, mieng: .3, nhin: [-.2, .1], nham: .15 }, { z: 1.52 }, 'phong')],
];
const TAP = taoTap({ so: 5, ten: 'Tài khoản của Thúy', tenTap: 'VIỆC NHẸ · TẬP 5', moTen: 'Thúy là công', CANH, ket: ['TẬP CUỐI', 'CÁI NHÀ VỆ SINH'], GHEP2: ['tổng đài', 'nhà kho', 'màn hình', 'người thân', 'trình báo', 'hẹn tám', 'tám giờ', 'bảy giờ', 'bảy rưỡi', 'lượt ba', 'nghỉ trưa', 'làm xa', 'nợ sáu', 'mười ngày', 'mười nghìn', 'vừa khít', 'quãng đường', 'công an', 'trụ sở', 'cánh cổng', 'danh sách', 'văn phòng', 'phần trăm', 'dấu đỏ', 'bảo đảm', 'nhà nước', 'nhân viên', 'tài khoản', 'ghi chú', 'cuốn sổ', 'người lạ', 'điện thoại', 'anh quang', 'nằm viện', 'cơ may', 'tử tế', 'nói dối', 'chị loan', 'chị kế toán', 'kế toán', 'phòng kế toán', 'nhà ăn', 'phong bì', 'cầu thang', 'dấu chấm', 'khay cơm', 'thông cảm', 'ngân hàng', 'cùng làng', 'mái tôn', 'hàng xóm', 'chuyên cần', 'luật sư', 'đèn pin', 'nước mưa', 'con số', 'số lạ', 'rời nhóm', 'hồ sơ', 'nằm viện', 'chị ngân', 'chị thảo', 'chị hạnh', 'chị thơm', 'anh phong', 'nhà vệ sinh', 'vệ sinh', 'nhóm chat', 'đơn đôi', 'học phí', 'hai chị', 'chị em', 'mười bảy', 'hai mươi', 'thợ xây', 'xưởng may', 'tiền gốc', 'tiền lãi', 'tiền chung', 'tiền cọc', 'trạm xá', 'chủ hụi', 'bỏ trốn', 'bỏ chạy', 'hạ sốt', 'sinh viên', 'xe tải', 'tài khoản', 'thao tác', 'người đàn', 'đàn ông', 'đĩa cơm', 'trái tim', 'pháo hoa', 'căn phòng', 'dành dụm', 'triệu tám', 'cánh cửa', 'mái tóc', 'năm ngoái', 'đứa bé', 'đường dẫn', 'cả nhóm', 'ba lượt', 'lượt cuối', 'lượt hai', 'ngón tay'], THE: [] });
const TIENG = [['tram', 1, 'đứng tên cô', -14], ['cham', 2, 'rồi bị lừa', -18], ['ting', 3, 'Quang giục cô', -30], ['tram', 3, 'Cũng là Hương', -14], ['cham', 4, 'Đây là lần', -18], ['tram', 5, 'Giờ cô ta', -18], ['rung', 6, 'Quang đổi sang', 1], ['ting', 6, 'Tiền của em', -30], ['cham', 6, 'Cô gõ một', -14], ['tram', 6, 'Không', -14], ['ting', 7, 'Vậy tám giờ', -26], ['tram', 8, 'Sao cô biết', -18], ['tut', 9, 'Hương cúp máy', 1], ['rung', 9, 'Sáu giờ chiều', 1], ['tram', 10, 'phải ghi tên', -16], ['cham', 10, 'khóa tài khoản', -14], ['cham', 11, 'Cô đẩy cửa', -14], ['tram', 11, 'Em gái chị', -12]];
const khung = TAP.khung, HET = TAP.HET;
