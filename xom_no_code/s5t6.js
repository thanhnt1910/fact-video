// Trận sau, tập 6 (cuối): Trận không xem. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const M6 = (ai, nen, t, u, d = {}, o = {}) => mat(ai, nen, t, u, { lo: .1, mieng: 0, nham: .1, nhin: [.1, 0], ...d }, o);
const bangK6 = (L_, y = 170) => luoi + L_.map(([a, b, k, m = '#ffb8a6'], i) => lan_(k, hop(400, y + i * 170, 1120, 136, '#143240', 24, 8) + chu(460, y + 92 + i * 170, a, 62, KEM, 700) + chu(1460, y + 94 + i * 170, b, 72, m, 800, 'end'))).join('');
const bongGach = (x, y, z, t, d = {}) => D('bong7', x, t, { tayT: [-40, -112], tayP: [40, -112], gT: 1, gP: -1, vat: vienGach(0, -124, .46) }, d, z, y);
const toGiay6 = (t, u) => banGo('#8f6a45', '#775637') + g(`translate(960,470) rotate(-1) scale(${1 + .04 * u})`, hop(-620, -380, 1240, 760, '#fbf8ee', 6, 10) + p('M-200,-370V370M180,-370V370M-610,-250H610', 'none', '#23405a', 6) + chu(-410, -290, 'nợ ai', 62, '#23405a', 800, 'middle') + chu(-10, -290, 'bao nhiêu', 62, '#23405a', 800, 'middle') + chu(400, -290, 'bao giờ trả', 62, '#23405a', 800, 'middle') + lan_(noi(u, .3, .4), chu(-410, -140, 'tổ thợ', 62, '#3a3028', 700, 'middle') + chu(-10, -140, '36 triệu', 62, '#a33c2c', 800, 'middle')) + lan_(noi(u, .6, .7), chu(400, -140, '8 tháng', 62, '#1f7a56', 800, 'middle'))) + gocToi;
const phuong6 = (t, u, nd, z = 1.1) => phong6(t, u, '#d3c79f', '#8c7a58', hop(560, 120, 800, 150, '#3f6b4a', 6, 11) + chu(960, 222, 'CÔNG AN PHƯỜNG', 78, '#ffe9a8', 800, 'middle') + hop(180, 200, 250, 260, '#9fcbd8', 5, 10) + p('M305,200V460', 'none', L, 7), nd, z);
const kham6 = (t, u, nd, z = 1.1) => phong6(t, u, '#c9d8d5', '#8fa5a2', hop(1300, 160, 300, 260, '#9fcbd8', 5, 10) + p('M1450,160V420', 'none', L, 7) + hop(300, 170, 340, 240, '#f6f4ea', 6, 9) + p('M340,230H600M340,280H600M340,330H520', 'none', '#8aa3a1', 8), nd, z);
const caPhe6 = (t, u, nd, z = 1.12, x = 960) => quay(x, 570, z + .06 * u, '<rect x="-400" y="-400" width="2800" height="1300" fill="#26344a"/>' + hop(500, 60, 1000, 800, '#6b4632', 6, 12) + hop(560, 230, 880, 440, '#ffdf9a', 6, 11) + hop(560, 90, 880, 110, '#2c1a14', 10, 9) + chu(1000, 170, 'CÀ PHÊ BÓNG ĐÁ', 74, '#ffd36a', 800, 'middle') + tvBong(t, 1000, 380, 400, { ts: '1 – 1', ph: 78 }) + ['thoson', 'giaohang', 'hangca'].map((a, i) => g(`translate(${720 + i * 280},690) scale(.62)`, '<circle cy="-60" r="78" fill="#4a3528"/><path d="M-130,60Q-120,-10 0,-10T130,60z" fill="#4a3528"/>')).join('') + hop(540, 660, 920, 200, '#5a3a28', 4, 10) + p('M-400,860H2400V1500H-400z', '#3f444d', L, 8) + nd) + sangLen(1000, 480, 760, '#ffd98a', .2) + gocToi;
const dep6 = (t, u) => banGo('#6f7a7c', '#626d6f') + g('translate(700,520) rotate(-8) scale(2.1)', p('M-60,150Q-80,0 -50,-120Q0,-170 50,-120Q80,0 60,150Q0,190 -60,150z', '#3f8f9a', L, 6) + p('M-54,-20L0,-100L54,-20', 'none', '#f3f0e6', 15)) + g('translate(1220,520) rotate(8) scale(2.1)', p('M-60,150Q-80,0 -50,-120Q0,-170 50,-120Q80,0 60,150Q0,190 -60,150z', '#d9483c', L, 6) + p('M-62,-30Q0,-90 62,-30L60,10Q0,-40 -60,10z', '#ffd36a', L, 6)) + gocToi;
const tiec6 = (t, u, nd, z = 1.08) => quay(960, 640, z + .05 * u, '<rect x="-400" y="-400" width="2800" height="1260" fill="#e8b48a"/>' + [...Array(15)].map((_, i) => p(`M${-400 + i * 200},-400L${-300 + i * 200},130L${-200 + i * 200},-400z`, i % 2 ? '#d9483c' : '#f2c14e', L, 6)).join('') + g('translate(960,300)', '<circle r="130" fill="#d9483c" stroke="' + L + '" stroke-width="9"/>' + chu(0, 36, 'HỶ', 110, '#ffd36a', 800, 'middle')) + p('M-400,850H2400V1500H-400z', '#a5714a', L, 8) + nd) + nhan('#ffe3b4') + gocToi;
const nhin4 = (t, u, k) => haiChieu(t, u, k, 1.0);
const batCom6 = (x, y, k) => g(`translate(${x},${y}) scale(${k})`, p('M-150,-40Q-140,90 0,96Q140,90 150,-40z', '#eef2ee', L, 9) + `<ellipse cy="-40" rx="150" ry="40" fill="#fff" stroke="${L}" stroke-width="8"/>` + p('M-110,-40Q0,-130 110,-40z', '#fbf8ee', L, 7));
const DOI_ = [[/^(Phú bảo em|Hải đáp ai|Anh Tư đứng|Không cốc nào)/, 'que']];
const DEM_ = /^(Hải nói em|Anh nói bằng|Không ai cầm|Hải nhìn con)/;
const CANH = [
// 1
[1, 'Tối chủ nhật', (t, u) => quanLong(t, u, NGHE('phu', 760, t, { tayP: [96, -106], gP: -1, vat: g('translate(104,-112) rotate(-30)', p('M-8,-44H8V34L0,52L-8,34z', '#c8553d', L, 5)) }, { lo: .9, mieng: .2, nhin: [.3, .5] }, 1.25, 970) + D('long', 1240, t, { tayT: [-96, -100], gT: 1 }, { xoay: -.4, nhin: [-.6, .1], mieng: -.7 }, 1.15, 1010), { tv: 0, z: 1.14 })],
[1, 'Quay lại anh', (t, u) => quanLong(t, u, D('hanh', 800, t, { tayT: [-60, -40] }, { lo: .9, mieng: .2, nhin: [.1, .1] }, 1.2, 1010) + bongGach(1110, 1010, .84, t, { mieng: -.3, lo: .2 }), { tv: 0, z: 1.2 })],
[1, 'Hạnh không mắng', (t, u) => M6('hanh', 'quannuoc', t, u, { lo: .5, mieng: .1, nham: .02 }, { x: 900, z: 1.44 })],
[1, 'Anh muốn xây', (t, u) => M6('hanh', 'quannuoc', t, u, { lo: .7, mieng: 0, nham: 0, noi: .6 * tieng_(t), nhin: [0, 0] }, { z: 1.62 })],
[1, 'Phú nhìn viên', (t, u) => quanLong(t, u, bongGach(960, 1000, .95, t, { lo: .3, mieng: -.2, nhin: [0, -.3] }), { tv: 0, z: 1.4 })],
[1, 'Suốt ba tháng', (t, u) => luoi + g('translate(560,560) scale(.62)', nhaNho5(t, u)) + quaBong(1360, 480, 170) + lan_(H(t, 1, 'hai việc ấy', .3), chuTo('=', 960, 540, 200, '#ffb8a6'))],
[1, 'Anh đặt cái', (t, u) => soLong(t, u, 'Phú', [['còn', '4 triệu', 1, '#1f7a56'], ['chủ nhật', '', 1]], { but: [tron(860, 1330, em(kep(u * 1.6))), tron(640, 800, em(kep(u * 1.6)))] })],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Chuyện của Phú')), 1],
[2, 'Chuyện của Phú', (t, u) => banGo('#8f6a45', '#775637') + mia(960, 800, 2.2, 1, 1) + gocToi],
[2, 'Tới đêm nay', (t, u) => bangK6([['Nợ tổ thợ', '36 triệu', 1], ['Nợ Long', '36 triệu', H(t, 2, 'nợ Long chừng', .3)], ['Gạch xây nhà', 'còn 1 viên', H(t, 2, 'Và chồng gạch', .3), '#ffd36a']])],
// 2
[3, 'Về phòng trọ', (t, u) => phongTho(t, u, ['haitho', 'tu', 'baytho'].map((a, i) => ngoi(a, 560 + i * 300, t + i, { tayP: [44, -96], gP: -1, dau: { nhin: [0, .5] } }, 1.12)).join('') + batCom6(710, 975, .42) + batCom6(1010, 975, .42), { z: 1.12 })],
[3, 'Phú đứng ở', (t, u) => PH('trotho', t, u, { lo: 1, mieng: .1, noi: .5 * tieng_(t), nham: 0, nhin: [0, .1] }, { z: 1.46 })],
[3, 'Anh nói bằng', (t, u) => baMat(t, u, ['tu', 'haitho', 'baytho'], () => ({ lo: .6, mieng: .1, nhin: [.3, 0], nham: 0 }), 'trotho')],
[3, 'Tháng mười tôi', (t, u) => bangK6([['Tháng mười', '14 triệu', H(t, 3, 'Tháng mười tôi', .3) || .01], ['Tháng mười một', '36 triệu', H(t, 3, 'Tháng mười một', .3)], ['Chủ thầu nợ', '0 đồng', H(t, 3, 'Chủ thầu không', .3), '#8fd6a8']].map((r, i) => i ? r : [r[0], r[1], 1]))],
[3, 'Tôi bảo vợ', (t, u) => PH('trotho', t, u, { lo: 1.3, mieng: .2, noi: .5 * tieng_(t), nham: 0, nhin: [-.3, .3] }, { x: 1000, z: 1.54 })],
[3, 'Ba triệu ấy', (t, u) => luoi + g('translate(560,640)', chongG(0, 0, 6, .9)) + chuTo('−3 triệu', 1300, 520, 170, '#ffb8a6')],
[3, 'Không ai cầm', (t, u) => baMat(t, u, ['haitho', 'baytho', 'tu'], () => ({ lo: 1, mieng: .3, nhin: [.3, 0], nham: 0 }), 'trotho')],
[3, 'Bống đứng nép', (t, u) => phongTho(t, u, bongGach(1090, 1010, .84, t, { lo: .8, mieng: .2, nhin: [-.3, 0] }) + D('hanh', 860, t, {}, { lo: 1, mieng: .3, nhin: [-.3, .1] }, 1.2, 1010), { z: 1.24 })],
[3, 'Hải nói em', (t, u) => M6('haitho', 'trotho', t, u, { lo: .2, mieng: .3, nham: .02, noi: .5 * tieng_(t), nhin: [.3, 0] }, { x: 880, z: 1.48 })],
[3, 'Phú bảo ừ', (t, u) => PH('trotho', t, u, { lo: 1.2, mieng: .3, noi: .4 * tieng_(t), nhin: [0, .6] }, { x: 1040, z: 1.44 })],
[3, 'Hải nhìn con', (t, u) => M6('haitho', 'trotho', t, u, { lo: .9, mieng: .1, nhin: [.5, .4], nham: .1 }, { x: 900, z: 1.42 })],
[3, 'lấy thêm hai', (t, u) => banGo('#5f8a74', '#557d69') + [560, 1360].map((x, i) => lan_(i ? noi(u, .3, .4) : 1, batCom6(x, 520, 1.5))).join('') + gocToi],
// 3
[4, 'Đêm ấy Hạnh', (t, u) => toGiay6(t, u)],
[4, 'Lương Phú mỗi', (t, u) => bangK6([['Lương mỗi tháng', '11,7 triệu', 1, '#ffd36a'], ['Trả tổ', '4,5 triệu', H(t, 4, 'Trả tổ bốn', .3)], ['Gửi về nhà', '5 triệu', H(t, 4, 'gửi về nhà', .3), '#8fd6a8'], ['Để ăn', '2,2 triệu', H(t, 4, 'còn lại để', .3), KEM]], 120)],
[4, 'Tám tháng thì', (t, u) => luoi + [...Array(8)].map((_, i) => lan_(i < 1 ? 1 : noi(u, .05 + i * .08, .1 + i * .08), hop(250 + (i % 4) * 370, 200 + Math.floor(i / 4) * 300, 310, 240, '#fbf8ee', 14, 9) + hop(250 + (i % 4) * 370, 200 + Math.floor(i / 4) * 300, 310, 62, '#1f7a56', 10, 8) + chu(405 + (i % 4) * 370, 385 + Math.floor(i / 4) * 300, String(i + 1), 120, '#23405a', 800, 'middle'))).join('')],
[4, 'Phú xin thôi', (t, u) => luoi + chanDung('phu', 480, 450, 190, { lo: .6 }, 'Phú') + p('M720,440H880m-36,-36l38,36l-38,36', 'none', '#ffd36a', 13) + phongBi(1130, 440, .8, 1) + lan_(H(t, 4, 'Từ nay anh', .3), chanDung('tu', 1540, 450, 190, {}, 'Anh Tư'))],
[4, 'và lương của', (t, u) => luoi + chanDung('tu', 480, 450, 190, {}, 'Anh Tư') + p('M740,440H1180m-46,-46l48,46l-48,46', 'none', '#8fd6a8', 15) + chu(960, 380, 'lương của Phú', 62, KEM, 700, 'middle') + chanDung('hanh', 1440, 450, 190, { mieng: -.3 }, 'Hạnh')],
[4, 'Khoa trả dần', (t, u) => luoi + chanDung('khoa', 480, 450, 190, { mieng: -.2 }, 'Khoa') + p('M740,440H1180m-46,-46l48,46l-48,46', 'none', '#8fd6a8', 15) + chu(960, 380, '450 nghìn', 76, '#ffd36a', 800, 'middle') + chanDung('hanh', 1440, 450, 190, { mieng: -.3 }, 'Hạnh')],
[4, 'Phú đưa nốt', (t, u) => banGo('#5f8a74', '#557d69') + g(`translate(960,520) rotate(-3) scale(2.4)`, hop(-150, -100, 300, 200, '#6e4a28', 14, 6) + p('M-150,0H150', 'none', '#4d3118', 5) + hop(92, -22, 58, 44, '#9c7040', 8, 5)) + lan_(H(t, 4, 'Trong ví còn', .3), chuTo('60 nghìn', 960, 230, 120, '#ffd36a')) + gocToi],
[4, 'Lạ thật trong', (t, u) => PH('trotho', t, u, { lo: .4, mieng: -.3, nham: Math.max(.05, .7 * Math.sin(u * 3)), nhin: [0, -.2] }, { z: 1.46 })],
// 4
[5, 'Còn Long Sáng', (t, u) => M6('long', 'quannuoc', t, u, { lo: -.3, mieng: -.5, nham: .1, nhin: [0, 0] }, { x: 1000, z: 1.46 })],
[5, 'Anh Tư bảo', (t, u) => haiSo(t, 1, 'đường một', 'trốn', H(t, 5, 'hoặc mày lên', .3), 'đường hai', 'lên phường', '#ffb8a6', '#8fd6a8')],
[5, 'Lên đấy thì', (t, u) => TU('trotho', t, u, { lo: .8, mieng: .1, noi: .5 * tieng_(t), nham: .05, nhin: [.2, 0] }, { x: 880, z: 1.5 })],
[5, 'Phú nghĩ tới', (t, u) => anhGach(t, u, { gio: '02:10' })],
[5, 'Bảy giờ sáng', (t, u) => phoDung(t, 5200 + 40 * t, GIO.ngay, DIBO('phu', 820, t, {}, { xoay: .4, nhin: [.5, 0], lo: .8, mieng: .1 }, 1.25, 1000) + DIBO('tu', 1120, t + .3, {}, { xoay: .4, nhin: [.5, 0], lo: .2 }, 1.25, 1000), u, 1.1)],
[5, 'Anh khai hết', (t, u) => phuong6(t, u, D('congan6', 1300, t, { tayT: [-60, -70], tayP: [60, -70] }, { xoay: -.4, nhin: [-.5, .3] }, 1.15, 1000) + D('phu', 640, t, {}, { xoay: .4, nhin: [.5, 0], lo: .9, noi: .5 * tieng_(t) }, 1.15, 1010) + banDai6(1230, 800, 700))],
[5, 'Khai cả tên', (t, u) => PH('phuong6', t, u, { lo: .8, mieng: .1, noi: .4 * dang(t, 5, 'Khai cả tên', 'Phần lỗi của'), nham: 0, nhin: [.2, 0] }, { x: 960, z: 1.52 })],
[5, 'Ba hôm sau', (t, u) => quay(960, 640, 1.08 + .05 * u, '<rect x="-400" y="-400" width="2800" height="1300" fill="#2f4a45"/>' + hop(420, 270, 1080, 590, '#8a9296', 4, 12) + [...Array(11)].map((_, i) => p(`M424,${320 + i * 50}H1496`, 'none', '#6f787c', 6)).join('') + hop(700, 200, 520, 130, '#a5432f', 8, 10) + chu(960, 294, 'NƯỚC MÍA', 84, '#ffe6bc', 800, 'middle') + p('M-400,860H2400V1500H-400z', '#6a5a4a', L, 8)) + gocToi],
[5, 'Người ta mang', (t, u) => phoDung(t, 5200 + 40 * t, GIO.ngay, DIBO('congan6', 960, t, { tayT: [-52, -110], tayP: [52, -110], gT: 1, gP: -1, vat: g('translate(0,-118) scale(.42)', hop(-210, -130, 420, 260, '#1b2a33', 14, 10) + hop(-186, -108, 372, 214, '#2f5a4a', 6, 6)) }, { xoay: .3, nhin: [.4, 0] }, 1.35, 1000), u, 1.12)],
[5, 'Trong sổ có', (t, u) => banGo('#8f6a45', '#775637') + g(`translate(960,470) rotate(-1) scale(${1 + .05 * u})`, hop(-600, -380, 1200, 760, '#2f5a4a', 10, 10) + hop(-570, -356, 1140, 712, '#f8efd2', 4, 6) + ['Phú', 'Tám', 'Lộc', 'Sơn', 'Dần', 'Hiếu', 'Quý', 'Bình', 'Toàn', 'Cường', 'Thịnh', 'Vinh'].map((n, i) => lan_(i < 3 ? 1 : noi(u, .04 * i, .04 * i + .05), chu(-500 + (i % 3) * 370, -240 + Math.floor(i / 3) * 170, n, 72, '#23405a', 700))).join('')) + gocToi],
[5, 'Cả xóm đứng', (t, u) => phoDung(t, 5200 + 40 * t, GIO.ngay, ['hangca', 'thoson', 'giaohang', 'baytho'].map((a, i) => D(a, 420 + i * 340, t + i, {}, { lo: .9, mieng: .2, nhin: [0, i === 1 || i === 2 ? .8 : .1], nham: i === 1 || i === 2 ? .6 : .1 }, 1.2, 1000)).join(''), u, 1.08)],
// 5
[6, 'Hạnh còn bắt', (t, u) => M6('hanh', 'trotho', t, u, { lo: .2, mieng: -.1, noi: .4 * tieng_(t), nhin: [.4, 0] }, { x: 880, z: 1.42 })],
[6, 'Phú ngượng lắm', (t, u) => PH('phong6', t, u, { lo: .7, mieng: -.1, noi: .5 * dang(t, 6, 'anh có điên', 'Bác sĩ chỉ'), nhin: [-.5, .3] }, { x: 1000, z: 1.46 })],
[6, 'Bác sĩ chỉ', (t, u) => kham6(t, u, D('bacsi6', 1300, t, { tayT: [-60, -70], tayP: [60, -70] }, { xoay: -.4, nhin: [-.5, 0], mieng: -.2 }, 1.15, 1000) + D('phu', 640, t, {}, { xoay: .4, nhin: [.5, .2], lo: .8 }, 1.15, 1010) + banDai6(1230, 800, 700, '#dfe6e2'))],
[6, 'Thua rồi anh', (t, u) => luoi + [['Thua rồi đặt tiếp để gỡ?', 1], ['Nói dối người nhà?', H(t, 6, 'Anh có nói', .3)], ['Muốn bỏ mà không được?', H(t, 6, 'Anh từng muốn', .3)]].map(([s, k], i) => lan_(k, hop(360, 170 + i * 190, 1200, 146, '#143240', 24, 8) + chu(430, 266 + i * 190, s, 66, KEM, 700))).join('')],
[6, 'Phú gật cả', (t, u) => PH('phong6', t, u, { lo: 1.1, mieng: .3, nham: .2, nhin: [0, .3 + .3 * Math.sin(t * 5)] }, { z: 1.5 })],
[6, 'Bác sĩ bảo', (t, u) => M6('bacsi6', 'phong6', t, u, { lo: .2, mieng: -.2, noi: .5 * tieng_(t), nham: .02, nhin: [-.2, 0] }, { x: 1020, z: 1.44 })],
[6, 'Bệnh thì chữa', (t, u) => bangK6([['Chữa được', 'có', 1, '#8fd6a8'], ['Mất bao lâu', 'lâu', H(t, 6, 'nhưng phải chữa', .3), '#ffd36a'], ['Chữa một mình', 'đừng', H(t, 6, 'đừng chữa một', .3)]])],
[6, 'Phú cầm tờ', (t, u) => kham6(t, u, hop(560, 780, 800, 40, '#5d7f9a', 8, 9) + p('M620,820V990M1300,820V990', 'none', L, 16) + g('translate(960,800) scale(1.2)', nguoi('phu', { chan: 'coi', tayT: [-40, -96], tayP: [40, -96], gT: 1, gP: -1, vat: g('translate(0,-104)', hop(-34, -46, 68, 88, '#fbf8ee', 4, 5) + p('M-20,-24H20M-20,-6H20M-20,12H8', 'none', '#8aa3a1', 5)), dau: { lo: .5, mieng: 0, nhin: [0, .5] } })), 1.16)],
[6, 'Lần đầu tiên', (t, u) => PH('phong6', t, u, { lo: .5, mieng: -.1, nham: .05, nhin: [0, -.2] }, { z: 1.52 })],
// 6
[7, 'Khó nhất là', (t, u) => luoi + hop(620, 140, 680, 660, '#fbf8ee', 24, 10) + hop(620, 140, 680, 150, '#a33c2c', 20, 10) + chu(960, 246, 'THỨ BẢY', 100, '#fff', 800, 'middle') + chu(960, 620, '19:00', 190, '#23405a', 800, 'middle')],
[7, 'Bảy giờ tối', (t, u) => phongTho(t, u, ngoi('phu', 960, t, { tayT: [-30 + 10 * Math.sin(t * 7), -80], tayP: [30 + 10 * Math.sin(t * 7), -80], dau: { lo: .8, mieng: .3, nhin: [.6 * Math.sin(t * 1.7), .1] } }, 1.3), { z: 1.16 })],
[7, 'Tuần thứ ba', (t, u) => phoDung(t, 5200 + 40 * t, GIO.dem, DIBO('phu', 960, t, {}, { xoay: .4, nhin: [.4, .1], lo: .3 }, 1.35, 1000), u, 1.1)],
[7, 'Ngang quán cà', (t, u) => caPhe6(t, u, '')],
[7, 'Anh đứng lại', (t, u) => caPhe6(t, u, D('phu', 330, t, {}, { xoay: .4, nhin: [.6, -.1], lo: .8, mieng: .2 }, 1.3, 1040), 1.1, 900)],
[7, 'Nhưng chân anh', (t, u) => M6('phu', 'quannuoc', t, u, { lo: 1.1, mieng: .3, nham: 0, nhin: [.6, 0], mohoi: 1 }, { x: 900, z: 1.5 })],
[7, 'Bác sĩ dặn', (t, u) => man(t, 'toi', goiAi('haitho', '19:42', 'Hải', 'đang gọi…', '', { mieng: -.2 }), { z: 1.14 + .05 * u })],
[7, 'Mười phút sau', (t, u) => caPhe6(t, u, D('phu', 330, t, {}, { xoay: .3, nhin: [.5, 0], lo: .8 }, 1.3, 1040) + D('haitho', tron(1100, 700, em(kep(u * 2))), t, { nghieng: 0 }, { xoay: -.4, nhin: [-.6, 0], mieng: .5, lo: .7, mohoi: 1 }, 1.3, 1040), 1.1, 900)],
[7, 'chân đi hai', (t, u) => dep6(t, u)],
[7, 'Cậu không hỏi', (t, u) => M6('haitho', 'quannuoc', t, u, { lo: .3, mieng: .2, nhin: [-.3, 0], nham: .05 }, { x: 1040, z: 1.44 })],
[7, 'Cậu chỉ bảo', (t, u) => M6('haitho', 'quannuoc', t, u, { lo: -.1, mieng: -.4, noi: .6 * tieng_(t), nhin: [-.3, 0], nham: .05 }, { x: 1000, z: 1.54 })],
[7, 'Hai người đi', (t, u) => phoDung(t, 5200 + 40 * t, GIO.dem, DIBO('phu', 800, t, {}, { xoay: .4, nhin: [.4, 0], mieng: -.1 }, 1.3, 1000) + DIBO('haitho', 1120, t + .4, {}, { xoay: .4, nhin: [.3, 0], mieng: -.5 }, 1.3, 1000), u, 1.1)],
[7, 'Phú không quay', (t, u) => M6('phu', 'quannuoc', t, u, { lo: .3, mieng: -.2, nham: .1, nhin: [.3, 0] }, { x: 960, z: 1.48 })],
// 7
[8, 'Tháng giêng Bảy', (t, u) => tiec6(t, u, D('baytho', 780, t, {}, { xoay: .3, nhin: [.3, 0], mieng: -.9 }, 1.25, 1010) + D('codau6', 1140, t, {}, { xoay: -.3, nhin: [-.3, 0], mieng: -.8 }, 1.2, 1010))],
[8, 'Cái nhẫn đặt', (t, u) => luoi + g('translate(960,520)', '<circle r="170" fill="none" stroke="' + L + '" stroke-width="40"/><circle r="170" fill="none" stroke="#ffd36a" stroke-width="20"/>') + chu(960, 200, 'mỏng hơn cái cũ', 64, KEM, 700, 'middle')],
[8, 'Phú không dám', (t, u) => man(t, 'toi', goiAi('baytho', '08:15', 'Bảy', 'cuộc gọi thứ ba', '', { mieng: -.7, noi: .5 * dang(t, 8, 'thiếu anh thì', 'Giữa tiệc bà') }), { z: 1.14 + .05 * u })],
[8, 'Giữa tiệc bà', (t, u) => tiec6(t, u, ['hangca', 'thoson', 'giaohang'].map((a, i) => D(a, 1240 + i * 230, t + i, {}, { mieng: -.7, xoay: -.3 }, 1, 940)).join('') + D('baytho', tron(1000, 760, em(kep(u * 2))), t, { tayT: [-46, -104], tayP: [46, -104], gT: 1, gP: -1, vat: homMung6(0, -100, .5) }, { xoay: -.4, nhin: [-.6, 0], mieng: -.8 }, 1.3, 1020) + D('phu', 400, t, {}, { xoay: .4, nhin: [.6, 0], lo: .3 }, 1.3, 1020))],
[8, 'Anh giữ giúp', (t, u) => M6('baytho', 'tiec6', t, u, { mieng: -.6, noi: .6 * tieng_(t), nhin: [-.3, 0], lo: 0 }, { x: 1240, z: 1.6 })],
[8, 'Phú lùi lại', (t, u) => tiec6(t, u, D('baytho', 1130, t, { tayT: [-46, -104], tayP: [46, -104], gT: 1, gP: -1, vat: homMung6(0, -100, .5) }, { xoay: -.4, nhin: [-.6, 0], mieng: -.2, lo: .5 }, 1.3, 1020) + D('phu', tron(780, 600, em(kep(u * 2))), t, { tayT: [-70, -120], tayP: [70, -120], gT: -1, gP: 1 }, { xoay: .4, nhin: [.6, .1], lo: 1, mieng: .3 }, 1.3, 1020), 1.16)],
[8, 'Bảy đứng ngẩn', (t, u) => M6('baytho', 'tiec6', t, u, { lo: tron(1, .3, kep(u * 1.4)), mieng: tron(.4, -.2, kep(u * 1.4)), nham: 0, nhin: [-.2, 0] }, { x: 1040, z: 1.48 })],
[8, 'Hồi trước Phú', (t, u) => haiSo(t, 1, 'hồi trước, sợ', 'mất mặt', H(t, 8, 'Còn hôm nay', .3), 'hôm nay, sợ', 'cầm tiền', '#ffb8a6', '#ffd36a')],
[8, 'Anh Tư ôm', (t, u) => tiec6(t, u, NGHE('tu', 760, t, { tayT: [-40, -100], tayP: [40, -100], gT: 1, gP: -1, vat: homMung6(0, -100, .5) }, { xoay: .3, nhin: [.4, .2], mieng: -.3 }, 1.35, 980) + NGHE('phu', 1180, t, { tayT: [-34, -110], tayP: [34, -110], gT: 1, gP: -1, vat: g('translate(0,-116)', p('M-20,-20H20L15,18H-15z', '#eef2ee', L, 5)) }, { xoay: -.3, nhin: [-.3, .3], mieng: -.3 }, 1.35, 980), 1.16)],
// 8
[9, 'Cuối tháng năm', (t, u) => quay(960, 860, 1.75 + .08 * u, xomDem(t, T_(9, 'Cuối tháng năm') - 9, T_(9, 'Trong phòng trọ') + 9))],
[9, 'Trong phòng trọ', (t, u) => nhin4(t, u, 1)],
[9, 'Bảy hỏi trong', (t, u) => M6('baytho', 'dem6', t, u, { lo: .2, mieng: -.4, noi: .5 * tieng_(t), nhin: [.4, 0], nham: .1 }, { x: 860, z: 1.44 })],
[9, 'Phú nghĩ một', (t, u) => PD(t, u, { lo: .3, mieng: -.2, noi: .4 * dang(t, 9, 'Muốn chứ Nhưng', 'Rồi anh ngủ'), nham: .05, nhin: [-.2, -.4] }, { x: 1000, z: 1.46 })],
[9, 'Rồi anh ngủ', (t, u) => PD(t, u, { lo: .1, mieng: -.4, nham: 1, mi: 1, nhin: [0, 0] }, { z: 1.5 })],
// 9
[10, 'Cuối tháng bảy', (t, u) => congTrinh(t, u, THO('tu', 460, t, { tayP: [120, -120], gP: -1, vat: g('translate(132,-128) scale(.4)', xap(0, 0, 5, M5, '', 1)) }, { xoay: .4, nhin: [.5, .2] }) + THO('haitho', 940, t, {}, { xoay: -.4, nhin: [-.6, 0], mieng: -.5 }) + THO('baytho', 1240, t + 1, {}, { xoay: -.4, nhin: [-.6, 0], mieng: -.5 }) + THO('phu', 1530, t + 2, {}, { xoay: -.4, nhin: [-.6, 0], mieng: -.2 }), { z: 1.06 })],
[10, 'rồi đếm thêm', (t, u) => luoi + chu(960, 280, 'lần thứ tám', 70, KEM, 700, 'middle') + chuTo('4.500.000 đ', 960, 540, 190, '#8fd6a8')],
[10, 'Hải nhận tiền', (t, u) => banGo('#8f6a45', '#775637') + g(`translate(960,470) rotate(-1) scale(${1 + .04 * u})`, hop(-520, -360, 1040, 720, '#fbf8ee', 8, 10) + chu(-420, -180, 'Anh Phú', 100, '#23405a', 800) + chu(420, -180, '36 triệu', 100, '#23405a', 800, 'end') + p('M-460,-120H460M-460,20H460M-460,160H460', 'none', '#cfd6d2', 5) + `<path d="M-440,-206H440" stroke="#c8352c" stroke-width="16" stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="${f1(100 - 100 * em(kep(H(t, 10, 'gạch tên Phú', .7))))}"/>`) + gocToi],
[10, 'Mẹ cậu đã', (t, u) => quay(960, 640, 1.12 + .05 * u, que(t, DIBO('ngoai5', 900 + 120 * u, t, {}, { xoay: .3, nhin: [.3, 0], mieng: -.7 }, 1.25, 1010))) + gocToi],
[10, 'Cậu không nói', (t, u) => M6('haitho', 'trotho', t, u, { lo: .3, mieng: 0, nhin: [.3, .3], nham: .1 }, { x: 900, z: 1.44 })],
[10, 'Tối ấy cậu', (t, u) => nhin4(t, u, 1 - em(kep(H(t, 10, 'kéo từ sát', 1.6))))],
// 10
[11, 'Tháng tám Phú', (t, u) => nenMong6(t, u, D('phu', 900, t, { tayP: [120, -96], gP: -1 }, { xoay: .3, nhin: [.4, .3], mieng: -.4 }, 1.15, 1000) + chongG(1640, 1010, 5, .7), { z: 1.08 })],
[11, 'Hạnh dành dụm', (t, u) => M6('hanh', 'bepque', t, u, { lo: 0, mieng: -.6, nhin: [.2, .2] }, { x: 900, z: 1.42 })],
[11, 'Anh vừa căng', (t, u) => nenMong6(t, u, D('phu', 1240, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: .6, mieng: -.2 }, 1.1, 1000), { z: 1.2, x: 1060 })],
[11, 'Anh Tư Bảy', (t, u) => quay(960, 640, 1.08 + .05 * u, que(t, ['tu', 'baytho', 'haitho'].map((a, i) => DIBO(a, 560 + i * 360 + 30 * u, t + i * .3, {}, { mieng: -.8, xoay: .2, nhin: [.3, 0], mu: i ? MUTHO : '#d8dcd6' }, 1.3, 1030)).join(''))) + gocToi],
[11, 'Phú bảo em', (t, u) => M6('phu', 'bepque', t, u, { lo: .8, mieng: -.1, noi: .5 * tieng_(t), nhin: [-.3, 0], nham: 0 }, { x: 1040, z: 1.46 })],
[11, 'Hải đáp ai', (t, u) => M6('haitho', 'bepque', t, u, { mu: MUTHO, lo: 0, mieng: -.8, noi: .6 * tieng_(t), nhin: [.3, 0] }, { x: 880, z: 1.46 })],
[11, 'Anh trải vữa', (t, u) => nenMong6(t, u, p('M352,990H1568L1580,1012H340z', '#b9b7ad', L, 6) + D('phu', 760, t, { tayT: [-90 + 26 * Math.sin(t * 2.4), -50], gT: 1 }, { xoay: -.2, nhin: [-.3, .7], mieng: -.4 }, 1.1, 1000), { z: 1.16 })],
[11, 'Bống chạy ra', (t, u) => nenMong6(t, u, bongGach(tron(1400, 1040, em(kep(u * 1.8))), 1000, .86, t, { xoay: -.3, mieng: -1, nhin: [-.4, 0] }) + D('phu', 640, t, {}, { xoay: .4, nhin: [.6, .2], mieng: -.8 }, 1.1, 1000), { z: 1.18 })],
[11, 'Viên đầu tiên', (t, u) => nenMong6(t, u, p('M352,990H1568L1580,1012H340z', '#b9b7ad', L, 6) + vienGach(700, tron(800, 958, em(kep(u * 1.5))), 1.1), { z: 1.5, x: 860, y: 860 })],
[11, 'Phú đã xây', (t, u) => luoi + [...Array(32)].map((_, i) => lan_(i < 4 ? 1 : noi(u, i * .012, i * .012 + .02), g(`translate(${330 + (i % 8) * 180},${230 + Math.floor(i / 8) * 150}) scale(.24)`, p('M-240,-40L0,-250L240,-40z', '#a5432f', L, 16) + hop(-190, -40, 380, 260, '#e6ddc6', 0, 16)))).join('')],
[11, 'Đây là căn', (t, u) => luoi + g('translate(960,690) scale(.84)', nhaNho5(t, u)) + g('translate(300,145)', hangGach6(4, 456, 690)) + chu(960, 160, 'căn thứ 33', 90, '#ffd36a', 800, 'middle')],
[11, 'Anh Tư đứng', (t, u) => M6('tu', 'bepque', t, u, { mu: '#d8dcd6', lo: 0, mieng: -.5, nham: .45, noi: .5 * dang(t, 11, 'Nhà này mấy', 'Phú gõ nhẹ'), nhin: [.2, .1] }, { x: 880, z: 1.48 })],
[11, 'Phú gõ nhẹ', (t, u) => nenMong6(t, u, p('M352,990H1568L1580,1012H340z', '#b9b7ad', L, 6) + hangGach6(6, 440, 958) + D('phu', 1330, t, { tayT: [-110, -40 + 8 * Math.sin(t * 6)], gT: 1 }, { xoay: -.4, nhin: [-.6, .6], mieng: -.4 }, 1.1, 1000), { z: 1.24, x: 1040, y: 720 })],
[11, 'Không cốc nào', (t, u) => M6('phu', 'bepque', t, u, { lo: .1, mieng: -.9, noi: .5 * tieng_(t), nhin: [-.1, 0], nham: .1 }, { z: 1.5 })],
];
const TAP = taoTap({ so: 6, ten: 'Trận không xem', tenTap: 'TRẬN SAU · TẬP CUỐI', moTen: 'Chuyện của Phú', CANH, ket: ['XÓM NỢ', 'MỘT Ô CỬA KHÁC'], GHEP2: ['nước mía', 'cá độ', 'xe khách', 'viên gạch', 'chồng gạch', 'phòng trọ', 'con số', 'chủ thầu', 'cầm đũa', 'tờ giấy', 'ba cột', 'tổ trưởng', 'phong bì', 'cái ví', 'sáu mươi nghìn', 'bốn triệu rưỡi', 'bốn trăm rưỡi', 'mười một triệu bảy', 'ba mươi sáu', 'mười bốn', 'công an', 'lên phường', 'ti vi', 'cúi mặt', 'bệnh viện', 'tâm thần', 'bác sĩ', 'cờ bạc', 'hành lang', 'bứt rứt', 'xà phòng', 'cà phê', 'thở hổn hển', 'tháng giêng', 'bê tráp', 'tiền mừng', 'mất mặt', 'nước chè', 'chung kết', 'bóng tối', 'đổ mái', 'cuốn sổ con', 'tha thứ', 'mép chiếu', 'sát tường', 'dành dụm', 'đào móng', 'căng dây', 'trải vữa', 'ba mươi hai', 'ba mươi ba', 'hàng gạch', 'nheo mắt', 'cán bay', 'thứ bảy', 'thứ hai', 'chủ nhật', 'tháng tám', 'tháng bảy', 'tháng năm', 'trận chung kết'] });
const TIENG = [['tram', 1, 'Anh muốn xây', -19], ['cham', 1, 'Anh đặt cái', -14], ['cham', 3, 'lấy thêm hai', -18], ['sot_giay', 4, 'Đêm ấy Hạnh'], ['cham', 5, 'Ba hôm sau', -13], ['tram', 6, 'Phú gật cả', -19], ['rung', 7, 'Bác sĩ dặn'], ['cham', 8, 'Anh Tư ôm', -20], ['sot_giay', 10, 'Hải nhận tiền'], ['cham', 11, 'Viên đầu tiên', -13]];
const khung = TAP.khung, HET = TAP.HET;
