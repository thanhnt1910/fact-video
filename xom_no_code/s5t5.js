// Trận sau, tập 5: Đống gạch. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const bepS5 = (t, u, nd, z = 1.1) => quay(960, 640, z + .06 * u, '<rect x="-400" y="-400" width="2800" height="1240" fill="#a57f5c"/>' + [...Array(24)].map((_, i) => p(`M${-380 + i * 120},-400V840`, 'none', '#8c6846', 6)).join('') + p('M-400,840H2400V1500H-400z', '#7c6250', L, 8) + hop(1300, 200, 300, 260, '#8fc0cf', 5, 10) + p('M1450,200V460M1300,330H1600', 'none', L, 7) + hop(120, 620, 420, 240, '#6e4a28', 5, 9) + g('translate(330,600)', '<ellipse cx="0" cy="-60" rx="120" ry="24" fill="#8a9296" stroke="' + L + '" stroke-width="8"/>' + p('M-120,-60V20Q0,60 120,20V-60', '#7a8488', L, 8)) + nd) + nhan('#ffe3b4') + gocToi;
const LG = (t, u, d = {}, o = {}) => LO_(t, u, { lo: -.3, mieng: 0, nham: .15, nhin: [-.2, 0], ...d }, o);
const bangK5 = (L_, y = 170) => luoi + L_.map(([a, b, k, m = '#ffb8a6'], i) => lan_(k, hop(400, y + i * 170, 1120, 136, '#143240', 24, 8) + chu(460, y + 92 + i * 170, a, 62, KEM, 700) + chu(1460, y + 94 + i * 170, b, 76, m, 800, 'end'))).join('');
const HAI5 = (nen, t, u, d = {}, o = {}) => mat('haitho', nen, t, u, { lo: 0, mieng: .1, nhin: [.3, 0], ...d }, o);
const BONG5 = (t, x, y, d = {}, z = .82) => D('bong7', x, t, { tayT: [-40, -112], tayP: [40, -112], gT: 1, gP: -1, vat: vienGach(0, -124, .46) }, d, z, y);
const nangGian = (t, u) => congTrinh(t, u, hop(680, 830, 760, 34, '#b98a4e', 4, 9) + p('M760,864V1030M1360,864V1030', 'none', '#b98a4e', 26) + THO('haitho', 1050, t, { tayT: [-120, -150 + 22 * Math.sin(t * 2.2)], gT: 1, vat: vienGach(-128, -168 + 22 * Math.sin(t * 2.2), .34) }, { xoay: -.5, nhin: [-.6, .1], mieng: -.2 }, 1.02, 830), { z: 1.12 });
const DOI_ = [[/^(Lúc ấy anh|Phú cúi đầu|Hải hỏi anh|Anh lấy tiền|Phú đáp nhà|Anh Tư biết)/, 'nganhang'], [/^(Bống không khóc|Người lái xe)/, 'que'], [/^(Anh ta lau|Phú bảo chú|Long cười Em|Rồi anh ta|Thứ hai không|Lưng Phú lạnh)/, 'hem15'], [/^(Mẹ hỏi con|Con bé bảo$)/, 'cabinn']];
const DEM_ = /^(Câu ấy không|Bà ngoại bảo|Phú nằm một|Ba người nằm|Bảy vốn hay)/;
const CANH = [
// 1
[1, 'Sáng thứ sáu', (t, u) => quay(960, 680, 1.06 + .05 * u, que(t, xeTaiGach(tron(760, 1180, em(kep(u * 1.6))), 1000, 0, 400 * em(kep(u * 1.6)), 1.02) + chongG(330, 1000, 8, .85))) + gocToi],
[1, 'Hai người đàn', (t, u) => quay(960, 680, 1.08 + .05 * u, que(t, xeTaiGach(1180, 1000, 1 + Math.floor(3 * u), 0, 1.02) + chongG(330, 1000, 7 - Math.floor(3 * u), .85) + D('laixe5', 760, t, { tayT: [-48, -112], tayP: [48, -112], gT: 1, gP: -1, vat: vienGach(0, -124, .5) }, { xoay: .4, nhin: [.5, 0] }, 1.1, 1020))) + gocToi],
[1, 'Chồng gạch ấy', (t, u) => anhGach(t, u, { gio: '17:20' })],
[1, 'Bống không khóc', (t, u) => mat('bong7', 'bepque', t, u, { lo: .7, mieng: .2, nhin: [.5, .1], nham: .02 }, { x: 900, z: 1.46 })],
[1, 'Con bé chỉ', (t, u) => quay(1020, 700, 1.26 + .06 * u, que(t, xeTaiGach(1420, 1000, 5, 0, 1.02) + BONG5(t, 820, 1010, { xoay: .3, lo: .5, mieng: .3, nhin: [.5, -.3] }, .8))) + gocToi],
[1, 'Người lái xe', (t, u) => mat('laixe5', 'bepque', t, u, { lo: .7, mieng: -.1, noi: .5 * tieng_(t), nhin: [-.2, .5] }, { x: 1040, z: 1.42 })],
[1, 'Hạnh cầm ba', (t, u) => HA(t, u, { lo: .8, mieng: .1, nhin: [.1, .5], nham: .2 }, { x: 900, z: 1.42 })],
[1, 'Chị tưởng số', (t, u) => man(t, 'luc', giaoDien('09:12', 'Ngân hàng', '#1f7a56', bong(-206, -240, 412, ['Đã gửi cho Phú'], '#d7efe0', '#1f7a56', noi(u, .02, .12), 42) + lan_(noi(u, .1, .25), tien(-70, '3.000.000 đ', '#1f7a56', 60)) + lan_(noi(u, .4, .55), bong(-206, 30, 412, ['Cho chú Hải mổ chân'], '#fff3cf', '#6b5420', 1, 38))), { z: 1.12 + .05 * u })],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Phú thua cá')), 1],
[2, 'Phú thua cá', (t, u) => bangK5([['Nợ tổ thợ', '36 triệu', 1], ['Nợ Long', '36 triệu', H(t, 2, 'và nợ thêm', .3)]], 330)],
[2, 'Hai hôm trước', (t, u) => soKy(t, u, 1, 1.0)],
// 2
[3, 'Lúc ấy anh', (t, u) => TU('congtrinh', t, u, { mu: '', lo: .8, mieng: .3, noi: .4 * dang(t, 3, 'tiền dính nước', 'Phú cúi đầu'), nhin: [.2, 0] }, { x: 880, z: 1.44 })],
[3, 'Phú cúi đầu', (t, u) => PH('congtrinh', t, u, { mu: '', lo: 1.1, mieng: .1, noi: .4 * tieng_(t), nhin: [0, .7] }, { x: 1040, z: 1.44 })],
[3, 'Hải hỏi anh', (t, u) => HAI5('congtrinh', t, u, { lo: -.6, mieng: .3, noi: .6 * dang(t, 3, 'anh mượn làm', 'Phú im'), nham: 0 }, { x: 860, z: 1.42 })],
[3, 'Anh lấy tiền', (t, u) => HAI5('congtrinh', t, u, { lo: .9, mieng: .4, noi: .8 * tieng_(t), nham: 0, nhin: [.4, 0] }, { x: 900, z: 1.62 })],
[3, 'Phú đáp nhà', (t, u) => PH('congtrinh', t, u, { mu: '', lo: .9, mieng: 0, noi: .4 * tieng_(t), nhin: [-.6, .3] }, { x: 1040, z: 1.48 })],
[3, 'Anh nói được', (t, u) => haiSo(t, 1, 'nói ra', '“nhà có việc”', H(t, 3, 'Nửa kia anh', .3), 'giữ lại', '“cá độ”', '#ffd36a', '#ffb8a6')],
[3, 'Vì nói ra', (t, u) => PD(t, u, { lo: .9, mieng: .3, nhin: [.3, .3] }, { z: 1.44 })],
[3, 'Anh Tư biết', (t, u) => TU('congtrinh', t, u, { mu: '', lo: .4, mieng: .1, noi: .4 * dang(t, 3, 'thứ sáu con', ''), nhin: [.2, .1], nham: .15 }, { z: 1.46 })],
// 3
[4, 'Phòng trọ của', (t, u) => haiChieu(t, u, H(t, 4, 'Tối ấy Hải', 1.4))],
[4, 'Ba người nằm', (t, u) => nguN('phu', t, u, { lo: .9, mieng: .3, mi: .1, nhin: [-.2, -.3] }, { chan: '#5f7f86', so: 0, lat: 1, x: 1080, cx: 1000, them: ['#8a6a5a', '#6f7a55', '#6a6a8a'].map((c, i) => p(`M${-140 + i * 330},830Q${-110 + i * 330},${640 - 4 * Math.sin(t * 1.5 + i)} ${60 + i * 330},660T${230 + i * 330},830z`, c, L, 9)).join('') })],
[4, 'Ở giữa là', (t, u) => haiChieu(t, u, 1, 1.1)],
[4, 'Bảy vốn hay', (t, u) => mat('baytho', 'trotho', t, u, { lo: .9, mieng: .2, noi: .5 * dang(t, 4, 'Anh Phú lúc', 'Phú không trả'), nhin: [.4, 0], nham: .05 }, { x: 860, z: 1.44 })],
[4, 'Phú không trả', (t, u) => PD(t, u, { lo: 1.2, mieng: .3, nham: 0, nhin: [-.3, -.2] }, { z: 1.46 })],
[4, 'Mười lăm năm', (t, u) => phongTho(t, u, ngoi('phu', 1240, t, { dau: { lo: 1.1, mieng: .4, nhin: [-.5, .4] } }, 1.2), { toi: 1, z: 1.14 })],
[4, 'anh thấy người', (t, u) => banGo('#3d4c50', '#334145') + hop(420, 380, 1080, 330, '#d9d2bf', 90, 12) + g(`translate(${tron(1180, 960, em(kep(u * 1.8)))},${tron(820, 690, em(kep(u * 1.8)))}) rotate(-5)`, hop(-190, -110, 380, 220, '#6e4a28', 16, 10) + p('M-150,-20H150', 'none', '#4d3118', 6) + hop(90, -34, 60, 44, '#9c7040', 8, 7)) + hop(420, 330, 1080, 260, '#e6e0cf', 90, 12) + gocToi],
// 4
[5, 'Sáng thứ năm', (t, u) => quanSang(t, u, D('phu', 760, t, { tayT: [-14, -80], tayP: [18, -80], gT: 1, gP: -1 }, { xoay: .4, nhin: [.6, 0], lo: .9, mieng: .2 }, 1.2, 1010) + D('long', 1250, t, { tayT: [-110 + 30 * Math.sin(t * 2.4), -70], gT: 1 }, { xoay: -.2, nhin: [-.1, .7], mieng: .1 }, 1.2, 1010))],
[5, 'Long không đẩy', (t, u) => banNho5(t, u)],
[5, 'Anh ta lau', (t, u) => lauBanN((a, b, c, d) => quanLong(a, b, c, { tv: 0, ...d }), 'long', t, u, { mieng: 0, lo: -.2, noi: .4 * dang(t, 5, 'Ba mươi sáu', 'Phú bảo') }, { z: 1.16 })],
[5, 'Phú bảo chú', (t, u) => PH('quannuoc', t, u, { lo: 1.1, mieng: 0, noi: .6 * tieng_(t), nhin: [.3, 0] }, { x: 880, z: 1.44 })],
[5, 'Long cười Em', (t, u) => LG(t, u, { mieng: -.7, noi: .5 * tieng_(t), nham: .1 }, { x: 1000, z: 1.48 })],
[5, 'Rồi anh ta', (t, u) => LG(t, u, { mieng: -.5, noi: .4 * dang(t, 5, 'Quê anh có', 'Hôm nọ anh'), nhin: [0, 0], nham: 0 }, { z: 1.62 })],
[5, 'Hôm nọ anh', (t, u) => anhGach(t, u, { gio: '17:20' })],
[5, 'Thứ hai không', (t, u) => LG(t, u, { mieng: -.2, noi: .5 * tieng_(t), nhin: [-.3, 0], nham: 0 }, { x: 1000, z: 1.7 })],
[5, 'Tấm ảnh ấy', (t, u) => sanGach(t, u, D('bong7', 1300, t, { tayT: [-110, -178], gT: 1 }, { xoay: -.4, nhin: [-.5, -.2], mieng: -.9 }, .82, 1010) + '<rect x="-400" y="-400" width="2800" height="2000" fill="#0f1a2c" opacity="' + f1(.5 * H(t, 5, 'Lưng Phú lạnh', .8) * 10) / 10 + '"/>', { h: 10, z: 1.3, x: 1120, y: 740 })],
[5, 'Lưng Phú lạnh', (t, u) => PH('quannuoc', t, u, { lo: 1.4, mieng: .5, nham: 0, mohoi: 1, nhin: [.2, 0] }, { z: 1.52 })],
// 5
[6, 'Trưa đó anh', (t, u) => congTrinh(t, u, THO('phu', 960, t, { tayP: [52, -226], gP: -1, vat: g('translate(56,-240) rotate(-10)', hop(-17, -34, 34, 68, '#1b2a33', 6, 5)) }, { lo: .9, mieng: .1, noi: .5 * dang(t, 6, 'Em bán chồng', 'Hạnh hỏi'), nhin: [-.4, .1] }, 1.4, 1050), { z: 1.14 })],
[6, 'Hạnh hỏi có', (t, u) => HA(t, u, { lo: .7, mieng: .1, noi: .5 * tieng_(t), nhin: [.2, 0], nham: 0 }, { x: 900, z: 1.44 })],
[6, 'Anh không dám', (t, u) => PH('congtrinh', t, u, { lo: .9, mieng: .1, nhin: [.7 * Math.sin(t * 1.6), -.2] }, { x: 960, z: 1.42 })],
[6, 'thấy Hải đang', (t, u) => nangGian(t, u)],
[6, 'Thế là anh', (t, u) => PH('congtrinh', t, u, { lo: .7, mieng: .1, noi: .6 * tieng_(t), nhin: [.5, -.4] }, { x: 1000, z: 1.54 })],
[6, 'Hạnh kêu lên', (t, u) => HA(t, u, { lo: 1.3, mieng: .6, nham: 0, nhin: [0, -.1], noi: .5 * dang(t, 6, 'chú ấy có', 'Phú bảo đau') }, { x: 960, z: 1.5 })],
[6, 'Phú bảo đau', (t, u) => PH('congtrinh', t, u, { lo: 1.2, mieng: .4, nham: .5, nhin: [0, .5] }, { z: 1.56 })],
[6, 'Cúp máy anh', (t, u) => nangGian(t, u)],
// 6
[7, 'Trưa thứ sáu', (t, u) => man(t, 'luc', giaoDien('11:40', 'Ngân hàng', '#1f7a56', bong(-206, -240, 412, ['Hạnh gửi cho bạn'], '#d7efe0', '#1f7a56', noi(u, .02, .12), 42) + lan_(noi(u, .1, .25), tien(-70, '3.000.000 đ', '#1f7a56', 60))), { z: 1.12 + .05 * u })],
[7, 'Hơn hai nghìn', (t, u) => sanGach(t, u, '<rect x="560" y="480" width="0" height="0"/>', { h: 0, z: 1.2, x: 960, y: 760 })],
[7, 'Phú định đưa', (t, u) => PH('trotho', t, u, { lo: .8, mieng: .1, nhin: [.1, .5] }, { x: 900, z: 1.42 })],
[7, 'Nhưng học phí', (t, u) => bangK5([['Học phí con anh Tư', '9 triệu', 1], ['Tiền bán gạch', '3 triệu', H(t, 7, 'Ba triệu thì', .3), '#ffd36a']], 330)],
[7, 'Và cái đầu', (t, u) => luoi + [['3', 'Và cái đầu'], ['6', 'thành sáu'], ['12', 'thành mười hai']].map(([s, c], i) => lan_(i ? H(t, 7, c, .3) : 1, chuTo(s, 440 + i * 520, 520, 220, i === 2 ? '#8fd6a8' : '#ffd36a')) + (i ? lan_(H(t, 7, c, .3), p(`M${570 + (i - 1) * 520},470h170m-40,-40l42,40l-42,40`, 'none', KEM, 14)) : '')).join('')],
[7, 'Chỉ cần thắng', (t, u) => PD(t, u, { lo: .1, mieng: -.2, nham: 0, nhin: [.2, -.2] }, { z: 1.5 })],
[7, 'Hồi trước ba', (t, u) => soLong(t, u, 'Phú', [['tối thứ bảy', '3.000.000', noi(u, .1, .3)]], {})],
[7, 'Giờ ba triệu', (t, u) => luoi + g('translate(960,700) scale(1.05)', nhaNho5(t, u))],
[7, 'Trận thứ nhất', (t, u) => tvTo(t, u, { ts: '0 – 1', ph: 90 })],
[7, 'Không có trận', (t, u) => quanLong(t, u, NGHE('phu', 960, t, { tayT: [-20, -60], tayP: [20, -60] }, { lo: 1.3, mieng: .4, nhin: [0, .7] }, 1.35, 970), { tv: 0, z: 1.2 })],
[7, 'Khi Phú về', (t, u) => phongTho(t, u, ngoi('tu', 900, t, { tayT: [-40, -100], tayP: [40, -100], gT: 1, gP: -1, vat: g('translate(0,-110) scale(.34)', xap(0, 0, 6, M5, '', 1)), dau: { nhin: [0, .7], lo: .3, mieng: .1 } }, 1.3), { z: 1.16 })],
[7, 'Chiếc xe máy', (t, u) => quay(960, 640, 1.1 + .05 * u, '<rect x="-400" y="-400" width="2800" height="1240" fill="#3c4a56"/>' + hop(1180, 160, 420, 690, '#5a4632', 4, 12) + p('M-400,850H2400V1500H-400z', '#4a4a50', L, 8) + '<ellipse cx="660" cy="930" rx="60" ry="14" fill="#2c2c33"/><ellipse cx="820" cy="960" rx="90" ry="16" fill="#2c2c33"/>' + p('M480,900H1000', 'none', '#8a8f94', 6, 'stroke-dasharray="26 22"') + chiaXe(1310, 420, .0001)) + gocToi],
[7, 'Anh Tư bảo', (t, u) => TU('trotho', t, u, { lo: .5, mieng: 0, noi: .4 * dang(t, 7, 'tao nộp cho', 'Câu ấy không'), nhin: [.2, 0], nham: .2 }, { x: 880, z: 1.46 })],
[7, 'Câu ấy không', (t, u) => PH('trotho', t, u, { lo: 1.4, mieng: .5, nhin: [-.2, .4], mi: .4 }, { x: 1000, z: 1.48 })],
// 7
[8, 'Trưa thứ bảy', (t, u) => bepS5(t, u, D('hanh', 900, t, { tayP: [52, -226], gP: -1, vat: g('translate(56,-240) rotate(-10)', hop(-17, -34, 34, 68, '#1b2a33', 6, 5)) }, { lo: .4, mieng: -.1, nhin: [.2, 0] }, 1.25, 1010))],
[8, 'Hải nghe máy', (t, u) => HAI5('trotho', t, u, { mieng: -.7, noi: .5 * dang(t, 8, 'Chị Hạnh à', 'Chị hỏi chú'), lo: -.1 }, { x: 860, z: 1.42 })],
[8, 'Chị hỏi chú', (t, u) => HA(t, u, { lo: .8, mieng: .1, noi: .5 * tieng_(t), nhin: [.2, 0], nham: 0 }, { x: 1000, z: 1.44 })],
[8, 'Hải ngơ ngác', (t, u) => HAI5('trotho', t, u, { lo: .8, mieng: .1, nham: 0, noi: .5 * dang(t, 8, 'Em có mổ', 'Đầu bên kia') }, { x: 880, z: 1.48 })],
[8, 'Đầu bên kia', (t, u) => HA(t, u, { lo: 1.3, mieng: .4, nham: 0, nhin: [-.2, .1] }, { z: 1.46 + .12 * u })],
[8, 'Hải nghe thấy', (t, u) => bepS5(t, u, [0, 1, 2].map(i => `<circle cx="${290 + i * 44}" cy="${f1(500 - ((t * 60 + i * 50) % 160))}" r="${26 + i * 6}" fill="#fff" opacity="${.22 * (1 - H(t, 8, 'tắt bếp', .6))}"/>`).join('') + D('hanh', 760, t, { tayT: [-120, -90], gT: 1 }, { xoay: -.3, lo: 1.1, mieng: .3, nhin: [-.4, .3] }, 1.2, 1010), 1.16)],
[8, 'Hạnh không khóc', (t, u) => HA(t, u, { lo: .6, mieng: .2, nham: 0, noi: .5 * tieng_(t), nhin: [0, 0] }, { x: 1000, z: 1.52 })],
[8, 'Anh ấy có', (t, u) => luoi + [['làm thêm buổi tối?', 1], ['nợ tiền các chú?', noi(u, .1, .2)], ['bao nhiêu?', H(t, 8, 'Bao nhiêu hả', .3)]].map(([s, k], i) => lan_(k, chu(960, 260 + i * 200, s, 104, i === 2 ? '#ffb8a6' : KEM, 800, 'middle'))).join('')],
[8, 'Hải nhìn sang', (t, u) => phongTho(t, u, ngoi('haitho', 640, t, { tayP: [120, -120], gP: -1, vat: g('translate(132,-130) rotate(8)', hop(-20, -40, 40, 80, '#1b2a33', 6, 5)), dau: { xoay: .4, lo: 1, mieng: .3, nhin: [.6, 0] } }, 1.25) + ngoi('tu', 1220, t, { tayT: [-110, -110], gT: 1, dau: { xoay: -.4, lo: .6, mieng: .2, nhin: [-.6, .2] } }, 1.25), { z: 1.14, ngay: 1 })],
[8, 'Anh Tư cầm', (t, u) => TU('trotho', t, u, { lo: .8, mieng: .1, noi: .5 * tieng_(t), nhin: [.1, .3] }, { z: 1.46 })],
[8, 'Từ cốc nước', (t, u) => banGo('#8f6a45', '#775637') + mia(960, 760, 2.2, 1, 1) + gocToi],
// 8
[9, 'Đêm ấy Hạnh', (t, u) => man(t, 'toi', nhanTin('23:05', 'Phú', '#2f7a78', [['b', -270, ['Anh gửi hai triệu,', 'tiền làm thêm.'], 1], ['b', -110, ['Anh gửi tám triệu', 'nhé.'], noi(u, .25, .35)], ['b', 50, ['Anh làm thêm', 'buổi tối.'], noi(u, .55, .65)]]), { z: 1.14 + .05 * u })],
[9, 'Chị hiểu ra', (t, u) => HA(t, u, { lo: 1.2, mieng: .4, nhin: [0, .3], mi: Math.max(.3, chop(t)) }, { z: 1.48 })],
[9, 'nhiều viên gạch', (t, u) => sanGach(t, u, '<rect x="-400" y="-400" width="2800" height="2000" fill="#14233c" opacity=".6"/>', { h: 0, z: 1.16 })],
[9, 'Bà ngoại bảo', (t, u) => mat('ngoai5', 'bepque', t, u, { lo: .2, mieng: .4, noi: .5 * tieng_(t), nhin: [.4, .1] }, { x: 860, z: 1.42 })],
[9, 'Hạnh đáp con', (t, u) => HA(t, u, { lo: .3, mieng: .1, nham: 0, noi: .5 * tieng_(t), nhin: [-.4, 0] }, { x: 1040, z: 1.46 })],
[9, 'Sáng chủ nhật', (t, u) => matDuong(g(`translate(${tron(700, 1180, u)},990) scale(-1.05,1.05)`, xeKhach(0, 0, -700 * u)), u, 1.06)],
[9, 'Bống đeo cặp', (t, u) => quay(960, 640, 1.1 + .05 * u, '<rect x="-400" y="-400" width="2800" height="1700" fill="#c9b88f"/>' + hop(320, 130, 1280, 420, '#a9d2de', 36, 12) + p(`M320,470Q640,${400 + 20 * Math.sin(t)} 960,460T1600,440V514Q1600,550 1564,550H356Q320,550 320,514z`, '#7da35a', L, 6) + hop(260, 640, 1400, 700, '#5b7f94', 40, 11) + D('hanh', 760, t, {}, { xoay: .3, nhin: [.5, .3], lo: .4, mieng: .1 }, 1.1, 1130) + g('translate(1130,1130) scale(1)', nguoi('bong7', { tayT: [-34, -110], tayP: [34, -110], gT: 1, gP: -1, dau: { xoay: -.2, mieng: -.4, nhin: [-.4, -.1] } })) + g(`translate(1130,1010) rotate(${7})`, hop(-96, -80, 192, 150, '#d9483c', 26, 10) + p('M-96,-20H96', 'none', '#8f2a22', 7) + hop(-22, -36, 44, 32, '#ffd36a', 6, 6))) + gocToi],
[9, 'Mẹ hỏi con', (t, u) => HA(t, u, { lo: .3, mieng: -.2, noi: .4 * dang(t, 9, 'con mang gì', 'Con bé bảo'), nhin: [.4, .4] }, { x: 880, z: 1.42 })],
[9, 'Con bé bảo', (t, u) => mat('bong7', 'bepque', t, u, { lo: -.2, mieng: -.8, noi: .7 * tieng_(t), nhin: [-.2, -.3] }, { x: 1000, z: 1.46 })],
// 9
[10, 'Tối chủ nhật', (t, u) => quanLong(t, u, [[420, .9], [1240, .9], [1530, .9]].map(([x]) => gheNhua(x, 960)).join('') + NGHE('phu', 830, t, { tayT: [-26, -90], tayP: [30, -90] }, { lo: 1, mieng: .3, nhin: [0, .3] }, 1.2, 970), { z: 1.08, ts: '0 – 0', ph: 1 })],
[10, 'Long mở sổ', (t, u) => soLong(t, u, 'Phú', [['được chơi tới', '40 triệu', 1, '#1f7a56'], ['đã ghi', '36 triệu', H(t, 10, 'Anh mới dùng', .3), '#a33c2c'], ['còn', '4 triệu', H(t, 10, 'vẫn còn bốn', .3), '#1f7a56']], {})],
[10, 'Anh ta bảo', (t, u) => LG(t, u, { mieng: -.8, noi: .5 * tieng_(t), nham: .05, nhin: [-.2, 0] }, { x: 1040, z: 1.48 })],
[10, 'Phú biết là', (t, u) => PH('quannuoc', t, u, { lo: 1.2, mieng: .3, nham: .1, nhin: [.2, .5] }, { x: 900, z: 1.46 })],
[10, 'Anh nợ khắp', (t, u) => luoi + chuTo('TRẬN SAU', 960, 520, 220 + 12 * u, '#ffb8a6')],
[10, 'Vậy mà tay', (t, u) => soLong(t, u, 'Phú', [['còn', '4 triệu', 1, '#1f7a56'], ['chủ nhật', '', 1]], { but: [tron(1500, 860, em(kep(u * 1.3))), tron(900, 640, em(kep(u * 1.3)))] })],
[10, 'Anh mở miệng', (t, u) => PH('quannuoc', t, u, { lo: .9, mieng: .5, noi: .3 * tieng_(t), nham: 0, nhin: [.3, 0] }, { z: 1.56 })],
[10, 'Phía sau lưng', (t, u) => quanLong(t, u, NGHE('phu', 960, t, { tayP: [110, -110], gP: -1 }, { lo: 1, mieng: .3, nham: 0, nhin: [-.7, 0] }, 1.35, 970), { z: 1.24, tv: 0 })],
[10, 'Bố ơi Phú', (t, u) => mat('bong7', 'quannuoc', t, u, { lo: -.1, mieng: -.7, noi: .8 * dang(t, 10, 'Bố ơi Phú', 'Phú quay lại'), nhin: [0, -.1], nham: 0 }, { z: 1.44 })],
[10, 'Phú quay lại', (t, u) => PH('quannuoc', t, u, { xoay: -.5 * kep(u * 2), lo: 1.5, mieng: .7, nham: -.05, nhin: [-.6, .2] }, { z: 1.5 })],
[10, 'Bống đứng giữa', (t, u) => quanLong(t, u, BONG5(t, 960, 1000, { lo: .1, mieng: -.4, nhin: [.2, -.3] }, .92), { z: 1.36, tv: 0 })],
[10, 'Con bé bảo người', (t, u) => mat('bong7', 'quannuoc', t, u, { lo: .3, mieng: -.4, noi: .7 * tieng_(t), nhin: [0, -.2] }, { x: 980, z: 1.52 })],
[10, 'Sau lưng con', (t, u) => mat('hanh', 'quannuoc', t, u, { lo: 1, mieng: .4, nham: 0, nhin: [.1, .5] }, { x: 1000, z: 1.42 + .16 * u })],
];
const TAP = taoTap({ so: 5, ten: 'Đống gạch', tenTap: 'TRẬN SAU · TẬP 5', moTen: 'Phú thua cá', CANH, ket: ['TẬP CUỐI', 'TRẬN KHÔNG XEM'], GHEP2: ['thợ hồ', 'tiền công', 'chủ thầu', 'xe tải', 'nhà ngoại', 'chồng gạch', 'viên gạch', 'viên gạch đỏ', 'hai nghìn', 'ba triệu', 'ba mươi sáu', 'bốn mươi', 'chín triệu', 'mười hai', 'cá độ', 'quán nước', 'nước mía', 'thứ hai', 'thứ sáu', 'thứ năm', 'thứ bảy', 'chủ nhật', 'tập chân', 'học phí', 'phòng trọ', 'cái chiếu', 'nền nhà', 'gang tay', 'xếp hàng', 'dưới gối', 'lau bàn', 'mời khách', 'lạnh toát', 'giàn giáo', 'gãy chân', 'mổ gấp', 'lành lặn', 'bức tường', 'ngày công', 'dành dụm', 'xe máy', 'trách móc', 'bữa cơm', 'ngơ ngác', 'nồi cơm', 'tắt bếp', 'điện thoại', 'làm thêm', 'bà ngoại', 'chuyến xe', 'cặp sách', 'nặng trĩu', 'phút bù giờ', 'trận sau', 'tiếng dép', 'trẻ con', 'chữ ký'] });
const TIENG = [['tram', 1, 'Chị tưởng số', -19], ['ting', 1, 'Chị tưởng số', -21], ['sot_giay', 2, 'Hai hôm trước'], ['cham', 3, 'Anh lấy tiền', -15], ['tram', 5, 'Thứ hai không', -16], ['tram', 6, 'Phú bảo đau', -18], ['ting', 7, 'Trưa thứ sáu', -20], ['tram', 7, 'Trận thứ nhất', -17], ['tram', 8, 'Đầu bên kia', -17], ['sot_giay', 10, 'Long mở sổ'], ['tram', 10, 'Anh nợ khắp', -17], ['cham', 10, 'Phía sau lưng', -20]];
const khung = TAP.khung, HET = TAP.HET;
