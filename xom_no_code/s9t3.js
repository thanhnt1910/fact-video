// Một chữ cho, tập 3: Người cùng bàn. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const LF = (t, u, d = {}, o = {}) => F_(LP, 'lop12', t, u, d, o), HR3 = (t, u, d = {}, o = {}) => F_(HR, 'lop12', t, u, d, o), BA = (t, u, d = {}, o = {}) => F_(BAT, 'que12', t, u, d, o), HQ = (t, u, d = {}, o = {}) => F_(HR, 'que12', t, u, d, o);
const PV1 = m9('pv1', { nham: .1 }), PV3 = m9('pv3', { nham: .1 });
const cui = { lo: 1.1, mieng: .3, nhin: [0, .8] };
const sauXe = (t, u, tui = 1, nd = '') => que9(t, u, xeMay9(760, 1010, 1.4) + chuoi(560, 770, .95) + (tui ? tuiV9(660, 800, .5) : '') + nd);
const damLan = (t, u, k1, k2) => trungDoi(t, u, k1, { up: k2 });
const NOI_ = [[/\/\*nha\*\//, 'nha11']];
const DOI_ = [[/^(Để phần thằng|Hải hỏi dạo|Bà cười Bác|Con ở gần|Hải nhai miếng|Anh nói đông)/, 'nhame']];   // đang ngồi ăn cơm trong nhà
const CANH = [
// 1
[1, 'Buổi họp lớp', (t, u) => hopLop(t, u, { dau_: (i, X) => t < T_(1, 'ơ sao năm') ? { lo: 0, mieng: -.8 } : { lo: .5, mieng: .1, ...(i === 2 ? { noi: .5 * tieng_(t) } : {}) } })],
[1, 'Cả bàn bỗng', (t, u) => hopLop(t, u, { dau_: () => cui, z: 1.12 })],
[1, 'Rồi một người', (t, u) => hopLop(t, u, { tay: i => i === 1 ? H(t, 1, 'giơ tay lên', .5) : 0, dau_: i => i === 1 ? { lo: .2, mieng: -.3, noi: .5 * tieng_(t) } : { lo: .8, nhin: [(580 - LOP[i][1]) / 900, .1] }, z: 1.12, x: 760 })],
[1, 'Một cánh tay', (t, u) => hopLop(t, u, { tay: i => i === 1 ? 1 : i === 4 ? H(t, 1, 'Một cánh tay', .5) : i === 2 ? H(t, 1, 'Rồi một cánh', .5) : i === 5 ? H(t, 1, 'Rồi một cánh', 1.2) : 0 })],
[1, 'Hải đếm Cả', (t, u) => hopLop(t, u, { tay: i => i === 3 ? H(t, 1, 'Cả tay anh', .5) : 1, z: 1.08 })],
[1, 'là sáu', (t, u) => luoi + [0, 1, 2, 3, 4, 5].map(i => lan_(kep(u * 9 - i), g(`translate(${360 + i * 240},640)`, p('M0,260V-20', 'none', L, 92) + p('M0,260V-20', 'none', ['#5f8fb0', '#8f3a44', '#c8553d', '#4f7a9a', '#c9a24a', '#5b6f8c'][i], 74) + p('M0,0V-70', 'none', L, 62) + p('M0,0V-70', 'none', '#d6a078', 46) + [-33, -11, 11, 33].map((a, j) => p(`M${a},-100V${-190 + 14 * Math.abs(j - 1.5)}`, 'none', L, 28) + p(`M${a},-100V${-190 + 14 * Math.abs(j - 1.5)}`, 'none', '#d6a078', 17)).join('') + `<rect x="-48" y="-130" width="96" height="76" rx="26" fill="#d6a078" stroke="${L}" stroke-width="7"/>` + p('M44,-90L76,-128', 'none', L, 28) + p('M40,-86L76,-128', 'none', '#d6a078', 17)))).join('') + chuTo('6 người', 960, 330, 150, '#ffd36a')],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Hải cho bạn')), 1],
[2, 'Hải cho bạn', (t, u) => ck12(t, u, 'Hải cho Toàn', { gui: 1 })],
[2, 'Toàn nói là', (t, u) => haiSo(t, 1, 'Lời Toàn nói', 'mổ tim', H(t, 2, 'rồi lại đi', .3), 'Việc Toàn làm', 'mở quán', KEM, '#ffb8a6')],
[2, 'Hải tới hỏi', (t, u) => man(t, 'toi', giaoDien('11:26', 'Trang cá nhân', '#5a6a74', `<circle cy="-190" r="96" fill="#c9d2d6"/><circle cy="-214" r="34" fill="#aab5ba"/><path d="M-64,-120Q0,-190 64,-120z" fill="#aab5ba"/>` + chu(0, 0, 'Không gửi được', 40, '#d8402c', 800, 'middle') + chu(0, 52, 'tin nhắn', 40, '#d8402c', 800, 'middle')), { z: 1.12 + .05 * u })],
// 2
[3, 'Hôm ấy là', (t, u) => HR3(t, u, { lo: 1, mieng: .3, nhin: [.3, .2] })],
[3, 'Hóa ra năm', (t, u) => hopLop(t, u, { dau_: () => ({ lo: 1, mieng: .3 }) })],
[3, 'Họ bắt đầu', (t, u) => luoi + chu(960, 110, 'Ai cho vay bao nhiêu?', 64, CAT, 800, 'middle') + g('translate(192,24) scale(.8)', bang9([['Người thứ nhất', '30 triệu', H(t, 3, 'Ba mươi hai', .2)], ['Người thứ hai', '25 triệu', H(t, 3, 'hai mươi lăm', .2)], ['Người thứ ba', '20 triệu', H(t, 3, 'hai mươi mười', .2)], ['Người thứ tư', '12 triệu', H(t, 3, 'mười hai tám', .2)], ['Cô lớp phó', '8 triệu', H(t, 3, 'tám Tất cả', .2)]], 160).replace(luoi, ''))],
[3, 'Tất cả là', (t, u) => chu9([['Năm người: 95 triệu', 1, KEM, 100], ['Thêm Hải: 40 triệu', H(t, 3, 'Thêm bốn mươi', .3), KEM, 100], ['= 135 triệu', H(t, 3, 'là một trăm', .3), '#ffb8a6', 170]], 330)],
[3, 'Cô lớp phó', (t, u) => LF(t, u, { lo: .7, mieng: .1, nhin: [.2, 0], ...NOI2(t) })],
[3, 'Mẹ tôi mổ tim', (t, u) => luoi + [['Mẹ mổ tim', 520, 360, 'Mẹ tôi mổ tim'], ['Mẹ mổ khớp', 1400, 360, 'Mẹ tôi mổ khớp'], ['Con nằm viện', 520, 660, 'Con tôi nằm'], ['Mẹ mổ mắt', 1400, 660, 'Mẹ tôi mổ mắt']].map(([a, x, y, c]) => lan_(H(t, 3, c, .25), hop(x - 330, y - 110, 660, 190, '#fdfaf0', 40, 10) + p(`M${x - 40},${y + 76}L${x - 80},${y + 140}L${x + 30},${y + 76}z`, '#fdfaf0', 'none', 0) + chu(x, y + 16, a, 84, DEN, 800, 'middle'))).join('')],
[3, 'Cả bàn bật', (t, u) => hopLop(t, u, { dau_: () => t < T_(3, 'rồi thôi ngay') ? { lo: -.3, mieng: -1, noi: .4 } : { lo: .9, mieng: .3, nhin: [0, .5] }, z: 1.1 })],
[3, 'Người nào cũng', (t, u) => baMat(t, u, ['pv1', 'hai9r', 'lp9'], i => ({ lo: 1.1, mieng: .3, nhin: [(i - 1) * -.3, .1] }), 'lop12')],
[3, 'Toàn không cần', (t, u) => chu9([['Toàn không cần dặn ai giữ kín', 1, KEM, 90], ['Sự ngại ngùng giữ hộ rồi', H(t, 3, 'Sự ngại ngùng', .3), '#ffd36a', 110]], 460)],
// 3
[4, 'Có anh bạn', (t, u) => F_(QG, 'lop12', t, u, { lo: -.7, mieng: .5, ...NOI2(t) }, { z: 1.5 })],
[4, 'Đăng ảnh nó', (t, u) => hopLop(t, u, { tay: i => i === 2 ? 1 : 0, dau_: i => i === 2 ? { lo: -.8, mieng: .6, noi: .5 * tieng_(t) } : { lo: .8, mieng: .2, nhin: [(830 - LOP[i][1]) / 900, 0] }, z: 1.16, x: 860, y: 530 })],
[4, 'Người khác bảo', (t, u) => F_(PV1, 'lop12', t, u, { lo: .7, mieng: .1, ...NOI2(t) })],
[4, 'Cô lớp phó', (t, u) => haiSo(t, 1, 'Cô lớp phó mất', '8 triệu', H(t, 4, 'ít nhất trong', .3), 'trong cả bàn', 'ít nhất')],
[4, 'Nhưng cô nói', (t, u) => LF(t, u, { lo: 1.2, mieng: .3, nhin: [0, .3], ...NOI2(t) })],
[4, 'Tôi hoãn khám', (t, u) => LF(t, u, { lo: 1.4, mieng: .4, nhin: [0, .6], khoc: .4 }, { z: 1.54 })],
[4, 'Lúc ấy không', (t, u) => hopLop(t, u, { dau_: () => cui, z: 1.1 })],
[4, 'Hải ngồi im', (t, u) => hopLop(t, u, { dau_: i => i === 3 ? { lo: 1.2, mieng: .3, nhin: [0, .6] } : { lo: .7, mieng: .2, nhin: [(1090 - LOP[i][1]) / 700, 0] }, z: 1.2, x: 1080, y: 530 })],
[4, 'Anh nói để', (t, u) => HR3(t, u, { lo: 1, mieng: .2, ...NOI2(t) })],
// 4
[5, 'Chủ nhật Hải', (t, u) => ngoaiDuong(t, u, g(`translate(${-160 + 300 * u},0)`, xeCu10(960, 1000, 1.15) + bao12(760, 800, .8) + g('translate(880,850) scale(1.1)', nguoi('hai9r', { chanT: [70, 90], chanP: [90, 90], tayT: [60, -110], tayP: [70, -110], dau: { mu: '#c8553d', xoay: .4, nhin: [.5, 0], lo: .8, mieng: .2, mi: chop(t) } }))))],
[5, 'Quê Toàn ngay', (t, u) => ao9(t, u, D('hai9r', 560, t, {}, { lo: 1, mieng: .2, nhin: [.5, .3], xoay: .3 }, 1.3, 1030), { ho: [600, 260] })],
[5, 'Trước cổng nhà', (t, u) => que9(t, u, gian(t) + thang12(520, 900) + D('bat9', 520, t, { tayP: [70, -230 + 12 * Math.sin(t * 3)], gP: -1 }, { mieng: -.4, xoay: .3, nhin: [.4, -.2] }, 1.05, 760), { z: 1.1, x: 760 })],
[5, 'Hải đứng chôn', (t, u) => HQ(t, u, { lo: 1.6, mieng: .7, nhin: [-.3, -.3] })],
[5, 'Bà cụ trèo', (t, u) => que9(t, u, gian(t) + thang12(420, 900) + D('bat9', 760, t, { tayP: [120, -160], gP: -1 }, { mieng: -1, lo: .3, xoay: .3, ...NOI2(t) }, 1.25, 1020) + D('hai9r', 1210, t, {}, { lo: 1.3, mieng: .3, xoay: -.3 }, 1.33, 1030), { z: 1.1 })],
[5, 'Vào đây vào', (t, u) => BA(t, u, { lo: .4, mieng: -.8, ...NOI2(t) })],
[5, 'Bàn tay bà', (t, u) => que9(t, u, D('bat9', 830, t, { tayP: [120, -96], tayT: [60, -80] }, { mieng: -.9, lo: .2, xoay: .3 }, 1.45, 1080) + D('hai9r', 1130, t, { tayT: [-100, -92] }, { lo: 1.2, mieng: .1, xoay: -.3 }, 1.5, 1080), { z: 1.2, y: 640 })],
[5, 'Cả đời làm', (t, u) => haiSo(t, 1, 'Mổ tim', '3 tháng trước', H(t, 5, 'mà trèo thang', .3), 'Hôm nay', 'trèo thang', KEM, '#9be0ac').replace(/font-size="130"/g, 'font-size="104"')],
// 5
[6, 'Bà giữ anh', (t, u) => nha12(t, u, NB12('bat9', 740, t, {}, { mieng: -.6 }) + NB12('hai9r', 1180, t, {}, { lo: .9, mieng: .1 }) + banBep(batCom(800, 800, .9) + batCom(1120, 800, .9) + diaRau(960, 800)), { z: 1.12, y: 640 })],
[6, 'Bà luộc một', (t, u) => trungDoi(t, u, H(t, 6, 'cắt làm đôi', .6))],
[6, 'Một nửa bà', (t, u) => trungDoi(t, u, 1, { up: 1, chi_: 0 })],
[6, 'Để phần thằng', (t, u) => /*nha*/ BA(t, u, { lo: .5, mieng: -.4, nhin: [-.4, 0], ...NOI2(t) })],
[6, 'Hải hỏi dạo', (t, u) => /*nha*/ HQ(t, u, { lo: 1, mieng: .1, ...NOI2(t) })],
[6, 'Bà cười Bác', (t, u) => /*nha*/ BA(t, u, { lo: 0, mieng: -1, ...NOI2(t) })],
[6, 'Rồi bà hạ', (t, u) => nha12(t, u, NB12('bat9', 800, t, { tayP: [36, -250], gP: 1 }, { mieng: -.7, nhin: [.6, 0], ...NOI2(t) }) + NB12('hai9r', 1160, t, {}, { lo: 1.1, mieng: .2, nhin: [-.5, .2] }) + banBep(batCom(800, 800, .9) + batCom(1120, 800, .9)), { z: 1.2, y: 640 })],
[6, 'Nó bảo quán', (t, u) => quanTC(t, u, ['pv1', 'lp9', 'pv3', 'lx2', 'qg9'].map((a, i) => D(a, 330 + i * 290, t + i, {}, { mieng: -.8, lo: 0 }, 1.1, 1010 + 14 * (i % 2))).join(''), { z: 1.04 }) + '<rect width="1920" height="1080" fill="#fff3cf" opacity=".22"/>'],
[6, 'Con ở gần', (t, u) => /*nha*/ BA(t, u, { lo: .5, mieng: -.6, nhin: [.3, 0], ...NOI2(t) }, { z: 1.5 })],
[6, 'Hải nhai miếng', (t, u) => /*nha*/ HQ(t, u, { lo: 1.4, mieng: .3, nhin: [0, .6], noi: .18 + .15 * Math.sin(t * 7) })],
[6, 'Anh nói đông', (t, u) => /*nha*/ HQ(t, u, { lo: 1.3, mieng: -.3, ...NOI2(t) }, { z: 1.54 })],
// 6
[7, 'Lúc anh về', (t, u) => sauXe(t, u, H(t, 7, 'với một cái', .4), D('bat9', 1240, t, { tayT: [-110, -110] }, { mieng: -.5, xoay: -.3, nhin: [-.5, .2] }, 1.25, 1020))],
[7, 'Con đưa hộ', (t, u) => canTui(t, u, 0, '', ['#b98a5c', '#a3764b'])],
[7, 'Dạo này nó', (t, u) => BA(t, u, { lo: 1, mieng: .1, nhin: [.3, .2], ...NOI2(t) })],
[7, 'Hải không dám', (t, u) => HQ(t, u, { lo: 1.2, mieng: .2, ...NOI2(t) })],
[7, 'Bà vuốt lại', (t, u) => sauXe(t, u, 1, D('bat9', 940, t, { tayT: [-190 + 14 * Math.sin(t * 2.4), -150] }, { mieng: .1, lo: .9, xoay: -.4, nhin: [-.6, .4] }, 1.3, 1030))],
[7, 'Quán đông mà', (t, u) => BA(t, u, { lo: 1.2, mieng: .1, nhin: [0, .3], ...NOI2(t) }, { z: 1.5 })],
[7, 'Bà biết Bà', (t, u) => BA(t, u, { lo: 1.4, mieng: .2, nhin: [.4, -.2], khoc: .3 }, { z: 1.54 })],
// 7
[8, 'Hải đi thẳng', (t, u) => diXe9(t, u, GIO.chieu, 5600, '#c8553d')],
[8, 'Có thể là', (t, u) => haiSo(t, 1, 'Có thể', 'chửi một trận', H(t, 8, 'Có thể là đưa', .3), 'Có thể', 'đưa túi rồi về').replace(/font-size="130"/g, 'font-size="100"')],
[8, 'Tấm biển Toàn', (t, u) => quanDong(t, u, D('hai9r', 720, t, {}, { lo: 1.3, mieng: .5, xoay: -.3, nhin: [-.5, .1] }, 1.3, 1030))],
[8, 'Trên cửa kính', (t, u) => quanDong(t, u, '', { z: 1.6, x: 1130, y: 520 })],
[8, 'Bên trong trống', (t, u) => quay(960, 590, 1.05 + .05 * u, R9 + '1340" fill="#a9c4b8"/>' + p('M-500,560H2500V800H-500z', '#7fa596', L, 5) + p('M-500,800H2500V1700H-500z', '#b9b09a', L, 8) + hop(1430, 540, 420, 280, '#c9ad5a', 8, 10) + [[400, 900], [760, 960], [1130, 900]].map(([a, b]) => `<ellipse cx="${a}" cy="${b}" rx="70" ry="16" fill="#a59b82"/>`).join('') + hop(620, 760, 90, 40, '#c9a878', 3, 6) + p('M300,560l60,-90M1250,300l40,-30', 'none', '#8fae9f', 6)) + gocToi],
[8, 'Chủ nhà đang', (t, u) => quanDong(t, u, D('son9q', 1240, t, { tayT: [-40, -120], tayP: [40, -70], vat: g(`rotate(${6 * Math.sin(t * 4)})`, p('M-46,-200L30,150', 'none', L, 20) + p('M-46,-200L30,150', 'none', '#c99a5e', 10) + p('M10,140L70,130L96,220H0z', '#d9b25a', L, 7)) }, { lo: .3, mieng: .2, xoay: -.3, nhin: [-.5, 0], ...NOI2(t) }, 1.25, 1010) + D('hai9r', 700, t, {}, { lo: 1.1, mieng: .2, xoay: .3 }, 1.33, 1030))],
[8, 'Nó dọn đi', (t, u) => bang9([['Dọn đi', '10 hôm rồi', 1], ['Thiếu tiền nhà', '2 tháng', H(t, 8, 'Thiếu tôi hai', .3), '#ffb8a6']], 330)],
[8, 'Cạnh thùng rác', (t, u) => quanDong(t, u, muBH(1380, 850, .62, 0) + D('hai9r', 860, t, {}, { lo: 1.2, mieng: .4, xoay: .3, nhin: [.6, .5] }, 1.33, 1040), { z: 1.2, x: 1180, y: 660 })],
[8, 'Có ai đó', (t, u) => canMu(t, u, H(t, 8, 'bên ngoài ghi', .4))],
// 8
[9, 'Tối ấy Hải', (t, u) => xuongM(t, u, AN9('hai9n', 960, t, { tayT: [-30, -90], tayP: [30, -90] }, { lo: 1, mieng: .2, nhin: [0, .7] }, 1.35, 990) + tuiV9(700, 1010, .8), { dem: 1, o: 0, z: 1.14, y: 640 })],
[9, 'Toàn tờ mười', (t, u) => canTui(t, u, 1)],
[9, 'Hai triệu một', (t, u) => luoi + chuTo('2.100.000 đ', 960, 560, 190, '#ffd36a')],
[9, 'Hường đứng sau', (t, u) => xuongM(t, u, D('hg9', 1250, t, {}, { lo: .5, mieng: .1, xoay: -.3, nhin: [-.5, .4], ...NOI2(t) }, 1.25, 960) + AN9('hai9n', 820, t, {}, { lo: 1.1, mieng: .2, nhin: [.3, .5] }, 1.35, 1010), { dem: 1, o: 0, z: 1.14, y: 640 })],
[9, 'coi như nó', (t, u) => F_(HG, 'xuong12d', t, u, { lo: .5, mieng: .1, ...NOI2(t) })],
[9, 'Hải lắc đầu', (t, u) => F_(HN, 'xuong12d', t, u, { lo: 1, mieng: .2, xoay: .22 * Math.sin(t * 3) * (u < .4 ? 1 : 0), ...NOI2(t) })],
[9, 'Hường nói anh', (t, u) => F_(HG, 'xuong12d', t, u, { lo: 1.1, mieng: .4, khoc: .4, ...NOI2(t) }, { z: 1.5 })],
[9, 'Cô đi vào', (t, u) => xuongM(t, u, LUNG('hg9', 1400 + 160 * u, t, 1.2, 940) + AN9('hai9n', 720, t, {}, { lo: 1.3, mieng: .4, nhin: [.4, .7] }, 1.35, 1010), { dem: 1, z: 1.1, o: .72 })],
[9, 'nhìn cái ô', (t, u) => oPhan(t, u, .8, '<rect x="-200" y="-200" width="2400" height="1500" fill="#1a2233" opacity=".5"/>', { cu: 1 })],
[9, 'Vợ anh nói', (t, u) => F_(HN, 'xuong12d', t, u, { lo: 1.2, mieng: .3, nhin: [-.2, .3] })],
[9, 'Mà bà cụ', (t, u) => trungDoi(t, u, 1, { up: 1, chi_: 0 })],
[9, 'Người đáng ngồi', (t, u) => xuongM(t, u, ghe11(960, 980, 1.4, '#8a5f38'), { dem: 1, o: 0, ban: 0, z: 1.12, y: 640 })],
];
const TAP = taoTap({ so: 3, ten: 'Người cùng bàn', tenTap: 'MỘT CHỮ CHO · TẬP 3', moTen: 'Hải cho bạn', CANH, ket: ['TẬP 4', 'CÂU NÓI QUEN'], GHEP2: ['họp lớp', 'lớp phó', 'bạn thân', 'trà chanh', 'liên lạc', 'mổ tim', 'mổ khớp', 'mổ mắt', 'nằm viện', 'ngại ngùng', 'khám bệnh', 'bà cụ', 'trèo thang', 'hái mướp', 'trứng', 'làm đôi', 'ông chủ', 'nghỉ lễ', 'buồng chuối', 'túi vải', 'bán gà', 'sang nhượng', 'mũ bảo', 'bảo hiểm', 'dây chun', 'thùng rác', 'xấu hổ'] });
const TIENG = [['tram', 1, 'là sáu', -17], ['tram', 3, 'là một trăm', -18], ['cham', 4, 'Tôi hoãn khám', -18], ['sot_giay', 6, 'cắt làm đôi'], ['tram', 6, 'Anh nói đông', -19], ['cham', 8, 'Có ai đó', -18], ['tram', 9, 'Người đáng ngồi', -18]];
const khung = TAP.khung, HET = TAP.HET;
