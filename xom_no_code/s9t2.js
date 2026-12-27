// Một chữ cho, tập 2: Mấy hôm nữa. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const nhD = { gio: '20:30', nen: 'toi' };
const giongT = (a, b, k, y) => lan_(k, hop(220, y - 88, 620, 126, '#fff', 40, 8) + chu(260, y - 6, a, 54, DEN, 800) + chuTo('= ' + b, 1290, y, 74, '#ffd36a'));
const DOI_ = [[/^Nhưng rồi anh/, 'cvien']];   // vệ cỏ ven đường
const CANH = [
// 1
[1, 'Trong ảnh Toàn', (t, u) => anhKT(t, u, { z: 1.02 })],
[1, 'Phía sau là', (t, u) => quanTC(t, u, D('toan9', 960, t, { tayT: [-90, -110], gT: 1 }, { mieng: -1, lo: -.2 }, 1.25, 1030), { z: 1.08, y: 520 })],
[1, 'Bốn trăm người', (t, u) => luoi + [...Array(14)].map((_, i) => { const f = (u * 1.3 + ngau(i)) % 1; return `<g opacity="${1 - f}">` + timH(160 + 1600 * ngau(i + 4), 1000 - 900 * f, .5 + .5 * ngau(i + 9)) + '</g>'; }).join('') + chuTo(String(Math.round(400 * noi(u, 0, .5))) + ' lượt tim', 960, 540, 150, KEM)],
[1, 'Hải nhìn ngày', (t, u) => anhKT(t, u, { tim: 1, ngay: H(t, 1, 'Mười bảy tháng', .5), z: 1.24, yy: 640 })],
[1, 'Mười lăm ngày', (t, u) => haiSo(t, 1, 'Mồng 2 tháng 3', '40 triệu', H(t, 1, 'sau hôm anh', .4), '17 tháng 3', 'khai trương', KEM, '#ffb8a6').replace(/font-size="130"/g, 'font-size="112"')],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Hải người thợ')), 1],
[2, 'Hải người thợ', (t, u) => ck12(t, u, 'Hải cho Toàn', { gui: 1 })],
[2, 'Bạn hẹn một', (t, u) => haiSo(t, 1, 'Giấy tờ', 'không có', H(t, 2, 'Bạn hẹn một', .3), 'Hẹn trả', '1 tháng', '#ffb8a6')],
[2, 'Số tiền ấy', (t, u) => oPhan(t, u, 1, g('translate(960,640) scale(1)', mayBao(0, 0, .95)))],
// 2
[3, 'Trước khi thấy', (t, u) => xuongM(t, u, D('hai9', 760, t, { tayP: [60, -100], vat: g('translate(62,-112)', hop(-18, -34, 36, 66, '#11181f', 6, 5)) }, { lo: 1, mieng: .3, nhin: [.2, .7] }, 1.35, 1030), { z: 1.12 })],
[3, 'Đầu tháng tư', (t, u) => tinT(t, u, [['b', -190, ['Mấy hôm nữa nhé.'], 1]], { gio: '23:04', nen: 'toi', z: 1.16 })],
[3, 'Anh nhắn lại', (t, u) => tinT(t, u, [['a', -270, ['Toàn ơi, sao rồi mày?'], 1], ['b', -180, ['Cuối tuần tao chuyển.'], H(t, 3, 'cuối tuần tao', .3)], ['b', -60, ['Ngân hàng nghỉ rồi', 'mày ạ.'], H(t, 3, 'Toàn bảo ngân', .3)], ['b', 90, ['Tao đang đi xa.'], H(t, 3, 'Toàn bảo đang', .3)]], nhD)],
[3, 'Thứ tư máy', (t, u) => man(t, 'toi', goiDen('16:02', 'toan9', 'Toàn').replace('đang gọi...', 'thuê bao không liên lạc được').replace('font-size="32"', 'font-size="26"'), { z: 1.12 + .05 * u })],
[3, 'Hải dần dần', (t, u) => HX(t, u, { lo: 1, mieng: .2, nhin: [.2, .5] })],
[3, 'Mấy hôm nữa nghĩa', (t, u) => luoi + chu(960, 200, 'Tiếng của người khất nợ', 66, KEM, 700, 'middle') + giongT('Mấy hôm nữa', 'chưa có', 1, 390) + giongT('Cuối tuần', 'đừng hỏi trong tuần', H(t, 3, 'Cuối tuần nghĩa', .3), 570).replace(/x="1290"/g, 'x="1330"') + giongT('Tao có quên đâu', 'mày nhắc hơi nhiều', H(t, 3, 'Còn tao có', .3), 750).replace(/x="1290"/g, 'x="1330"')],
[3, 'Mà lần nào', (t, u) => HD(t, u, { lo: 1.2, mieng: .4, nhin: [-.1, .6] })],
// 3
[4, 'Hai mươi tám', (t, u) => lichN(t, u, '28', 'THÁNG 4')],
[4, 'Máy về rồi', (t, u) => cuaMay(t, u, D('bm9', 1420, t, nghe9, { mieng: -.5, ...NOI2(t) }, 1.3, 1020) + mayBao(800, 1000, 1))],
[4, 'Trong sổ tiết', (t, u) => haiSo(t, 1, 'Phải trả nốt', '50 triệu', H(t, 4, 'Trong sổ tiết', .3), 'Trong sổ còn', '10 triệu', '#ffd36a', '#ffb8a6')],
[4, 'Anh xin khất', (t, u) => cuaMay(t, u, D('hai9r', 480, t, {}, { lo: 1.1, mieng: .3, xoay: .3, ...(t < T_(4, 'Người bán máy') ? NOI2(t) : {}) }, 1.3, 1020) + mayBao(930, 1000, .9) + D('bm9', 1430, t, {}, { lo: .5, xoay: -.3, mieng: .2, ...(t > T_(4, 'Người bán máy') ? NOI2(t) : {}) }, 1.3, 1020))],
[4, 'Có người khác', (t, u) => cuaMay(t, u, mayBao(930, 1000, .95) + D('bm9', 1430, t, { tayT: [-110, -90] }, { lo: .4, xoay: -.2, ...NOI2(t) }, 1.3, 1020), { z: 1.14, x: 1080, y: 520 })],
[4, 'Hải ngồi xuống', (t, u) => xuongM(t, u, AN9('hai9', 960, t, {}, { lo: 1.4, mieng: .5, nhin: [0, .7] }, 1.4, 1010), { z: 1.16, y: 640 })],
[4, 'Mấy hôm nữa', (t, u) => HX(t, u, { lo: 1.3, mieng: .4, ...NOI2(t) }, { z: 1.52 })],
[4, 'Anh gọi cho', (t, u) => man(t, 'toi', goiDen('19:' + (10 + Math.floor(u * 40)), 'toan9', 'Toàn').replace('đang gọi...', 'không trả lời') + hop(-190, 130, 380, 96, '#c0392b', 30, 0) + chu(0, 194, Math.max(1, Math.round(11 * noi(u, 0, .7))) + ' cuộc gọi', 48, '#fff', 800, 'middle'), { z: 1.12 + .05 * u })],
[4, 'Hai hôm sau', (t, u) => ngoaiDuong(t, u, g(`translate(${-60 + 520 * u},0)`, xeTai(900, 1000, .9, mayBao(-150, -176, .72))))],
[4, 'Mười triệu tiền', (t, u) => chu9([['Tiền cọc', 1, KEM, 90], ['− 10.000.000 đ', 1, '#ffb8a6', 170]], 440)],
// 4
[5, 'Không có máy', (t, u) => xuongM(t, u, D('hai9', 960, t, nghe9, { lo: 1.2, mieng: .4, ...NOI2(t) }, 1.35, 1030), { z: 1.14 })],
[5, 'Bên kia tiếc', (t, u) => F_(m9('cq9', { nham: .12 }), 'quan12', t, u, { lo: .8, mieng: .2, ...NOI2(t) })],
[5, 'Tính ra riêng', (t, u) => bang9([['Mất tiền cọc', '10 triệu', 1], ['Mất tiền công', '25 triệu', H(t, 5, 'anh mất chừng', .3)]], 330)],
[5, 'Chiều ấy Hải', (t, u) => oPhan(t, u, 0, hop(560, 190, 800, 620, 'none', 4, 16, '#f6f3e8') + g(`translate(${tron(560, 1100, em(u))},0)`, hop(-100, 150, 200 + 500 * 0, 700, '#978c7a', 60, 0)) + `<rect x="420" y="140" width="${tron(20, 700, em(u))}" height="720" fill="#978c7a"/>` + g(`translate(${tron(560, 1100, em(u))},${500 + 220 * Math.sin(u * 14)}) rotate(${14 * Math.sin(t * 5)})`, p('M-120,-60Q-60,-100 20,-70T130,-40Q150,30 90,70T-90,60Q-150,20 -120,-60z', '#a9c4cc', L, 9)))],
[5, 'Mơ vừa đi', (t, u) => xuongM(t, u, LUNG('hai9', 1040, t, 1.2, 1030) + MOD(520, t, {}, { lo: 1, mieng: .2, xoay: .3, nhin: [.5, .3] }, .92, 1000), { z: 1.12, o: 0, x: 860 })],
[5, 'Máy không về', (t, u) => F_(MO, 'xuong12', t, u, { lo: 1.1, mieng: .3, nhin: [.2, -.3], ...NOI2(t) })],
[5, 'Hải nói để', (t, u) => HX(t, u, { lo: 1.2, mieng: .1, nhin: [-.3, .4], ...NOI2(t) })],
[5, 'Mơ không nói', (t, u) => xuongM(t, u, D('hai9', 520, t, {}, { lo: 1.1, mieng: .3, nhin: [.5, .5], xoay: .3 }, 1.3, 1020) + be_(DIBO('mo9', tron(1300, 980, u), t * 1.4, {}, { lo: .6, nhin: [0, .7] }, .88, 1000)), { z: 1.12, o: 0 })],
[5, 'vẽ lại cái', (t, u) => oPhan(t, u, .8 * noi(u, 0, .7), phan_(1300, 760, 30, 1.6), { cu: 1 })],
// 5
[6, 'Tối ấy Hường', (t, u) => ban12(t, u, NB12('hg9', 960, t, { tayP: [36, -76], vat: g('translate(38,-88)', hop(-18, -34, 36, 66, '#bfe6f2', 6, 5)) }, { lo: .8, nhin: [.2, .6] }), batCom(700, 800))],
[6, 'Anh ra đây', (t, u) => GD_(t, u, { lo: 1.3, mieng: .3, ...NOI2(t) })],
[6, 'Một người bạn', (t, u) => anhKT(t, u, { tim: 1 })],
[6, 'Mười bảy tháng', (t, u) => anhKT(t, u, { tim: 1, ngay: 1, z: 1.3, yy: 670 })],
[6, 'Hải nhìn mãi', (t, u) => HD(t, u, { lo: 1.4, mieng: .4, nhin: [0, .5] })],
[6, 'Hay là nó', (t, u) => HD(t, u, { lo: 1.1, mieng: .1, nhin: [.4, -.3], ...NOI2(t) }, { z: 1.54 })],
[6, 'Hường hỏi thế', (t, u) => GD_(t, u, { lo: .8, mieng: .1, nhin: [.3, 0], ...NOI2(t) })],
[6, 'Hải mở lại', (t, u) => tinT(t, u, [['a', -290, ['Bác nằm viện nào', 'để tao tới thăm?'], 1], ['b', -170, ['Thôi, mày cứ làm đi.'], 1], ['a', -90, ['Bác mổ ở viện nào?'], H(t, 6, 'Anh đã hỏi', .3)], ['b', -10, ['Dạo này đông việc không?'], H(t, 6, 'Anh đã hỏi', .3)], ['a', 70, ['Viện nào hả mày?'], H(t, 6, 'Cả ba lần', .3)], ['b', 150, ['Mày ăn cơm chưa?'], H(t, 6, 'Toàn đều nói', .3)]], { gio: '21:10' })],
[6, 'Hường không trách', (t, u) => ban12(t, u, NB12('hg9', 1180, t, {}, { lo: 1, mieng: .2, nhin: [-.3, .4], ...NOI2(t) }) + NB12('hai9n', 740, t, {}, { lo: 1.4, mieng: .5, nhin: [0, .7] }), '')],
[6, 'mình nhịn ăn', (t, u) => luoi + [...Array(9)].map((_, i) => lan_(kep(u * 14 - i), batCom(330 + (i % 3) * 170, 330 + Math.floor(i / 3) * 190, 1.5))).join('') + p('M900,520H1080M1030,470L1086,520L1030,570', 'none', KEM, 16) + lan_(H(t, 6, 'để người ta', .3), langHoa(1310, 800, 1.5) + langHoa(1620, 800, 1.5))],
// 6
[7, 'Sáng hôm sau', (t, u) => diXe9(t, u)],
[7, 'Trên đường anh', (t, u) => F_(HR, 'pho', t, u, { lo: .9, mieng: .1, nhin: [.2, 0], mu: '#4f7a9a', ...NOI2(t) })],
[7, 'Quán có hai', (t, u) => quanTC(t, u, banQ(1500, 1000, 1) + g('translate(600,0)', D('pv1', 0, t, { chan: 'an' }, { nhin: [.4, .4] }, 1.1, 1010)) + banQ(600, 1010, 1.15, 1), { kho: 1 })],
[7, 'Hai lẵng hoa', (t, u) => quanTC(t, u, langHoa(760, 1010, 1.9, 1) + langHoa(1180, 1010, 1.9, 1), { hoa: 0, ban: 0, z: 1.1 })],
[7, 'Toàn từ trong', (t, u) => quanTC(t, u, D('hai9r', 520, t, {}, { lo: .8, xoay: .3, mieng: .2 }, 1.3, 1030) + D('toan9', 1160, t, {}, { lo: 1.4, mieng: .5, xoay: -.3, nhin: [-.6, 0] }, 1.3, 1020), { kho: 1 })],
[7, 'Rồi nó cười', (t, u) => quanTC(t, u, D('toan9', 1060, t, { tayT: [-130, -190] }, { mieng: -1, lo: .1, xoay: -.3, ...NOI2(t) }, 1.3, 1030) + D('hai9r', 780, t, {}, { lo: .8, xoay: .3, mieng: .2 }, 1.33, 1030), { kho: 1, z: 1.1, y: 520 })],
[7, 'Hải nói tao', (t, u) => F_(HR, 'quan12', t, u, { lo: .9, mieng: .2, ...NOI2(t) })],
[7, 'Toàn lau cái', (t, u) => lauBan(t, u, 1)],
[7, 'Hải hỏi khẽ', (t, u) => F_(HR, 'quan12', t, u, { lo: 1.1, mieng: .2, nhin: [.3, .1], ...NOI2(t) }, { z: 1.52 })],
[7, 'Cái khăn trên', (t, u) => lauBan(t, u, 0)],
// 7
[8, 'Toàn không nhìn', (t, u) => F_(TOA, 'quan12', t, u, { lo: .8, mieng: .3, xoay: .5, nhin: [.7, .3], ...NOI2(t) })],
[8, 'Hải nói tao', (t, u) => bang9([['Mất máy', 'người khác mua', 1], ['Mất cọc', '10 triệu', H(t, 8, 'Mất cả cọc', .3), '#ffb8a6'], ['Mất đơn hàng', '30 bộ bàn ghế', H(t, 8, 'mất cả đơn', .3), '#ffb8a6']], 260)],
[8, 'Mỗi mình mày', (t, u) => F_(TOA, 'quan12', t, u, { lo: -.7, mieng: .5, nhin: [-.3, 0], ...NOI2(t) }, { z: 1.52 })],
[8, 'Hải nghe thấy', (t, u) => F_(HR, 'quan12', t, u, { lo: 1.5, mieng: .4, ...NOI2(t) })],
[8, 'Người khách duy', (t, u) => quanTC(t, u, DIBO('pv1', tron(700, 200, u), t * 1.6, {}, { xoay: -.6, nhin: [-.6, 0] }, 1.2, 960) + D('hai9r', 960, t, {}, { lo: 1, mieng: .3 }, 1.3, 1040) + D('toan9', 1360, t, {}, { lo: 1, mieng: .4, xoay: -.5, nhin: [-.8, 0] }, 1.3, 1030), { kho: 1, ban: 0 })],
[8, 'rồi quay lại', (t, u) => F_(TOA, 'quan12', t, u, { lo: -.4, mieng: .5, nhin: [-.2, .2] }) + `<ellipse cx="860" cy="650" rx="70" ry="36" fill="#d8402c" opacity=".22"/><ellipse cx="1060" cy="650" rx="70" ry="36" fill="#d8402c" opacity=".22"/>`],
[8, 'Bạn bè mà', (t, u) => quanTC(t, u, D('hai9r', 640, t, {}, { lo: 1.4, mieng: .4, xoay: .3, nhin: [.4, .3] }, 1.33, 1030) + D('toan9', 1200, t, { tayT: [-150, -170], gT: 1 }, { lo: -.8, mieng: .7, xoay: -.3, nhin: [-.6, 0], ...NOI2(t) }, 1.33, 1030), { kho: 1, z: 1.1, y: 520 })],
[8, 'Ngày xưa tao', (t, u) => duoiNuoc(t, u, 300, noi(u, 0, .4))],
// 8
[9, 'Hải không cãi', (t, u) => F_(HR, 'quan12', t, u, { lo: 1.4, mieng: .5, nhin: [0, .7] })],
[9, 'Anh dắt xe', (t, u) => quanTC(t, u, banQ(960, 1010, 1.9) + muBH(960, 756, .8), { hoa: 0, ban: 0, z: 1.08, y: 540 })],
[9, 'Đi được nửa', (t, u) => veDuong(t, u)],
[9, 'Đáng lẽ anh', (t, u) => haiSo(t, 1, 'Mạng của Hải', '1 mạng', H(t, 9, 'thế mạng tao', .4), 'giá', '40 triệu?', KEM, '#ffb8a6')],
[9, 'Nhưng rồi anh', (t, u) => F_(HR, 'cong11', t, u, { lo: 1.1, mieng: .1, nhin: [.3, -.2] })],
[9, 'Điện thoại rung', (t, u) => veDuong(t, u, 1)],
[9, 'Trang của Toàn', (t, u) => man(t, 'toi', giaoDien('11:26', 'Trang cá nhân', '#5a6a74', `<circle cy="-190" r="96" fill="#c9d2d6"/><circle cy="-214" r="34" fill="#aab5ba"/><path d="M-64,-120Q0,-190 64,-120z" fill="#aab5ba"/>` + chu(0, -30, 'Người dùng', 42, XAM, 700, 'middle') + chu(0, 60, 'Không gửi được', 40, '#d8402c', 800, 'middle') + chu(0, 112, 'tin nhắn', 40, '#d8402c', 800, 'middle')), { z: 1.14 + .05 * u })],
[9, 'Ba mươi năm', (t, u) => haiSo(t, 1, 'Bạn bè', '30 năm', H(t, 9, 'chỉ bằng một', .3), 'Chặn', '1 lần bấm', KEM, '#ffb8a6')],
];
const TAP = taoTap({ so: 2, ten: 'Mấy hôm nữa', tenTap: 'MỘT CHỮ CHO · TẬP 2', moTen: 'Hải người thợ', CANH, ket: ['TẬP 3', 'NGƯỜI CÙNG BÀN'], GHEP2: ['bạn thân', 'thợ mộc', 'máy bào', 'khai trương', 'trà chanh', 'lẵng hoa', 'giấy tờ', 'ngân hàng', 'thuê bao', 'liên lạc', 'tiết kiệm', 'bàn ghế', 'tiền cọc', 'tiền công', 'vợ chồng', 'tin nhắn', 'điện thoại', 'mũ bảo', 'bảo hiểm', 'xin lỗi', 'giận dữ', 'xấu hổ'] });
const TIENG = [['ting', 1, 'Bốn trăm người', -19], ['tram', 1, 'Mười lăm ngày', -17], ['ting', 3, 'Đầu tháng tư', -19], ['cham', 4, 'còn đúng mười', -17], ['tram', 4, 'Mười triệu tiền', -18], ['tram', 6, 'Mười bảy tháng', -18], ['cham', 7, 'Cái khăn trên', -18], ['ting', 9, 'Điện thoại rung', -18], ['tram', 9, 'Trang của Toàn', -17]];
const khung = TAP.khung, HET = TAP.HET;
