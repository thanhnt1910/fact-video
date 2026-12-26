// Số tối thiểu, tập 5: Mười hai triệu trong tủ. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const NHd = m9('nghian', { nham: .12 }), NHt = m9('nghia', { nham: .08 }), BIN5 = m9('bin', { nham: .02 });
const FACE = (f, ai, t, u, d = {}, o = {}) => f(ai, t, u, d, { x: 960, z: 1.48, sl: .5, ...o });
const NOI = (t, k = .5) => ({ noi: k * tieng_(t) });
const mam5 = [[-260, '#e8c25a'], [0, '#7fa85a'], [260, '#c98a5a']].map(([a, m]) => `<ellipse cx="${960 + a}" cy="794" rx="96" ry="24" fill="#fff" stroke="${L}" stroke-width="6"/><ellipse cx="${960 + a}" cy="789" rx="62" ry="13" fill="${m}"/>`).join('');
const banHai = (t, u, dn = {}, dv = {}, o = {}, tay = {}) => banN(t, u, NB11('nghian', 690, t, tay.n || {}, dn) + NB11('van', 1230, t, tay.v || {}, dv), o.vat || '', { dem: 1, z: 1.14, y: 640, ...o }) + (o.dem === 0 ? '' : sangN());
const giayBn_5 = (x = 960) => hop(x - 90, 782, 180, 16, '#fffbe6', 3, 5) + hop(x - 74, 772, 150, 14, '#fdfcf6', 3, 5);
const san5 = (t, u, dn = {}, dv = {}, o = {}) => nha11(t, u, AN9('nghia', 640, t, {}, { xoay: .3, nhin: [.4, .3], lo: 1.3, mieng: .4, ...dn }, 1.25, 1010) + ngoiGhe(1240, t, {}, { xoay: -.3, nhin: [-.5, .5], lo: .8, mieng: .2, ...dv }, 'van', 1.24, 830) + hop(1150, 850, 180, 24, '#9a6b45', 6, 8) + p('M1172,874V1000M1308,874V1000', 'none', L, 22) + p('M1172,874V1000M1308,874V1000', 'none', '#9a6b45', 11), { z: 1.12, tu: 0, ...o });
const muiT = (d, k) => { const m = d.match(/M(\d+),(\d+)H(\d+)/), a = +m[1], y = +m[2], b = +m[3], e = a + (b - a) * kep(k); return k <= 0 ? '' : p(`M${a},${y}H${e}M${e - 34},${y - 34}L${e},${y}L${e - 34},${y + 34}`, 'none', '#ffd36a', 16); };
const CANH = [
// 1
[1, 'Năm rưỡi chiều', (t, u) => nha11(t, u, DIBO('nghia', 330 + 200 * u, t, {}, { lo: .7, mieng: -.1, xoay: .4, nhin: [.5, .1] }, 1.3, 1020), { z: 1.08 })],
[1, 'Mâm cơm đã', (t, u) => banN(t, u, '', longBan(960, 804, 1.5), { z: 1.24, y: 700 })],
[1, 'Vân ngồi bên', (t, u) => banN(t, u, NB11('van', 1180, t, {}, { lo: .5, mieng: .1, nhin: [0, .3], xoay: 0 }), longBan(720, 804, 1.2), { z: 1.16, y: 650 })],
[1, 'Nghĩa treo áo', (t, u) => FACE(NHt, 'nha11', t, u, { mieng: -.3, lo: .6, nhin: [-.4, .1], ...NOI(t) })],
[1, 'Vân mở cái', (t, u) => banN(t, u, NB11('van', 960, t, {}, { lo: .5, mieng: .1, nhin: [0, .8], xoay: 0 }), comNho(960, 800, 1.6, 0), { z: 1.26, y: 650 })],
[1, 'Hộp sạch trơn', (t, u) => hopCom11(t, u, { com: 0, trung: 0 })],
[1, 'Cô hỏi rất', (t, u) => FACE(VA, 'nha11', t, u, { lo: .4, mieng: 0, nhin: [.1, 0], ...NOI(t, .4) }, { z: 1.54 })],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Bốn tháng nay')), 1],
[2, 'Bốn tháng nay', (t, u) => cvien11(t, u, ngoiGhe(860, t, {}, { lo: 1, mieng: .3, nhin: [.3, .4] }), { z: 1.12 })],
[2, 'Phong bì lương', (t, u) => luoi + g(`translate(520,520) scale(1.05)`, the11(0, 0, 1, -7)) + muiT('M850,520H1060', noi(u, .05, .4)) + lan_(noi(u, .3, .5), g('translate(1440,530) rotate(4)', PB(0, 0, 0, 'LƯƠNG', 1.5, '#f3e3c0', 2)))],
[2, 'Trưa nay Vân', (t, u) => congTy(t, u, LUNG('van', 720, t, 1.25, 1040), { co: 1, z: 1.08 })],
[2, 'và thấy hai', (t, u) => khoaCan(t, u, 1)],
// 2
[3, 'Nghĩa nói anh', (t, u) => FACE(NHt, 'nha11', t, u, { mieng: -.1, lo: .8, nhin: [.3, .2], ...NOI(t) })],
[3, 'Vân không nói', (t, u) => FACE(VA, 'nha11', t, u, { lo: .5, mieng: .2, nhin: [0, .2] })],
[3, 'Cô đặt lên', (t, u) => banGo('#a5733f', '#8f6236') + coCong(960, 520, 2.6 + .1 * u, -6) + gocToi],
[3, 'Cao tới đây', (t, u) => FACE(VA, 'nha11', t, u, { lo: .6, mieng: .1, nhin: [.1, 0], ...NOI(t) }, { z: 1.52 })],
[3, 'Trong nhà chỉ', (t, u) => nha11(t, u, '', { x: 1240, y: 660, z: 1.7 })],
[3, 'Nghĩa ngồi xuống', (t, u) => san5(t, u)],
[3, 'Bài nói ấy', (t, u) => FACE(NHt, 'nha11', t, u, { lo: 1.1, mieng: .3, nhin: [0, .4] })],
[3, 'Tập trên đường', (t, u) => phoDung(t, 4200 + 900 * u, GIO.som, xeCu10(960, 1000, 1.15) + g('translate(900,866) scale(1.15)', nguoi('nghia', { chanT: [70, 90], chanP: [90, 90], tayT: [120, -80], tayP: [130, -80], dau: { mu: '#4f7f98', xoay: .5, nhin: [.5, .1], lo: 1, ...NOI(t, .4) } })), 0, 1.06)],
[3, 'tập dưới gầm', (t, u) => gamCau(t, u, D('nghia', 960, t, {}, { lo: 1, mieng: .1, ...NOI(t, .4) }, 1.3, 1030))],
  [3, 'tập trước gương', (t, u) => soiGuong11(t, u, { lo: 1, mieng: 0, ...NOI(t, .3) })],
[3, 'Bây giờ anh', (t, u) => FACE(NHt, 'nha11', t, u, { mieng: .4, lo: 1.4, nhin: [.1, .7] }, { z: 1.54 })],
[3, 'Anh chỉ nói', (t, u) => FACE(NHt, 'nha11', t, u, { mieng: .4, lo: 1.5, nhin: [.3, -.1], noi: .5 * dang(t, 3, 'Anh xin lỗi', 'Vân hỏi bốn') }, { z: 1.6 })],
[3, 'Vân hỏi bốn', (t, u) => FACE(VA, 'nha11', t, u, { lo: .7, mieng: .1, nhin: [-.2, .2], ...NOI(t) })],
[3, 'Công viên', (t, u) => cvien11(t, u, '', { z: 1.16 })],
[3, 'Gầm cầu Vân', (t, u) => gamCau(t, u, D('nghia', 960, t, {}, { lo: 1.2, mieng: .4, nhin: [0, .4] }, 1.25, 1010), { z: 1.1 })],
[3, 'Vân quay mặt', (t, u) => FACE(VA, 'nha11', t, u, { lo: 1.1, mieng: .4, nhin: [.8, .2], xoay: .5 * noi(u, .05, .4) }, { z: 1.52 })],
[3, 'Cô nhớ ra', (t, u) => quay(960, 560, 1.08 + .05 * u, R9 + '1340" fill="#cfd9c0"/>' + hop(420, 130, 1080, 560, '#8fa9b5', 6, 14, '#8a6242') + `<clipPath id="cs${_id}"><rect x="428" y="138" width="1064" height="544"/></clipPath><g clip-path="url(#cs${_id++})">${mua11(t)}</g>` + p('M960,130V690M420,410H1500', 'none', '#8a6242', 12) + p('M-500,860H2500V1700H-500z', '#c9a27c', L, 8) + D('van', 960, t, {}, { lo: .3, mieng: -.4, nhin: [.3, -.1] }, 1.35, 1130) + hop(560, 850, 800, 44, '#a5733f', 8, 9) + hop(600, 894, 720, 400, '#8a5c34', 0, 8) + hop(1080, 812, 170, 38, '#e9e2cf', 4, 6)) + gocToi],
[3, 'còn mừng thầm', (t, u) => khoN(t, u, NGD(960, t, {}, { mieng: -.4 }), { z: 1.1 })],
// 3
[4, 'Rồi Vân giận', (t, u) => FACE(VA, 'nha11', t, u, { lo: -.7, mieng: .5, nhin: [-.1, .1] }, { z: 1.56 })],
[4, 'Em không giận', (t, u) => san5(t, u, {}, { lo: -.4, mieng: .2, ...NOI(t) }, { z: 1.18 })],
[4, 'Em giận là', (t, u) => FACE(VA, 'nha11', t, u, { lo: .4, mieng: .4, nhin: [-.2, .2], ...NOI(t) }, { z: 1.58 })],
[4, 'Nghĩa nói anh', (t, u) => FACE(NHt, 'nha11', t, u, { mieng: .3, lo: 1.3, nhin: [.3, -.1], ...NOI(t) })],
[4, 'Anh sợ em lo hay', (t, u) => haiSo(t, 1, 'Anh sợ', 'em lo', H(t, 4, 'hay anh sợ', .3), 'hay anh sợ', 'em hết nể')],
[4, 'Câu hỏi ấy', (t, u) => FACE(NHt, 'nha11', t, u, { mieng: .5, lo: 1.5, nhin: [0, .8] }, { z: 1.58 })],
[4, 'Từ trong buồng', (t, u) => FACE(BIN5, 'nha11', t, u, { lo: 1.4, mieng: .5, nhin: [-.2, -.1], noi: .5 * dang(t, 4, 'Mẹ đừng mắng', 'Bin đứng ở') }, { z: 1.5 })],
[4, 'Bin đứng ở', (t, u) => nha11(t, u, hop(100, 236, 200, 564, '#4a3a2c', 4, 9) + BE(250, t, {}, { lo: 1.2, mieng: .4, nhin: [.5, .1], xoay: .3 }, 1, 1010) + g('translate(262,476) rotate(12)', hop(-26, -11, 52, 22, '#e8f4fb', 6, 4)), { z: 1.3, x: 480, y: 660 })],
[4, 'Vân nhìn con', (t, u) => FACE(VA, 'nha11', t, u, { lo: 1.1, mieng: .4, nhin: [-.7 + 1.4 * H(t, 4, 'rồi nhìn chồng', .3), .1], xoay: -.25 + .5 * H(t, 4, 'rồi nhìn chồng', .3) }, { z: 1.52 })],
[4, 'Cô hiểu ra', (t, u) => baMat(t, u, ['nghia', 'van', 'bin'], i => ({ lo: 1.2, mieng: .4, nhin: [[.5, .3], [0, .5], [-.5, .3]][i] }), 'nha11')],
[4, 'Lúc ấy cô', (t, u) => FACE(VA, 'nha11', t, u, { lo: 1.6, mieng: .7, mi: .3 }, { z: 1.6 }) + le(960, 1.6, t)],
// 4
[5, 'Bin ngủ rồi', (t, u) => nha11(t, u, g('translate(960,930) scale(1.25)', p('M-380,40H380L440,110H-440z', '#c9b98f', L, 9) + hop(-330, -46, 200, 90, '#fff', 30, 8) + g('translate(-210,0) rotate(-90) scale(.42)', dauNV('bin', { mi: 1, lo: .2, mieng: -.1 })) + p(`M-150,40Q-140,${-60 - 4 * Math.sin(t * 2.4)} 0,-54T350,0V60H-150z`, '#7f9ac0', L, 9)), { tu: 0, quat: 0, dem: 1, z: 1.2, y: 700 }) + sangN()],
[5, 'Vân lau mặt', (t, u) => banN(t, u, NB11('van', 960, t, { tayP: [60 + 70 * Math.sin(t * 3), -34], tayT: [-60, -40] }, { lo: .3, mieng: .2, nhin: [.2, .7], xoay: 0 }), g(`translate(${1040 + 84 * Math.sin(t * 3)},800)`, p('M-60,0q10,-26 60,-20t60,20z', '#e2a05a', L, 6)), { dem: 1, z: 1.2, y: 660 }) + sangN()],
[5, 'Cô nói giờ', (t, u) => FACE(VA, 'nha11d', t, u, { lo: -.1, mieng: .2, nhin: [-.2, 0], ...NOI(t) })],
[5, 'Nghĩa mở cốp', (t, u) => '<rect width="1920" height="1080" fill="#4a5460"/>' + g(`translate(960,560) scale(${1 + .05 * u})`, p('M-560,-60Q-560,-330 0,-330T560,-60V240Q560,330 440,330H-440Q-560,330 -560,240z', '#6f8a8c', L, 14) + p('M-470,-40Q-470,-250 0,-250T470,-40V190Q470,250 390,250H-390Q-470,250 -470,190z', '#1c242a', L, 9) + p('M-440,230V60Q-300,-20 -180,40T140,20T440,70V230z', '#3f7fb0', L, 8) + p('M-300,60q60,60 30,150M80,40q-30,80 30,170', 'none', '#2f6289', 7) + g(`translate(0,${-90 * noi(u, .2, .6)})`, [0, 1, 2, 3].map(i => g(`translate(${-90 + i * 60},${-10 - 14 * i}) rotate(${-12 + 8 * i})`, hop(-90, -60, 180, 120, '#fdfcf6', 4, 6) + p('M-64,-26H60M-64,4H30', 'none', '#aab3b0', 7))).join(''))) + gocToi],
[5, 'Vân cầm bút', (t, u) => banHai(t, u, { lo: 1.2, mieng: .4, nhin: [.4, .7] }, { lo: .2, mieng: .1, nhin: [-.2, .8] }, { vat: giayBn_5(1130) + giay10(860, 806, 0, 1.2) }, { v: { tayT: [-66, -52], gT: 1, tayP: [50, -40], vat: g('translate(-66,-60) rotate(-24)', p('M0,24L-6,8V-56H6V8z', '#2f5a9a', L, 4)) } })],
[5, 'Thẻ cũ nợ', (t, u) => giayT(t, u, 'Nợ', [['Thẻ cũ', 'gần 56 triệu', 1], ['Thẻ mới', 'gần 16 triệu', H(t, 5, 'Thẻ mới gần', .3)], ['Tổng cộng', 'hơn 71 triệu', H(t, 5, 'Tổng cộng hơn', .3), '#c0392b']])],
[5, 'Cô hỏi thế', (t, u) => FACE(VA, 'nha11d', t, u, { lo: .4, mieng: .1, nhin: [-.2, .1], ...NOI(t) })],
[5, 'Nghĩa cộng lại', (t, u) => giayT(t, u, 'Đã trả', [['Bốn lần trả', '6,7 triệu', H(t, 5, 'Bốn lần trả', .3), '#2f7a4a']])],
[5, 'Còn tiền mình', (t, u) => FACE(VA, 'nha11d', t, u, { lo: .6, mieng: .1, nhin: [-.1, .4], ...NOI(t) }, { z: 1.54 })],
[5, 'Viện phí của', (t, u) => giayT(t, u, 'Đã tiêu', [['Viện phí của con', '5 triệu', 1], ['Quạt, xăng, cơm', '6 triệu', H(t, 5, 'cái quạt xăng', .3)], ['4 phong bì × 15', '60 triệu', H(t, 5, 'bốn cái phong', .3)], ['Cộng lại', '71 triệu', H(t, 5, 'Bảy mươi mốt', .3), '#c0392b']])],
// 5
[6, 'Hai vợ chồng', (t, u) => banHai(t, u, { lo: 1.1, mieng: .3, nhin: [.4, .7] }, { lo: .9, mieng: .3, nhin: [-.4, .7] }, { vat: giayBn_5() })],
[6, 'Tiêu bảy mươi', (t, u) => giayT(t, u, 'Sao lại thế?', [['Tiêu', '71 triệu', 1], ['Đã trả', '6,7 triệu', H(t, 6, 'Đã trả sáu', .3), '#2f7a4a'], ['Vẫn còn nợ', 'hơn 71 triệu', H(t, 6, 'Mà vẫn còn', .3), '#c0392b']], { khoanh: H(t, 6, 'hơn bảy mươi mốt', .7) })],
[6, 'Vân hỏi thế', (t, u) => FACE(VA, 'nha11d', t, u, { lo: 1, mieng: .3, nhin: [-.2, .1], ...NOI(t) })],
[6, 'Nghĩa chỉ vào', (t, u) => bang9([['Phí', 'hơn 2 triệu', 1], ['Lãi', 'khoảng 5 triệu', H(t, 6, 'Lãi khoảng năm', .3)], ['Cộng lại', 'hơn 7 triệu', H(t, 6, 'Cộng lại hơn', .3), '#ffb8a6']], 250)],
[6, 'Vậy là bốn', (t, u) => luoi + chu(960, 290, 'Mồng năm hằng tháng', 70, KEM, 700, 'middle') + [6, 7, 8, 9].map((n, i) => lan_(noi(u, i * .12, i * .12 + .12), hop(330 + i * 330, 380, 270, 260, '#143240', 26, 9) + chu(465 + i * 330, 470, 'THÁNG ' + n, 48, KEM, 800, 'middle') + (n < 10 || 1 ? p(`M${405 + i * 330},555l44,44l84,-88`, 'none', '#9be0ac', 20) : ''))).join('')],
[6, 'Mà chỗ tiền', (t, u) => haiSo(t, 1, 'Đã trả', '6,7 triệu', H(t, 6, 'chưa đủ trả', .3), 'Phí và lãi', 'hơn 7 triệu', '#9be0ac', '#ffb8a6')],
[6, 'Tiền gốc thì', (t, u) => luoi + chu(960, 300, 'Tiền gốc', 76, KEM, 700, 'middle') + hop(360, 400, 1200, 200, '#143240', 30, 10) + '<rect x="372" y="412" width="1176" height="176" rx="22" fill="#d8553a"/>' + chu(960, 530, 'chưa động tới', 96, '#fff', 800, 'middle')],
[6, 'Vân gạch chân', (t, u) => saoKe11(t, u, { ngay: '20/9', no: '54.968.000 đ', tt: '2.748.000 đ', z: 1.08, y: 490 }) + g('translate(960,490) rotate(-1.5)', p(`M-60,${232}H${-60 + 610 * noi(u, .1, .5)}`, 'none', '#2f5a9a', 14))],
[6, 'Cô nói em', (t, u) => FACE(VA, 'nha11d', t, u, { lo: .5, mieng: .2, nhin: [0, .3], ...NOI(t) }, { z: 1.52 })],
[6, 'Hóa ra trả', (t, u) => chu9([['Trả tối thiểu', 1, KEM, 130], ['là nợ được lâu nhất', H(t, 6, 'là nợ được', .3), '#ffb8a6', 130]], 470)],
// 6
[7, 'Vân ngồi im', (t, u) => FACE(VA, 'nha11d', t, u, { lo: .8, mieng: .1, nhin: [.6 * noi(u, .5, .8), -.1] }, { z: 1.5 })],
[7, 'rồi đứng dậy', (t, u) => nha11(t, u, LUNG('van', 1500, t, 1.3, 1030, { tay: [60, -300] }), { dem: 1, moTu: noi(u, .4, .7), z: 1.24, x: 1340, y: 640 }) + sangN()],
[7, 'Cô lấy ra', (t, u) => banHai(t, u, { lo: 1, mieng: .3, nhin: [.3, .7] }, { lo: .4, mieng: 0, nhin: [-.5, .3] }, { vat: pbNgang(860, 806, 1.7, 2) })],
[7, 'Ngoài phong bì', (t, u) => banGo('#b98a5c', '#a3764b') + g(`translate(960,560) scale(${1 + .05 * u})`, hop(-520, -290, 1040, 600, '#d9c79c', 10, 10) + hop(-520, -320, 1040, 600, '#f3e3c0', 10, 11) + p('M-512,-312L0,-60L512,-312', 'none', '#b99f6c', 9) + chu(0, 70, 'Để dành', 120, '#2f5a9a', 800, 'middle') + chu(0, 200, 'cho bố nó', 120, '#2f5a9a', 800, 'middle')) + gocToi],
[7, 'Từ tháng sáu', (t, u) => luoi + [6, 7, 8, 9].map((n, i) => lan_(noi(u, i * .14, i * .14 + .14), hop(330 + i * 330, 330, 270, 260, '#143240', 26, 9) + chu(465 + i * 330, 420, 'THÁNG ' + n, 48, KEM, 800, 'middle') + chu(465 + i * 330, 530, '3 triệu', 66, '#ffd36a', 800, 'middle'))).join('')],
[7, 'Em định gom', (t, u) => luoi + g('translate(960,860) scale(1.6)', xeCu10(0, 0, 1).replace(/#6f8a8c/g, '#d5604a')) + chu(960, 210, 'xe cho anh đi làm', 84, KEM, 800, 'middle')],
[7, 'Xe anh đi', (t, u) => FACE(VA, 'nha11d', t, u, { lo: .9, mieng: 0, nhin: [-.2, .2], ...NOI(t) })],
[7, 'Nghĩa mở ra', (t, u) => banGo('#b98a5c', '#a3764b') + g(`translate(960,${560}) scale(${1 + .04 * u})`, g(`translate(0,${-120 * noi(u, 0, .4)})`, [0, 1, 2, 3, 4].map(i => toTien(-160 + i * 76, -110 - i * 6, -10 + i * 5, i % 2 ? '#6fa3b8' : '#b58f7a', '500.000', 2)).join('')) + PB(0, 120, -2, 'cho bố nó', 2, '#f3e3c0', 2)) + lan_(H(t, 7, 'Mười hai triệu', .3), chuTo('12.000.000 đ', 960, 250, 150, '#ffd36a')) + gocToi],
[7, 'Anh nhận ra', (t, u) => FACE(NHd, 'nha11d', t, u, { lo: 1.4, mieng: .5, nhin: [0, .8] }, { z: 1.54 })],
[7, 'Đó chính là', (t, u) => luoi + g('translate(360,470) scale(.72)', the11(0, 0, 1, -6)) + muiT('M590,470H730', H(t, 7, 'đưa cho vợ', .3)) + lan_(H(t, 7, 'đưa cho vợ', .3), g('translate(960,470)', PB(0, 0, 3, 'LƯƠNG', .9))) + muiT('M1190,470H1330', H(t, 7, 'Vợ anh cất', .3)) + lan_(H(t, 7, 'Vợ anh cất', .3), tuAo(1530, 720, .92, 0)) + chu(960, 860, 'vẫn là một món tiền', 72, '#ffd36a', 800, 'middle')],
[7, 'Mà anh thì', (t, u) => FACE(NHd, 'nha11d', t, u, { lo: 1.5, mieng: .6, mi: .35 }, { z: 1.58 }) + le(960, 1.58, t)],
[7, 'Bốn tháng tiền', (t, u) => haiSo(t, 1, 'Tiền trong tủ', 'nằm im', H(t, 7, 'Còn lãi của', .3), 'Lãi mỗi năm', '30%', KEM, '#ffb8a6')],
[7, 'Hai người nhìn', (t, u) => baMat(t, u, ['nghian', 'van'], i => { const c = H(t, 7, 'cả hai cùng', .4), l = H(t, 7, 'Cười xong thì', .4); return { lo: 1 - .6 * c, mieng: .3 - 1.2 * c, noi: .5 * c * (1 - l) * Math.abs(Math.sin(t * 7)), mi: 1 - .6 * c, xoay: i ? -.3 : .3, nhin: [i ? -.6 : .6, 0] }; }, 'nha11d')],
// 7
[8, 'Vân cầm bút', (t, u) => FACE(VA, 'nha11d', t, u, { lo: 0, mieng: .1, nhin: [-.2, 0], ...NOI(t) })],
[8, 'Nghĩa mở ví', (t, u) => banGo('#a5733f', '#8f6236') + g(`translate(${700},540) scale(1)`, the11(0, 60 * (1 - noi(u, 0, .4)), 1.1, -7, M2.m, M2.m2, M2.so)) + g('translate(1390,540) rotate(4)', `<rect x="-270" y="-170" width="540" height="340" rx="28" fill="none" stroke="#f3dfb4" stroke-width="9" stroke-dasharray="34 24"/>` + lan_(H(t, 8, 'Còn tấm kia', .3), chu(0, 50, '?', 190, '#f3dfb4', 800, 'middle'))) + gocToi],
[8, 'Mặt Nghĩa tái', (t, u) => FACE(m9('nghian', { nham: -.12 }), 'nha11d', t, u, { lo: 1.5, mieng: .5, mohoi: 1, nhin: [.1, .2] }, { z: 1.58 })],
[8, 'Trưa nay anh', (t, u) => tiemK(t, u, D('kien', 1200, t, { tayT: [-110, -110], gT: 1 }, { xoay: -.3, nhin: [-.5, .1], mieng: -.7 }, 1.3, 1000) + tuKinh11(pos11(930, 726, .32) + the11(770, 776, .2, -6)) + D('nghia', 560, t, {}, { xoay: .35, nhin: [.6, .1], lo: 1, mieng: .3 }, 1.35, 1060), { z: 1.1 })],
[8, 'Để cả mã', (t, u) => '<rect width="1920" height="1080" fill="#cfe6ee"/>' + p('M0,130L1920,40M0,980L1920,900', 'none', '#a9c9d4', 14) + the11(680, 540, 1.35, -8) + g('translate(1430,600) rotate(6)', hop(-270, -160, 540, 320, '#fff8dc', 5, 8) + chu(0, -60, 'mã mở thẻ', 52, XAM, 700, 'middle') + chu(0, 70, '• • • • • •', 110, '#2f5a9a', 800, 'middle')) + gocToi],
[8, 'Chủ tiệm hẹn', (t, u) => KI('tiemk', t, u, { mieng: -.8, lo: .1, nhin: [-.2, 0] }, { x: 960, z: 1.48 })],
[8, 'Vân hỏi anh', (t, u) => FACE(VA, 'nha11d', t, u, { lo: 1.2, mieng: .4, nhin: [-.2, 0], ...NOI(t) }, { z: 1.54 })],
[8, 'Nghĩa chỉ biết', (t, u) => FACE(NHd, 'nha11d', t, u, { lo: 1.4, mieng: .4, nhin: [.2, .5] })],
[8, 'Lúc trưa ngồi', (t, u) => man(t, 'toi', goiDen('13:25', 'van', 'Vân').replace('đang gọi...', 'gọi nhỡ') + hop(-190, 130, 380, 96, '#c0392b', 30, 0) + chu(0, 194, '5 cuộc gọi', 48, '#fff', 800, 'middle'), { z: 1.14 + .05 * u })],
[8, 'Tấm thẻ ấy', (t, u) => luoi + chu(960, 250, 'Thẻ cũ', 80, KEM, 800, 'middle') + hop(260, 400, 1400, 200, '#143240', 30, 10) + `<rect x="272" y="412" width="${1376 * (.927 - .9 * H(t, 8, 'Nhưng nếu người', .8) + .9 * H(t, 8, 'rồi quẹt ra', .8))}" height="176" rx="22" fill="#d8553a"/>` + chu(960, 790, H(t, 8, 'Nhưng nếu người', .1) ? 'trả vào, rồi quẹt ra' : 'còn trống hơn 4 triệu', 100, '#ffd36a', 800, 'middle')],
[8, 'thì quẹt bao', (t, u) => posCan(t, u, '? ? ?', { sang: 1, the_: 1 })],
// 8
[9, 'Chín giờ tối', (t, u) => nha11(t, u, D('coxoi', 1420, t, {}, { xoay: -.3, nhin: [-.6, .1], lo: .6 }, 1.25, 1010) + BE(1130, t, {}, { lo: 1, mieng: .3, nhin: [-.5, -.2] }, 1, 1010) + D('van', 620, t, {}, { xoay: .3, nhin: [.6, .2], lo: .9, mieng: .1 }, 1.28, 1020), { dem: 1, tu: 0, quat: 0, z: 1.1 }) + sangN()],
[9, 'chở nhau đi', (t, u) => phoDung(t, 5200 + 700 * u, GIO.dem, xeCu10(960, 1000, 1.15) + g('translate(830,850) scale(1.1)', nguoi('van', { chanT: [70, 90], chanP: [90, 90], tayT: [70, -110], tayP: [80, -110], dau: { mu: '#d98a72', xoay: .4, nhin: [.5, 0], lo: 1, mieng: .3 } })) + g('translate(930,866) scale(1.15)', nguoi('nghia', { chanT: [70, 90], chanP: [90, 90], tayT: [120, -80], tayP: [130, -80], dau: { mu: '#4f7f98', xoay: .6, nhin: [.6, 0], lo: 1, mieng: .2 } })), 0, 1.08)],
[9, 'Con ngõ tối', (t, u) => cuon11(t, u, DIBO('nghia', 560 + 90 * u, t, {}, { xoay: .4, nhin: [.6, 0], lo: 1.1, mieng: .3 }, 1.28, 1040) + DIBO('van', 330 + 90 * u, t + .4, {}, { xoay: .4, nhin: [.6, 0], lo: 1.1, mieng: .3 }, 1.24, 1030), { hoi: 0, sang: 0, z: 1.06 })],
[9, 'Nghĩa đập cửa', (t, u) => cuon11(t, u, LUNG('nghia', 900, t, 1.35, 1050, { go: 1 }) + D('van', 1330, t, {}, { xoay: -.3, nhin: [-.6, 0], lo: 1.1, mieng: .3 }, 1.26, 1040), { hoi: 0, sang: 0, z: 1.14 })],
[9, 'Anh gọi vào', (t, u) => FACE(m9('nghia', { nham: .12 }), 'ngo11', t, u, { lo: 1.4, mieng: .4, nhin: [.4, 0] }, { z: 1.5 })],
[9, 'Bên trong cửa', (t, u) => cuon11(t, u, '', { hoi: 0, sang: 1, z: 1.3 + .1 * u, y: 700 })],
[9, 'Và có một', (t, u) => posCan(t, u, '', { sang: .5 + .5 * Math.sin(t * 5) > .5 ? 1 : 0 }) + '<rect width="1920" height="1080" fill="#0c1220" opacity=".55"/>'],
[9, 'Nghĩa đã nghe', (t, u) => FACE(m9('nghia', { nham: .1 }), 'ngo11', t, u, { lo: 1.5, mieng: .5, mohoi: 1, nhin: [.4, 0] }, { z: 1.56 })],
[9, 'Đó là tiếng', (t, u) => cuon11(t, u, LUNG('nghia', 800, t, 1.3, 1040) + LUNG('van', 1120, t, 1.26, 1040), { hoi: 0, sang: 1, z: 1.12 })],
];
const TAP = taoTap({ so: 5, ten: 'Mười hai triệu trong tủ', tenTap: 'SỐ TỐI THIỂU · TẬP 5', moTen: 'Bốn tháng nay', CANH, ket: ['TẬP CUỐI', 'PHONG BÌ THẬT'], GHEP2: ['phong bì', 'công viên', 'công ty', 'tín dụng', 'hộp cơm', 'mâm cơm', 'lồng bàn', 'đầu gối', 'gầm cầu', 'ổ khóa', 'sao kê', 'hóa đơn', 'mầm non', 'viện phí', 'tối thiểu', 'quần áo', 'để dành', 'phần trăm', 'mã mở', 'chủ tiệm', 'điện thoại', 'im lặng', 'cửa cuốn', 'cột điện', 'cuộc gọi', 'hạ sốt', 'quẹt thẻ', 'ánh đèn', 'áo mưa'] });
const TIENG = [['tram', 1, 'Cô hỏi rất', -20], ['tram', 3, 'Cô đặt lên', -18], ['tram', 4, 'Câu hỏi ấy', -19], ['sot_giay', 5, 'Vân cầm bút'], ['tram', 6, 'Mà vẫn còn', -17], ['cham', 6, 'Hóa ra trả', -20], ['tram', 7, 'Ngoài phong bì', -20], ['tram', 8, 'Còn tấm kia', -17], ['go_cua', 9, 'Nghĩa đập cửa', -15], ['ting', 9, 'Và có một', -20]];
const khung = TAP.khung, HET = TAP.HET;
