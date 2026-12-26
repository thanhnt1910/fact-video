// Việc nhẹ, tập 6 (tập cuối): Cái nhà vệ sinh. [mục, cụm chữ mở cảnh, vẽ(t,u)]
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
const MA_s3t6 = (ai, noi, t, u, d = {}, o = {}) => mat(ai, noi, t, u, { lo: .4, mieng: 0, nhin: [0, 0], nham: .15, ...d }, o);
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
const HG_s3t6 = (t, u, d = {}, o = {}) => mat('huong', 'bep', t, u, { lo: .9, mieng: .2, nhin: [.1, .1], nham: .15, ...d }, o);
const TX = (t, u, d = {}, o = {}) => mat('thuy', 'xuong', t, u, { lo: .8, mieng: .1, nhin: [-.2, .1], nham: .15, ...d }, o) + apTai('thuy', 960, (o.z || 1.34) + .1 * u);
const TB = (t, u, d = {}, o = {}) => mat('thuy', 'dem', t, u, { lo: .8, mieng: .1, nhin: [-.2, .1], nham: .15, ...d }, o) + apTai('thuy', 960, (o.z || 1.34) + .1 * u);
const NHB = [['#8f86c8', 'Vy'], ['#c98a3a', 'Phong'], ['#d98a94', 'Hạnh']];
const thuyKho = (t, d = {}) => D('thuy', 900, t, { ...goTai('thuy') }, { nhin: [-.3, .2], lo: 1.2, mieng: .3, ...d }, 1.35, 1090);
const hangNo = (t, k1, k2, k3) => luoi + chuTo('36 triệu', 960, 210, 150, '#ffd36a') + [[k1, 'trả nợ sáu người'], [k2, 'xây nhà vệ sinh cho mẹ'], [k3, 'Thơm không bao giờ biết']].map(([k, s], i) => bat(k, 960, 390 + i * 135, hop(-460, -54, 920, 108, ['#2f6f8a', '#3f7a5c', '#7a3f4c'][i], 24, 8) + chu(0, 20, s, 56, '#fff', 800, 'middle'))).join('');
const muoiNgay = (t, u) => luoi + chu(960, 190, 'mười ngày', 80, KEM, 800, 'middle') + [...Array(10)].map((_, i) => { const k = noi(u, i * .07, i * .07 + .15), x = 300 + (i % 5) * 330, y = 350 + Math.floor(i / 5) * 250; return lan_(k, `<circle cx="${x}" cy="${y}" r="88" fill="#2b5668" stroke="${CAT}" stroke-width="7"/>` + p(`M${x},${y - 28}m-32,0a32,32 0 1 0 64,0a32,32 0 1 0 -64,0M${x - 58},${y + 56}q58,-66 116,0`, 'none', CAT, 9)); }).join('');
const baGia = (t, k) => luoi + ['vy', 'aphong', 'chanh'].map((ai, i) => g('', chanDung(ai, 420 + i * 540, 420, 170, { lo: 1, mieng: .3, mi: Math.max(.25, chop(t + i)) }, TENN[ai])) + `<circle cx="${420 + i * 540}" cy="420" r="174" fill="#7d8990" opacity="${.88 * k}"/>`).join('') + lan_(k, chu(960, 740, 'không có thật', 76, '#ffb8a6', 800, 'middle'));
const TP = (t, u, d = {}, o = {}) => mat('thuy', 'phong', t, u, { lo: 1, mieng: .2, nhin: [-.2, .1], nham: .15, ...d }, o);
const QT = (t, u, d = {}, o = {}) => mat('met', 'que', t, u, { lo: .2, mieng: -.3, nhin: [.1, .1], nham: .15, ...d }, o);
const CL = (t, u, d = {}, o = {}) => mat('chiloan', 'xuong', t, u, { lo: .4, mieng: 0, nhin: [.1, .1], nham: .15, ...d }, o);
const tinSau = (t, u, L_, gui = 0) => man(t, 'luc', giaoDien('21:52', '6 người ở xưởng', '#3f6b66', bong(-196, -262, 392, L_.map(x => x[0].slice(0, Math.round(x[0].length * x[1]))), '#cfe6f7', DEN, 1, 40) + nut(170, 'GỬI', '#1f7a56')), { z: 1.1 + .05 * u, nen: '#f3f6f7', ...(gui ? { ng: [40, tron(340, 220, em(kep(u * 2.4)))], nut: kep(u * 2.4 - 1) } : {}) });
const TN_1 = ['Mẹ em không', 'nằm viện. Em đã', 'nói dối anh chị', 'để mượn tiền.'];
const SVC = (t, u, d = {}, o = {}) => mat('sv', 'pho', t, u, { lo: 1.1, mieng: .3, nhin: [.1, .3], nham: .2, ...d }, o);
const NO8 = [['Chị Loan', '5 triệu'], ['Năm người', '10 triệu'], ['Chị Hương', '3 triệu'], ['Cậu sinh viên', '4 triệu']];
const banKhai = (t, u, k) => luoi + g(`translate(960,450) rotate(-2) scale(${1 + .05 * u})`, hop(-420, -390, 840, 780, '#fbf8ee', 6, 10) + chu(0, -280, 'TỜ KHAI', 84, DEN, 800, 'middle') + [0, 1, 2, 3, 4].map(i => p(`M-340,${-180 + i * 64}H${[340, 300, 340, 220, 330][i]}`, 'none', '#b9bdb6', 9)).join('') + chu(60, 170, 'Người khai', 44, XAM, 700) + lan_(k, g('translate(190,280) rotate(-5)', chu(0, 0, 'Thúy', 120, '#23405a', 700, 'middle'))));
const buaTet = (t, u, dM, oM = {}, o = {}, mam = 1) => nhaTet(t, u, ngoi('chithom', 540, t, { dau: { xoay: .4, nhin: [.6, .1], lo: .2, mieng: -.4, ...(o.th || {}) } }) + ngoi('met', 960, t, { ...oM, dau: { nhin: [0, .2], lo: .1, mieng: -.6, ...dM } }) + ngoi('thuy', 1380, t, { dau: { xoay: -.4, nhin: [-.6, .1], lo: .4, mieng: -.4, ...(o.tu || {}) } }) + (mam ? mamCom(t, 1170) + mamCom(t + 2, 750) : ''), o.q || {});
const cocTay = (m = 1) => p('M-20,-34L-15,30H15L20,-34z', '#dcebf0', L, 5) + (m ? p('M-17,-16L-14,27H14L17,-16z', '#8fcbe2', 'none', 0) : '');
const NOI_ = [[/haiChi|PT\(/, 'phong'], [/quanCom|NEP\(|nhaAn/, 'quan'], [/toiPhong|thomNgu/, 'phongtoi'], [/nhaQue|que\(/, 'que'], [/congXuong/, 'pho'], [/vanPhong/, 'congso']];
const GIU = { 'Nhưng đủ xây': [1, 2, 6, 10, 11], 'Tuần sau mẹ': [1, 2, 6, 10, 11], 'Tiền thưởng Tết': [0, 1, 2, 6, 8, 10, 11], 'Đêm ba mươi': [0, 1, 2, 6, 8, 10, 11] };
const DEM_ = /^(Bà không để|Chỉ có hai|Câu ấy Thúy)/;
const CANH = [
// 1. Tin nhắn thứ hai
[1, 'Mẹ em không', (t, u) => tinSau(t, u, TN_1.map((s, i) => [s, kep(u * 5 - i * .9)]))],
[1, 'Gần mười giờ', (t, u) => PT(t, u, 1312, ngoi('thuy', 960, t, { ...camNo, dau: { nhin: [0, .8], lo: 1, mieng: .2 } }))],
[1, 'Người nhận là', (t, u) => luoi + hang6(t, i => noi(u, i * .1, i * .1 + .12), 460)],
[1, 'Tháng trước cũng', (t, u) => luoi + hang6(t, () => 1, 330) + SAU.map((_, i) => lan_(H(t, 1, 'cô mượn mười', .3), p(`M${235 + i * 290},480L960,640`, 'none', '#5d7f90', 7))).join('') + lan_(H(t, 1, 'cô mượn mười'), chuTo('15 triệu', 960, 780, 150, '#ffd36a'))],
[1, 'Không ai bắt', (t, u) => TP(t, u, { lo: .6, mieng: 0 }, { z: 1.46 })],
[1, 'Thật ra có', (t, u) => Q1(t, u, { mieng: -.6 }, { z: 1.42 })],
[1, 'để tin nhắn', (t, u) => luoi + chu(960, 300, 'giá của sự im lặng', 74, KEM, 700, 'middle') + chuTo('4 triệu', 960, 530, 230, '#ffb8a6')],
[1, 'Thúy bấm gửi', (t, u) => tinSau(t, u, TN_1.map(s => [s, 1]), 1)],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Thúy là công')), 1],
[2, 'Thúy là công', (t, u) => mat('thuy', 'xuong', t, u, { lo: .3, mieng: -.2, nhin: [-.1, 0] }, { x: 1330, z: 1.2 })],
[2, 'ở trọ với', (t, u) => haiChi(t, u, { mieng: -.4, lo: .1 }, { mieng: -.2, lo: .4 }, mamCom(t, 950))],
[2, 'Hai chị em', (t, u) => nhaQue(t, u, D('met', 700, t, {}, { xoay: .3, nhin: [.6, 0], lo: .2, mieng: -.5 }, 1, 960) + nhaVs(1480, 860, 1.05))],
[2, 'Thúy giấu chị', (t, u) => luoi + chanDung('thuy', 520, 460, 170, { lo: 1.4, mieng: .5 }, 'Thúy') + lan_(H(t, 2, 'rồi mất hết'), chu(1280, 330, 'mất hết', 64, KEM, 700, 'middle') + chuTo('36 triệu', 1280, 510, 180, '#ffb8a6'))],
[2, 'Kẻ lừa tên', (t, u) => matNa6(t, u, ['quang'], 'luật sư giả')],
[2, 'để nhận tiền', (t, u) => luoi + p('M560,440H1360', 'none', '#ffd36a', 10, 'stroke-dasharray="28 20"') + chanDung('huong', 360, 440, 140, { lo: 1.1, mieng: .3 }, 'Hương') + chanDung('thuy', 960, 440, 150, { lo: .9 }, 'Thúy') + chanDung('quang', 1560, 440, 130, { lo: 0, mieng: -.6 }, 'Quang')],
[2, 'Khi cô không', (t, u) => man(t, 'do', giaoDien('19:30', 'Số lạ', '#46586a', bong(-206, -230, 400, ['Em gái chị là', 'kẻ lừa đảo.'], '#f3c4bb', DEN, H(t, 2, 'hắn nhắn cho', .3), 48)), { z: 1.14 + .06 * u })],
// 2. Có phải không
[3, 'Quay lại bảy', (t, u) => PT(t, u, 1180, ngoi('chithom', 700, t, { dau: { xoay: .4, nhin: [.7, -.2], lo: 1.3, mieng: .3 } }) + D('thuy', 1260, t, {}, { xoay: -.4, nhin: [-.6, .3], lo: 1.4, mieng: .4 }, 1.15, 980))],
[3, 'Thơm giơ điện', (t, u) => C1(t, u, { lo: 1.5, noi: .6 * dang(t, 3, 'có phải không', 'Thúy ngồi'), nhin: [.2, 0] }, { z: 1.48 })],
[3, 'Thúy ngồi xuống', (t, u) => PT(t, u, 1181, ngoi('chithom', 700, t, { dau: { xoay: .4, nhin: [.6, 0], lo: 1.2, mieng: .3 } }) + ngoi('thuy', 1200, t, { dau: { xoay: -.3, nhin: [-.4, .6], lo: 1.4, mieng: .3 } }))],
[3, 'Em có nhận', (t, u) => TP(t, u, { lo: 1.2, noi: .6 * tieng_(t), nhin: [-.3, .2] }, { z: 1.42 })],
[3, 'Rồi cô kể', (t, u) => luoi + [['Rồi cô kể', '17 triệu của hai chị em', '#ffd36a'], ['Lời nói dối', 'lời nói dối ở xưởng', '#ffb8a6'], ['Đêm ngồi trong', 'đêm không dám bật đèn', '#8fdcf2']].map(([c, s, m], i) => lan_(H(t, 3, c, .3), hop(380, 190 + i * 190, 1160, 130, '#2b5668', 26, 8) + chu(960, 276 + i * 190, s, 72, m, 800, 'middle'))).join('')],
[3, 'Thơm nghe hết', (t, u) => C1(t, u, { lo: 1.4, mieng: .3, nhin: [.2, .2], nham: .1 }, { z: 1.4 })],
[3, 'hôm chị bưng', (t, u) => quay(960, 560, 1.08 + .06 * u, `<rect x="-400" y="-400" width="2800" height="2000" fill="#1b2836"/>` + hop(900, 120, 460, 830, '#3f5b66', 4, 11) + `<circle cx="960" cy="560" r="16" fill="#d9b04a" stroke="${L}" stroke-width="6"/>` + p('M-400,950H2400V1500H-400z', '#141d28', L, 8) + p('M880,100V960', 'none', '#0e1720', 26) + D('chithom', 560, t, { tayP: [70, -90], gP: 1, vat: g('translate(76,-112)', cocTay()) }, { xoay: .4, nhin: [.7, .1], lo: .8 }, 1.25, 1040) + g('translate(1130,860) scale(1.15)', nguoi('thuy', { chan: 'an', tayT: [-20, -90], tayP: [20, -90], gT: 1, gP: -1, dau: { nhin: [0, .8], lo: 1.6, mieng: .5, mi: .8 } })) + nhan('#8fa0c0', .7)) + gocToi],
[3, 'Thúy gật đầu', (t, u) => TP(t, u, { lo: 1.5, mieng: .4, nhin: [0, .5 + .3 * Math.sin(t * 5)], nham: .3 }, { z: 1.48 }) + le(960, 1.48 + .1 * u, t)],
[3, 'Thơm quay mặt', (t, u) => C1(t, u, { xoay: .6, lo: 1.5, mieng: .4, nhin: [.8, .1], noi: .5 * dang(t, 3, 'Tiền thì chị', 'Nhưng em nằm') }, { z: 1.4 })],
[3, 'Nhưng em nằm', (t, u) => PT(t, u, 1186, ngoi('chithom', 700, t, { dau: { xoay: .4, lo: 1.6, mieng: .4, noi: .5 * tieng_(t), nhin: [.7, 0] } }) + ngoi('thuy', 1200, t, { dau: { xoay: -.3, lo: 1.6, mieng: .5, nhin: [-.3, .7] } }))],
// 3. Bốn triệu
[4, 'Chín giờ tối', (t, u) => man(t, 'do', giaoDien('21:00', 'Số lạ', '#46586a', bong(-206, -262, 400, ['Chị chuyển cho', 'tôi 4 triệu.'], '#fff', DEN, H(t, 4, 'chị chuyển cho', .3), 44) + bong(-206, -112, 400, ['Không thì 10 giờ,', 'cả xưởng sẽ biết', 'em chị nói dối.'], '#f3c4bb', DEN, H(t, 4, 'Không thì mười', .3), 40)), { z: 1.12 + .05 * u })],
[4, 'Hắn biết chuyện', (t, u) => luoi + g(`translate(960,450) rotate(-1.5) scale(${1 + .05 * u})`, hop(-430, -390, 860, 780, '#fbf8ee', 6, 10) + chu(0, -290, 'HỒ SƠ LẤY LẠI TIỀN', 60, XANHL, 800, 'middle') + [['Mượn của ai', '6 người ở xưởng', 'Mượn của ai'], ['Bao nhiêu', '15 triệu', 'bao nhiêu'], ['Lý do', 'nói mẹ nằm viện', 'bằng lý do']].map(([a, b, c], i) => chu(-370, -150 + i * 170, a, 46, XAM, 700) + p(`M-370,${-50 + i * 170}H370`, 'none', '#c9ccc4', 5) + lan_(H(t, 4, c, .3), chu(-370, -76 + i * 170, b, 66, i === 2 ? '#d3392c' : DEN, 800))).join(''))],
[4, 'Thơm vừa lĩnh', (t, u) => man(t, 'luc', giaoDien('21:04', 'Chuyển tiền', '#1f7a56', chu(0, -190, 'Tài khoản của Thơm', 36, XAM, 700, 'middle') + chu(0, -110, 'Số tiền', 34, XAM, 700, 'middle') + tien(-30, '4.000.000 đ', DEN, 58) + nut(100, 'CHUYỂN', '#1f7a56')), { z: 1.12, ng: [40, tron(340, 262, em(kep(u * 1.1)))], nut: 0 })],
[4, 'Bốn triệu thôi', (t, u) => C1(t, u, { lo: 1.2, noi: .6 * tieng_(t), nhin: [.2, .2] }, { z: 1.46 })],
[4, 'Suốt một tháng', (t, u) => PT(t, u, 1265, ngoi('chithom', 700, t, { dau: { xoay: .4, lo: .8, mieng: 0, nhin: [.1, .8] } }) + ngoi('thuy', 1200, t, { dau: { xoay: -.3, lo: 1.4, mieng: .4, nhin: [-.2, .4] } }))],
[4, 'Vậy mà bây', (t, u) => luoi + chanDung('chithom', 480, 440, 170, { lo: 1.1, mieng: .2 }, 'Thơm') + p('M690,440H1230M1190,400L1236,440L1190,480', 'none', '#ffb8a6', 12) + chu(960, 380, '4 triệu', 74, '#ffd36a', 800, 'middle') + chanDung('quang', 1440, 440, 170, { lo: 0, mieng: -.7 }, 'Quang')],
[4, 'Chị không tham', (t, u) => C1(t, u, { lo: 1.4, mieng: .1, nhin: [.3, 0], nham: .2 }, { z: 1.52 })],
// 4. Nói trước
[5, 'Thúy đặt tay', (t, u) => banGo('#c98a52', '#a86c3c') + g('translate(980,470) rotate(-4)', hop(-190, -330, 380, 660, '#11181f', 40, 8) + hop(-170, -308, 340, 616, '#f3f6f7', 26) + chu(0, -150, '4.000.000 đ', 44, DEN, 800, 'middle') + hop(-130, 40, 260, 90, '#1f7a56', 24, 5) + chu(0, 102, 'CHUYỂN', 44, '#fff', 800, 'middle')) + bannTay(860, 640, 24, 'chithom') + bannTay(tron(1500, 1060, em(kep(u * 2.5))), tron(820, 600, em(kep(u * 2.5))), -34, 'thuy') + nhan('#fff0d2') + gocToi],
[5, 'Đừng chị Em', (t, u) => TP(t, u, { lo: .9, noi: .6 * tieng_(t), nhin: [-.3, 0] }, { z: 1.46 })],
[5, 'Hắn hẹn tám', (t, u) => luoi + chu(560, 300, 'hẹn', 70, KEM, 700, 'middle') + chuTo('20:00', 560, 480, 160, KEM) + lan_(H(t, 5, 'mà bảy rưỡi'), chu(1360, 300, 'đã nhắn', 70, KEM, 700, 'middle') + chuTo('19:30', 1360, 480, 160, '#ffb8a6')) + lan_(H(t, 5, 'Mình trả rồi'), chu(960, 730, 'trả rồi, hắn vẫn đòi nữa', 76, '#ffd36a', 800, 'middle'))],
[5, 'Thơm hỏi thế', (t, u) => C1(t, u, { lo: 1.3, noi: .6 * dang(t, 5, 'thế mười giờ', 'Thúy cầm'), nhin: [.3, 0] }, { z: 1.42 })],
[5, 'Thúy cầm máy', (t, u) => PT(t, u, 1306, ngoi('chithom', 700, t, { dau: { xoay: .4, nhin: [.7, .1], lo: 1.1, mieng: .2 } }) + ngoi('thuy', 1180, t, { ...camNo, dau: { nhin: [-.1, .7], lo: .5, mieng: 0 } }))],
[5, 'Hắn dọa được', (t, u) => TP(t, u, { lo: .4, noi: .6 * tieng_(t), nhin: [-.2, 0], nham: .05 }, { z: 1.5 })],
[5, 'Thế là cô', (t, u) => tinSau(t, u, [['Em nói dối.', H(t, 5, 'Em nói dối', .6)], ['Tiền em bị lừa', H(t, 5, 'Tiền em bị', .7)], ['mất rồi.', H(t, 5, 'lừa mất rồi', .5)], ['Em sẽ trả,', H(t, 5, 'Em sẽ trả', .7)], ['từng người một.', H(t, 5, 'từng người một', .6)]])],
[5, 'Mười giờ Quang', (t, u) => man(t, 'do', giaoDien('22:00', 'Số lạ', '#46586a', bong(-206, -240, 380, ['Hết giờ rồi đấy.'], '#f3c4bb', DEN, 1, 42) + (() => { const k = H(t, 5, 'Em tôi nói', .3); return bong(-150, -120, 356, ['Em tôi nói', 'hết rồi.'], '#cfe6f7', DEN, k, 54); })()), { z: 1.12 + .05 * u })],
[5, 'Ở căn phòng', (t, u) => trongLua(t, u, 'quang', { z: 1.2 })],
[5, 'Cạnh tên Thúy', (t, u) => soTay(t, u, 1, 1, 1) + lan_(H(t, 5, 'Hắn gạch cả', .3), p('M440,130L1480,800M1480,130L440,800', 'none', '#d3392c', 22, 'stroke-linecap="round"'))],
// 5. Bên kia đường
[6, 'Sáng hôm sau', (t, u) => congCA(t, u, D('chithom', 1060 + 90 * u, t, buocDi(t), { xoay: .2, nhin: [.3, 0], lo: .5 }, 1.2, 1070) + D('thuy', 780 + 90 * u, t, buocDi(t + .5), { xoay: .3, nhin: [.5, 0], lo: 1, mieng: .2 }, 1.2, 1070))],
[6, 'Lần trước Thúy', (t, u) => mat('thuy', 'pho', t, u, { lo: 1, mieng: .2, nhin: [.4, 0] }, { z: 1.36 })],
[6, 'Lần này Thơm', (t, u) => luoi + g(`translate(960,470) scale(${1.1 + .08 * u})`, p('M-900,190 L-120,70 L-90,-60 L-900,-20z', NV.chithom.ao, L, 12) + p('M900,210 L140,80 L110,-60 L900,0z', NV.thuy.ao, L, 12) + p('M-150,-66 Q-20,-110 90,-50 Q130,0 96,60 Q0,120 -150,76z', NV.thuy.da, L, 11) + p('M-160,-60 Q-60,-120 30,-70 L64,-40 Q80,-14 50,-6 Q74,16 42,32 Q56,56 22,62 Q24,90 -20,84 L-160,72z', NV.chithom.da, L, 11) + p('M-10,-36H46M-14,2H46M-16,34H36', 'none', NV.chithom.da2, 6)) + nhan('#ffe9c4', .5) + gocToi],
[6, 'Thúy đưa ra', (t, u) => luoi + [['Thúy đưa ra', 'tin nhắn'], ['biên lai cả', 'biên lai'], ['cả bảy triệu', '7 triệu']].map(([c, s], i) => bat(H(t, 6, c, .3), 420 + i * 540, 430, hop(-220, -250, 440, 500, '#fbf8ee', 14, 10) + [0, 1, 2, 3].map(j => p(`M-160,${-170 + j * 60}H${[160, 110, 160, 60][j]}`, 'none', '#b9bdb6', 10)).join('') + chu(0, 170, s, 58, i === 2 ? '#d3392c' : DEN, 800, 'middle'))).join('')],
[6, 'Cô hỏi em', (t, u) => mat('thuy', 'congso', t, u, { lo: 1.4, noi: .6 * tieng_(t), nhin: [.2, 0] }, { z: 1.46 })],
[6, 'Anh công an', (t, u) => mat('canbo', 'congso', t, u, { lo: .2, mieng: 0, noi: .6 * tieng_(t), nhin: [-.1, 0] }, { z: 1.4 })],
[6, 'Không ai bảo', (t, u) => mat('thuy', 'congso', t, u, { lo: .8, mieng: 0, nhin: [.1, .3] }, { z: 1.4 })],
[6, 'Nhưng lúc ký', (t, u) => banKhai(t, u, H(t, 6, 'tay cô không', .5))],
// 6. Tiền học phí
[7, 'Trong bảy triệu', (t, u) => luoi + chuTo('7 triệu', 960, 250, 170, '#ffd36a') + lan_(H(t, 7, 'ba triệu là'), chanDung('huong', 560, 520, 130, { lo: .8 }, 'Hương') + chu(560, 770, '3 triệu', 74, KEM, 800, 'middle')) + lan_(H(t, 7, 'Còn bốn triệu'), `<circle cx="1360" cy="520" r="130" fill="#2b5668" stroke="${CAT}" stroke-width="7"/>` + chu(1360, 572, '?', 150, CAT, 800, 'middle') + chu(1360, 770, '4 triệu', 74, KEM, 800, 'middle'))],
[7, 'Mấy hôm sau', (t, u) => congCA(t, u, D('sv', 900, t, {}, { xoay: .1, nhin: [.1, .5], lo: 1.1, mieng: .3 }, 1.2, 1070))],
[7, 'Cậu lấy tiền', (t, u) => SVC(t, u, {}, { z: 1.44 })],
[7, 'Thúy ngồi lặng', (t, u) => T1(t, u, { lo: 1.4, mieng: .3, nhin: [0, .3], nham: .1 }, { z: 1.46 }, 'congso')],
[7, 'Hồi ở trong', (t, u) => man(t, 'tim', giaoDien('12:20', 'Nhóm đơn đôi (4)', '#3f6b66', `<circle cx="-186" cy="-200" r="28" fill="#8f86c8" stroke="${L}" stroke-width="5"/>` + bong(-148, -240, 350, ['Chị ơi, em lỡ', 'nộp tiền học phí', 'vào rồi.'], '#fff', DEN, noi(u, .05, .2), 40)), { z: 1.1 + .06 * u })],
[7, 'Vy không có', (t, u) => luoi + chanDung('vy', 560, 430, 190, { lo: .8, mieng: .3, mi: Math.max(.25, chop(t)) }, 'Vy') + `<circle cx="560" cy="430" r="194" fill="#7d8990" opacity="${.88 * H(t, 7, 'Vy không có', .6)}"/>` + chu(560, 760, 'không có thật', 64, '#ffb8a6', 800, 'middle') + lan_(H(t, 7, 'Nhưng cậu này'), chanDung('sv', 1360, 430, 190, { lo: 1.1, mieng: .3, mi: Math.max(.25, chop(t + 2)) }) + chu(1360, 760, 'có thật', 64, '#8fd6a8', 800, 'middle'))],
[7, 'Bốn triệu ấy', (t, u) => T1(t, u, { lo: .7, mieng: 0, nhin: [.1, .5] }, { z: 1.4 }, 'congso')],
[7, 'Cô vẫn mở', (t, u) => soNo6(t, u, NO8.map(([a, b], i) => [a, b, i < 3 ? 1 : H(t, 7, 'viết thêm tên', .8)]))],
[7, 'Cộng cả sáu', (t, u) => luoi + chu(960, 300, 'tổng cộng còn nợ', 74, KEM, 700, 'middle') + lan_(H(t, 7, 'là hai mươi', .3), chuTo('22 triệu', 960, 540, 230, '#ffb8a6'))],
// 7. Chị Loan
[8, 'Ở xưởng có', (t, u) => luoi + hang6(t, () => 1, 420) + lan_(noi(u, .3, .5), chu(960, 700, 'đã xem', 70, '#9fb4bf', 800, 'middle'))],
[8, 'Có người nói', (t, u) => mat('m3', 'xuong', t, u, { lo: -.4, mieng: .4, noi: .7 * tieng_(t), nhin: [.2, .1] }, { z: 1.4 })],
[8, 'Thúy cúi đầu', (t, u) => mat('thuy', 'xuong', t, u, { lo: 1.4, mieng: .3, nhin: [0, .9], nham: .45 }, { z: 1.44 })],
[8, 'Khó nhất là', (t, u) => mayMat(t, u, 'chiloan', { lo: .3, mieng: .1 })],
[8, 'Chị đã đưa', (t, u) => luoi + phongBiT(560, 460, 1.5, -5) + lan_(H(t, 8, 'cô năm triệu', .3), chuTo('5 triệu', 1300, 420, 170, '#ffd36a')) + lan_(H(t, 8, 'tiền để dành'), chu(1300, 600, 'tiền học của con', 70, KEM, 700, 'middle'))],
[8, 'Cả buổi sáng', (t, u) => mayMat(t, u + .4, 'thuy', { lo: 1.2, mieng: .2 })],
[8, 'Tới giờ nghỉ', (t, u) => CL(t, u, { noi: .6 * dang(t, 8, 'chị biết mẹ', 'Thúy ngẩng'), nhin: [.2, .2] }, { z: 1.4 })],
[8, 'Thúy ngẩng lên', (t, u) => mat('thuy', 'xuong', t, u, { lo: 1.6, mieng: .4, noi: .6 * dang(t, 8, 'Sao chị không', 'Chị Loan cắt'), nhin: [-.3, 0], nham: .02 }, { z: 1.48 })],
[8, 'Chị Loan cắt', (t, u) => banGo('#c9b48e', '#ab946c') + p('M300,560 Q700,500 960,540', 'none', '#b5483c', 9) + p(`M960,540 Q1200,${tron(560, 640, H(t, 8, 'cắt sợi chỉ', .5))} 1560,${tron(520, 720, H(t, 8, 'cắt sợi chỉ', .5))}`, 'none', '#b5483c', 9) + (() => { const m = 24 * (1 - em(H(t, 8, 'cắt sợi chỉ', .4))); return g('translate(960,540)', [1, -1].map(q => g(`rotate(${q * m})`, p(`M-10,0 L${-14 * q - 6},-250 Q0,-290 ${10 * q + 8},-250 L12,0z`, '#cfd8da', L, 8) + `<ellipse cx="${q * 52}" cy="170" rx="46" ry="74" fill="none" stroke="#3f6b8a" stroke-width="26"/>` + p(`M0,0L${q * 40},110`, 'none', '#3f6b8a', 26))).join('') + `<circle r="15" fill="#8b979c" stroke="${L}" stroke-width="6"/>`); })() + nhan('#fff0d2') + gocToi],
[8, 'Chị chờ em', (t, u) => CL(t, u, { lo: .5, mieng: -.3, noi: .6 * dang(t, 8, 'Chị chờ em', 'Từ tháng'), nhin: [.1, 0] }, { z: 1.52 })],
[8, 'Từ tháng ấy', (t, u) => luoi + [[H(t, 8, 'Từ tháng ấy', .3), 500, 'chithom', 'lương của Thơm', 'để sống', '#2f6f8a'], [H(t, 8, 'Lương của Thúy', .3), 1420, 'thuy', 'lương của Thúy', 'trả nợ 5 triệu', '#7a3f4c']].map(([k, x, ai, a, b, m]) => lan_(k, chanDung(ai, x, 290, 140, { lo: .4 }) + hop(x - 350, 490, 700, 270, m, 26, 10) + chu(x, 600, a, 62, KEM, 700, 'middle') + chu(x, 710, b, 80, '#ffd36a', 800, 'middle'))).join('')],
[8, 'Trước ngày khai', (t, u) => duaTien6(t, u, 'thuy', 'chiloan', '5 triệu')],
// 8. Bốn bức tường
[9, 'Còn bốn triệu', (t, u) => luoi + chuTo('4 triệu', 960, 330, 200, '#ffd36a') + chanDung('chithom', 960, 610, 140, { lo: .3, mieng: -.3, mi: Math.max(.25, chop(t)) }, 'Thơm') + lan_(H(t, 9, 'chị vẫn giữ'), chu(1380, 640, 'vẫn giữ', 76, '#8fd6a8', 800, 'middle'))],
[9, 'Chủ nhật hai', (t, u) => nhaQue(t, u, DIBO('chithom', tron(420, 620, u), t, {}, { xoay: .4, nhin: [.6, 0], lo: .3 }, 1.15, 980) + DIBO('thuy', tron(700, 900, u), t + .4, {}, { xoay: .4, nhin: [.6, 0], lo: .8, mieng: .1 }, 1.15, 980) + D('met', 1420, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: .1, mieng: -.6 }, 1.05, 970))],
[9, 'Sau nhà cái', (t, u) => nhaQue(t, u, mong(1000, 960, 1, 1.25), 1.28) + nhan('#8fa0c0', .4)],
[9, 'Thúy kể hết', (t, u) => mat('thuy', 'que', t, u, { lo: 1.5, mieng: .4, nhin: [.2, .4], noi: .5 * tieng_(t) }, { z: 1.4 })],
[9, 'Mẹ cô ngồi', (t, u) => QT(t, u, { lo: .9, mieng: .1, noi: .6 * dang(t, 9, 'thế cả tháng', 'Người thợ') }, { z: 1.46 })],
[9, 'Người thợ cùng', (t, u) => mat('tho', 'que', t, u, { lo: .2, mieng: -.3, noi: .6 * tieng_(t), nhin: [.1, 0] }, { z: 1.36 })],
[9, 'Nhưng đủ xây', (t, u) => nhaQue(t, u, tuongGach(1200, 950, 1.35, { k: Math.max(.1, em(kep(u * 1.5))), mai: H(t, 9, 'lợp lại mái') }) + D('tho', 640, t, { tayP: [74, -80 + 20 * Math.sin(t * 4)], gP: 1 }, { xoay: .4, nhin: [.6, .1] }, 1.15, 1000), 1.1)],
[9, 'Phần còn lại', (t, u) => mat('tho', 'que', t, u, { lo: .1, mieng: -.6, noi: .6 * tieng_(t), nhin: [0, 0] }, { z: 1.5 })],
[9, 'Hai chị em tát', (t, u) => nhaQue(t, u, tuongGach(1500, 940, 1, { k: .5 }) + gach(360, 1000, 3, .7) + ['thuy', 'chithom'].map((ai, i) => D(ai, 700 + i * 380, t, { tayT: [-46, -92 + 10 * Math.sin(t * 3 + i)], tayP: [46, -92 + 10 * Math.sin(t * 3 + i)], gT: 1, gP: -1, vat: hop(-44, -128 + 10 * Math.sin(t * 3 + i), 88, 44, '#b9654a', 3, 6) }, { xoay: .4, nhin: [.5, .3], lo: .1, mieng: -.4 }, 1.18, 1000)).join(''), 1.08)],
[9, 'Tuần sau mẹ', (t, u) => nhaQue(t, u, tuongGach(1330, 950, 1.25, { mai: 1, bat_: 1, t }) + D('met', 760, t, goTai('met'), { xoay: .2, nhin: [.3, 0], lo: 0, mieng: -.6, noi: .6 * tieng_(t) }, 1.12, 985), 1.1)],
[9, 'Nhưng bước ba', (t, u) => QT(t, u, { lo: 0, mieng: -1, noi: .7 * tieng_(t), nhin: [0, 0] }, { z: 1.48 })],
// 9. Cốc nước
[10, 'Đầu tháng mười', (t, u) => luoi + chanDung('sv', 560, 440, 200, { lo: .1, mieng: -.6, mi: Math.max(.2, chop(t)) }) + chu(1330, 320, 'nợ cậu sinh viên', 66, KEM, 700, 'middle') + chuTo('4 triệu', 1330, 510, 170, '#ffd36a') + p('M1010,470L1650,440', 'none', '#d3392c', 24, `pathLength="100" stroke-dasharray="100" stroke-dashoffset="${100 - 100 * em(H(t, 10, 'gạch tên cậu', .9))}"`)],
[10, 'Năm triệu của', (t, u) => mat('huong', 'bep', t, u, { lo: .2, mieng: -.6, nhin: [0, .1] }, { z: 1.38 }) + lan_(H(t, 10, 'cũng đã về'), hop(1310, 200, 510, 130, '#1f7a56', 24, 8) + chu(1565, 288, '+5.000.000 đ', 58, '#fff', 800, 'middle'))],
[10, 'Ba mươi sáu', (t, u) => luoi + chuTo('36 triệu', 960, 430, 220, '#ffb8a6') + lan_(H(t, 10, 'chưa thấy đâu', .3), chu(960, 640, 'chưa thấy đâu', 80, KEM, 700, 'middle'))],
[10, 'Quang là ai', (t, u) => LUNG1(t, u, phongN('phongtoi', 1, t), 'quang', chuTo('?', 1480, 560, 420, '#ffb8a6'), { x: 760, y: 760, z: 1.4 })],
[10, 'Cuối năm xưởng', (t, u) => mayMat(t, u, 'chithom', { lo: 0, mieng: -.5 })],
[10, 'Tiền thưởng Tết', (t, u) => nhaQue(t, u, tuongGach(1200, 950, 1.35, { mai: 1, cua: H(t, 10, 'có cửa có', .3), den: H(t, 10, 'có một bóng', .3), t }) + D('tho', 680, t, {}, { xoay: .3, nhin: [.6, 0], lo: 0, mieng: -.7 }, 1.15, 1000), 1.1)],
[10, 'Đêm ba mươi', (t, u) => queToi(t, u, tuongGach(1180, 950, 1.3, { mai: 1, cua: 1, den: 1, t }))],
[10, 'Hồi mới ngã', (t, u) => vuonMua(t, u, D('met', 760, t, { tayP: [80, -90], gP: 1 }, { xoay: .3, nhin: [.5, .3], lo: 1.2, mieng: .3 }, 1.1, 980) + chum(1320, 960, 1))],
[10, 'Câu ấy Thúy', (t, u) => mat('thuy', 'bep', t, u, { lo: .9, mieng: .1, nhin: [-.4, .1] }, { z: 1.42 })],
[10, 'Giữa bữa cơm', (t, u) => cocNuoc(t, u, Math.max(.04, em(kep(u * 1.25))), u < .8 ? 1 : 0)],
[10, 'uống một hơi', (t, u) => buaTet(t, u, { nhin: [0, -.2], mi: .7, lo: .1, mieng: 0 }, { tayP: [16, -196], gP: 1, vat: g('translate(14,-206) rotate(-38)', cocTay()) }, { q: { z: 1.3, y: 620 } })],
[10, 'Bà không để', (t, u) => mat('met', 'bep', t, u, { lo: 0, mieng: -.7, nhin: [.2, .4] }, { z: 1.42 })],
[10, 'Chỉ có hai', (t, u) => QV(t, u, 'bep', 'thuy', 'chithom', { lo: 0, mieng: -.6, nhin: H(t, 10, 'rồi cùng cúi') > .5 ? [-.2, .9] : [-.6, 0] })],
// 10. Người ta được cái gì
[11, 'Ra Giêng ở', (t, u) => NEP(t, u, D('thuy', 700, t, { chan: 'an', tayT: [-50, -40], tayP: [50, -44] }, { nhin: [.1, .5], lo: .2, mieng: -.2 }, 1.15, 1000) + D('chithom', 1160, t, { chan: 'an', tayT: [-50, -40], tayP: [50, -44] }, { xoay: -.4, nhin: [-.6, .1], lo: .1, mieng: -.4 }, 1.15, 1000) + banQuan(hop(740, 748, 90, 16, '#1a2430', 5, 5)), { quay: 0 })],
[11, 'Việc nhẹ làm', (t, u) => dtTin(t, u, 1)],
[11, 'Ngày trước cô', (t, u) => mat('thuy', 'quan', t, u, { lo: .8, mieng: .1, xoay: .6 * Math.sin(u * 6.3), nhin: [.7 * Math.sin(u * 6.3), 0] }, { z: 1.44 }) + nhan('#5f7196', .6)],
[11, 'Lần này cô', (t, u) => mat('thuy', 'quan', t, u, { lo: .1, mieng: -.3, noi: .6 * tieng_(t), nhin: [-.2, .4] }, { z: 1.36 })],
[11, 'Thơm hỏi lại', (t, u) => mat('chithom', 'quan', t, u, { lo: .2, mieng: -.2, noi: .6 * dang(t, 11, 'Người ta trả', 'Hồi ấy'), nhin: [.2, 0] }, { z: 1.44 })],
[11, 'Hồi ấy Thúy', (t, u) => haiChi(t, u, { mieng: 0, lo: .4, nhin: [.7, 0] }, { mieng: .2, lo: .9, xoay: .3, nhin: [.6, .2] })],
[11, 'Bây giờ cô', (t, u) => mat('thuy', 'quan', t, u, { lo: .1, mieng: -.3, noi: .6 * dang(t, 11, 'Người ta được', 'Cô chặn'), nhin: [-.2, 0], nham: .05 }, { z: 1.52 })],
[11, 'Cô chặn số', (t, u) => man(t, 'toi', giaoDien('21:41', 'Số lạ', '#46586a', chu(0, -190, 'Chặn số này?', 48, DEN, 800, 'middle') + nut(-60, 'CHẶN', '#d3392c') + lan_(H(t, 11, 'rồi úp điện', .3), chu(0, 110, 'Đã chặn', 56, '#1f7a56', 800, 'middle'))), { z: 1.14, ng: [40, tron(280, -8, em(kep(u * 2.6)))], nut: kep(u * 2.6 - 1) })],
[11, 'Chị Thảo đặt', (t, u) => { const x = tron(1500, 900, em(kep(u * 1.8))); return banGo('#a5673a', '#8f5530') + g(`translate(${x},480)`, dia(0, 0, 1.6)) + tayX(x + 400, 560, 'thao', { k: 1.15, r: -6 }) + gocToi; }],
[11, 'Lần này Thúy', (t, u) => mat('thuy', 'quan', t, u, { lo: 0, mieng: -.9, nhin: [0, .3] }, { z: 1.4 })],
[11, 'Trong Xóm Nợ', (t, u) => quay(960, 580, 1.02 + .08 * u, xomHaiO(t, u, H(t, 11, 'vừa tắt đèn', .4), 1))],
];
const TAP = taoTap({ so: 6, ten: 'Cái nhà vệ sinh', tenTap: 'VIỆC NHẸ · TẬP CUỐI', moTen: 'Thúy là công', CANH, ket: ['HẾT CÂU CHUYỆN', 'VIỆC NHẸ'], GHEP2: ['bốn triệu', 'nhà vệ sinh', 'vệ sinh', 'im lặng', 'mười giờ', 'chín giờ', 'sinh viên', 'học phí', 'khai giảng', 'sợi chỉ', 'mái tôn', 'bức tường', 'tấm bạt', 'cốc nước', 'bóng đèn', 'sổ nợ', 'thưởng tết', 'việc nhẹ', 'đĩa cơm', 'chị hương', 'chị thơm', 'tờ khai', 'hai hai', 'tổng đài', 'nhà kho', 'màn hình', 'người thân', 'trình báo', 'hẹn tám', 'tám giờ', 'bảy giờ', 'bảy rưỡi', 'lượt ba', 'nghỉ trưa', 'làm xa', 'nợ sáu', 'mười ngày', 'mười nghìn', 'vừa khít', 'quãng đường', 'công an', 'trụ sở', 'cánh cổng', 'danh sách', 'văn phòng', 'phần trăm', 'dấu đỏ', 'bảo đảm', 'nhà nước', 'nhân viên', 'tài khoản', 'ghi chú', 'cuốn sổ', 'người lạ', 'điện thoại', 'anh quang', 'nằm viện', 'cơ may', 'tử tế', 'nói dối', 'chị loan', 'chị kế toán', 'kế toán', 'phòng kế toán', 'nhà ăn', 'phong bì', 'cầu thang', 'dấu chấm', 'khay cơm', 'thông cảm', 'ngân hàng', 'cùng làng', 'mái tôn', 'hàng xóm', 'chuyên cần', 'luật sư', 'đèn pin', 'nước mưa', 'con số', 'số lạ', 'rời nhóm', 'hồ sơ', 'nằm viện', 'chị ngân', 'chị thảo', 'chị hạnh', 'chị thơm', 'anh phong', 'nhà vệ sinh', 'vệ sinh', 'nhóm chat', 'đơn đôi', 'học phí', 'hai chị', 'chị em', 'mười bảy', 'hai mươi', 'thợ xây', 'xưởng may', 'tiền gốc', 'tiền lãi', 'tiền chung', 'tiền cọc', 'trạm xá', 'chủ hụi', 'bỏ trốn', 'bỏ chạy', 'hạ sốt', 'sinh viên', 'xe tải', 'tài khoản', 'thao tác', 'người đàn', 'đàn ông', 'đĩa cơm', 'trái tim', 'pháo hoa', 'căn phòng', 'dành dụm', 'triệu tám', 'cánh cửa', 'mái tóc', 'năm ngoái', 'đứa bé', 'đường dẫn', 'cả nhóm', 'ba lượt', 'lượt cuối', 'lượt hai', 'ngón tay'], THE: [] });
const TIENG = [['cham', 1, 'Thúy bấm gửi', -14], ['ting', 1, 'Thúy bấm gửi', -30], ['cham', 2, 'rồi mất hết', -18], ['tram', 2, 'Em gái chị', -18], ['tram', 3, 'hôm chị bưng', -20], ['rung', 4, 'Chín giờ tối', 1], ['tram', 4, 'Không thì mười', -18], ['cham', 5, 'Thúy đặt tay', -16], ['ting', 5, 'Thế là cô', -30], ['rung', 5, 'Mười giờ Quang', 1], ['sot_giay', 5, 'Hắn gạch cả'], ['sot_giay', 6, 'Nhưng lúc ký'], ['tram', 7, 'Nhưng cậu này', -18], ['sot_giay', 7, 'viết thêm tên'], ['cham', 8, 'cắt sợi chỉ', -18], ['sot_giay', 8, 'chị Loan là'], ['cham', 9, 'Hai chị em tát', -18], ['sot_giay', 10, 'gạch tên cậu'], ['cham', 10, 'uống một hơi', -22], ['rung', 11, 'Việc nhẹ làm', 1], ['cham', 11, 'rồi úp điện', -14], ['cham', 11, 'Chị Thảo đặt', -18]];
const khung = TAP.khung, HET = TAP.HET;
