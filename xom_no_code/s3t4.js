// Việc nhẹ, tập 4: Người lấy lại tiền. [mục, cụm chữ mở cảnh, vẽ(t,u)]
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
const MA = (ai, noi, t, u, d = {}, o = {}) => mat(ai, noi, t, u, { lo: .4, mieng: 0, nhin: [0, 0], nham: .15, ...d }, o);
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
const CANH = [
// 1. Tiếng ting
[1, 'Mười giờ đêm', (t, u) => toiPhong(t, u, thomNgu + ngoiDt(t, 760, { lo: .6 }), { anh: [760, 780, 420], z: 1.2, phut: 1320 })],
[1, 'Năm triệu vừa', (t, u) => tienVao(t, u, '22:00', '5.000.000 đ', 'HƯƠNG', [], 1, 0)],
[1, 'Có người nhắn', (t, u) => LQ(t, u, '22:01', [['b', -240, ['Chuyển đi ngay', 'em nhé, trong', '10 phút.'], H(t, 1, 'Chuyển đi ngay', .3), '#fff', DEN, 42]], { ten: 'Quang' })],
[1, 'Thúy đã đặt', (t, u) => chuyen(t, .35 + .1 * u, '5.000.000 đ', '22:01')],
[1, 'Rồi cô đọc', (t, u) => T1(t, u, { lo: 1.3, mieng: .3, nhin: [0, .4], nham: .05 }, { z: 1.5 })],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Thúy là công')), 1],
[2, 'Thúy là công', (t, u) => mat('thuy', 'xuong', t, u, { lo: .3, mieng: -.2, nhin: [-.1, 0] }, { x: 1330, z: 1.2 })],
[2, 'ở trọ với', (t, u) => haiChi(t, u, { mieng: -.5, lo: .1 }, { mieng: -.3, lo: .3 }, mamCom(t, 950))],
[2, 'Cô nhận việc', (t, u) => luoi + chanDung('thuy', 520, 460, 170, { lo: 1.4, mieng: .5 }, 'Thúy') + lan_(H(t, 2, 'rồi bị lừa'), chu(1280, 330, 'bị lừa mất', 64, KEM, 700, 'middle') + chuTo('36 triệu', 1280, 510, 180, '#ffb8a6'))],
[2, 'Trong đó có', (t, u) => nhaQue(t, u, mong(1200, 960, 1, 1.1) + D('met', 720, t, {}, { xoay: .3, nhin: [.6, .4], lo: .9 }, 1.05, 970))],
[2, 'Có cả tiền', (t, u) => luoi + hang6(t, i => noi(u, i * .08, i * .08 + .2), 430) + lan_(H(t, 2, 'bằng một lời'), chu(960, 720, 'một lời nói dối', 80, '#ffb8a6', 800, 'middle'))],
[2, 'Đêm kẻ lừa', (t, u) => LQ(t, u, '03:00', [['b', -260, ['Chào em, anh là', 'luật sư.'], H(t, 2, 'Anh ta xưng', .3), '#fff', DEN, 40], ['b', -110, ['Anh biết em vừa', 'mất 36 triệu.'], H(t, 2, 'biết đúng số', .3), '#fff', DEN, 40], ['b', 40, ['Anh lấy lại được', 'cho em.'], H(t, 2, 'và hứa lấy', .3), '#ffe9bd', DEN, 40]], { ten: 'Số lạ' })],
// 2. Dòng bốn mươi hai
[3, 'Lúc ấy là', (t, u) => phong(t, u, thomNgu + thuyNam(t) + g('translate(960,945)', hop(-50, -14, 100, 22, '#cfeaf4', 6, 5)) + sangLen(960, 900, 380, '#8fdcf2', .5), { den: 0, phut: 180, z: 1.22, x: 1000, y: 820 })],
[3, 'Cô gõ sao', (t, u) => LQ(t, u, '03:02', [['a', -220, ['Sao anh biết em', 'mất bao nhiêu?'], 1, null, null, 40]], { ten: 'Số lạ' })],
[3, 'Người kia gửi', (t, u) => danhSach(t, u, 0)],
[3, 'Có hơn trăm', (t, u) => LQ(t, u, '03:04', [['b', -260, ['Hơn trăm người', 'bị lừa giống em.'], 1, '#fff', DEN, 40], ['b', -110, ['Văn phòng anh', 'đang theo vụ này.'], H(t, 3, 'văn phòng anh', .3), '#fff', DEN, 38], ['b', 40, ['Em ở dòng 42.'], H(t, 3, 'Em ở dòng', .3), '#ffe9bd', DEN, 40]], { ten: 'Số lạ' })],
[3, 'Thúy phóng to', (t, u) => danhSach(t, u, em(kep(u * 2.4)))],
[3, 'Anh ta tên', (t, u) => luoi + chanDung('quang', 960, 430, 230, { lo: 0, mieng: -.6, mi: Math.max(.2, chop(t)) }, 'Luật sư Quang')],
[3, 'Cô hỏi em', (t, u) => LQ(t, u, '03:07', [['a', -250, ['Em phải trả anh', 'bao nhiêu?'], 1, null, null, 40], ['b', -100, ['10 phần trăm.'], H(t, 3, 'mười phần trăm', .3), '#fff', DEN, 40], ['b', 0, ['Em nhận được tiền', 'anh mới lấy.'], H(t, 3, 'Bao giờ em', .3), '#ffe9bd', DEN, 38]])],
[3, 'Thúy nhớ lời', (t, u) => TH(t, u, { noi: .6 * tieng_(t), lo: .3 })],
[3, 'Nhưng người này', (t, u) => T1(t, u, { lo: .7, mieng: -.2, nhin: [.2, .2] }, { z: 1.46 })],
// 3. Chiếc điện thoại thứ năm
[4, 'Ở một căn', (t, u) => trongLua(t, u, 'quang')],
[4, 'Suốt một tháng', (t, u) => bonLua(t, u)],
[4, 'Bốn cái tên', (t, u) => nganKeo4(t, u)],
[4, 'Giờ anh ta', (t, u) => '<rect width="1920" height="1080" fill="#1a222d"/>' + sangLen(960, 480, 620, '#8fdcf2', .5) + g(`translate(960,520) scale(${1.85 + .15 * u})`, dtDung('quang', 0, 0, 1, t)) + chu(960, 120, 'chiếc thứ năm', 70, KEM, 800, 'middle') + gocToi],
[4, 'Anh ta biết', (t, u) => Q1(t, u, { mieng: -.4, nhin: [0, .1] }, { z: 1.4 })],
[4, 'Trong cuốn sổ', (t, u) => soTay(t, u, H(t, 4, 'Mẹ ở quê'), H(t, 4, 'Giấu chị gái'), H(t, 4, 'Hay thương'))],
[4, 'Người vừa mất', (t, u) => T1(t, u, { lo: 1.4, mieng: .4, nhin: [0, .4] }, { z: 1.44 })],
[4, 'Họ chỉ mong', (t, u) => haiChi(t, u, { mieng: -.7, lo: 0 }, { mieng: -.7, lo: 0 }, mamCom(t, 950)) + `<rect width="1920" height="1080" fill="#cbb98a" opacity=".16"/>`],
// 4. Trước cổng công an
[5, 'Chiều hôm sau', (t, u) => congCA(t, u, LUNG('thuy', 900, t, 1.35, 1120), { z: 1.04 })],
[5, 'Cô đứng ở', (t, u) => mat('thuy', 'pho', t, u, { lo: 1.2, mieng: .2, nhin: [.3, -.1] }, { z: 1.42 })],
[5, 'Bước vào cô', (t, u) => congCA(t, u, LUNG('thuy', 960, t, 1.35, 1120), { z: 1.3 })],
[5, 'Kể cả chuyện', (t, u) => nhaQue(t, u, luongRau(900, 940) + D('met', 780, t, { tayP: [96, -70], gP: 1 }, { xoay: .4, nhin: [.6, .5], lo: 0, mieng: -.6 }, 1.06, 960) + binhTuoi(866, 726, t))],
[5, 'Cô sợ chuyện', (t, u) => luoi + chanDung('thuy', 420, 330, 130, { lo: 1.5, mieng: .5 }, 'Thúy') + p('M580,330H1200', 'none', '#ffb8a6', 10, 'stroke-dasharray="28 18"') + chanDung('chithom', 1360, 330, 130, { lo: 1, mieng: .3 }, 'Thơm') + lan_(H(t, 5, 'rồi tới cả'), hang6(t, () => 1, 690))],
[5, 'Cô nhắn cho', (t, u) => LQ(t, u, '17:20', [['a', -250, ['Hay em báo công', 'an, anh nhé?'], 1, null, null, 40], ['b', -100, ['Báo bây giờ là', 'tiền bị giữ', 'cả năm.'], H(t, 5, 'Báo bây giờ', .3), '#fff', DEN, 40], ['b', 90, ['Để anh làm, một', 'tuần là xong.'], H(t, 5, 'Em để anh', .3), '#ffe9bd', DEN, 40]])],
[5, 'Câu ấy là', (t, u) => Q1(t, u, { mieng: -.7, nhin: [.1, .3] }, { z: 1.48 })],
[5, 'Bị lừa thì', (t, u) => luoi + chu(960, 260, 'bị lừa', 70, KEM, 700, 'middle') + chuTo('báo càng sớm', 960, 440, 150, '#8fd6a8') + lan_(H(t, 5, 'càng có cơ'), chu(960, 610, 'càng có cơ may giữ được tiền', 72, KEM, 800, 'middle'))],
[5, 'Nhưng Thúy đang', (t, u) => congCA(t, u, D('thuy', 900 - 330 * u, t, { ...buocDi(t) }, { xoay: -.5, nhin: [-.7, .3], lo: 1.3, mieng: .3 }, 1.25, 1090), { z: 1.08 })],
// 5. Vy quay lại
[6, 'Tối đó một', (t, u) => VYC(t, u, '20:15', [['b', -220, ['Chị Thúy ơi,', 'em Vy đây.'], H(t, 6, 'Chị Thúy ơi', .3), '#fff', DEN, 46]])],
[6, 'Vy là cô', (t, u) => luoi + chanDung('vy', 960, 430, 220, { lo: .8, mieng: .1, mi: Math.max(.2, chop(t)) }, 'Vy')],
[6, 'Đêm nhóm chat', (t, u) => man(t, 'toi', nhanTin('00:41', 'Vy', '#655d9c', [['a', -250, ['Em có lấy lại', 'được tiền học', 'phí không?'], 1, null, null, 42]]) + lan_(H(t, 6, 'mà tin nhắn'), chu(214, 0, '! Không gửi được', 34, '#d3392c', 800, 'end')), { z: 1.1 + .05 * u, nen: '#f3f6f7' })],
[6, 'Vy viết em', (t, u) => VYC(t, u, '20:17', [['b', -250, ['Em bị chặn hết', 'nên phải đổi số.'], 1, '#fff', DEN, 40], ['b', -100, ['Em nhờ anh Quang,', 'hôm nay lấy lại', 'được rồi chị ạ.'], H(t, 6, 'Em nhờ anh', .3), '#fff', DEN, 38]])],
[6, 'Kèm theo là', (t, u) => man(t, 'luc', giaoDien('20:18', 'Tài khoản của Vy', '#1f7a56', chu(0, -170, 'Vừa nhận', 38, XAM, 700, 'middle') + tien(-70, '+17.000.000 đ', '#1f8a56', 50)), { z: 1.12 + .06 * u })],
[6, 'Thúy bật khóc', (t, u) => T1(t, u, { lo: 1.1, mieng: -.45, nhin: [0, .3], nham: .3 }, { z: 1.46 }) + le(960, 1.46 + .08 * u, t)],
[6, 'Ở căn phòng', (t, u) => trongLua(t, u, 'vy', { z: 1.16 })],
[6, 'Tấm ảnh ấy', (t, u) => Q1(t, u, { mieng: -.1, nhin: [-.3, .2] }, { z: 1.46 })],
// 6. Hai triệu
[7, 'Hôm sau Quang', (t, u) => giayDo(t, u, H(t, 7, 'đóng dấu đỏ'))],
[7, 'Anh giữ lại', (t, u) => LQ(t, u, '12:10', [['b', -260, ['Anh giữ lại được', 'tiền của em rồi.'], 1, '#fff', DEN, 40], ['b', -110, ['Chỉ còn phí mở', 'hồ sơ, 2 triệu.'], H(t, 7, 'Giờ chỉ còn', .3), '#ffe9bd', DEN, 40]])],
[7, 'Thúy hỏi anh', (t, u) => mat('thuy', 'xuong', t, u, { lo: .8, noi: .6 * tieng_(t), nhin: [0, .3] }, { z: 1.4 })],
[7, 'Quang đáp phần', (t, u) => LQ(t, u, '12:12', [['a', -270, ['Anh bảo xong mới', 'lấy tiền mà?'], 1, null, null, 38], ['b', -130, ['Phần của anh thì', 'xong mới lấy.'], 1, '#fff', DEN, 38], ['b', 10, ['2 triệu này nộp', 'cho nhà nước.'], H(t, 7, 'Hai triệu này', .3), '#ffe9bd', DEN, 38]])],
[7, 'Tháng này lương', (t, u) => luoi + chu(960, 190, 'lương tháng này', 66, KEM, 700, 'middle') + thanhGom(1, 330) + lan_(H(t, 7, 'bị trừ bốn'), hop(815, 330, 845, 120, '#7a3f4c', 60, 9) + chu(1240, 412, 'trừ 4 triệu ứng trước', 56, '#fff', 800, 'middle')) + lan_(H(t, 7, 'Cô chỉ còn'), chuTo('còn 2,5 triệu', 960, 660, 140, '#ffd36a'))],
[7, 'Cô đã hẹn', (t, u) => luoi + g('translate(330,420)', hop(-150, -170, 300, 340, '#f6f0dd', 18, 9) + hop(-150, -170, 300, 80, '#b5483c', 18, 9) + chu(0, 70, '31', 170, DEN, 800, 'middle') + chu(0, 140, 'hạn trả', 44, '#b5483c', 800, 'middle')) + SAU.map((ai, i) => chanDung(ai, 760 + (i % 3) * 330, 290 + Math.floor(i / 3) * 300, 120, { lo: .4, mi: Math.max(.25, chop(t + i)) })).join('')],
[7, 'Bỏ ra hai', (t, u) => haiDuong(t, 1, H(t, 7, 'lấy về ba'), [['bỏ ra', 58, KEM], ['2 triệu', 100, '#ffd36a']], [['lấy về', 58, KEM], ['36 triệu', 100, '#8fd6a8']])],
[7, 'rồi bấm chuyển', (t, u) => chuyen(t, .12 + u * .6, '2.000.000 đ', '12:20')],
// 7. Thơm ra ngân hàng
[8, 'Thơm vẫn chưa', (t, u) => mayMat(t, u, 'chithom')],
[8, 'Thúy bảo chị', (t, u) => haiChi(t, u, { lo: .5 }, { lo: 1.1, noi: .6 * tieng_(t) })],
[8, 'Chờ mãi không', (t, u) => quay(960, 560, 1.03 + .05 * u, nhaBank(t, D('chithom', 880 + 90 * u, t, { ...buocDi(t) }, { xoay: .4, nhin: [.6, 0], lo: .6 }, 1.25, 1040)))],
[8, 'Cô nhân viên', (t, u) => mat('cna', 'congso', t, u, { lo: .3, noi: .6 * tieng_(t) })],
[8, 'Nhưng tiền treo', (t, u) => mat('chithom', 'congso', t, u, { lo: 1.1, mieng: .2, nhin: [.1, .1], nham: .05 }, { z: 1.44 })],
[8, 'Tối về Thơm', (t, u) => haiChi(t, u, { lo: .7 }, { lo: .8, nhin: [-.2, .8] }, mamCom(t, 950))],
[8, 'Chị không mắng', (t, u) => C1(t, u, { lo: .9, noi: .6 * dang(t, 8, 'có chuyện gì', 'Thúy đặt'), nhin: [.2, 0] }, { z: 1.4 })],
[8, 'Thúy đặt đũa', (t, u) => T1(t, u, { lo: 1.5, mieng: .3, noi: .6 * dang(t, 8, 'chị ơi', 'Lần này'), nhin: [-.3, 0] }, { z: 1.46 }, 'phong')],
[8, 'Đúng lúc ấy', (t, u) => LQ(t, u, '19:32', [['b', -200, ['Hai hôm nữa', 'tiền về.'], H(t, 8, 'hai hôm nữa tiền', .3), '#ffe9bd', DEN, 48]])],
[8, 'Thúy nhìn dòng', (t, u) => T1(t, u, { lo: 1.2, mieng: .1, nhin: [-.4 * noi(u, .5, .7), .6 - .6 * noi(u, .5, .7)] }, { z: 1.5 }, 'phong')],
[8, 'Cô bảo hai', (t, u) => haiChi(t, u, { lo: .9, mieng: .1 }, { lo: .8, noi: .6 * tieng_(t), mieng: -.1 }, mamCom(t, 950))],
// 8. Thứ anh ta cần
[9, 'Hai hôm sau', (t, u) => taiKhoan(t, '500.000 đ', '21:00', '', 'Tài khoản của Thúy')],
[9, 'Quang lại nhắn', (t, u) => LQ(t, u, '21:05', [['b', -250, ['Số tiền lớn quá.'], 1, '#fff', DEN, 40], ['b', -150, ['Em phải nộp thêm', '5 triệu bảo đảm.'], H(t, 9, 'em phải nộp', .3), '#ffe9bd', DEN, 40]])],
[9, 'Thúy gõ em', (t, u) => LQ(t, u, '21:06', [['a', -200, ['Em hết sạch rồi,', 'anh ạ.'], 1, null, null, 42]])],
[9, 'Rồi cô ngồi', (t, u) => toiPhong(t, u, thomNgu + ngoiDt(t, 760, { lo: 1.2 }), { anh: [760, 780, 420], z: 1.22 })],
[9, 'giống như Ngân', (t, u) => luoi + chanDung('ngan', 960, 440, 220, { mieng: -.8, lo: 0 }) + `<circle cx="960" cy="440" r="224" fill="#7d8990" opacity="${noi(u, .2, .7)}"/>` + chu(960, 760, 'Ngân', 60, XAM, 700, 'middle')],
[9, 'Nhưng Quang không', (t, u) => LQ(t, u, '21:09', [['b', -260, ['Thôi, để anh tìm', 'cách khác.'], H(t, 9, 'thôi để anh', .3), '#fff', DEN, 40], ['b', -110, ['Em không có tiền,', 'thì em giúp anh', 'một việc.'], H(t, 9, 'Em không có', .3), '#ffe9bd', DEN, 40]])],
[9, 'Anh đang thu', (t, u) => duongTien(t, H(t, 9, 'Anh đang thu', .3), H(t, 9, 'Tiền phải đi'), H(t, 9, 'rồi mới chia'))],
[9, 'Tiền vào chỗ', (t, u) => LQ(t, u, '21:12', [['b', -240, ['Tiền vào chỗ em,', 'em chuyển tiếp', 'cho anh là được.'], 1, '#fff', DEN, 40]])],
[9, 'Thúy đọc lại', (t, u) => T1(t, u, { lo: .6, mieng: 0, nhin: [.25 * Math.sin(t * 2), .4] }, { z: 1.42 })],
[9, 'Cô trả lời', (t, u) => LQ(t, u, '21:15', [['a', -180, ['Vâng.'], H(t, 9, 'Cô trả lời', .3), null, null, 60]])],
[9, 'Lần này anh', (t, u) => soTen(t, u)],
// 9. Hai tối nhẹ lòng
[10, 'Tối đầu tiên', (t, u) => tienVao(t, u, '21:40', '3.000.000 đ', '. . .', [], 1, 0)],
[10, 'Thúy chuyển đi', (t, u) => chuyen(t, u, '3.000.000 đ', '21:42')],
[10, 'Quang khen nhờ', (t, u) => LQ(t, u, '21:45', [['b', -230, ['Nhờ em mà có', 'người vừa lấy lại', 'được tiền đấy.'], 1, '#ffe9bd', DEN, 40]])],
[10, 'Tối thứ hai', (t, u) => tienVao(t, u, '21:52', '4.000.000 đ', '. . .', [], 1, 0)],
[10, 'Suốt một tháng', (t, u) => T1(t, u, { lo: .8, mieng: .1, nhin: [-.2, .1] }, { z: 1.4 }, 'phong')],
[10, 'Giờ cô thấy', (t, u) => T1(t, u, { lo: .1, mieng: -.7, nhin: [.1, 0] }, { z: 1.46 }, 'phong')],
[10, 'Đêm ấy cô', (t, u) => phong(t, u, thomNgu + g('translate(640,960)', p('M-250,40 Q-230,-60 -60,-70 H150 Q250,-60 250,40z', '#a8763f', L, 8) + p('M-60,-70 Q-40,0 -90,40M60,-72 Q80,0 40,40', 'none', '#7d5530', 6) + hop(200, 30, 170, 36, '#d9d3c0', 14, 6) + g('translate(300,20) rotate(62) scale(.3)', dauNV('thuy', { nhin: [0, 0], lo: 0, mieng: -.4, mi: .02 }))), { den: 0, phut: 200, z: 1.2, x: 1000, y: 820 })],
[10, 'Ở xưởng chị', (t, u) => mat('chiloan', 'xuong', t, u, { lo: .6, noi: .6 * dang(t, 10, 'Dạo này em', 'Chị là người'), nhin: [.2, 0] })],
[10, 'Chị là người', (t, u) => luoi + chanDung('chiloan', 560, 440, 190, { lo: .1, mieng: -.4 }, 'chị Loan') + phongBiT(1290, 360, 1.1, -5) + lan_(H(t, 10, 'tiền để dành'), chu(1290, 610, '5 triệu tiền học của con', 58, KEM, 800, 'middle'))],
[10, 'Thúy cười cuối', (t, u) => mat('thuy', 'xuong', t, u, { lo: 0, mieng: -.8, noi: .6 * dang(t, 10, 'Cuối tháng em', 'Lần đầu'), nhin: [-.2, 0] }, { z: 1.4 })],
[10, 'Lần đầu tiên', (t, u) => mayMat(t, u, 'thuy', { lo: 0, mieng: -.6 })],
// 10. Dòng ghi chú
[11, 'Tối thứ ba', (t, u) => toiPhong(t, u, thomNgu + ngoiDt(t, 760, { lo: .1, mieng: -.4 }), { anh: [760, 780, 420], z: 1.2, phut: 1320 })],
[11, 'Năm triệu người', (t, u) => tienVao(t, u, '22:00', '5.000.000 đ', 'HƯƠNG', [], 1, 0)],
[11, 'Quang giục chuyển', (t, u) => LQ(t, u, '22:01', [['b', -240, ['Chuyển đi ngay', 'em nhé, trong', '10 phút.'], 1, '#fff', DEN, 42]])],
[11, 'Hai lần trước', (t, u) => T1(t, u, { lo: .9, mieng: .2, nhin: [0, .4 + .2 * noi(u, .5, .7)] }, { z: 1.46 })],
[11, 'Hương lượt hai', (t, u) => tienVao(t, u, '22:02', '5.000.000 đ', 'HƯƠNG', ['HUONG LUOT 2', 'DON DOI.'], 1, 1, [H(t, 11, 'có một dấu', .3), 9, 115])],
[11, 'Thúy lạnh cả', (t, u) => T1(t, u, { lo: 1.7, mieng: .6, nhin: [0, .3], nham: .02 }, { z: 1.56 })],
[11, 'Mấy tuần trước', (t, u) => bienLai(t, u, H(t, 11, 'vì gõ thiếu'))],
[11, 'Người tên Hương', (t, u) => luoi + chu(960, 230, 'Hương', 90, KEM, 800, 'middle') + chuTo('không được trả tiền', 960, 430, 110, '#ffb8a6') + lan_(H(t, 11, 'Chị ấy đang'), chuTo('đang nạp tiền vào', 960, 620, 120, '#ffd36a'))],
[11, 'Ở một nhóm', (t, u) => nhomKhac(t, u)],
[11, 'Thúy mở lại', (t, u) => man(t, 'luc', giaoDien('22:04', 'Tiền vào', '#1f7a56', [['+3.000.000 đ', 'LUOT 1 DON DOI.'], ['+4.000.000 đ', 'LUOT 1 DON DOI.']].map(([a, b], i) => hop(-212, -250 + i * 190, 424, 168, '#fff', 14, 4, '#d3dce0') + chu(-190, -186 + i * 190, a, 50, '#1f8a56', 800) + chu(-190, -118 + i * 190, b, 42, i || 1 ? DEN : DEN, 800) + `<circle cx="${167}" cy="${-122 + i * 190}" r="22" fill="none" stroke="#d3392c" stroke-width="7" opacity="${H(t, 11, 'Cũng có dấu')}"/>`).join('')), { z: 1.12 + .05 * u })],
[11, 'Bảy triệu ấy', (t, u) => T1(t, u, { lo: 1.6, mieng: .5, nhin: [0, .7], nham: .3 }, { z: 1.5 })],
[11, 'Điện thoại lại sáng', (t, u) => LQ(t, u, '22:09', [['b', -260, ['Sao chưa chuyển,', 'em?'], H(t, 11, 'sao chưa chuyển', .3), '#fff', DEN, 40], ['b', -110, ['Tài khoản tên em,', 'tiền em nhận.'], H(t, 11, 'Tài khoản tên', .3), '#fff', DEN, 38], ['b', 40, ['Em tưởng em', 'đứng ngoài à?'], H(t, 11, 'Em tưởng em', .3), '#f3c4bb', DEN, 42]])],
[11, 'Năm triệu của', (t, u) => taiKhoan(t, '5.500.000 đ', '22:10', chu(0, 0, 'có 5 triệu của Hương', 38, '#d3392c', 800, 'middle'), 'Tài khoản của Thúy')],
[11, 'Nếu lúc này', (t, u) => man(t, 'toi', giaoDien('22:10', 'Chuyển tiền thành công', '#1f7a56', chu(0, -216, 'Người nhận', 38, XAM, 700, 'middle') + lan_(H(t, 11, 'chị ấy sẽ'), chu(0, -84, 'THÚY', 100, '#d3392c', 800, 'middle')) + chu(0, 20, '5.000.000 đ', 58, DEN, 800, 'middle')), { z: 1.16 + .08 * u })],
];
const TAP = taoTap({ so: 4, ten: 'Người lấy lại tiền', tenTap: 'VIỆC NHẸ · TẬP 4', moTen: 'Thúy là công', CANH, ket: ['TẬP SAU', 'TÀI KHOẢN CỦA THÚY'], GHEP2: ['công an', 'trụ sở', 'cánh cổng', 'danh sách', 'văn phòng', 'phần trăm', 'dấu đỏ', 'bảo đảm', 'nhà nước', 'nhân viên', 'tài khoản', 'ghi chú', 'cuốn sổ', 'người lạ', 'điện thoại', 'anh quang', 'nằm viện', 'cơ may', 'tử tế', 'nói dối', 'chị loan', 'chị kế toán', 'kế toán', 'phòng kế toán', 'nhà ăn', 'phong bì', 'cầu thang', 'dấu chấm', 'khay cơm', 'thông cảm', 'ngân hàng', 'cùng làng', 'mái tôn', 'hàng xóm', 'chuyên cần', 'luật sư', 'đèn pin', 'nước mưa', 'con số', 'số lạ', 'rời nhóm', 'hồ sơ', 'nằm viện', 'chị ngân', 'chị thảo', 'chị hạnh', 'chị thơm', 'anh phong', 'nhà vệ sinh', 'vệ sinh', 'nhóm chat', 'đơn đôi', 'học phí', 'hai chị', 'chị em', 'mười bảy', 'hai mươi', 'thợ xây', 'xưởng may', 'tiền gốc', 'tiền lãi', 'tiền chung', 'tiền cọc', 'trạm xá', 'chủ hụi', 'bỏ trốn', 'bỏ chạy', 'hạ sốt', 'sinh viên', 'xe tải', 'tài khoản', 'thao tác', 'người đàn', 'đàn ông', 'đĩa cơm', 'trái tim', 'pháo hoa', 'căn phòng', 'dành dụm', 'triệu tám', 'cánh cửa', 'mái tóc', 'năm ngoái', 'đứa bé', 'đường dẫn', 'cả nhóm', 'ba lượt', 'lượt cuối', 'lượt hai', 'ngón tay'], THE: [] });
const TIENG = [['ting', 1, 'kêu ting', -8], ['tram', 1, 'Tay cô dừng', -18], ['cham', 2, 'rồi bị lừa', -18], ['rung', 3, 'Lúc ấy là', 1], ['ting', 3, 'Có hơn trăm', -30], ['tram', 4, 'vì chính anh', -16], ['ting', 5, 'Báo bây giờ', -30], ['ting', 6, 'Chị Thúy ơi', -26], ['cham', 6, 'người đàn ông đặt', -18], ['ting', 7, 'Anh giữ lại', -30], ['cham', 7, 'rồi bấm chuyển', -16], ['rung', 8, 'điện thoại sáng', 1], ['ting', 9, 'Quang lại nhắn', -30], ['ting', 9, 'thôi để anh', -28], ['tram', 9, 'Anh ta lấy cái', -14], ['ting', 10, 'Tối đầu tiên', -14], ['ting', 10, 'Tối thứ hai', -14], ['ting', 11, 'kêu ting', -8], ['tram', 11, 'có một dấu', -14], ['ting', 11, 'sao chưa chuyển', -28], ['tram', 11, 'Nếu lúc này', -16]];
const khung = TAP.khung, HET = TAP.HET;
