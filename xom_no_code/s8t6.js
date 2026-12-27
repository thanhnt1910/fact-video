// Số tối thiểu, tập 6: Phong bì thật. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const NHd = m9('nghian', { nham: .12 }), NHt = m9('nghia', { nham: .08 }), NHl = m9('nghial', { nham: .08 }), BIN6 = m9('bin', { nham: .02 });
const FACE = (f, ai, t, u, d = {}, o = {}) => f(ai, t, u, d, { x: 960, z: 1.48, sl: .5, ...o });
const NOI = (t, k = .5) => ({ noi: k * tieng_(t) });
const MXE = { mu: '#c8553d' };
NV.vand = { ...NV.van, ao: '#c2486e', ao2: '#8f2f4e' };
const VD = m9('vand', { nham: .13 });
const GDV = m9('conv');
const haiNH = (t, u, dn = {}, dv = {}, o = {}, vat = '') => nganHang(t, u, NGK('nghia', 480, t, dn) + NGK('vand', 790, t, dv) + vat, { sau: ngan3(t, 'conv', { nv: o.nv || {} }), z: o.z || 1.08, ...(o.x ? { x: o.x } : {}) });
const banBa = (t, u, dn = {}, db = {}, dv = {}, vat = '', o = {}, tay = {}) => banN(t, u, NB11('nghian', 600, t, tay.n || {}, dn) + NB11('bin', 960, t, tay.b || {}, db, 1.04, 1040) + NB11('van', 1320, t, tay.v || {}, dv), vat, { dem: 1, z: 1.14, y: 640, ...o }) + sangN();
const pb4 = (k = 4, mong = 0) => [['nhà', 560], ['ăn', 820], ['học', 1080], ['trả nợ', 1340]].slice(0, k).map(([s, x]) => pbNgang(x, 806, 1.25, mong ? .3 : 1)).join('');
const ngo = (t, u, nd = '', o = {}) => cuon11(t, u, nd, { hoi: 0, sang: 1, z: 1.1, ...o });
const CANH = [
// 1
[1, 'Chín giờ tối', (t, u) => ngo(t, u, LUNG('nghia', 800, t, 1.3, 1040) + LUNG('van', 1120, t, 1.26, 1040))],
[1, 'Bên trong có', (t, u) => ngo(t, u, '', { z: 1.3 + .08 * u, y: 700 })],
[1, 'Tấm thẻ của', (t, u) => posCan(t, u, '', { sang: Math.sin(t * 5) > 0 ? 1 : 0, the_: 1 }) + '<rect width="1920" height="1080" fill="#0c1220" opacity=".4"/>'],
[1, 'Cả mã mở', (t, u) => '<rect width="1920" height="1080" fill="#8fa6b0"/>' + p('M0,130L1920,40M0,980L1920,900', 'none', '#7f96a0', 14) + the11(680, 540, 1.35, -8) + g('translate(1430,600) rotate(6)', hop(-270, -160, 540, 320, '#fff8dc', 5, 8) + chu(0, -60, 'mã mở thẻ', 52, XAM, 700, 'middle') + chu(0, 70, '• • • • • •', 110, '#2f5a9a', 800, 'middle')) + gocToi],
[1, 'Nghĩa giơ tay', (t, u) => ngo(t, u, D('nghia', 820, t, { tayP: u < .5 ? [70, -230 - 40 * u] : [96, -150], gP: -1 }, { xoay: .3, nhin: [.5, 0], lo: 1.2, mieng: .4 }, 1.32, 1040) + D('van', 1130, t, { tayT: u < .5 ? [-60, -60] : [-100, -170], gT: 1 }, { xoay: -.3, nhin: [-.6, .1], lo: .8, mieng: .1 }, 1.28, 1040), { z: 1.18 })],
[1, 'Cô hỏi một', (t, u) => FACE(VA, 'ngo11', t, u, { lo: .3, mieng: 0, nhin: [-.2, 0], ...NOI(t) })],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Nghĩa mất việc')), 1],
[2, 'Nghĩa mất việc', (t, u) => cvien11(t, u, ngoiGhe(860, t, {}, { lo: 1, mieng: .3, nhin: [.3, .4] }), { z: 1.12 })],
[2, 'vay thẻ tín', (t, u) => banGo('#b98a5c', '#a3764b') + g(`translate(960,520) scale(${1 + .05 * u})`, [6, 7, 8, 9].map((n, i) => PB(-600 + i * 400, 20 * (i % 2 ? 1 : -1), -5 + i * 3, 'THÁNG ' + n, .85)).join('')) + gocToi],
[2, 'Giờ hai vợ', (t, u) => haiSo(t, 1, 'Đang nợ', 'hơn 71 triệu', H(t, 2, 'Trong tủ có', .3), 'Trong tủ có', '12 triệu', '#ffb8a6', '#9be0ac')],
[2, 'Và một tấm', (t, u) => theCan(t, u, { z: .82, nen: ['#4c4668', '#403a58'] })],
// 2
[3, 'Nghĩa gọi tổng', (t, u) => ngo(t, u, D('nghia', 960, t, nghe9, { lo: 1.3, mieng: .3, nhin: [-.2, .1], xoay: -.1, ...NOI(t) }, 1.36, 1050), { z: 1.16 })],
[3, 'Anh đọc họ', (t, u) => FACE(m9('nghia', { nham: .1 }), 'ngo11', t, u, { lo: 1.5, mieng: .2, mohoi: 1, nhin: [.1, 0], ...NOI(t, .6) }, { z: 1.54 })],
[3, 'Bốn phút sau', (t, u) => TD11(t, u)],
[3, 'Từ giờ không', (t, u) => theCan(t, u, { z: .84, them: lan_(1, oKhoa11(1300, 660, 2.3)) })],
[3, 'Hôm nay đã', (t, u) => FACE(m9('nghia', { nham: .1 }), 'ngo11', t, u, { lo: 1.4, mieng: .2, nhin: [-.1, 0], ...NOI(t) })],
[3, 'Dạ chưa có', (t, u) => chu9([['Hôm nay', 1, KEM, 100], ['chưa ai quẹt', 1, '#9be0ac', 170]], 440)],
[3, 'Nghĩa dựa lưng', (t, u) => ngo(t, u, AN9('nghia', 860, t, {}, { lo: 1, mieng: .3, mi: .4, nhin: [0, .3] }, 1.28, 1030 - 60 * (1 - noi(u, 0, .4))) + D('van', 1240, t, {}, { xoay: -.3, nhin: [-.5, .6], lo: .9, mieng: .1 }, 1.27, 1040), { z: 1.12 })],
[3, 'Tiếng tít vừa', (t, u) => posCan(t, u, '', { sang: 1, the_: 1, m: '#3f8a5f', m2: '#6fb58a', so4: '6093' }).replace('NGHIA', 'HANH')],
[3, 'Trong cái tủ', (t, u) => '<rect width="1920" height="1080" fill="#8fb0bc"/>' + hop(120, 90, 1680, 800, '#cfe6ee', 14, 14) + p('M120,480H1800', 'none', '#7f9fab', 14) + [...Array(8)].map((_, i) => { const k = Math.min(1, Math.max(0, (t - T_(3, 'Trong cái tủ') - .05 - i * .27) / .4)); return k <= 0 ? '' : the11(370 + (i % 4) * 395, 290 + Math.floor(i / 4) * 400 - 90 * (1 - k), .66 * (.6 + .4 * k), -4 + 3 * (i % 3), ...[['#1f5a86', '#3f8fb5'], ['#3f8a5f', '#6fb58a'], ['#8a2f3c', '#c9655c'], ['#5a4680', '#8f78b5']][(i * 3 + 1) % 4], ['2207', '6093', '1158', '9930', '4471', '7716', '3082', '5549'][i]).replace('NGHIA', ['LAN', 'HANH', 'TUAN', 'BINH', 'THAO', 'HOA', 'DUC', 'MAI'][i]); }).join('') + g(`translate(${900 * u},0)`, p('M160,130L520,130L200,560z', '#fff', 'none', 0, 'opacity=".25"')) + gocToi],
[3, 'Cửa cuốn kéo', (t, u) => cuon11(t, u, D('kien', 960, t, {}, { lo: .9, mieng: .1, nhin: [-.3, .1], ...NOI(t) }, 1.26, 1010) + LUNG('nghia', 520, t, 1.3, 1070) + LUNG('van', 1370, t, 1.26, 1070), { hoi: 1, z: 1.1 })],
[3, 'Vân chìa tay', (t, u) => FACE(VA, 'ngo11', t, u, { lo: -.5, mieng: .2, nhin: [.1, 0], ...NOI(t) }, { z: 1.54 })],
// 3
[4, 'Mồng năm tháng', (t, u) => phoDung(t, 8200 + 260 * u, GIO.nang, DIBO('nghia', 820, t, {}, { lo: .8, mieng: 0, xoay: .3, nhin: [.5, 0] }, 1.32, 1030) + DIBO('vand', 1100, t + .4, {}, { lo: .5, mieng: -.1, xoay: .3, nhin: [.5, 0] }, 1.28, 1020), 0, 1.1)],
[4, 'Vân mặc cái', (t, u) => haiNH(t, u, { lo: 1, mieng: .1 }, { mieng: -.2, lo: .5 })],
[4, 'Nghĩa mang theo', (t, u) => banGo('#d3a878', '#c0936a') + g(`translate(620,540) scale(${1 + .04 * u})`, PB(0, 0, -5, 'cho bố nó', 1.5, '#f3e3c0', 2)) + lan_(H(t, 4, 'và mảnh giấy', .3), g('translate(1370,540) rotate(5)', hop(-260, -270, 520, 560, '#fffbe6', 5, 8) + [['Thẻ cũ', '56'], ['Thẻ mới', '16'], ['Cộng', '71']].map(([a, b], i) => chu(-220, -140 + i * 140, a, 58, DEN, 700) + chu(220, -140 + i * 140, b, 72, i === 2 ? '#c0392b' : '#2f5a9a', 800, 'end')).join(''))) + gocToi],
[4, 'Họ trả số', (t, u) => haiSo(t, 1, 'Thẻ cũ', 'tối thiểu', H(t, 4, 'Chín triệu còn', .3), 'Thẻ mới', 'dồn 9 triệu', KEM, '#9be0ac')],
[4, 'Món nhỏ thì', (t, u) => bang9([['Thẻ mới', 'còn 6,6 triệu', 1, '#9be0ac'], ['Thẻ cũ', 'còn gần 53 triệu', noi(u, .2, .4)]], 330)],
[4, 'Rồi Nghĩa hít', (t, u) => FACE(NHt, 'nganhang', t, u, { lo: 1.1, mieng: .2, mi: .5 + .5 * noi(u, .5, .7), nhin: [.2, 0] }, { z: 1.5 })],
[4, 'Anh mất việc', (t, u) => FACE(NHt, 'nganhang', t, u, { lo: 1.3, mieng: .2, nhin: [.3, 0], ...NOI(t) }, { z: 1.58 })],
[4, 'Cô nhân viên không', (t, u) => FACE(GDV, 'dienmay', t, u, { lo: .5, mieng: -.1, nhin: [-.2, 0] })],
[4, 'Cô bảo thế', (t, u) => haiNH(t, u, { lo: 1.1, mieng: .2 }, { lo: .8, mieng: 0 }, { nv: { mieng: -.2, ...NOI(t) }, z: 1.18, x: 1000 })],
// 4
[5, 'Cô xoay màn', (t, u) => haiNH(t, u, { lo: .9, mieng: .1 }, { lo: .7, mieng: .1 }, { nv: { mieng: -.2, ...NOI(t) }, z: 1.2, x: 1040 })],
[5, 'gom món nợ', (t, u) => manNH(t, u, [['Cách trả', 'trả góp', H(t, 5, 'chuyển sang trả', .3)], ['Mỗi tháng', 'đúng một số', H(t, 5, 'Tháng nào cũng', .3)], ['Gồm', 'cả gốc và lãi', H(t, 5, 'có cả gốc', .3)], ['Số lần', '24', H(t, 5, 'Trả đủ hai', 0.3), '#2f7a4a']], { tieu: 'Gom nợ thẻ' })],
[5, 'Vân hỏi lãi', (t, u) => FACE(VD, 'nganhang', t, u, { lo: .7, mieng: 0, nhin: [.3, 0], ...NOI(t) })],
[5, 'Cô nói thật', (t, u) => FACE(GDV, 'dienmay', t, u, { lo: .4, mieng: 0, nhin: [-.2, 0], ...NOI(t) })],
[5, 'một phẩy hai', (t, u) => haiSo(t, 1, 'Mỗi tháng', '1,25%', H(t, 5, 'Nhưng tính trên', .3), 'Tính trên', 'cả món đầu', KEM, '#ffb8a6')],
[5, 'nên cũng không', (t, u) => haiNH(t, u, { lo: .9, mieng: .1 }, { lo: .8, mieng: .1 }, { nv: { mieng: -.1, ...NOI(t) }, z: 1.14 })],
[5, 'Được cái là', (t, u) => chu9([['có ngày hết', 1, '#9be0ac', 170]], 580)],
[5, 'Nhưng ngân hàng', (t, u) => luoi + chu(960, 260, 'Giữa tháng quay lại, mang theo', 64, KEM, 700, 'middle') + lan_(noi(u, .1, .2), g('translate(960,590) rotate(-3)', hop(-260, -250, 520, 500, '#fdfaf0', 5, 9) + chu(0, -140, 'GIẤY', 70, DEN, 800, 'middle') + chu(0, -60, 'NHẬN VIỆC', 70, DEN, 800, 'middle') + p('M-190,20H190M-190,80H190M-190,140H60', 'none', '#b9c0bc', 12)))],
[5, 'Vân hỏi thêm', (t, u) => FACE(VD, 'nha11', t, u, { lo: .6, mieng: 0, nhin: [.3, 0], ...NOI(t) })],
[5, 'Cô đáp dùng', (t, u) => FACE(GDV, 'dienmay', t, u, { lo: .1, mieng: -.7, nhin: [-.2, 0], ...NOI(t) })],
[5, 'Vân nói thế', (t, u) => FACE(VD, 'nganhang', t, u, { lo: -.3, mieng: -.1, nhin: [.2, 0], ...NOI(t) }, { z: 1.58 })],
// 5
[6, 'Sáng hôm sau', (t, u) => phoDung(t, 6200, GIO.som, hop(1020, 330, 330, 560, '#7d5f45', 4, 12) + hop(1060, 380, 250, 210, '#8f7052', 4, 7) + LUNG('nghial', 960, t, 1.32, 1040, { go: 1 }), u, 1.12)],
[6, 'Việc bốc xếp', (t, u) => FACE(NHl, 'cong11', t, u, { lo: 1.1, mieng: .1, nhin: [.3, 0], ...NOI(t) })],
[6, 'Anh Dũng nhìn', (t, u) => FACE(DUG, 'cong11', t, u, { ...MXE, lo: .4, mieng: -.3, nhin: [-.2, .6 * (1 - H(t, 6, 'Đi luôn bây', .3))], noi: .5 * dang(t, 6, 'Đi luôn bây', 'Bao đầu tiên') })],
[6, 'Bao đầu tiên', (t, u) => khoBX(t, u, VACBAO('nghial', 560 + 300 * u, t, { lo: 1.4, mieng: .5, mohoi: 1 }, 1.32, 1020, .7), { z: 1.14 })],
[6, 'thì khuỵu gối', (t, u) => khoBX(t, u, bao11(1210, 940, 1.35, 6) + AN9('nghial', 900, t, {}, { lo: 1.5, mieng: .6, mohoi: 1, nhin: [.4, .4] }, 1.3, 1020), { z: 1.18 })],
[6, 'Có người cười', (t, u) => FACE(m9('lx1'), 'bx', t, u, { lo: .2, mieng: -1, mi: .5, noi: .5 * Math.abs(Math.sin(t * 7)), nhin: [-.3, .2] })],
[6, 'Rồi cũng chính', (t, u) => khoBX(t, u, D('nghial', 760, t, {}, { xoay: .3, nhin: [.6, -.1], lo: 1, mieng: 0 }, 1.32, 1030) + D('lx1', 1120, t, { tayT: [-60, -236], gT: 1 }, { xoay: -.3, nhin: [-.6, 0], mieng: -.4, ...NOI(t) }, 1.28, 1030), { z: 1.18 })],
[6, 'Trưa anh ngồi', (t, u) => khoBX(t, u, [['lx2', 420], ['nghial', 760], ['lx1', 1100], ['pv4', 1440]].map(([a, x], i) => bao11(x, 950, 1.25, 0) + ngoiGhe(x, t + i, { vat: comNho(0, -64, .72) }, { mieng: -.5, lo: .3, xoay: (930 - x) / 1400, nhin: [(930 - x) / 900, .2] }, a, 1.12, 840)).join(''), { z: 1.1 })],
[6, 'Có người nhìn', (t, u) => hopCom11(t, u, { trung: 1 })],
[6, 'Vợ ông cuộn', (t, u) => FACE(m9('lx1'), 'bx', t, u, { lo: .7, mieng: -.8, nhin: [-.3, .2], ...NOI(t) }, { z: 1.52 })],
[6, 'Nghĩa gắp cho', (t, u) => khoBX(t, u, bao11(780, 950, 1.35, 0) + bao11(1140, 950, 1.35, 0) + ngoiGhe(1140, t, { vat: comNho(0, -64, .72) }, { mieng: -.7, xoay: -.3, nhin: [-.5, .2] }, 'lx1', 1.24, 830) + ngoiGhe(780, t, { tayP: [120, -110], gP: -1, vat: comNho(-20, -64, .72) + g('translate(150,-128) rotate(-14)', p('M-20,-8L70,-26M-20,4L70,-14', 'none', '#8a5a34', 5) + `<circle cx="80" cy="-18" r="15" fill="#f0c24a" stroke="${L}" stroke-width="4"/>`) }, { mieng: -.6, xoay: .3, nhin: [.5, .2] }, 'nghial', 1.26, 830), { z: 1.24, y: 680 })],
[6, 'Bốn tháng nay', (t, u) => FACE(NHl, 'bx', t, u, { lo: .8, mieng: -.6, nhin: [.2, .1] }, { z: 1.54 })],
[6, 'Chiều về áo', (t, u) => nha11(t, u, D('nghial', 800, t, { tayT: [-50, -120], tayP: [50, -120], gT: 1, gP: -1 }, { lo: .8, mieng: 0, mohoi: 1, nhin: [0, .7] }, 1.34, 1040) + D('van', 1240, t, {}, { xoay: -.4, nhin: [-.6, .3], lo: .9, mieng: 0 }, 1.28, 1030), { z: 1.14, tu: 0 })],
[6, 'Bin ngồi bôi', (t, u) => nha11(t, u, AN9('nghial', 760, t, { tayP: [120, -80], gP: 1 }, { xoay: .3, nhin: [.6, .3], mieng: -.6, lo: .5 }, 1.28, 1020) + BENG(1130, t, { tayT: [-96 + 10 * Math.sin(t * 5), -110], gT: 1, tayP: [40, -60], gP: -1, vat: g('translate(46,-84)', hop(-14, -34, 28, 46, '#4f8a56', 5, 5) + hop(-9, -46, 18, 14, '#e8c25a', 3, 4)) }, { xoay: -.4, nhin: [-.6, .3], mieng: -.2, lo: .6 }, 1.08, 1010) + g('translate(330,960)', `<ellipse rx="150" ry="42" fill="#d5604a" stroke="${L}" stroke-width="8"/><ellipse cy="-8" rx="122" ry="28" fill="#a9d6e0" stroke="${L}" stroke-width="5"/>`), { tu: 0, quat: 0, z: 1.2, y: 660, x: 900 })],
// 6
[7, 'Giữa tháng mười', (t, u) => khoBX(t, u, D('nghial', 960, t, nghe9, { lo: .9, mieng: .2, xoay: -.1, nhin: [-.2, .1] }, 1.36, 1050), { z: 1.14 })],
[7, 'Công ty bán', (t, u) => FACE(BV, 'cong11', t, u, { lo: .4, mieng: -.4, nhin: [-.2, 0], ...NOI(t) })],
[7, 'Chín triệu Nghĩa', (t, u) => congTy(t, u, LUNG('nghial', 800, t, 1.3, 1040), { co: 1, z: 1.12 }) + lan_(1 - noi(u, .4, .5), chuTo('9 triệu', 1250, 560, 150, '#9be0ac'))],
[7, 'Chỗ ấy anh', (t, u) => FACE(NHl, 'cong11', t, u, { lo: 1, mieng: 0, nhin: [.4, 0] })],
[7, 'Anh mang hết', (t, u) => banN(t, u, NB11('nghian', 690, t, {}, { mieng: -.3, lo: .4 }) + NB11('van', 1230, t, {}, { mieng: -.3, lo: .3, nhin: [-.3, .7] }), [0, 1, 2].map(i => toTien(880 + i * 22, 796 - i * 6, -4 + i * 3, '#6fa3b8', '', .7)).join('') + hop(1110, 776, 230, 24, '#fffbe6', 4, 6), { dem: 1, z: 1.16, y: 640 }) + sangN()],
[7, 'Thẻ mới còn', (t, u) => giayT(t, u, 'Sổ nợ', [['Thẻ mới', '6,7 triệu', 1], ['Trả dứt', '0', H(t, 7, 'trả dứt luôn', .3), '#2f7a4a'], ['Phần thừa', 'sang thẻ cũ', H(t, 7, 'Phần thừa dồn', .3)]])],
[7, 'Còn lại năm', (t, u) => haiSo(t, 1, 'Còn nợ', '51 triệu', H(t, 7, 'Ngân hàng xem', .3), 'Trả góp', '24 tháng')],
[7, 'Mỗi tháng hai', (t, u) => chu9([['Mỗi tháng', 1, KEM, 90], ['2.763.000 đồng', noi(u, .1, .3), '#ffd36a', 170]], 440)],
[7, 'Vân nhẩm vẫn', (t, u) => chu9([['Vẫn mất', 1, KEM, 100], ['15 triệu tiền lãi', 1, '#ffb8a6', 170]], 440)],
[7, 'Nghĩa gật đầu', (t, u) => FACE(NHd, 'nha11d', t, u, { lo: .4, mieng: -.3, nhin: [.2, .2 * Math.abs(Math.sin(t * 4)) * (u < .4)], noi: .5 * dang(t, 7, 'Nhưng lần này') }, { z: 1.54 })],
// 7
[8, 'Tối ấy Vân', (t, u) => banGo('#a5733f', '#8f6236') + the11(560, 480, 1, -7) + the11(1180, 520, 1, 5, M2.m, M2.m2, M2.so) + lan_(H(t, 8, 'Cô đưa cho', .3), keo11(1660, 560, 1.1, 14, .2)) + gocToi],
[8, 'Nghĩa cắt mãi', (t, u) => banGo('#a5733f', '#8f6236') + the11(900, 560, 1.35, -4) + keo11(1130 - 16 * Math.abs(Math.sin(t * 5)), 800, 1.35, -30, Math.abs(Math.sin(t * 5))) + gocToi],
[8, 'Bin chạy vào', (t, u) => banBa(t, u, { mieng: -.6, lo: .4, nhin: [.4, .7] }, { mieng: -.8, lo: .4, nhin: [0, .8] }, { mieng: -.6, lo: .3, nhin: [-.4, .7] }, g('translate(960,790) rotate(-4)', the11(0, -14, .22, 0)), { z: 1.24 })],
[8, 'mới xong được', (t, u) => banGo('#a5733f', '#8f6236') + theCat(960, 520, 1.5, -4, '#1f5a86', '#3f8fb5', '4821', noi(u, 0, .35)) + gocToi],
[8, 'Bin hỏi thế', (t, u) => FACE(BIN6, 'nha11d', t, u, { lo: .9, mieng: -.2, nhin: [-.2, -.2], ...NOI(t) })],
[8, 'Cái va li', (t, u) => nha11(t, u, g(`translate(${800 + 60 * Math.sin(t)},980) rotate(-4)`, g('scale(1.25)', vaLi(0, 0, '#d5604a')) + g('translate(-10,-196) scale(.95)', be_(nguoi('bin', { chanT: [70, 110], chanP: [96, 104], tayT: [80, -60], tayP: [96, -60], dau: { mieng: -.9, xoay: .4, nhin: [.6, 0] } })))) + g('translate(1240,986)', `<circle r="26" fill="#2b3036" stroke="${L}" stroke-width="7"/><circle r="9" fill="#aab6ba"/>`), { quat: 0, z: 1.18, y: 680, dem: 1, tu: 0 }) + sangN()],
[8, 'Vân bảo giữ', (t, u) => FACE(VA, 'nha11d', t, u, { lo: .2, mieng: -.4, nhin: [-.1, .1], ...NOI(t) })],
[8, 'Vì nó mà', (t, u) => luoi + g('translate(560,760) scale(1.9)', vaLi(0, 0, '#d5604a')) + chuTo('hơn 70 triệu', 1290, 570, 150, '#ffb8a6')],
[8, 'Rồi Nghĩa lấy', (t, u) => hopLeCan(t, u, 0, 0)],
[8, 'Một trăm tám', (t, u) => FACE(NHd, 'nha11d', t, u, { lo: .7, mieng: -.4, nhin: [-.1, .4], noi: .5 * dang(t, 8, 'Bố trả con', 'Bin mở ra') }, { z: 1.52 })],
[8, 'Bin mở ra', (t, u) => banN(t, u, NB11('bin', 960, t, {}, { lo: .5, mieng: -.1, nhin: [0, .8] }, 1.1, 1050), hopLe(960, 790, .42, 1) + [0, 1, 2].map(i => toTien(1200 + i * 30, 796 - i * 5, i * 4, ['#8fae6a', '#c9705c', '#6fa3b8'][i], '', .5)).join(''), { dem: 1, z: 1.26, y: 660 }) + sangN()],
[8, 'Nó rút ra', (t, u) => banGo('#b98a5c', '#a3764b') + g(`translate(960,520) scale(${3 + .2 * u})`, toTien(0, 0, -6, '#8fae6a', '2.000', 1.2)) + gocToi],
[8, 'Tiền thưởng', (t, u) => FACE(BIN6, 'nha11d', t, u, { lo: .3, mieng: -1, nhin: [-.2, -.2], ...NOI(t) }, { z: 1.56 })],
// 8
[9, 'Mồng năm tháng', (t, u) => lichN(t, u, '5', 'THÁNG 11')],
[9, 'Vân bày phong', (t, u) => banN(t, u, NB11('van', 960, t, {}, { mieng: -.3, lo: .3, nhin: [0, .7], xoay: 0 }), pb4(H(t, 9, 'Bây giờ có', .01) ? 4 : 3), { dem: 1, z: 1.18, y: 660 }) + sangN()],
[9, 'bên ngoài ghi', (t, u) => banGo('#b98a5c', '#a3764b') + g(`translate(960,520) scale(${2.1 + .08 * u})`, PB(0, 0, -3, 'TIỀN TRẢ NỢ', 1)) + gocToi],
[9, 'Nghĩa ngồi xuống', (t, u) => banBa(t, u, { mieng: -.2, lo: .6, nhin: [.2, .7] }, { mieng: .1, lo: .8, nhin: [-.6, .3] }, { mieng: 0, lo: .6, nhin: [-.6, .3] }, pb4(4), { z: 1.12 }, { n: { tayT: [-30, -110], tayP: [40, -110], gT: 1, gP: -1, vat: toTien(4, -126, -6, '#6fa3b8', '', .55) } })],
[9, 'Hai tay anh', (t, u) => FACE(NHd, 'nha11d', t, u, { lo: .7, mieng: -.1, nhin: [0, .8] }, { z: 1.52 })],
[9, 'Bảy triệu sáu', (t, u) => chu9([['7.600.000 đồng', 1, '#9be0ac', 180], ['làm từ mồng sáu', H(t, 9, 'Anh đi làm', .3), KEM, 96]], 470)],
[9, 'Chỉ bằng một', (t, u) => chiaPB(t, u, [1, H(t, 9, 'Vân chia rất', .3), H(t, 9, 'cái nào cũng', .3)], { mong: 1 })],
[9, 'Cô bảo tháng', (t, u) => FACE(VA, 'nha11d', t, u, { lo: .3, mieng: -.6, nhin: [-.2, .1], ...NOI(t) })],
[9, 'Bin nhìn mẹ', (t, u) => FACE(BIN6, 'nha11d', t, u, { lo: 1.1, mieng: .2, nhin: [.7 - 1.4 * H(t, 9, 'nhìn bố rồi', .3), 0], xoay: .25 - .5 * H(t, 9, 'nhìn bố rồi', .3) }, { z: 1.54 })],
[9, 'Bố ơi hôm', (t, u) => FACE(BIN6, 'nha11d', t, u, { lo: 1.2, mieng: .1, nhin: [-.4, -.1], ...NOI(t) }, { z: 1.6 })],
[9, 'Nghĩa nói thật', (t, u) => FACE(NHd, 'nha11d', t, u, { lo: .4, mieng: -.5, nhin: [.3, .2], ...NOI(t) }, { z: 1.56 })],
[9, 'Thằng bé chồm', (t, u) => banN(t, u, NB11('bin', 960, t, { tayT: [-20, -150], tayP: [26, -150], gT: 1, gP: -1, vat: g('translate(4,-168)', hop(-60, -26, 120, 60, '#f3e3c0', 4, 5) + p('M-58,-24L0,8L58,-24', 'none', '#b99f6c', 4)) }, { nhin: [0, .5], mieng: -.8 }, 1.16, 1050), pbNgang(660, 806, 1.3, .3) + pbNgang(1260, 806, 1.3, .3), { quat: 0, dem: 1, z: 1.24, y: 660 }) + sangN()],
[9, 'Rồi nó nhăn', (t, u) => FACE(BIN6, 'nha11d', t, u, { lo: .5, mieng: .8, mi: .3, nhin: [0, .2] }, { z: 1.56 })],
[9, 'Vân cười cô', (t, u) => FACE(VA, 'nha11d', t, u, { lo: .1, mieng: -.9, nhin: [-.3, 0], noi: .5 * dang(t, 9, 'cảm ơn bố', 'Lần này Nghĩa') }, { z: 1.54 })],
[9, 'Lần này Nghĩa', (t, u) => baMat(t, u, ['nghian', 'van'], i => ({ lo: .3, mieng: -.7, xoay: i ? -.3 : .3, nhin: [i ? -.6 : .6, 0] }), 'nha11d')],
];
const TAP = taoTap({ so: 6, ten: 'Phong bì thật', tenTap: 'SỐ TỐI THIỂU · TẬP CUỐI', moTen: 'Nghĩa mất việc', CANH, ket: ['XÓM NỢ · SỐ TỐI THIỂU', 'HẾT'], GHEP2: ['phong bì', 'ngân hàng', 'nhân viên', 'tín dụng', 'cửa cuốn', 'quẹt thẻ', 'mã mở', 'đơn giản', 'tổng đài', 'giao dịch', 'tủ kính', 'quá hạn', 'trả góp', 'phần trăm', 'thu nhập', 'nhận việc', 'xe ôm', 'bốc xếp', 'bến xe', 'đồng hồ', 'khuỵu gối', 'bao tải', 'hộp cơm', 'phồng rộp', 'khuỷu tay', 'bảo vệ', 'bàn ghế', 'giả vờ', 'va li', 'đầu tròn', 'tiền lẻ', 'tiền thưởng', 'rụt rè', 'mười hai'] });
const TIENG = [['ting', 1, 'Bên trong có', -20], ['ting', 3, 'Từ giờ không', -20], ['tram', 3, 'Trong cái tủ', -19], ['tram', 4, 'Anh mất việc', -20], ['cham', 5, 'Được cái là', -20], ['go_cua', 6, 'Sáng hôm sau', -19], ['tram', 6, 'thì khuỵu gối', -19], ['ting', 7, 'Giữa tháng mười', -21], ['sot_giay', 8, 'mới xong được'], ['cham', 9, 'Bảy triệu sáu', -20]];
const khung = TAP.khung, HET = TAP.HET;
