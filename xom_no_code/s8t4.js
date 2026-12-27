// Số tối thiểu, tập 4: Thẻ thứ hai. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const NHd = m9('nghian', { nham: .12 }), NHt = m9('nghia', { nham: .08 });
const MXE = { mu: '#c8553d' };
const TI_5 = (t, u, d = {}, o = {}) => m9('conv')('dienmay', t, u, { mieng: -.9, noi: .55 * tieng_(t), nhin: [0, 0], ...d }, { x: 960, z: 1.44, ...o });
const gheN = (t, u, o = {}, d = {}, q = {}) => cvien11(t, u, ngoiGhe(860, t, o, d), { z: 1.24, y: 680, x: 880, ...q });
const tiemHai = (t, u, dn = {}, dk = {}, o = {}, tay = {}) => tiemK(t, u, D('kien', 1200, t, tay, { xoay: -.3, nhin: [-.5, .1], ...dk }, 1.3, 1000) + tuKinh11(pos11(930, 726, .32) + (o.vat || '')) + D('nghia', 560, t, o.tn || {}, { xoay: .35, nhin: [.6, .1], lo: .9, mieng: .2, ...dn }, 1.35, 1060), { z: o.z || 1.08 });
const cocTien4 = (x, y, k = 1) => g(`translate(${x},${y}) scale(${k})`, [0, 1, 2, 3, 4, 5].map(i => toTien(i % 2 * 8, -i * 13, (i % 3 - 1) * 2, '#6fa3b8', '500.000', 1)).join(''));
const hoaDon4 = (t, u) => banGo('#8f86a8', '#7d7496') + g(`translate(620,520) rotate(-5) scale(${.86 + .04 * u})`, hop(-400, -440, 800, 860, '#fffdf4', 4, 9) + chu(0, -320, 'HÓA ĐƠN', 84, DEN, 800, 'middle') + p('M-350,-280H350', 'none', '#b9b4a4', 6) + chu(-350, -170, 'Mặt hàng', 52, XAM, 700) + chu(350, -80, '1 bộ loa', 96, DEN, 800, 'end') + chu(-350, 60, 'Giá tiền', 52, XAM, 700) + chu(350, 160, '15.450.000 đ', 100, '#a33c2c', 800, 'end')) + lan_(H(t, 4, 'Lại mười lăm', .3), cocTien4(1420, 600, 2)) + gocToi;
const goiVan = (t, u, nd = '', o = {}) => vien11(t, u, D('van', o.vx ?? 700, t, o.nghe === 0 ? {} : nghe9, { lo: 1, mieng: .3, xoay: -.1, nhin: [-.2, .1], ...o.d }, 1.32, 1030) + nd, { dem: 0, z: o.z || 1.1 });
const manNho = (t, u, n, z = 1.1) => man(t, 'toi', goiDen('13:' + (20 + n), 'nghia', 'Bố Bin').replace('đang gọi...', 'không trả lời') + lan_(1, hop(-190, 130, 380, 96, '#c0392b', 30, 0) + chu(0, 194, n + ' cuộc gọi', 48, '#fff', 800, 'middle')), { z: z + .05 * u });
const nhaLien = (t, u, nd = '', o = {}) => nha11(t, u, g('translate(960,930) scale(1.25)', p('M-380,40H380L440,110H-440z', '#c9b98f', L, 9) + hop(-330, -46, 200, 90, '#fff', 30, 8) + g('translate(-210,0) rotate(-90) scale(.42)', dauNV('bin', { mi: chop(t), lo: 1, mieng: .4, ...o.d }) + hop(-76, -330, 152, 60, '#fff', 14, 7)) + p(`M-150,40Q-140,${-60 - 4 * Math.sin(t * 2.4)} 0,-54T350,0V60H-150z`, '#7f9ac0', L, 9)) + nd, { tu: 0, quat: 0, z: o.z || 1.14, y: 660 });
// cận cảnh Bin nằm trên gối, tay mẹ đặt lên trán rồi vuốt lại cái khăn
const soTran = (t, u) => { const d = 7 * Math.sin(t * 2.2), h = em(kep(u * 2.2)); return quay(960, 540, 1.02 + .05 * u, R9 + '1340" fill="#c99a6b"/>' + p('M-200,240H2120M-200,860H2120', 'none', '#a97a50', 8) + hop(330, 120, 1040, 640, '#f3efe2', 120, 11) + p('M420,190Q850,150 1280,190', 'none', '#cfc8b4', 8) + g('translate(850,770) scale(1.6)', dauNV('bin', { mi: 1, lo: 1, mieng: .1 }) + g(`translate(0,-222) rotate(${d * .1}) scale(1.08)`, p('M-92,-78Q0,-116 92,-78L96,-30Q0,-60 -96,-30z', '#fdfdf6', L, 7) + p('M-80,-54Q0,-86 80,-54', 'none', '#bcd3da', 5))) + p('M-200,1500V900Q300,770 850,800T2120,900V1500z', '#5f86a8', L, 11) + p('M200,960Q500,900 800,930M1000,930Q1400,900 1700,980', 'none', '#456a8a', 9) + tayX(tron(1240, 950, h) + d, tron(150, 330, h), 'van', { k: .95, r: -8 })) + gocToi; };
const CANH = [
// 1
[1, 'Chúc mừng anh', (t, u) => TI_5(t, u)],
[1, 'Nghĩa đang ngồi', (t, u) => gheN(t, u, nghe9, { xoay: -.1, nhin: [-.3, .1], lo: .6, mieng: .3 }, { z: 1.12 })],
[1, 'Anh tưởng người', (t, u) => NHt('cvien', t, u, { lo: .8, mieng: .3, nhin: [.3, 0] }, { x: 960, z: 1.48 })],
[1, 'Dạ không nhầm', (t, u) => TI_5(t, u, {}, { z: 1.5 })],
[1, 'Bên em xin', (t, u) => theCan(t, u, { ...M2, nen: ['#5a7a8a', '#4c6a79'], z: .66, r: 5, them: lan_(H(t, 1, 'hạn mức ba', .3), chuTo('hạn mức 30 triệu', 960, 840, 88)) })],
[1, 'Tấm thẻ cũ', (t, u) => haiSo(t, 1, 'Thẻ cũ', 'sắp hết chỗ', H(t, 1, 'Mồng năm thì', .3), 'Mồng năm', 'sắp tới', '#ffb8a6', '#ffd36a')],
[1, 'Nghĩa nói ừ', (t, u) => NHt('cvien', t, u, { lo: 1.1, mieng: .2, noi: .45 * tieng_(t), nhin: [-.2, .5] }, { x: 960, z: 1.56 })],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Nghĩa mất việc')), 1],
[2, 'Nghĩa mất việc', (t, u) => congTy(t, u, LUNG('nghia', 960, t, 1.3, 1040), { z: 1.1 })],
[2, 'Ba tháng liền', (t, u) => banGo('#b98a5c', '#a3764b') + g(`translate(960,500) scale(${1 + .05 * u})`, PB(-500, -10, -6, 'THÁNG 6', 1.05) + PB(0, 40, 3, 'THÁNG 7', 1.05) + PB(500, -10, 6, 'THÁNG 8', 1.05)) + gocToi],
[2, 'Con trai anh', (t, u) => baMat(t, u, ['nghian', 'bin'], i => ({ lo: 1, mieng: .2, xoay: i ? -.3 : .3, nhin: [i ? -.6 : .6, .1] }), 'nha11d')],
// 2
[3, 'Thật ra cuối', (t, u) => gheN(t, u, {}, { lo: 1, mieng: .3, nhin: [.3, .4] }, { z: 1.06 })],
[3, 'Anh Dũng chạy', (t, u) => cvien11(t, u, ngoiGhe(800, t, {}, { xoay: .3, nhin: [.6, -.2], lo: 1.2, mieng: .4 }) + DIBO('dung11', 1330 - 160 * u, t, {}, { ...MXE, xoay: -.4, nhin: [-.6, .3], lo: .6 }, 1.25, 1010), { z: 1.12 })],
[3, 'nhìn một cái', (t, u) => DUG('cvien', t, u, { ...MXE, lo: .8, mieng: .1, nhin: [-.3, .3] }, { x: 960, z: 1.42 })],
[3, 'Anh Dũng không', (t, u) => DUG('cvien', t, u, { ...MXE, lo: .5, mieng: -.1, noi: .5 * tieng_(t), nhin: [-.3, .1] }, { x: 960, z: 1.48 })],
[3, 'Chín triệu một', (t, u) => haiSo(t, 1, 'Bốc xếp', '9 triệu', H(t, 3, 'Vào làm ngay', .3), 'Vào làm', 'ngay', KEM, '#9be0ac')],
[3, 'Nghĩa theo anh', (t, u) => khoBX(t, u, D('dung11', 560, t, {}, { ...MXE, xoay: .3, nhin: [.5, 0] }, 1.28, 1020) + D('nghia', 860, t, {}, { xoay: .3, nhin: [.6, 0], lo: .9, mieng: .2 }, 1.3, 1030), { z: 1.08 })],
[3, 'Người ta vác', (t, u) => khoBX(t, u, VACBAO('lx1', 520 + 300 * u, t) + VACBAO('lx2', 880 + 300 * u, t + .6), { z: 1.1 })],
[3, 'Có người gọi', (t, u) => m9('lx1')('bx', t, u, { lo: -.4, mieng: .4, noi: .6 * dang(t, 3, 'ông kia vác', 'Nghĩa từng quản'), nhin: [-.4, 0], mohoi: 1 }, { x: 960, z: 1.46 })],
[3, 'Nghĩa từng quản', (t, u) => khoN(t, u, NGD(700, t, { tayP: [96, -150], gP: -1 }, { mieng: -.2, xoay: .3, nhin: [.5, 0] }) + D('lx1', 1130, t, {}, {}, 1.2, 990) + D('lx2', 1390, t, {}, {}, 1.22, 1000) + D('pv4', 1620, t, {}, {}, 1.18, 990), { z: 1.08 })],
[3, 'Anh lùi lại', (t, u) => khoBX(t, u, D('nghia', 900 - 90 * noi(u, .1, .6), t, {}, { lo: 1.2, mieng: .4, xoay: .2, nhin: [.5, .3] }, 1.32, 1030), { z: 1.16 })],
[3, 'Anh nói với', (t, u) => NHt('bx', t, u, { lo: .9, mieng: .1, noi: .5 * tieng_(t), nhin: [-.4, .1] }, { x: 960, z: 1.46 })],
[3, 'Tháng nào em', (t, u) => haiSo(t, 1, 'Việc trả', '9 triệu', 1, 'Phải đưa vợ', '15 triệu', KEM, '#ffb8a6')],
[3, 'Anh Dũng gãi', (t, u) => khoBX(t, u, D('dung11', 1010, t, { tayP: [44, -262], gP: -1 }, { ...MXE, lo: .7, mieng: .1, noi: .4 * tieng_(t), xoay: -.3, nhin: [-.5, .1] }, 1.3, 1020) + D('nghia', 700, t, {}, { xoay: .3, nhin: [.4, .6], lo: 1.3, mieng: .4 }, 1.3, 1030), { z: 1.16 })],
// 3
[4, 'Mồng năm tháng', (t, u) => haiSo(t, 1, 'Trả tối thiểu', '2.819.000', H(t, 4, 'Tiền trợ cấp', .3), 'Trợ cấp tháng này', 'gần hết', KEM, '#ffb8a6')],
[4, 'Rồi anh cầm', (t, u) => tiemHai(t, u, {}, { mieng: -.6 }, { z: 1.06, vat: g('translate(740,790)', the11(0, -20, .2, -6, M2.m, M2.m2, M2.so)) })],
[4, 'Tiệm này có', (t, u) => posCan(t, u, '15.450.000', { sang: 1, the_: noi(u, 0, .3), giay: noi(u, .45, .9), m: M2.m, m2: M2.m2, so4: M2.so })],
[4, 'Lại một bộ', (t, u) => hoaDon4(t, u)],
[4, 'Anh Kiên đưa', (t, u) => KI('tiemk', t, u, { mieng: -.9, lo: .1, noi: .5 * dang(t, 4, 'Anh là khách', 'Tối ấy phong'), nhin: [-.2, 0] }, { x: 960, z: 1.48 })],
[4, 'Tối ấy phong', (t, u) => pbCan(t, u, 'LƯƠNG', { mo: 0 })],
[4, 'Vân bảo cảm', (t, u) => VA('nha11d', t, u, { lo: .1, mieng: -.9, noi: .5 * tieng_(t), nhin: [-.3, 0] }, { x: 960, z: 1.48, sl: .5 })],
[4, 'Lần này Bin', (t, u) => banN(t, u, NB11('nghian', 610, t, {}, { lo: 1.1, mieng: .3, nhin: [.4, .4] }) + NB11('bin', 960, t, {}, { lo: 1, mieng: .3, nhin: [0, .7] }, 1.02, 1040) + NB11('van', 1310, t, {}, { mieng: -.4 }), [860, 1080].map(x => pbNgang(x, 806, 1.3)).join(''), { dem: 1, z: 1.14, y: 640 }) + sangN()],
[4, 'nhìn cái phong', (t, u) => BI('nha11d', t, u, { lo: 1, mieng: .3, nhin: [-.6 * H(t, 4, 'rồi nhìn bố', .3), .7 * (1 - H(t, 4, 'rồi nhìn bố', .3))], xoay: -.15 * H(t, 4, 'rồi nhìn bố', .3) }, { x: 960, z: 1.56, sl: .5 })],
// 4
[5, 'Cuối tháng chín', (t, u) => '<rect width="1920" height="1080" fill="#cfc9b4"/>' + p('M0,250H1920M0,900H1920', 'none', '#a9a38f', 12) + [[640, -7, '54.968.000 đ', '#1f5a86'], [1290, 6, '15.450.000 đ', '#8a2f3c']].map(([x, r, s, m]) => g(`translate(${x},530) rotate(${r}) scale(${1 + .04 * u})`, hop(-280, -330, 560, 660, '#fdfcf6', 4, 9) + hop(-280, -330, 560, 90, m, 4, 9) + chu(-250, -268, 'SAO KÊ THẺ', 46, '#fff', 800) + chu(0, -90, 'Tổng nợ', 50, XAM, 700, 'middle') + chu(0, 0, s, 66, DEN, 800, 'middle') + p('M-220,80H220M-220,140H120', 'none', '#cfd6d2', 10) + `<ellipse cx="0" cy="235" rx="80" ry="56" fill="#8f9498" stroke="${L}" stroke-width="9"/>`)).join('') + gocToi],
[5, 'Thẻ cũ nợ', (t, u) => bang9([['Thẻ cũ', 'gần 55 triệu', 1], ['Thẻ mới', 'hơn 15 triệu', H(t, 5, 'Thẻ mới nợ', .3)], ['Mồng năm phải trả', '3,5 triệu', H(t, 5, 'mồng năm tới', .3), '#ffb8a6']], 250)],
[5, 'Trợ cấp thất', (t, u) => luoi + chu(960, 280, 'Trợ cấp thất nghiệp', 72, KEM, 700, 'middle') + ['THÁNG 7', 'THÁNG 8', 'THÁNG 9'].map((s, i) => hop(330 + i * 440, 400, 380, 240, '#143240', 26, 9) + chu(520 + i * 440, 545, s, 70, i === 2 ? '#ffd36a' : KEM, 800, 'middle') + lan_(H(t, 5, 'và tháng chín', .3), i === 2 ? chu(520 + i * 440, 720, 'tháng cuối', 60, '#ffb8a6', 800, 'middle') : p(`M${360 + i * 440},620L${680 + i * 440},420`, 'none', '#7f9a9c', 12))).join('')],
[5, 'Nghĩa lộn túi', (t, u) => gheN(t, u, { tayT: [-30, -70], tayP: [30, -70], vat: g('translate(0,-84)', toTien(-14, 0, -10, '#6fa3b8', '', .3) + toTien(16, -4, 8, '#8fae6a', '', .3)) }, { nhin: [0, .7], lo: 1.1, mieng: .4 }, { z: 1.3 })],
[5, 'Còn sáu trăm', (t, u) => chu9([['640.000 đồng', 1, '#ffb8a6', 180]], 580)],
[5, 'Bốn tháng qua', (t, u) => haiSo(t, 1, 'Trong túi', '640.000', H(t, 5, 'Lần này đến', .3), 'Số ít nhất', '3.521.000', KEM, '#ffb8a6')],
[5, 'anh cũng không', (t, u) => NHt('cvien', t, u, { lo: 1.4, mieng: .5, nhin: [.1, .6] }, { x: 960, z: 1.52 })],
// 5
[6, 'Trưa mồng hai', (t, u) => cuon11(t, u, LUNG('nghia', 760, t, 1.28, 1040), { hoi: 1, ngay: 1, z: 1.08 })],
[6, 'Anh Kiên nghe', (t, u) => KI('tiemk', t, u, { mieng: -.3, lo: .3, nhin: [-.3, .1 + .2 * Math.max(0, Math.sin(t * 4))] }, { x: 960, z: 1.44 })],
[6, 'Dễ thôi anh', (t, u) => tiemHai(t, u, {}, { mieng: -.9, noi: .5 * tieng_(t) }, { z: 1.12 }, { tayT: [-90, -170], gT: 1 })],
[6, 'Trả xong thẻ', (t, u) => { const a = H(t, 6, 'thẻ lại trống', 1.2), b = H(t, 6, 'Em quẹt lại', 1.8), k = .95 * (1 - a); return luoi + chu(960, 180, 'Thẻ cũ', 80, KEM, 800, 'middle') + hop(260, 240, 1400, 170, '#143240', 30, 10) + `<rect x="272" y="252" width="${1376 * k}" height="146" rx="22" fill="#d8553a"/>` + chu(960, 354, a > .5 ? 'trống' : 'đầy', 84, '#fff', 800, 'middle') + lan_(H(t, 6, 'Em quẹt lại', .3), hop(260, 470, 1400, 170, '#143240', 30, 10) + `<rect x="272" y="482" width="${1376 * .95 * b}" height="146" rx="22" fill="#e0912f"/>` + chu(960, 584, 'quẹt lại: nợ như cũ', 84, '#fff', 800, 'middle')) + lan_(H(t, 6, 'Anh chỉ mất', .3), chuTo('mất 3%', 960, 800, 130, '#ffb8a6')); }],
[6, 'Nghĩa nhẩm ba', (t, u) => haiSo(t, 1, '3% của', '55 triệu', H(t, 6, 'là hơn một', .3), 'Tiền phí', 'hơn 1,6 triệu', KEM, '#ffb8a6')],
[6, 'Thế rồi tôi', (t, u) => NHt('tiemk', t, u, { mieng: .2, lo: .9, noi: .5 * tieng_(t), nhin: [.3, 0] }, { x: 960, z: 1.46 })],
[6, 'Thì vẫn nợ', (t, u) => KI('tiemk', t, u, { mieng: -.9, lo: .1, noi: .5 * tieng_(t), nhin: [-.2, 0] }, { x: 960, z: 1.5 })],
[6, 'Hơn một triệu sáu chỉ', (t, u) => chu9([['1,6 triệu', 1, '#ffb8a6', 180], ['mua được một tháng', H(t, 6, 'chỉ để mua', .3), KEM, 116]], 470)],
[6, 'Nghĩa biết là', (t, u) => NHt('tiemk', t, u, { mieng: .4, lo: 1.3, nhin: [.1, .6] }, { x: 960, z: 1.52 })],
[6, 'Nhưng người sắp', (t, u) => '<rect width="1920" height="1080" fill="#23506b"/>' + p('M0,0H1920V430H0z', '#8fb6c6', 'none', 0) + g(`translate(960,${520 + 14 * Math.sin(t * 1.6)}) rotate(${4 * Math.sin(t)})`, `<circle r="150" fill="none" stroke="${L}" stroke-width="92"/><circle r="150" fill="none" stroke="#fbf6ea" stroke-width="74"/><circle r="150" fill="none" stroke="#d8453a" stroke-width="74" stroke-dasharray="118 118"/>`) + [0, 1, 2, 3].map(i => p(`M-100,${560 + i * 120 + 8 * Math.sin(t * 1.4 + i)}q120,-46 240,0t240,0t240,0t240,0t240,0t240,0t240,0t240,0t240,0V1200H-100z`, ['#3f7f9a', '#357089', '#2c6079', '#23506b'][i], L, 6)).join('') + gocToi],
[6, 'Anh Kiên chìa', (t, u) => tiemHai(t, u, { lo: 1.1 }, { mieng: -.7, noi: .5 * dang(t, 6, 'Anh để thẻ', 'Nghĩa đặt tấm') }, { z: 1.14 }, { tayT: [-110, -110], gT: 1 })],
[6, 'Nghĩa đặt tấm', (t, u) => '<rect width="1920" height="1080" fill="#cfe6ee"/>' + p('M0,130L1920,40M0,980L1920,900', 'none', '#a9c9d4', 14) + the11(680 - 700 * (1 - H(t, 6, 'Nghĩa đặt tấm', 1.8)), 540 + 260 * (1 - H(t, 6, 'Nghĩa đặt tấm', 1.8)), 1.35 + .16 * H(t, 6, 'Nghĩa đặt tấm', 5), -8 - 16 * (1 - H(t, 6, 'Nghĩa đặt tấm', 1.8))) + lan_(H(t, 6, 'rồi viết sáu', .3), g('translate(1430,600) rotate(6)', hop(-270, -160, 540, 320, '#fff8dc', 5, 8) + chu(0, -60, 'mã mở thẻ', 52, XAM, 700, 'middle') + chu(0, 70, '• • • • • •', 110, '#2f5a9a', 800, 'middle'))) + gocToi],
// 6
[7, 'Cũng trưa hôm', (t, u) => m9('cogiao')('nha11', t, u, { lo: 1, mieng: .2, noi: .5 * tieng_(t), nhin: [.1, 0] }, { x: 960, z: 1.46 })],
[7, 'Vân nhờ đồng', (t, u) => phoDung(t, 6000 + 300 * u, GIO.nang, DIBO('van', 900, t * 1.5, { tayT: [-60, -90], gT: 1 }, { lo: 1.2, mieng: .5, xoay: .3, nhin: [.6, 0] }, 1.35, 1030), 0, 1.1)],
[7, 'Trên đường cô', (t, u) => phoDung(t, 6600 + 260 * u, GIO.nang, D('van', 960, t, nghe9, { lo: 1.1, mieng: .4, xoay: -.1, nhin: [-.2, .1] }, 1.4, 1050), 0, 1.12)],
[7, 'Cô gọi lần', (t, u) => manNho(t, u, H(t, 7, 'Lần thứ ba', .01) ? 3 : 2)],
[7, 'Từ hồi con', (t, u) => goiVan(t, u, BE(1000, t, {}, { lo: 1.1, mieng: .5, mohoi: 1, mi: .4 }, .95, 1010), { nghe: 0, vx: 730, d: { nhin: [.5, .5], xoay: .3, lo: 1.3 } })],
[7, 'Bác sĩ khám', (t, u) => BS('vien', t, u, { lo: .2, mieng: -.4, noi: .5 * tieng_(t), nhin: [.1, .1] }, { x: 960, z: 1.46 })],
[7, 'Vân thở ra', (t, u) => VA('vien', t, u, { lo: .5, mieng: -.3, noi: .3 * (1 - u), mi: .4 }, { x: 960, z: 1.48 })],
[7, 'Cô gọi tiếp', (t, u) => goiVan(t, u, BE(1010, t, {}, { lo: .9, mieng: .3, mi: .4 }, .95, 1010), { vx: 740 })],
[7, 'Năm cuộc gọi', (t, u) => manNho(t, u, 5, 1.14)],
[7, 'Cô bắt đầu', (t, u) => khoN(t, u, '', { z: 1.1, toi: .35 })],
[7, 'Hay là anh', (t, u) => m9('van', { nham: -.05 })('vien', t, u, { lo: 1.5, mieng: .6, nhin: [.2, 0] }, { x: 960, z: 1.6 })],
// 7
[8, 'Vân gửi con', (t, u) => nhaLien(t, u, D('coxoi', 1420, t, {}, { xoay: -.3, nhin: [-.6, .4], lo: .6 }, 1.22, 1000) + D('van', 300, t, {}, { xoay: .3, nhin: [.6, .5], lo: 1.1, mieng: .3 }, 1.25, 1010), { d: { mi: 1 }, z: 1.08 })],
[8, 'Cô phải tới', (t, u) => VA('nha11', t, u, { lo: 1.1, mieng: .2, nhin: [.4, 0] }, { x: 960, z: 1.46 })],
[8, 'Bin mơ màng', (t, u) => nhaLien(t, u, AN9('van', 480, t, { tayP: [104, -70], gP: -1 }, { xoay: .4, nhin: [.6, .4], lo: 1, mieng: .2 }, 1.2, 990), { d: { noi: .4 * dang(t, 8, 'Mẹ đi đâu', 'Mẹ tới chỗ') }, z: 1.2 })],
[8, 'Mẹ tới chỗ', (t, u) => VA('nha11', t, u, { lo: .8, mieng: -.2, noi: .5 * tieng_(t), nhin: [-.1, .5] }, { x: 960, z: 1.48 })],
[8, 'Thằng bé mở', (t, u) => m9('bin', { nham: -.1 })('nha11', t, u, { lo: 1.5, mieng: .5, nhin: [.2, 0], xoay: .18 * Math.sin(t * 6) }, { x: 960, z: 1.52 }) + le(960, 1.52, t)],
[8, 'Mẹ đừng tới', (t, u) => BI('nha11', t, u, { lo: 1.6, mieng: .7, noi: .5 * tieng_(t), nhin: [.2, 0] }, { x: 960, z: 1.6 }) + le(960, 1.6, t)],
[8, 'Vân sờ trán', (t, u) => soTran(t, u)],
// 8
[9, 'Vân chưa bao', (t, u) => phoDung(t, 7600 + 600 * u, GIO.nang, xeCu10(960, 1000, 1.12).replace(/#6f8a8c/g, '#b0607a') + g('translate(900,868) scale(1.12)', nguoi('van', { chanT: [70, 90], chanP: [90, 90], tayT: [120, -80], tayP: [130, -80], dau: { mu: '#d98a72', xoay: .5, nhin: [.6 * Math.sin(t), 0], lo: .9, mieng: .2 } })), 0, 1.08)],
[9, 'Hai giờ chiều', (t, u) => congTy(t, u, LUNG('van', 720, t, 1.25, 1040), { co: 1, z: 1.08 })],
[9, 'Cổng có hai', (t, u) => khoaCan(t, u, 1)],
[9, 'Cô nghĩ mình', (t, u) => VA('cong11', t, u, { lo: 1.1, mieng: .3, nhin: [.1, -.5] }, { x: 960, z: 1.48 })],
[9, 'Cô đọc lại', (t, u) => congTy(t, u, '', { co: 1, z: 1.5 + .1 * u, x: 960, y: 420 })],
[9, 'Chú bảo vệ', (t, u) => congTy(t, u, D('van', 740, t, {}, { xoay: .4, nhin: [.6, 0], lo: 1.1, mieng: .2 }, 1.27, 1030) + DIBO('baove', 1330 - 160 * u, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: .4 }, 1.28, 1020), { co: 1, z: 1.1 })],
[9, 'Dạ cháu tìm', (t, u) => VA('cong11', t, u, { lo: 1, mieng: 0, noi: .5 * tieng_(t), nhin: [.4, 0] }, { x: 960, z: 1.46 })],
[9, 'Chú bảo vệ đứng', (t, u) => m9('baove', { nham: 0 })('cong11', t, u, { lo: 1.2, mieng: .3, nhin: [-.3, .7 * H(t, 9, 'Chú nhìn cái', .3)] }, { x: 960, z: 1.5 })],
[9, 'Kho này đóng', (t, u) => BV('cong11', t, u, { lo: 1.1, mieng: .2, noi: .5 * tieng_(t), nhin: [-.3, 0] }, { x: 960, z: 1.54 })],
[9, 'Vân đứng im', (t, u) => congTy(t, u, D('van', 960, t, {}, { lo: 1.4, mieng: .5, nhin: [0, .3] }, 1.32, 1040), { co: 1, z: 1.12 })],
[9, 'Trong túi cô', (t, u) => tin9(t, u, [['b', -140, ['Anh đang bận', 'kiểm hàng,', 'tí anh gọi lại nhé.'], H(t, 9, 'Anh đang bận', .3), '#fff', DEN, 34]], { gio: '14:06', ten: 'Bố Bin', nen: 'toi' })],
];
const TAP = taoTap({ so: 4, ten: 'Thẻ thứ hai', tenTap: 'SỐ TỐI THIỂU · TẬP 4', moTen: 'Nghĩa mất việc', CANH, ket: ['TẬP 5', '12 TRIỆU TRONG TỦ'], GHEP2: ['chúc mừng', 'khách hàng', 'lịch sử', 'phong bì', 'công viên', 'công ty', 'tín dụng', 'hạn mức', 'bí mật', 'thất nghiệp', 'xe ôm', 'bốc xếp', 'bến xe', 'trợ cấp', 'tối thiểu', 'tiền mặt', 'thân mật', 'sao kê', 'hòn sỏi', 'phần trăm', 'bác sĩ', 'cô giáo', 'đồng nghiệp', 'xuất huyết', 'viêm họng', 'tai nạn', 'xe nâng', 'mơ màng', 'bảo vệ', 'trưởng kho', 'ổ khóa', 'mắt cá', 'điện thoại', 'kiểm hàng', 'tin nhắn', 'tủ kính'] });
const TIENG = [['ting', 1, 'Chúc mừng anh', -19], ['tram', 3, 'Anh lùi lại', -20], ['sot_giay', 4, 'Lại một bộ'], ['tram', 5, 'Còn sáu trăm', -18], ['ting', 7, 'Cô gọi lần', -21], ['tram', 7, 'Năm cuộc gọi', -18], ['tram', 9, 'Cổng có hai', -17], ['ting', 9, 'Anh đang bận', -17]];
const khung = TAP.khung, HET = TAP.HET;
