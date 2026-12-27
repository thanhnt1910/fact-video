// Trận sau, tập 2: Thứ hai tính sổ. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const loLang = { lo: .9, mieng: .3 };
const longBan5 = (t, d = {}, x = 960) => D('long', x, t, { tayT: [-60, -70], tayP: [60, -70] }, { mieng: -.6, nhin: [0, .3], ...d }, 1.2, 1010) + banNho(x, 860, soNam(x, 858));
const demTien_5 = (t, u, n, c, { ch = '', k = 1 } = {}) => banGo('#8a6440', '#755233') + xap(700, 640, n) + lan_(k, chuTo(c, 1330, 480, 160, '#ffd36a') + (ch ? chu(1330, 590, ch, 56, KEM, 700, 'middle') : '')) + gocToi;
const ketQua = (t, u, L_, o = {}) => luoi + L_.map(([a, b, k, m = '#ffb8a6'], i) => lan_(k, hop(400, 170 + i * 170, 1120, 136, '#143240', 24, 8) + chu(460, 262 + i * 170, a, 62, KEM, 700) + chu(1460, 264 + i * 170, b, 76, m, 800, 'end'))).join('') + (o.them || '');
const mayDem = (t, u, z = 1.12) => quay(960, 640, z + .06 * u, '<rect x="-400" y="-400" width="2800" height="1240" fill="#4d4133"/>' + p('M-400,840H2400V1500H-400z', '#3d3229', L, 8) + hop(180, 170, 260, 240, '#16243a', 6, 11) + p('M310,170V410', 'none', L, 8) + `<circle cx="390" cy="230" r="26" fill="#ffe9bd"/>` + D('hanh', 860, t, { tayT: [40, -90 + 6 * Math.sin(t * 9)], tayP: [110, -90 - 6 * Math.sin(t * 9)] }, { xoay: .3, nhin: [.4, .6], lo: .3, mieng: .1 }, 1.25, 1010) + hop(760, 860, 560, 400, '#5a4330', 4, 9) + hop(720, 830, 640, 40, '#8a5c30', 6, 9) + p('M940,830V700H1160V640H1220V830H1150V740H1000V830z', '#2b3238', L, 8) + p(`M980,700V${800 + 14 * Math.sin(t * 26)}`, 'none', '#cfd8da', 7) + p('M1220,820Q1330,770 1420,830L1400,900Q1300,860 1210,850z', '#c98a5a', L, 7) + [0, 1, 2, 3, 4].map(i => hop(1470, 800 - i * 44, 260, 40, ['#c98a8a', '#8fb0b5', '#d9b45c'][i % 3], 8, 6)).join('')) + sangLen(1060, 660, 620, '#ffcf7e', .4) + gocToi;
const quanTrong = (t, u, d = {}) => quanLong(t, u, '<rect x="640" y="140" width="640" height="370" rx="14" fill="#0d1418"/>' + `<path d="M860,480 Q880,330 960,320 Q1040,330 1060,480z" fill="#26343a"/><circle cx="960" cy="300" r="52" fill="#26343a"/>` + NGHE('phu', 960, t, {}, { lo: .9, mieng: .3, nhin: [0, -.5], ...d }, 1.25, 960), { ts: '1 – 2', ph: 90, z: 1.14 }) + '<rect width="1920" height="1080" fill="#0a1420" opacity=".25"/>';
const phongKhuya = (t, u, nd, o = {}) => phongTho(t, u, ngoi('phu', 780, t, { dau: { lo: .9, mieng: .2, xoay: .3, nhin: [.5, .5], ...(o.d || {}) }, ...(o.o || {}) }, 1.22) + nd, { z: 1.16, toi: 0, ...o });
const DOI_ = [[/^(Họ ngồi cúi|Anh ta gọi|Người ngồi ghế|Đếm hai|triệu Đếm|Anh ta bảo|Lạ một|Long không bao|Cậu ta cũng|Long vẫn|Cậu kia|Long đáp thế|Phú không có$|Long quay sang|Trên em)/, 'hem15']];
const DEM_ = /^(Anh hỏi đủ|Phú bảo đủ)/;
const CANH = [
// 1
[1, 'Bảy giờ sáng', (t, u) => quanSang(t, u, boThu2(t), { z: 1.04 })],
[1, 'Không ai gọi', (t, u) => '<rect width="1920" height="1080" fill="#3f5a53"/>' + p('M0,760H1920V1080H0z', '#8a6440', L, 8) + [0, 1, 2, 3].map(i => mia(480 + i * 320, 800, 1.9, 0, 0)).join('') + gocToi],
[1, 'Họ ngồi cúi', (t, u) => baMat(t, u, ['hangca', 'thoson', 'giaohang'], { lo: .9, mieng: .3, nhin: [0, .6], xoay: 0 }, 'hem15')],
[1, 'Long ngồi ở', (t, u) => quanSang(t, u, longBan5(t), { z: 1.16 })],
[1, 'Anh ta gọi', (t, u) => LO_(t, u, { noi: .5 * tieng_(t), nhin: [-.4, .1] }, { x: 1040, z: 1.42 })],
[1, 'Ai được gọi', (t, u) => quanSang(t, u, longBan5(t, { xoay: -.3, nhin: [-.5, 0] }, 1240) + D('hangca', 700, t, { tayP: [130, -120], gP: -1, vat: g('translate(140,-130) scale(.45)', toTien(0, 0, -6, M5, '500.000', 1)) }, { xoay: .3, nhin: [.5, .2], ...loLang }, 1.18, 1010), { z: 1.14 })],
[1, 'Người ngồi ghế', (t, u) => PH('quannuoc', t, u, { lo: .8, mieng: .2, nhin: [-.3, .1] }, { z: 1.44 })],
[1, 'Trong túi anh', (t, u) => banGo('#7d858a', '#6c7479') + phongBiT(700, 480, 1.7, -4) + lan_(1, chanDung('bong7', 1330, 440, 210, { mieng: -.7 }, 'Bống')) + gocToi],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Tập trước Phú')), 1],
[2, 'Tập trước Phú', (t, u) => luoi + g('translate(560,560)', mong(0, 0, 0, 1.1)) + p(`M400,660L${400 + 320 * em(kep(u * 1.6))},${660 - 260 * em(kep(u * 1.6))}`, 'none', '#e8604c', 24) + quaBong(1330, 450, 170)],
[2, 'Anh thắng được', (t, u) => sanGach(t, u, '', { h: 6, z: 1.14 })],
[2, 'Rồi Long chủ', (t, u) => soLong(t, u, 'Phú', [['được chơi tới', '20 triệu', noi(u, .3, .45), '#a33c2c']], { but: [1080, 760] })],
[2, 'Chơi trước sáng', (t, u) => LO_(t, u, { mieng: -1, nham: .3 }, { z: 1.46 })],
// 2
[3, 'Trận đầu tiên', (t, u) => tvTo(t, u, { ts: '0 – 0', ph: 3 })],
[3, 'Trước đó Phú', (t, u) => banGo('#8a6440', '#755233') + xanh200(960 - 500 * em(kep(u)), 470, -4, 1.7) + chanDung('phu', 1440, 440, 200, { lo: .8, mieng: .3, nhin: [-.5, .1] }) + gocToi],
[3, 'Giờ anh chỉ', (t, u) => quanLong(t, u, longBan5(t, { xoay: -.3, nhin: [-.4, .2] }, 1200) + D('phu', 680, t, {}, { xoay: .4, nhin: [.6, 0], mieng: -.2, noi: .5 * tieng_(t) }, 1.2, 1010), { ts: '0 – 0', ph: 1, z: 1.12 })],
[3, 'Mọi lần anh', (t, u) => haiSo(t, 1, 'mọi lần', '300 nghìn', H(t, 3, 'ba triệu', .3), 'tối ấy', '3 triệu', KEM, '#ffd36a')],
[3, 'Nói xong chính', (t, u) => PH('quannuoc', t, u, { lo: 1, mieng: .1, nham: 0, nhin: [.3, .1] }, { z: 1.48 })],
[3, 'Ba triệu là', (t, u) => luoi + [...Array(7)].map((_, i) => lan_(noi(u, i * .06, .06 + i * .06), g(`translate(${360 + i * 200},380)`, `<circle r="58" fill="#ffb93f" stroke="${L}" stroke-width="8"/>` + [...Array(8)].map((_, j) => p('M0,-74V-94', 'none', '#ffb93f', 11, `transform="rotate(${j * 45})"`)).join('')))).join('') + chuTo('7 ngày nắng', 960, 680, 130, '#ffd36a')],
[3, 'Nhưng nó chỉ', (t, u) => soLong(t, u, 'Phú', [['thứ bảy', '3.000.000', noi(u, 0, .1)]], { but: [1180, 720] })],
[3, 'nên nghe nhẹ', (t, u) => tvTo(t, u, { ts: '2 – 0', ph: 90, vao: 0 })],
[3, 'Sáng thứ hai', (t, u) => demTien_5(t, u, 2 + Math.floor(kep(u * 1.3) * 5), '3 triệu', { ch: 'tiền thật' })],
[3, 'Phú không bỏ', (t, u) => PH('quannuoc', t, u, { lo: -.2, mieng: -1, nhin: [0, .5] }, { z: 1.46 })],
[3, 'Anh gửi về', (t, u) => ketQua(t, u, [['Gửi về cho vợ', '2 triệu', 1, '#8fd6a8'], ['Mời cả tổ ăn lẩu', '1 triệu', H(t, 3, 'Còn một triệu', .3), '#ffd36a']])],
[3, 'Bảy với Hải', (t, u) => phongTho(t, u, ngoi('baytho', 420, t, { tayP: [120, -96 + 26 * Math.sin(t * 3.4)], gP: -1, dau: { xoay: .3, mieng: -.9, nhin: [.4, .2] } }) + ngoi('phu', 960, t, { dau: { mieng: -1, lo: -.2 } }) + ngoi('haitho', 1500, t, { tayT: [-120, -96 + 26 * Math.sin(t * 3.4 + 2)], gT: 1, dau: { xoay: -.3, mieng: -.9, nhin: [-.4, .2] } }) + noiCanh(700, 960, .5, t), { z: 1.12 })],
[3, 'Anh Tư ăn', (t, u) => banGo('#5f8a74', '#557d69') + lyNuocBat(560, 560) + g(`translate(${tron(1700, 1200, em(kep(u * 1.5)))},520)`, toTien(0, 0, -5, '#6f9ccc', '100.000', 2)) + gocToi],
[3, 'Anh bảo tao', (t, u) => TU('trotho', t, u, { lo: .3, mieng: .2, noi: .5 * tieng_(t), nhin: [.2, 0] }, { z: 1.46 })],
// 3
[4, 'Cuối tuần kế', (t, u) => tvTo(t, u, { ts: '0 – 1', ph: 90 })],
[4, 'Thua trên giấy', (t, u) => soLong(t, u, 'Phú', [['thứ bảy', '−3.000.000', 1, '#a33c2c']], { but: [1180, 740] })],
[4, 'Anh chỉ thấy', (t, u) => PH('quannuoc', t, u, { lo: .5, mieng: .1, nhin: [.4, -.2] }, { x: 860, z: 1.42 })],
[4, 'Anh tính đặt', (t, u) => ketQua(t, u, [['Thứ bảy', '−3 triệu', 1], ['Chủ nhật, nếu thắng', '+5 triệu', noi(u, .15, .25), '#8fd6a8'], ['Còn dư', '2 triệu', H(t, 4, 'còn dư hai', .3), '#ffd36a']])],
[4, 'Đấy là lần', (t, u) => PH('quannuoc', t, u, { lo: .2, mieng: -.2, nhin: [.2, 0] }, { x: 1040, z: 1.4 })],
[4, 'Trận sau', (t, u) => luoi + chuTo('TRẬN SAU', 960, 540, 230 + 20 * u, '#ffd36a')],
[4, 'Tối chủ nhật đội', (t, u) => tvTo(t, u, { ts: '1 – 0', ph: 61 })],
[4, 'Phút tám mươi', (t, u) => tvTo(t, u, t > T_(4, 'Phút tám mươi bảy') ? { ts: '1 – 2', ph: 87 } : { ts: '1 – 1', ph: 80 })],
[4, 'Ti vi tắt', (t, u) => quanLong(t, u, '<rect x="640" y="140" width="640" height="370" rx="14" fill="#0d1418"/>' + gheNhua(330, 970) + DIBO('baytho', 1240 + 90 * u, t, {}, { lo: .4, mieng: .1 }, 1.05, 1000) + DIBO('haitho', 1520 + 90 * u, t + .4, {}, { lo: .4, mieng: .1 }, 1.05, 1000) + NGHE('phu', 760, t, {}, { lo: .9, mieng: .3 }), { z: 1.06 })],
[4, 'Phú ngồi lại', (t, u) => quanTrong(t, u)],
[4, 'Hai tối tám', (t, u) => luoi + chu(960, 330, 'hai buổi tối', 66, KEM, 700, 'middle') + chuTo('−8 triệu', 960, 580, 220, '#ffb8a6')],
// 4
[5, 'Hôm sau là', (t, u) => congTrinh(t, u, THO('tu', 480, t, {}, { lo: 0 }) + THO('baytho', 800, t + 1, {}, { mieng: -.5 }) + THO('haitho', 1120, t + 2, {}, { mieng: -.5 }) + THO('phu', 1440, t + 3, {}, { lo: .7, mieng: .2, nhin: [0, .5] }), { z: 1.06 })],
[5, 'Phần của Phú', (t, u) => luoi + chu(960, 300, 'lương tháng chín của Phú', 62, KEM, 700, 'middle') + chuTo('11,7 triệu', 960, 540, 200, '#ffd36a')],
[5, 'Mọi tháng anh', (t, u) => ketQua(t, u, [['Gửi về quê', '8 triệu', 1, '#8fd6a8'], ['Giữ lại để ăn', '3,7 triệu', H(t, 5, 'giữ lại một', .3), KEM]])],
[5, 'Bảy giờ kém', (t, u) => quanSang(t, u, boThu2(t), { z: 1.14, x: 1300 })],
[5, 'Tới lượt anh', (t, u) => demTien_5(t, u, 3 + Math.floor(kep(u * 1.1) * 10), '8 triệu')],
[5, 'Đếm hai lần', (t, u) => PH('quannuoc', t, u, { lo: 1, mieng: .3, nhin: [0, .7] }, { z: 1.46 })],
[5, 'Long nhận tiền', (t, u) => soLong(t, u, 'Phú', [['hai trận', '8.000.000', 1]], { but: [tron(480, 1400, em(kep(u * 1.7))), 440] }) + g(`rotate(-1.4 960 470)`, p(`M440,384H${440 + 1040 * em(kep(u * 1.7))}`, 'none', '#d3392c', 11, 'stroke-linecap="round"'))],
[5, 'Anh ta bảo', (t, u) => LO_(t, u, { mieng: -.8, noi: .5 * tieng_(t), nhin: [-.3, 0] }, { x: 1060, z: 1.44 })],
[5, 'Lạ một điều', (t, u) => PH('quannuoc', t, u, { lo: .2, mieng: -.4, nhin: [.3, 0] }, { x: 860, z: 1.44 })],
[5, 'Trưa anh gửi', (t, u) => man(t, 'luc', giaoDien('12:10', 'Ngân hàng', '#1f7a56', bong(-206, -240, 412, ['Đã gửi cho Hạnh'], '#d7efe0', '#1f7a56', noi(u, .05, .2), 42) + lan_(noi(u, .2, .35), tien(-70, '2.000.000 đ', '#1f7a56', 60))), { z: 1.12 + .05 * u })],
[5, 'Anh nhắn chủ', (t, u) => man(t, 'cam', nhanTin('12:12', 'Hạnh', '#c98a5a', [['a', -270, ['Chủ thầu đang kẹt.'], noi(u, 0, .1)], ['a', -170, ['Tháng này trả trước', 'một ít.'], noi(u, .2, .35)]]), { z: 1.14 + .05 * u })],
// 5
[6, 'Hạnh không trách', (t, u) => HA(t, u, { lo: .7, mieng: .1, noi: .4 * dang(t, 6, 'thế anh có', 'Rồi chị'), nhin: [.1, .1] }, { x: 860, z: 1.42 })],
[6, 'Rồi chị nhận', (t, u) => mayDem(t, u)],
[6, 'Mỗi cái áo', (t, u) => luoi + chu(620, 330, 'một cái áo', 60, KEM, 700, 'middle') + chuTo('4 nghìn', 620, 500, 130, '#ffd36a') + lan_(H(t, 6, 'hai trăm cái', .3), chu(1320, 330, 'may thêm', 60, KEM, 700, 'middle') + chuTo('200 cái', 1320, 500, 130, '#8fd6a8'))],
[6, 'Bống thì đang', (t, u) => sanGach(t, u, g('translate(520,1010) rotate(8)', '') + g('translate(480,1000)', nguoiNgoiVe(t)), { h: 6, z: 1.14, x: 760, y: 760 })],
[6, 'Một ô là', (t, u) => nhaPhan(t, u, H(t, 6, 'Một ô là', .4) + H(t, 6, 'chỗ học của', .4))],
[6, 'Ô to nhất', (t, u) => nhaPhan(t, u, 2 + noi(u, .1, .4), 1.14)],
[6, 'Nó gọi điện', (t, u) => mat('bong7', 'bepque', t, u, { lo: -.2, mieng: -.7, noi: .7 * dang(t, 6, 'bố ơi phòng', 'Phú bảo'), nhin: [.1, -.1] }, { z: 1.42 })],
[6, 'Phú bảo có', (t, u) => PH('trotho', t, u, { lo: .3, mieng: -.6, noi: .4 * dang(t, 6, 'có chứ', 'Tắt máy'), nhin: [0, .3] }, { z: 1.44 })],
[6, 'Tắt máy xong', (t, u) => man(t, 'toi', giaoDien('21:05', 'Lịch thi đấu', '#2f4a45', [['19:30', 'ĐỎ – TRẮNG'], ['21:45', 'XANH – VÀNG'], ['23:00', 'TÍM – CAM']].map(([a, b], i) => hop(-206, -270 + i * 130, 412, 108, i === 1 ? '#ffe9bd' : '#e6ebe8', 16) + chu(-186, -226 + i * 130, a, 28, '#a33c2c', 800) + chu(-186, -186 + i * 130, b, 36, DEN, 800)).join('')), { z: 1.14 + .05 * u, nen: '#f3f6f7' })],
[6, 'Anh nghĩ chỉ', (t, u) => PD(t, u, { lo: .5, mieng: 0 }, { z: 1.42 })],
// 6
[7, 'Nhưng tháng mười', (t, u) => tvTo(t, u, { ts: '0 – 2', ph: 88 })],
[7, 'Thắng một trận', (t, u) => luoi + [[520, 90, 1], [960, 150, 0], [1400, 150, 0]].map(([x, r, ok], i) => lan_(noi(u, i * .18, .1 + i * .18), `<circle cx="${x}" cy="450" r="${r}" fill="${ok ? '#2a7a54' : '#a33c2c'}" stroke="${L}" stroke-width="9"/>` + (ok ? p(`M${x - 38},454l28,30l54,-64`, 'none', '#fff', 18) : p(`M${x - 56},394l112,112m0,-112l-112,112`, 'none', '#fff', 26)))).join('')],
[7, 'Tuần đầu anh', (t, u) => ketQua(t, u, [['Tuần thứ nhất', '−3 triệu', 1], ['Tuần thứ hai', '−4 triệu', H(t, 7, 'Tuần thứ hai', .3)], ['Tuần thứ ba', '−5 triệu', H(t, 7, 'Tuần thứ ba', .3)]])],
[7, 'Cứ thua là', (t, u) => PH('quannuoc', t, u, { lo: .8, mieng: .3, nham: .05, nhin: [.2, -.2] }, { z: 1.5 })],
[7, 'Hết lương rồi', (t, u) => quanSang(t, u, longBan5(t, { xoay: -.3, nhin: [-.4, 0] }, 1220) + D('phu', 700, t, { tayT: [-30, -80], tayP: [30, -80], gT: 1, gP: -1 }, { xoay: .3, nhin: [.5, .3], ...loLang }, 1.2, 1010), { z: 1.12 })],
[7, 'Long không bao', (t, u) => LO_(t, u, { mieng: -.9, nham: .28, noi: .4 * dang(t, 7, 'chỗ anh em', 'Chỉ có điều'), nhin: [-.2, .1] }, { x: 1060, z: 1.42 })],
[7, 'Chỉ có điều', (t, u) => soLong(t, u, 'Phú', [['ba tuần', '12.000.000', 1], ['tiền chờ', '1.000.000', H(t, 7, 'Một triệu tiền', .3), '#a33c2c'], ['tiền chờ', '1.000.000', H(t, 7, 'Khất hai lần', .3), '#a33c2c']], { but: [760, 840] })],
[7, 'Phú cộng lại', (t, u) => luoi + chanDung('phu', 470, 450, 190, { lo: 1.2, mieng: .5, nham: .05 }, 'Phú') + chuTo('14 triệu', 1250, 520, 200, '#ffb8a6')],
// 7
[8, 'Sáng ấy ngồi', (t, u) => quanSang(t, u, NGHE('giaohang', 660, t, {}, { ...loLang, nhin: [.2, .5] }, 1.25, 960) + g('translate(800,985)', muXe5(0, 0, .8)) + NGHE('phu', 1240, t, {}, { ...loLang, xoay: -.2, nhin: [-.5, 0] }, 1.25, 960), { z: 1.16 })],
[8, 'Cậu ta cũng', (t, u) => GH(t, u, { noi: .4 * tieng_(t) }, { z: 1.42 })],
[8, 'Long vẫn cười', (t, u) => LO_(t, u, { mieng: -.9, nham: .3, noi: .5 * dang(t, 8, 'xe em để', 'Cậu kia'), nhin: [-.4, 0] }, { x: 1060, z: 1.42 })],
[8, 'Cậu kia bảo', (t, u) => GH(t, u, { lo: 1.3, noi: .6 * tieng_(t), nham: .03 }, { x: 860, z: 1.46 })],
[8, 'Long đáp thế', (t, u) => LO_(t, u, { mieng: -.5, nham: .35, noi: .5 * tieng_(t), nhin: [-.3, .1] }, { z: 1.54 })],
[8, 'Cậu giao hàng đặt', (t, u) => soLong(t, u, 'Cậu giao hàng', [['còn thiếu', '6.500.000', 1, '#a33c2c']], {}) + chiaXe(tron(1650, 1000, em(kep(u * 1.7))), tron(980, 640, em(kep(u * 1.7))), 1.5, tron(40, -14, em(kep(u * 1.7))))],
[8, 'Rồi cậu đi', (t, u) => phoDung(t, 5200 + 50 * t, GIO.ngay, DIBO('giaohang', 940, t, { tayT: [-20, -66], tayP: [24, -66], gT: 1, gP: -1, vat: muXe5(2, -66, .5) }, { lo: 1, mieng: .4, nhin: [.2, .6] }, 1.2, 985), u, 1.18)],
[8, 'Phú không có', (t, u) => PH('quannuoc', t, u, { lo: .9, mieng: .2, nhin: [-.4, .1] }, { z: 1.44 })],
[8, 'Long quay sang', (t, u) => LO_(t, u, { xoay: -.3, mieng: -.6, nham: .3, noi: .5 * dang(t, 8, 'Anh Phú còn', ''), nhin: [-.6, .1] }, { x: 1120, z: 1.52 })],
// 8
[9, 'Chiều thứ sáu', (t, u) => congTrinh(t, u, THO('chuthau', 720, t, { tayP: [136, -120], gP: -1, vat: phongBiT(150, -120, .42, -6) }, { mu: '#f1f1ec', xoay: .3, nhin: [.5, 0], mieng: -.2 }) + THO('phu', 1200, t, { tayT: [-110, -110], gT: 1 }, { xoay: -.3, nhin: [-.5, .3], mieng: .1, lo: .6 }), { z: 1.12 })],
[9, 'Tiền công tháng', (t, u) => banGo('#8f6a45', '#775637') + phongBi(600, 500, 1.4, 1) + chuTo('36 triệu', 1330, 460, 170, '#ffd36a') + lan_(H(t, 9, 'sáng thứ hai', .3), chu(1330, 590, 'sáng thứ hai phát', 62, KEM, 700, 'middle')) + gocToi],
[9, 'Vừa ra khỏi', (t, u) => man(t, 'cam', nhanTin('17:42', 'Long', '#2f4a45', [['b', -280, ['Sáng mai anh tất toán', 'giúp em 14 triệu nhé.'], H(t, 9, 'sáng mai anh', .3) || 1], ['b', -140, ['Trên em, người ta', 'cũng đang hỏi.'], H(t, 9, 'Trên em người', .3)]]), { z: 1.14 + .05 * u })],
[9, 'Trên em người', (t, u) => LO_(t, u, { lo: .3, mieng: .1, nham: .1, nhin: [0, .5] }, { x: 1000, z: 1.44 })],
[9, 'Rồi thêm một', (t, u) => man(t, 'cam', nhanTin('17:43', 'Long', '#2f4a45', [['b', -280, ['Trả xong, em mở lại', 'sổ cho anh ngay.'], noi(u, .1, .2)], ['b', -140, ['Tối mai có trận lớn.'], H(t, 9, 'Tối mai có', .3)]]), { z: 1.18 + .05 * u })],
[9, 'Tối ấy ba', (t, u) => phongKhuya(t, u, phongBiT(1150, 960, .8, 4))],
[9, 'Mười lăm năm', (t, u) => luoi + g('translate(960,470) rotate(-18) scale(1.7)', p('M-190,-70L40,-90L100,0L40,90L-190,70z', '#b9c4c8', L, 8) + p('M100,0H170V-30H200', 'none', L, 20) + p('M100,0H170V-30H200', 'none', '#7b8a90', 11) + hop(190, -56, 170, 50, '#a5733f', 20, 8))],
[9, 'Anh ngồi nhìn', (t, u) => chieu(t, u, phongBiT(960, 500, 2.1 + .1 * u, -3))],
[9, 'Rồi anh nói', (t, u) => PH('trotho', t, u, { lo: .8, mieng: .2, noi: .5 * dang(t, 9, 'Mượn thôi', 'Anh mở'), nhin: [.2, .4] }, { z: 1.48 })],
[9, 'Anh mở phong', (t, u) => chieu(t, u, phongBi(600, 560, 1.3, 1) + xap(1060, 700, Math.floor(1 + kep(u * 1.3) * 13)) + chuTo('14 triệu', 1330, 330, 140, '#ffd36a'))],
[9, 'Có tiếng gõ', (t, u) => phongKhuya(t, u, phongBi(1130, 970, .5, 1), { d: { lo: 1.3, nham: 0, mieng: .5, xoay: -.6, nhin: [-.8, -.1] }, z: 1.2 })],
[9, 'Anh Tư về', (t, u) => phongTho(t, u, hop(120, 120, 360, 760, '#16202a', 4, 12) + D('tu', 330, t, {}, { xoay: .3, nhin: [.6, .3], lo: .3, mieng: .1 }, 1.25, 960) + ngoi('phu', 1000, t, { dau: { xoay: -.4, nhin: [-.6, -.2], lo: 1.2, mieng: .4 } }, 1.22) + phongBi(1360, 960, .5, 1) + xap(1500, 980, 6, M5, '', .5), { z: 1.1 })],
[9, 'Anh hỏi đủ', (t, u) => TU('trotho', t, u, { lo: .2, mieng: .1, noi: .5 * dang(t, 9, 'đủ không', 'Phú bảo'), nhin: [.3, .3] }, { x: 860, z: 1.5 })],
[9, 'Phú bảo đủ', (t, u) => PH('trotho', t, u, { lo: 1.1, mieng: -.1, nham: .05, noi: .5 * tieng_(t), nhin: [-.4, -.1] }, { x: 1040, z: 1.5 })],
];
function lyNuocBat(x, y) { return g(`translate(${x},${y}) scale(1.6)`, p('M-150,-40Q-140,90 0,96Q140,90 150,-40z', '#f1f3ee', L, 9) + `<ellipse cy="-40" rx="150" ry="36" fill="#dfe4de" stroke="${L}" stroke-width="8"/>` + p('M60,-60L250,-190M84,-50L274,-176', 'none', '#a5733f', 10)); }
function nguoiNgoiVe(t) { return g('scale(.86)', nguoi('bong7', { chan: 'coi', tayT: [-26, -40], tayP: [70 + 18 * Math.sin(t * 3), 26], gP: -1, dau: { xoay: .2, nhin: [.4, .8], lo: 0, mieng: -.6, mi: Math.max(.2, chop(t)) } })) + p('M70,26h200v46h-260', 'none', '#f6f2e6', 9); }
function muXe5(x, y, k) { return g(`translate(${x},${y}) scale(${k})`, `<path d="M-86,10A86,92 0 0 1 86,10L104,20L-86,26z" fill="#d0763a" stroke="${L}" stroke-width="9"/>`); }
const TAP = taoTap({ so: 2, ten: 'Thứ hai tính sổ', tenTap: 'TRẬN SAU · TẬP 2', moTen: 'Tập trước Phú', CANH, ket: ['TẬP SAU', 'PHÚT BÙ GIỜ'], GHEP2: ['thợ hồ', 'tiền công', 'chủ thầu', 'công trường', 'ba mươi sáu', 'mười bốn', 'mười lăm', 'mười một', 'hai mươi', 'quán nước', 'gọi nước', 'cuốn sổ', 'trang sổ', 'cá độ', 'chồng gạch', 'tiền làm móng', 'thứ hai', 'thứ bảy', 'thứ sáu', 'chủ nhật', 'trận sau', 'phút tám mươi bảy', 'phút tám mươi', 'màn hình', 'ti vi', 'sòng phẳng', 'may đêm', 'bốn nghìn', 'hai trăm', 'phòng bố', 'cửa sổ', 'thi đấu', 'giao hàng', 'chìa khóa', 'mũ bảo hiểm', 'phong bì', 'tất toán', 'điện thoại', 'tin nhắn', 'gõ cửa', 'áo khoác', 'cái bay', 'ghế thứ tư', 'tháng chín', 'tháng mười', 'phơi nắng', 'ăn lẩu', 'tiền ăn học'] });
const TIENG = [['sot_giay', 1, 'Long ngồi ở'], ['tram', 1, 'Trong túi anh', -19], ['ting', 3, 'Sáng thứ hai', -20], ['cham', 3, 'Anh Tư ăn', -16], ['tram', 4, 'Hai tối tám', -17], ['sot_giay', 5, 'Long nhận tiền'], ['ting', 5, 'Trưa anh gửi', -21], ['sot_giay', 7, 'Chỉ có điều'], ['tram', 7, 'Phú cộng lại', -17], ['cham', 8, 'Cậu giao hàng đặt', -13], ['ting', 9, 'Vừa ra khỏi', -20], ['ting', 9, 'Rồi thêm một', -20], ['tram', 9, 'Anh mở phong', -18], ['go_cua', 9, 'Có tiếng gõ']];
const khung = TAP.khung, HET = TAP.HET;
