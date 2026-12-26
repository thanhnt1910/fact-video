// Sổ mừng, tập 6: Một mâm cơm
NV.sen14e = { ...NV.sen14, ao: '#d9606c', ao2: '#a13e4a' }; NV.dinh14e = { ...NV.dinh14, ao: '#3f7f8f', ao2: '#2b5b68', tayDai: 1 }; NV.tam14e = { ...NV.tam14, ao: '#6f4a86', ao2: '#4e3260' }; NV.nga14e = { ...NV.nga14, kieu: 'me' };
const TAE = mk14('tam14e', { nham: .16 }), SEE = mk14('sen14e', { nham: .05 }), BIT = mk14('binh14t', { nham: .2 }), MUT = mk14('muoi14t', { nham: .26 });
const SAU6 = ['muoi14t', 'nga14e', 'binh14t', 'hien14', 'lua', 'chithom'];
const mam6 = (t, u, d = {}, them = '') => mamTet(t, u, SAU6.map((a, i) => AN9(a, 330 + i * 250, t, {}, { mieng: -.6, ...d }, 1.02, 930)).join('') + them);
const bep14 = (t, u, nd = '', o = {}) => quay(o.x || 960, o.y || 590, (o.z || 1.06) + .05 * u, R9 + '1340" fill="#b8a58a"/>' + [...Array(8)].map((_, r) => p(`M-500,${-40 + r * 100}H2500`, 'none', '#a59276', 5)).join('') + p('M-500,800H2500V1700H-500z', '#8f6f58', L, 8) + hop(1240, 640, 500, 46, '#7d6a58', 6, 10) + hop(1270, 686, 440, 130, '#66574a', 4, 8) + noiBun(1480, 642, .8, t) + (o.bang ? bangTuong(o.bang) : hop(300, 230, 380, 26, '#8a5f38', 4, 7) + [340, 440, 540, 630].map((a, i) => hop(a - 30, 160, 60, 70, ['#d5604a', '#e8c65a', '#6fa35c', '#5b93a8'][i], 10, 7)).join('')) + nd + (o.dem === 0 ? '' : nhan('#a9b0cc', .4))) + gocToi + (o.dem === 0 ? '' : sangLen(1300, 520, 1000, '#ffb86a', .32));
const bangTuong = k => g('translate(560,330)', hop(-330, -200, 660, 430, '#fdfbf0', 4, 9) + chu(0, -130, 'Thu chi nhà mình', 52, '#c8443a', 800, 'middle') + [['Lương Định', '11'], ['Lương Sen', '7'], ['Làm cửa', '5–6'], ['Trả nợ', '− 5,3']].map(([a, b], i) => chu(-290, -56 + i * 72, a, 46, DEN, 700) + chu(290, -56 + i * 72, b, 48, '#2a3f78', 800, 'end')).join(''));
const baNg6 = (t, u, a = {}, b = {}, c = {}, vat = '', o = {}) => nha14(t, u, NGOIT('dinh14k', 500, t, {}, { xoay: .3, nhin: [.5, .4], ...a }, 1.28, 1000) + NGOIT('tam14k', 960, t, {}, { nhin: [0, .6], ...b }, 1.24, 990) + NGOIT('sen14k', 1410, t, {}, { xoay: -.3, nhin: [-.5, .4], ...c }, 1.22, 1000) + vat, { son: 1, cu: 0, trung: 0, ...o });
const saoNg6 = (t, u, a = {}, b = {}, oa = {}) => nhaNga(t, u, D('nga14', 1220, t, {}, { xoay: -.3, nhin: [-.5, .1], ...a }, 1.3, 1030) + D('tam14k', 700, t, oa, { xoay: .3, nhin: [.5, .1], ...b }, 1.26, 1030));
const nhaMuoi = (t, u, a = {}, b = {}, oa = {}, ob = {}) => cong14(t, u, D('muoi14', 1180, t, oa, { xoay: -.3, nhin: [-.5, .2], ...a }, 1.32, 1035) + D('tam14k', 720, t, ob, { xoay: .3, nhin: [.5, .1], ...b }, 1.26, 1035));
const to200 = hop(-54, -34, 108, 68, '#e0a08a', 3, 6) + p('M0,-34V34', 'none', '#b5705a', 4);
const CANH = [
[1, 'Hôm cưới con', (t, u) => mam46(t, u, H(t, 1, 'Mười bốn mâm', .3)) + chu(960, 170, '60 mâm', 90, KEM, 800, 'middle')],
[1, 'Gần ba tháng', (t, u) => mamTet(t, u)],
[1, 'Không rạp không', (t, u) => mamTet(t, u, D('tam14e', 760, t, {}, { mieng: -.6 }, 1.2, 1000))],
[1, 'Ngoài cổng bà', (t, u) => cong14(t, u, '', { giay_: 1, y: 560, z: 1.3 })],
[1, 'Và lần này', (t, u) => mam6(t, u, { mieng: -.9 })],
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Vì một đám')), 1],
[2, 'Vì một đám', (t, u) => rap(t, u, '', { n: 5 })],
[2, 'Định nợ một', (t, u) => bang9([['Nợ công ty tài chính', '100 triệu', 1], ['Nợ cô Nga', '2 chỉ vàng', H(t, 2, 'cộng thêm hai', .3)]], 340)],
[2, 'Vì bị giấu', (t, u) => cong14(t, u, DIBO('sen14n', 1040 - 260 * u, t, {}, { xoay: -.6, nhin: [-.5, .2], lo: 1, mieng: .2 }, 1.3, 1035))],
[2, 'Rồi cô mở', (t, u) => trangDau(t, u, [['Bác Mười', 'một thúng gạo, thức ba đêm', 1], ['Cô Nga', 'hai triệu, bảo không phải trả', 1], ['Cô Liên', 'nấu cơm cho khách bốn bữa', 1]])],
[2, 'Trang ấy không', (t, u) => luoi + chuTo('GHI TIỀN', 960, 360, 110, '#7f9aa4') + p('M660,322H1260', 'none', '#ffb8a6', 14) + lan_(H(t, 2, 'Trang ấy ghi ơn', .3), chuTo('GHI ƠN', 960, 620, 180, '#ffd36a'))],
// 2
[3, 'Quay lại giữa', (t, u) => duong14(t, u, g(`translate(${500 + 700 * u},0)`, xeMay6(0, 1010, 1.2, t) ), { dem: 1 })],
[3, 'Bà Tâm đang', (t, u) => bep14(t, u, NGOIT('tam14k', 860, t, { tayT: [-10 + 8 * Math.sin(t * 5), -84], tayP: [14 - 8 * Math.sin(t * 5), -80], gT: 1, gP: -1 }, { nhin: [0, .6], lo: .8, mieng: .2 }, 1.35, 1010))],
[3, 'Thấy con dâu', (t, u) => bep14(t, u, NGOIT('tam14k', 860, t, { tayT: [-86, -30], tayP: [86, -30] }, { mi: 0, lo: .9, mieng: 0, xoay: -.4, nhin: [-.6, 0] }, 1.35, 1010) + D('sen14k', 420, t, {}, { xoay: .4, nhin: [.5, .3], lo: .9 }, 1.26, 1035))],
[3, 'Sen không nói', (t, u) => SEK('nha14d', t, u, { lo: 1.1, mieng: .2, nhin: [.2, .5] })],
[3, 'Cô ngồi xuống', (t, u) => banTay14(t, u, 1, { dau_: 1 })],
[3, 'Rồi cô đặt', (t, u) => bep14(t, u, NGOIT('tam14k', 1040, t, camSo, { nhin: [-.1, .7], lo: .9, mieng: .2 }, 1.3, 1010) + NGOIT('sen14k', 640, t, {}, { xoay: .4, nhin: [.6, .4], lo: .5 }, 1.24, 1010))],
[3, 'Bà Tâm đọc', (t, u) => trangDau(t, u, [['Bác Mười', 'một thúng gạo, thức ba đêm', H(t, 3, 'bác Mười', .4) || .01]])],
[3, 'thì bà không', (t, u) => mat('tam14k', 'nha14d', t, u, { lo: 1.4, mieng: .4, mi: .7, nhin: [0, .6] }, { x: 960, z: 1.46, sl: .4 }) + p(`M868,${650 + 70 * ((t * .4) % 1)}q-10,18 0,26q10,-8 0,-26z`, '#cfeaf6', L, 4)],
[3, 'Mãi sau bà', (t, u) => TAK('nha14d', t, u, { lo: 1.1, mieng: .1, nhin: [.2, .3], ...N_(t) })],
[3, 'Chẳng biết từ', (t, u) => haiSo(t, 1, 'Hồi ấy ghi', 'để nhớ', H(t, 3, 'mẹ ghi để đòi', .3), 'Bây giờ ghi', 'để đòi', '#9be0ac', '#ffb8a6')],
[3, 'Sen bảo con', (t, u) => SEK('nha14d', t, u, { lo: 1, mieng: .1, nhin: [.3, .2], ...N_(t) })],
[3, 'Định nói lỗi', (t, u) => DIK('nha14d', t, u, { lo: 1.1, mieng: .2, nhin: [.1, .3], ...N_(t) })],
[3, 'Có một chữ', (t, u) => chu9([['Ừ', 1, '#ffb8a6', 260]], 620)],
// 3
[4, 'Sáng hôm sau', (t, u) => baNg6(t, u, {}, {}, {}, g('translate(960,1040)', hop(-150, -90, 300, 120, '#a5733f', 6, 9) + p('M-150,-90L-130,-150H130L150,-90z', '#8a5a34', L, 9) + hop(-22, -60, 44, 40, '#c9ced2', 5, 6)))],
[4, 'Lần đầu tiên', (t, u) => hom14(t, u, {})],
[4, 'Tiền mừng còn', (t, u) => phepTru(t, u, [['Tiền mừng còn', '32 triệu', 1], ['2 chỉ × 16', '− 32 triệu', H(t, 4, 'Mua lại hai', .3), '#ffb8a6']], ['Còn', '0', H(t, 4, 'hết đúng ba', .4)])],
[4, 'Cái hòm trống', (t, u) => hom14(t, u, { tien_: 0 })],
[4, 'Sáu mươi mâm', (t, u) => rap(t, u, '', { mua: 1, n: 5 })],
[4, 'cuối cùng còn', (t, u) => hom14(t, u, { tien_: 0, z: 1.5 })],
[4, 'Họ mang năm', (t, u) => hopVang(t, u, { chuT: 'đủ 5 chỉ' })],
[4, 'Còn hơn ba', (t, u) => duong14(t, u, D('dinh14k', 620, t, {}, { mieng: -.2 }, 1.34, 1035) + D('tam14k', 960, t, camVang14, { mieng: -.2 }, 1.26, 1035) + D('sen14k', 1290, t, {}, { mieng: -.3 }, 1.24, 1035))],
[4, 'Cô Nga đang', (t, u) => thiepHang(t, u, 9, ['#8aa7b0', '#78959f'])],
[4, 'Năm mươi mâm', (t, u) => chu9([['50 mâm', 1, '#ffb8a6', 200]], 580)],
[4, 'Bà Tâm nhìn', (t, u) => saoNg6(t, u, { lo: .5 }, { lo: .7, nhin: [.5, .4] }, camSo)],
[4, 'Hồi chồng tôi', (t, u) => trangDau(t, u, [['Cô Nga', 'hai triệu, bảo không phải trả', 1]], { z: 1.15 })],
[4, 'Tôi quên mất', (t, u) => TAK('nhas14', t, u, { lo: 1.1, mieng: .2, nhin: [.3, .2], ...N_(t) })],
[4, 'Rồi bà kể', (t, u) => saoNg6(t, u, { lo: 1, mieng: .1 }, { lo: .9, ...N_(t) })],
[4, 'mười bốn cái', (t, u) => rap(t, u, '', { mua: 1, sk: 0, n: 6, z: 1.15, y: 640 })],
[4, 'Tháng giêng Diệp', (t, u) => rapDiep(t, u, CD(1110, t, {}, { mieng: -1 }, 1.3, 1035, { ai: 'diep14c', vang_: 1 }) + D('tro14b', 800, t, { vat: VEST }, { mieng: -.9 }, 1.3, 1035))],
[4, 'Mười lăm mâm', (t, u) => rapDiep(t, u, [0, 1, 2, 3, 4, 5].map(i => D(['ban', 'lien', 'khach', 'hau14', 'cn', 'chulam14'][i], 230 + i * 290, t, {}, { mieng: -.9, xoay: i % 2 ? -.3 : .3 }, 1.08, 960)).join('') + [420, 960, 1500].map(a => mamCo(a, 930, .95)).join(''))],
// 4
[5, 'Còn một người', (t, u) => MUO('san14', t, u, { lo: .9, mieng: .1, nhin: [-.2, .4] })],
[5, 'Bà Tâm đứng', (t, u) => cong14(t, u, D('tam14k', 760, t, {}, { xoay: .4, nhin: [.5, 0], lo: 1, mieng: .2 }, 1.28, 1035))],
[5, 'Bác Mười ra', (t, u) => nhaMuoi(t, u, { mi: 0, lo: 1.3, mieng: .3 }, { lo: .7 })],
[5, 'Bác lập cập', (t, u) => hopThiec(t, u, H(t, 5, 'lấy ra một', .4))],
[5, 'Bác nói hôm', (t, u) => MUO('san14', t, u, { lo: 1.3, mieng: .3, nhin: [-.1, .4], ...N_(t) })],
[5, 'tôi dán phong', (t, u) => moPB(t, u, { ten: 'Bác Mười mừng hai cháu', trong_: 1 })],
[5, 'về nhà mới', (t, u) => quay(960, 540, 1 + .06 * u, '<rect width="1920" height="1080" fill="#7b6a52"/>' + p('M1300,-50Q1420,500 1360,1130H1930V-50z', '#584b39', 'none', 0, 'opacity=".7"') + p('M940,-20V1100', 'none', '#584b39', 9) + g('translate(640,470)', g('translate(0,-120) rotate(-6) scale(2)', to200) + chu(0, -120, '200.000', 58, '#7a3426', 800, 'middle') + p('M-230,-60H230V240Q0,330 -230,240z', '#7b6a52', L, 12) + p('M-230,-10H230', 'none', '#584b39', 8))) + gocToi],
[5, 'Tôi để riêng', (t, u) => MUO('san14', t, u, { lo: 1.4, mieng: .4, nhin: [0, .7], ...N_(t) }, { z: 1.55 })],
[5, 'Một tháng trời', (t, u) => duong14(t, u, DIBO('muoi14', 560 + 380 * u, t, {}, { xoay: .8, nhin: [.3, .7], lo: 1.1, mieng: .3 }, 1.28, 1035))],
[5, 'Bà Tâm đẩy', (t, u) => nhaMuoi(t, u, { lo: 1.2 }, { lo: 1, mieng: -.2 }, { tayT: [-110, -110], gT: 1 }, { tayP: [146, -112], gP: -1, vat: g('translate(172,-122) scale(.8)', to200) })],
[5, 'Bác trả từ', (t, u) => trangDau(t, u, [['Bác Mười', 'một thúng gạo, thức ba đêm', 1]], { z: 1.15 })],
[5, 'Người còn nợ', (t, u) => TAK('san14', t, u, { lo: 1.2, mieng: -.1, nhin: [.2, .1], ...N_(t) })],
[5, 'Tối ấy bà', (t, u) => nha14(t, u, NGOIT('tam14k', 960, t, { ...camSo, tayP: [34 + 6 * Math.sin(t * 6), -112] }, { nhin: [0, .7], mieng: -.2 }, 1.4, 1010), { son: 1, cu: 0, trung: 0, dem: 1 })],
[5, 'Bác Mười đã', (t, u) => banGo('#7a5a44', '#664936') + g(`translate(960,480) scale(${1.1 + .06 * u})`, hop(-760, -360, 1520, 740, '#f0e6cc', 4, 9) + chu(0, -90, 'Bác Mười', 130, '#b9a98a', 800, 'middle') + p('M-420,-130L-240,-142L-100,-122L60,-142L200,-120L420,-134L400,-104L200,-88L60,-110L-90,-86L-250,-112L-410,-100z', '#7a5a44', '#a9854f', 6) + chu(0, 150, 'Bác Mười, đã tới.'.slice(0, Math.max(1, Math.round(17 * kep(u * 2)))), 130, '#2a3f78', 800, 'middle')) + gocToi],
// 5
[6, 'Nợ một trăm', (t, u) => haiSo(t, 1, 'Còn', '21 kỳ', H(t, 6, 'mỗi kỳ năm', .3), 'Mỗi kỳ', '5,3 triệu', '#ffb8a6')],
[6, 'Không ai xóa', (t, u) => DIK('nha14', t, u, { lo: .5, mieng: 0 })],
[6, 'Nhưng bây giờ', (t, u) => bep14(t, u, '', { dem: 0, bang: 1, x: 620, y: 420, z: 1.5 })],
[6, 'Ai làm ra', (t, u) => bep14(t, u, D('sen14k', 1040, t, { tayT: [-130, -210], gT: -1 }, { xoay: -.4, nhin: [-.6, -.1], mieng: -.6 }, 1.26, 1035), { dem: 0, bang: 1 })],
[6, 'Gian ngoài dọn', (t, u) => nha14(t, u, mayCat14(1160, 1010, 1.05, t, 0, 0) + D('dinh14k', 620, t, {}, { xoay: .3, nhin: [.5, .3], mieng: -.6 }, 1.36, 1035), { son: 1, cu: 0, trung: 0 })],
[6, 'Định treo một', (t, u) => san14(t, u, '', { bien: 1, no_: H(t, 6, 'Cái nơ đỏ', .2) > .5 ? 1 : 0, x: 800, y: 440, z: 1.5 })],
[6, 'mỗi tháng thêm', (t, u) => haiSo(t, 1, 'Làm cửa thêm', '5–6 triệu', H(t, 6, 'Vừa đủ một', .3), 'Trả nợ', '5,3 triệu', '#9be0ac')],
[6, 'Còn chín đám', (t, u) => thiepHang(t, u, 9)],
[6, 'Có đám bà mừng', (t, u) => banGo('#a9505a', '#93424c') + g(`translate(960,500) scale(${2.4 + .1 * u})`, phong14(0, 0, 1, -3)) + lan_(1, hop(700, 60, 520, 130, '#143240', 26, 8) + chu(960, 150, '100 nghìn', 80, '#ffd36a', 800, 'middle')) + gocToi],
[6, 'Có đám bà không', (t, u) => ruaBat(t, u, RUA('tam14k', 700, t, { mieng: -.5 }, { non: 0 }) + RUA('chithom', 1260, t, { mieng: -.4 }))],
[6, 'Bà bảo với', (t, u) => TAK('bat14', t, u, { mieng: -.7, ...N_(t) })],
[6, 'Không ai cười', (t, u) => ruaBat(t, u, D('hau14', 700, t, { tayP: [90, -120] }, { xoay: .3, nhin: [.5, 0], mieng: -.8 }, 1.28, 1035) + D('tam14k', 1120, t, {}, { xoay: -.3, nhin: [-.5, 0], mieng: -.8 }, 1.26, 1035))],
// 6
[7, 'Rồi tới ngày', (t, u) => cong14(t, u, '', { giay_: 1 })],
[7, 'Một mâm sáu', (t, u) => luoi + ['muoi14t', 'nga14', 'binh14t', 'hien14', 'lua', 'chithom'].map((a, i) => chanDung(a, 360 + 600 * (i % 3), 250 + 330 * Math.floor(i / 3), 140, { mieng: -.6 })).join('') + chu(960, 850, 'một mâm, sáu người', 72, '#ffd36a', 800, 'middle')],
[7, 'Bác Mười ngồi', (t, u) => MUT('nha14', t, u, { mieng: -.8 })],
[7, 'Rồi ông Bình', (t, u) => luoi + [['binh14t', 'Ông Bình', 560], ['hien14', 'Bà Hiền', 1360]].map(([a, s, x], i) => g(`translate(${x},640) scale(1.35)`, dauNV(a, { mieng: -.9, mi: Math.max(.2, chop(t + i)) })) + chu(x, 780, s, 70, KEM, 800, 'middle')).join('')],
[7, 'Rồi bà Lụa', (t, u) => luoi + [['lua', 'Bà Lụa', 560, 1], ['chithom', 'Chị Thảo', 1360, H(t, 7, 'Rồi chị Thảo', .3)]].map(([a, s, x, k], i) => lan_(k, g(`translate(${x},640) scale(1.35)`, dauNV(a, { mieng: -.9, mi: Math.max(.2, chop(t + i)) })) + chu(x, 780, s, 70, KEM, 800, 'middle'))).join('')],
[7, 'Nhưng ăn được', (t, u) => mam6(t, u, {}, D('lien', 200 + 60 * kep(u * 2), t, {}, { xoay: .4, mieng: -.8 }, 1.05, 860) + (H(t, 7, 'Rồi chú Lâm', .3) > .5 ? D('chulam14', 1740, t, {}, { xoay: -.4, mieng: -.8 }, 1.08, 860) : ''))],
[7, 'Phải lấy thêm', (t, u) => san14(t, u, NGOIT('chulam14', 700, t, { tayT: [-20, -90], tayP: [20, -90], gT: 1, gP: -1, vat: p('M-34,-112H34Q28,-76 0,-74Q-28,-76 -34,-112z', '#fff', L, 6) }, { mieng: -.8 }, 1.15, 930) + NGOIT('lien', 1000, t, { tayT: [-20, -90], tayP: [20, -90], gT: 1, gP: -1, vat: p('M-34,-112H34Q28,-76 0,-74Q-28,-76 -34,-112z', '#fff', L, 6) }, { mieng: -.8 }, 1.1, 930), { bien: 1, no_: 1 })],
[7, 'Ông Bình ghé', (t, u) => BIT('nha14', t, u, { mieng: -.6, ...N_(t) })],
[7, 'Bà Tâm nhìn', (t, u) => TAE('nha14', t, u, { mieng: -.5, nhin: [-.4, 0], ...(t > T_(7, 'Còn tôi') ? N_(t) : {}) })],
[7, 'Hai ông bà', (t, u) => mamTet(t, u, AN9('binh14t', 720, t, {}, { xoay: .3, mi: .75, mieng: -1, noi: .4 + .2 * Math.sin(t * 9), nhin: [.4, 0] }, 1.3, 920) + AN9('tam14e', 1200, t, {}, { xoay: -.3, mi: .75, mieng: -1, noi: .4 + .2 * Math.sin(t * 9 + 2), nhin: [-.4, 0] }, 1.25, 920))],
[7, 'Sen mở quyển', (t, u) => mamTet(t, u, AN9('sen14e', 720, t, camSo, { xoay: .3, nhin: [.5, .2], mieng: -.7 }, 1.25, 920) + AN9('tam14e', 1200, t, {}, { xoay: -.3, nhin: [-.5, .3], mieng: -.4 }, 1.25, 920))],
[7, 'Bà Tâm nghĩ', (t, u) => soMung(t, u, [['Người tới ngồi với mình', '', H(t, 7, 'Người tới ngồi', .5)]], { tieu: '28 tháng Chạp' })],
[7, 'Dưới đó là', (t, u) => soMung(t, u, [['Bác Mười', 'Cô Nga', 1], ['Ông Bình', 'Bà Hiền', H(t, 7, 'Dưới đó là', .5)], ['Bà Lụa', 'Chị Thảo', H(t, 7, 'mười cái tên', .3)], ['Cô Liên', 'Chú Lâm', H(t, 7, 'mười cái tên', .6)], ['Định', 'Sen', H(t, 7, 'và không có', .3)]], { tieu: 'Người tới ngồi với mình', c: 66 })],
// 7
[8, 'Ra Tết có', (t, u) => san14(t, u, D('tro14b', 640, t, {}, { xoay: .2, mieng: -.7 }, 1.3, 1035) + D('tro14', 960, t, {}, { xoay: .2, mieng: -.8 }, 1.25, 1035) + khungCua(1330, 1010, 1.05), { bien: 1, no_: 1 })],
[8, 'Cô gái thấy', (t, u) => san14(t, u, D('tro14', 620, t, {}, { xoay: .3, nhin: [.5, .3], mieng: -.6 }, 1.25, 1035) + roTrung(1330, 1010, 1) + NGOIT('tam14', 1080, t, { tayT: [-26, -96], tayP: [30, -100], gT: 1, gP: -1, vat: trung14(0, -124, .62) }, { nhin: [.1, .6] }, 1.25, 1010), { bien: 1, no_: 1 })],
[8, 'Bác ơi cưới', (t, u) => TRO('san14', t, u, { mieng: -.4, lo: .4, ...N_(t) })],
[8, 'Bà Tâm đặt', (t, u) => TAM('san14', t, u, { mieng: -.4, nhin: [.5, -.1] })],
[8, 'Bà nhìn ra', (t, u) => duong14(t, u, '')],
[8, 'chỗ mấy cái', (t, u) => san14(t, u, '', { loc: 2, y: 860, z: 1.35 })],
[8, 'Cháu thử nghĩ', (t, u) => TAM('san14', t, u, { mieng: -.4, nhin: [-.2, 0], ...N_(t) })],
[8, 'Hôm ấy mà', (t, u) => duong14(t, u, [['muoi14t', 460], ['nga14e', 760], ['chithom', 1060], ['lua', 1360]].map(([a, x], i) => D(a, x, t, { tayT: [-60, -190], gT: -1 }, { mieng: -.6 }, 1.14, 1035) + o14(x - 64, 740, 1.1, ['#4f7fae', '#c8505a', '#e8b23a', '#5f8f6a'][i])).join(''), { mua: 1 })],
[8, 'Bà lại cầm', (t, u) => viTrung(t, u)],
[8, 'Bấy nhiêu người', (t, u) => mam6(t, u, { mieng: -1 })],
];
const camVang14 = { tayT: [-34, -92], tayP: [34, -92], gT: 1, gP: -1, vat: hop(-54, -150, 108, 72, '#b5303c', 8, 7) + p('M-54,-114H54', 'none', '#7f1f2a', 5) };
const xeMay6 = (x, y, k, t) => g(`translate(${x},${y}) scale(${k})`, g('translate(-96,-330) scale(.92)', nguoi('sen14k', { chanT: [70, 150], chanP: [90, 150], tayT: [84, -110], tayP: [92, -100], gT: -1, gP: -1, dau: { mu: '#e98f98', xoay: .6, nhin: [.5, 0], mi: Math.max(.2, chop(t + 1)) } })) + g('translate(10,-320) scale(1)', nguoi('dinh14k', { chanT: [80, 150], chanP: [100, 150], tayT: [140, -76], tayP: [150, -70], gT: -1, gP: -1, dau: { mu: '#3f6fa0', xoay: .7, nhin: [.6, 0], mi: Math.max(.2, chop(t)) } })) + banhXe(-190, -80, 80, t * 6) + banhXe(220, -80, 80, t * 6) + p('M-230,-200Q-200,-270 -90,-262L60,-256Q90,-190 140,-190L170,-330H214L226,-170Q230,-120 190,-110L120,-90H-120Q-220,-110 -230,-200z', '#3f6fa0', L, 10) + p('M-210,-262Q-120,-300 50,-270L56,-244H-200z', '#2b2623', L, 8) + p('M176,-330L150,-372M206,-330L240,-366', 'none', L, 14) + `<circle cx="216" cy="-290" r="26" fill="#ffe9b0" stroke="${L}" stroke-width="7"/>`);
const rapDiep = (t, u, nd) => quay(960, 590, 1.06 + .05 * u, S_('#8fd0ea', '#fff0c8', `<circle cx="1640" cy="190" r="90" fill="#fff3b8"/>` + p('M-500,640Q500,580 1300,610T2500,590V900H-500z', '#9fc07a', L, 7) + hop(560, 230, 800, 400, '#c8505a', 10, 11) + hop(590, 258, 740, 344, '#fff1e6', 8, 5) + chu(960, 400, 'TÂN HÔN', 104, '#c8323e', 800, 'middle') + tim14(960, 520, .9) + p('M-500,790H2500V1700H-500z', '#d3bd92', L, 8) + nd)) + gocToi;
const TAP = taoTap({ so: 6, ten: 'Một mâm cơm', tenTap: 'SỔ MỪNG · TẬP CUỐI', moTen: 'Vì một đám', CANH, ket: ['XÓM NỢ · SỔ MỪNG', 'HẾT'], GHEP2: ['mâm cỗ', 'hai tám', 'hai mươi tám', 'dọn cỗ', 'đèn chùm', 'tờ giấy', 'viết tay', 'phong bì', 'chỗ ngồi', 'đám cưới', 'vàng mượn', 'nhà mẹ', 'đầu tiên', 'quyển sổ', 'mẹ chồng', 'xe máy', 'dưới bếp', 'xoa dầu', 'bàn tay', 'nứt nẻ', 'con dâu', 'sau lưng', 'không nói', 'bác Mười', 'thúng gạo', 'nhớ ơn', 'bao giờ', 'có lỗi', 'cái hòm', 'tiền mừng', 'trống không', 'đáy hòm', 'cô Nga', 'viết thiệp', 'xấp thiệp', 'tháng giêng', 'lập cập', 'hộp thiếc', 'gấp làm tư', 'túi áo', 'xấu hổ', 'ông già', 'cổng nhà', 'đêm trắng', 'gạch rách', 'đã tới', 'phép màu', 'tường bếp', 'tiền trứng', 'trả nợ', 'gian ngoài', 'bàn ghế', 'cắt nhôm', 'tấm biển', 'cửa nhôm', 'nơ đỏ', 'góc biển', 'rửa bát', 'ông Bình', 'bà Hiền', 'bà Lụa', 'chị Thảo', 'cô Liên', 'chú Lâm', 'bậc cửa', 'nước mắt', 'trang mới', 'cái tên', 'con số', 'dãy trọ', 'cửa sổ', 'nhặt trứng', 'chân đê', 'lỗ cọc', 'mọc cỏ', 'quả trứng', 'bấy nhiêu'] });
const TIENG = [['sot_giay', 3, 'Rồi cô đặt'], ['sot_giay', 7, 'Sen mở quyển']];
const khung = TAP.khung, HET = TAP.HET;
