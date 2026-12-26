// Sổ mừng, tập 4: Món quà
NV.nga14v = { ...NV.nga14, kieu: 'me' }; NV.sen14v = { ...NV.sen14, ao: '#d9606c', ao2: '#a13e4a' };
const SEV = mk14('sen14v', { nham: .05 }), NGV = mk14('nga14v');
const sanMay = (t, u, nd = '', o = {}, no_ = 1) => san14(t, u, mayCat14(1130, 1000, .92, t, no_) + nd, o);
const bonNg = (t, u, a = {}, b = {}, c = {}, d = {}, o = {}, oc = {}) => san14(t, u, mayCat14(960, 900, .62, t, 1) + D('tam14', 360, t, {}, { xoay: .3, nhin: [.5, 0], ...a }, 1.2, 1035) + D('dinh14', 700, t, {}, { xoay: .2, nhin: [.4, 0], ...b }, 1.28, 1035) + D('sen14v', 1230, t, {}, { xoay: .2, nhin: [.4, 0], ...c }, 1.2, 1035) + D('nga14v', 1560, t, oc, { xoay: -.3, nhin: [-.5, 0], ...d }, 1.22, 1035), o);
const cam14 = (x, y, r = 34) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#f0932f" stroke="${L}" stroke-width="6"/><circle cx="${x - r * .3}" cy="${y - r * .35}" r="${r * .18}" fill="#ffd9a0"/>` + p(`M${x},${y - r}q8,-14 20,-12`, 'none', '#5f8f48', 7);
const tuiXach = (x, y, k = 1) => g(`translate(${x},${y}) scale(${k})`, p('M-60,-120Q-50,-210 0,-210Q50,-210 60,-120', 'none', L, 13) + hop(-120, -130, 240, 140, '#5b7f9f', 18, 9) + p('M-120,-84H120', 'none', '#3f5f7c', 8));
const CANH = [
[1, 'Giữa sân nhà', (t, u) => sanMay(t, u, '', { x: 1100, y: 640, z: 1.25 })],
[1, 'Cô dâu mới', (t, u) => sanMay(t, u, D('sen14v', 720, t, {}, { mieng: -1, xoay: .2, nhin: [.3, 0] }, 1.28, 1035) + D('dinh14', 380, t, {}, { xoay: .4, nhin: [.6, .2], mi: .6, mieng: -.4, lo: .8 }, 1.35, 1035))],
[1, 'Đúng lúc ấy', (t, u) => duong14(t, u, D('nga14v', 1000, t, {}, { mieng: -.9 }, 1.3, 1035) + xeDap14(700, 1040, 1.15))],
[1, 'Chị Tâm ơi', (t, u) => NGV('san14', t, u, { mieng: -1, ...N_(t) })],
[1, 'Và trong sân', (t, u) => bonNg(t, u, { lo: 1.3, mieng: .5, mi: 0 }, { lo: 1.3, mieng: .5, mi: 0 }, { mieng: 0, lo: .7 }, { mieng: -.3 })],
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Sen về')), 1],
[2, 'Sen về', (t, u) => SEV('nha14', t, u, { mieng: -.8 })],
[2, 'Có hai chuyện', (t, u) => nha14(t, u, D('tam14', 700, t, {}, { xoay: .3, nhin: [.5, 0], lo: .8, mieng: .1 }, 1.26, 1035) + D('dinh14', 1160, t, {}, { xoay: -.3, nhin: [-.5, .2], lo: .9, mieng: .1 }, 1.36, 1035), { son: 1, cu: 0 })],
[2, 'Định vay một', (t, u) => bang9([['Giấu Sen 1', 'vay 100 triệu', 1], ['Giấu Sen 2', '5 chỉ vàng mượn', H(t, 2, 'là vàng mượn', .3), '#ffb8a6']], 340, 'Cả nhà giấu')],
[2, 'Còn Sen cũng', (t, u) => canV14(t, u, '28 triệu', H(t, 2, 'Cô đã bán', .3))],
// 2
[3, 'Cái máy ấy', (t, u) => quay(960, 560, 1.05 + .05 * u, '<rect x="-300" y="-300" width="2600" height="1800" fill="#33566e"/>' + sangLen(960, 480, 800, '#ffe9b0', .4) + mayCat14(960, 860, 1.35, t, 0)) + gocToi],
[3, 'Hai mươi tám', (t, u) => haiSo(t, 1, 'Bán lắc', '28 triệu', H(t, 3, 'vừa đúng số', .3), 'Mua máy', '28 triệu')],
[3, 'Cô dặn người', (t, u) => SEV('san14', t, u, { mieng: -.8, ...N_(t) })],
[3, 'Vì thứ tư', (t, u) => luoi + chanDung('dinh14', 560, 460, 240, { mieng: -.7 }) + chu(1330, 380, 'thứ tư', 90, KEM, 700, 'middle') + chuTo('ĐƯỢC NGHỈ', 1330, 560, 150, '#8fe0a8')],
[3, 'Cô quên mất', (t, u) => tuan14(t, u, H(t, 3, 'là ngày thứ', .3))],
[3, 'Tám giờ sáng', (t, u) => san14(t, u, g(`translate(${120 * (1 - kep(u * 2))},0)`, bat14(1180, 1000, .95)))],
[3, 'Sen lấy tay', (t, u) => san14(t, u, bat14(1260, 1000, .95) + D('dinh14', 760, t, {}, { mieng: -.4, xoay: .3 }, 1.35, 1035) + D('sen14v', 600, t, { tayP: [116, -288], gP: 1 }, { xoay: .4, nhin: [.5, -.1], mieng: -1 }, 1.28, 1035) + g('translate(752,372)', hop(-62, -30, 128, 58, NV.sen14.da, 24, 7) + p('M-6,-12L54,-10M-6,6L54,8', 'none', NV.sen14.da2, 5)))],
[3, 'rồi mới giật', (t, u) => { const k = em(kep(u * 1.8)); return san14(t, u, mayCat14(1130, 1000, .92, t, 1) + g(`translate(${500 * k},${160 * k}) rotate(${24 * k} 1130 1000)`, `<g opacity="${1 - .98 * kep((k - .6) / .4)}">` + bat14(1130, 1010, .98) + '</g>') + D('dinh14', 520, t, {}, { xoay: .4, nhin: [.6, .1], mi: 0, lo: .6, mieng: .2 }, 1.35, 1035)); }],
[3, 'Định nhìn cái', (t, u) => DIN('san14', t, u, { mi: 0, lo: .9, mieng: .1, nhin: [.4, .3] })],
[3, 'Anh sờ lên', (t, u) => sanMay(t, u, D('dinh14', 800, t, { tayP: [150, -96], gP: -1 }, { xoay: .4, nhin: [.6, .4], lo: .9, mieng: .1 }, 1.35, 1035), { x: 1000, y: 680, z: 1.25 })],
[3, 'rồi sờ hai', (t, u) => ngonTay14(t, u)],
[3, 'Nước mắt cứ', (t, u) => mat('dinh14', 'san14', t, u, { lo: 1.1, mi: .65, mieng: -.4, nhin: [0, .4] }, { x: 960, z: 1.46, sl: .4 }) + [-1, 1].map(s => { const f = (t * .5 + (s > 0 ? .5 : 0)) % 1; return p(`M${960 + s * 92},${640 + 110 * f}q-11,20 0,28q11,-8 0,-28z`, '#cfeaf6', L, 4, `opacity="${1 - f * .5}"`); }).join('')],
[3, 'Anh bảo anh', (t, u) => sanMay(t, u, D('sen14v', 720, t, {}, { mieng: -1, xoay: -.2, nhin: [-.4, 0] }, 1.28, 1035) + D('dinh14', 400, t, {}, { xoay: .3, nhin: [.5, 0], mieng: -.7, lo: .6, ...N_(t) }, 1.35, 1035))],
// 3
[4, 'Khóc xong Định', (t, u) => DIN('san14', t, u, { lo: .3, mieng: -.4, nhin: [.4, .1], ...N_(t) })],
[4, 'Sen ghé vào', (t, u) => sanMay(t, u, D('dinh14', 440, t, {}, { xoay: .3, nhin: [.4, .1], mieng: -.2 }, 1.35, 1035) + D('sen14v', 660, t, { tayT: [-60, -196], gT: 1 }, { xoay: -.5, nhin: [-.6, 0], mieng: -.8, ...N_(t) }, 1.3, 1035))],
[4, 'Mẹ bảo để', (t, u) => SEV('san14', t, u, { mieng: -1, nhin: [-.3, 0], ...N_(t) })],
[4, 'Mặt Định trắng', (t, u) => DIN('san14', t, u, { mi: 0, lo: 1.5, mieng: .5 }, { z: 1.55 })],
[4, 'Vừa lúc cô', (t, u) => san14(t, u, xeDap14(1260, 1040, 1.1) + D('nga14v', 1000, t, { tayT: [-86, -20] }, { xoay: -.3, nhin: [-.4, 0], mieng: -.8 }, 1.3, 1035) + p('M850,1010Q840,900 888,870Q936,900 930,1010z', '#ffe0b0', L, 6, 'fill-opacity=".7"') + cam14(872, 984, 24) + cam14(908, 984, 24) + cam14(890, 950, 24))],
[4, 'Cô nói với', (t, u) => san14(t, u, D('tam14', 790, t, {}, { lo: 1.4, mi: 0, mieng: .5, nhin: [.4, .1] }, 1.1, 950), { x: 790, y: 640, z: 1.35 })],
[4, 'Hôm nay đúng', (t, u) => NGV('san14', t, u, { mieng: -.9, ...N_(t) })],
[4, 'Sen nhìn cô', (t, u) => SEV('san14', t, u, { mieng: -.9, nhin: [.4, 0], ...N_(t) })],
[4, 'Không ai nói', (t, u) => quay(960, 540, 1.02 + .06 * u, S_('#9fd0dc', '#fdf3d3', hop(-400, 860, 2800, 500, '#c3ccd2', 0, 10)) + no14(960, 420, 4.2, t * 2)) + gocToi],
[4, 'Chỉ có cái', (t, u) => quay(960, 540, 1.02 + .05 * u, S_('#9fd0dc', '#fbeecb', '') + no14(960, 460, 2.8, t * 2.2)) + gocToi],
[4, 'Cô Nga nhìn', (t, u) => NGV('san14', t, u, { lo: 1.2, mi: 0, mieng: .3, nhin: [t < T_(4, 'rồi nhìn cháu') ? -.6 : .5, 0] })],
[4, 'Cô buông tay', (t, u) => quay(960, 540, 1.03, '<rect x="-300" y="-300" width="2600" height="1800" fill="#d3bd92"/>' + [...Array(7)].map((_, i) => p(`M-300,${60 + i * 160}Q960,${100 + i * 160} 2300,${40 + i * 160}`, 'none', '#c0a878', 7)).join('') + [0, 1, 2, 3, 4, 5].map(i => { const f = 1 - Math.pow(1 - kep(u * 1.6), 3), a = i * 1.05 + .3; return g(`translate(${960 + 620 * f * Math.cos(a)},${480 + 300 * f * Math.sin(a)}) rotate(${520 * f}) scale(1.9)`, cam14(0, 0)); }).join('')) + gocToi],
// 4
[5, 'Sen vào buồng', (t, u) => buongC(t, u, D('sen14v', 1260, t, {}, { xoay: .5, nhin: [.6, .3], lo: 1, mieng: .2 }, 1.28, 1035), { dem: 0 })],
[5, 'Lát sau cô', (t, u) => hopVang(t, u, { lac: 0 })],
[5, 'Cháu trả cô', (t, u) => san14(t, u, D('sen14v', 700, t, { tayT: [40, -96], tayP: [110, -100], gT: -1, gP: -1, vat: kieng14(88, -130, .42) }, { xoay: .3, nhin: [.5, .3], lo: 1, ...N_(t) }, 1.3, 1035) + D('nga14v', 1160, t, {}, { xoay: -.3, nhin: [-.5, .3], lo: 1.2, mieng: .3 }, 1.3, 1035), { loc: 0 })],
[5, 'Còn cái lắc', (t, u) => hopVang(t, u, { kieng: 0, lac: 0, chuT: 'cái lắc: đã bán', k: H(t, 5, 'cháu trót bán', .3) })],
[5, 'Cháu xin lỗi', (t, u) => SEV('san14', t, u, { lo: 1.2, mieng: .3, nhin: [.2, .4], ...N_(t) })],
[5, 'Rồi cô quay', (t, u) => sanMay(t, u, D('sen14v', 760, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: .8, ...N_(t) }, 1.28, 1035) + D('dinh14', 400, t, {}, { xoay: .3, nhin: [.4, .5], lo: 1.2, mieng: .4 }, 1.35, 1035))],
[5, 'Định gật đầu', (t, u) => mat('dinh14', 'san14', t, u, { lo: 1.2, mieng: .4, nhin: [0, .5 + .3 * Math.sin(t * 4)], mi: .45 }, { x: 960, y: 0, z: 1.46, sl: .4 })],
[5, 'Trừ em', (t, u) => SEV('san14', t, u, { lo: 1.1, mieng: .1, nhin: [-.2, 0], ...N_(t) }, { z: 1.55 })],
[5, 'Định lại gật', (t, u) => DIN('san14', t, u, { lo: 1.4, mieng: .5, nhin: [0, .7], mi: .5 }, { z: 1.55 })],
[5, 'Sen hít một', (t, u) => SEV('san14', t, u, { lo: 1, mieng: .2, nhin: [-.2, .1], mi: t < T_(5, 'Còn gì nữa') ? .9 : .1, ...(t > T_(5, 'Còn gì nữa') ? N_(t) : {}) })],
[5, 'Lần này Định', (t, u) => sanMay(t, u, D('dinh14', 440, t, { tayP: [118, -100], gP: -1, vat: g('translate(128,-118) rotate(6)', hop(-34, -46, 68, 88, '#fdfbf0', 3, 6)) }, { xoay: .3, nhin: [.4, .5], lo: 1.3, mieng: .4 }, 1.35, 1035) + D('sen14v', 800, t, {}, { xoay: -.3, nhin: [-.5, .3], lo: 1 }, 1.28, 1035))],
[5, 'Vay một trăm', (t, u) => giayKe(t, u, [['Vay', '100 triệu', 1], ['Trả trong', '2 năm', H(t, 5, 'Trả hai năm', .3)], ['Đã trả', '2 kỳ', H(t, 5, 'mới trả được', .3)], ['Mỗi tháng', '5,3 triệu', H(t, 5, 'Mỗi tháng năm', .3)], ['Ngày ký', '15 tháng 9', H(t, 5, 'Ngày ký', .3), '#c8443a']], { tieu: 'HỢP ĐỒNG VAY' })],
[5, 'Sen đọc cái', (t, u) => SEV('san14', t, u, { lo: 1.1, mieng: .3, nhin: [0, .7] })],
[5, 'Hôm ấy cô', (t, u) => tiemVay(t, u, CD(1160, t, {}, { mieng: -1, xoay: -.3, nhin: [-.5, 0], ...N_(t) }, 1.35, 1040, { hoa: 0 }) + D('dinh14', 700, t, {}, { xoay: .3, nhin: [.5, .2], lo: 1.1, mieng: .1 }, 1.4, 1040))],
[5, 'Và anh nói', (t, u) => DIN('tiem14', t, u, { lo: 1, mieng: -.2 }, { z: 1.55 })],
// 5
[6, 'Cô Nga ngồi', (t, u) => san14(t, u, NGOIT('nga14v', 790, t, {}, { lo: 1.4, mieng: .4, ...N_(t) }, 1.15, 900), { x: 790, y: 660, z: 1.25 })],
[6, 'Nhưng mồng mười', (t, u) => luoi + lich13(620, 480, 2.6, '10') + chu(620, 850, 'tháng Giêng', 70, KEM, 700, 'middle') + thiep14(1300, 500, 2.1, 4) + chu(1300, 850, 'Diệp cưới', 70, '#ffd36a', 800, 'middle')],
[6, 'Nhà trai bên', (t, u) => NGV('san14', t, u, { lo: 1.4, mieng: .4, ...N_(t) })],
[6, 'Bà Tâm nói', (t, u) => TAM('san14', t, u, { lo: 1.2, mieng: .3, ...N_(t) })],
[6, 'Định gọi ra', (t, u) => san14(t, u, D('dinh14', 960, t, nghe9, { lo: 1.1, mieng: .3, nhin: [.2, .3] }, 1.4, 1035))],
[6, 'Mười sáu triệu', (t, u) => haiSo(t, 1, 'Hôm bán, 1 chỉ', '14 triệu', 1, 'Hôm nay, 1 chỉ', '16 triệu', '#9be0ac', '#ffb8a6')],
[6, 'Hai chỉ là', (t, u) => chu9([['2 chỉ × 16 triệu', 1, KEM, 110], ['32 triệu', H(t, 6, 'ba mươi hai', .3), '#ffb8a6', 180]], 430)],
[6, 'Trong hòm của', (t, u) => hom14(t, u, { chuT: 'còn đúng 32 triệu', k: H(t, 6, 'tiền mừng còn', .3) })],
[6, 'Nhưng tháng nào', (t, u) => bang9([['Tiền mừng', '32 triệu', 1], ['Trả vàng', '32 triệu', H(t, 6, 'Lấy trả vàng', .2), '#ffb8a6'], ['Trả nợ tháng này', '5,3 triệu', H(t, 6, 'năm triệu ba', .3), '#ffb8a6']], 270)],
[6, 'Bà Tâm ôm', (t, u) => nha14(t, u, AN9('tam14', 960, t, { tayT: [-96, -56], tayP: [96, -56], vat: hop(-92, -108, 184, 96, '#a5733f', 6, 8) + hop(-14, -84, 28, 34, '#c9ced2', 4, 5) }, { lo: 1.4, mieng: .5, nhin: [0, .7] }, 1.5, 1010), { son: 1, cu: 0, trung: 0 })],
[6, 'Tại mẹ', (t, u) => TAM('nha14', t, u, { lo: 1.4, mieng: .4, nhin: [.1, .7], ...N_(t) }, { z: 1.55 })],
[6, 'Sen nghe thấy', (t, u) => SEV('nha14', t, u, { lo: .9, mieng: .3, nhin: [.3, .3] })],
// 6
[7, 'Trưa hôm ấy', (t, u) => buongC(t, u, D('sen14n', 900, t, { tayT: [40, -60], tayP: [110, -60], gT: -1, gP: -1 }, { xoay: .3, nhin: [.4, .7], lo: 1, mieng: .2 }, 1.28, 1035) + tuiXach(1080, 1010, 1.15), { dem: 0 })],
[7, 'Hai cái nhẫn', (t, u) => hopVang(t, u, { nhan_: 1, nen: ['#5a5478', '#4b4666'] })],
[7, 'Cái túi đựng', (t, u) => banGo('#8a4a5a', '#763d4c') + g(`translate(960,560) scale(${2.4 + .1 * u})`, soNho14(70, -110, .75, 12) + hop(-70, -170, 74, 96, '#fdfbf0', 3, 6) + p('M20,-150l16,-60', 'none', '#2f6f9a', 12) + hop(-150, -110, 300, 210, '#e8b23a', 12, 9) + p('M-150,-60H150', 'none', '#b5842a', 7)) + gocToi],
[7, 'Định đứng chắn', (t, u) => buongC(t, u, D('dinh14', 460, t, { tayT: [-120, -150], tayP: [120, -150] }, { xoay: .3, nhin: [.5, 0], lo: 1.4, mieng: .4, ...N_(t) }, 1.36, 1035) + D('sen14n', 1100, t, { tayT: [-80, -20] }, { xoay: -.3, nhin: [-.5, .2], lo: .9, mieng: .2 }, 1.28, 1035) + tuiXach(1000, 1040, .9), { dem: 0 })],
[7, 'Sen lắc đầu', (t, u) => mat('sen14n', 'buong14n', t, u, { xoay: .35 * Math.sin(t * 4) * (1 - kep(u * 4)), lo: 1, mieng: .2, ...N_(t) }, { x: 960, z: 1.46, sl: .4 })],
[7, 'Em giận vì', (t, u) => SEI('buong14n', t, u, { lo: 1.1, mieng: .2, nhin: [-.2, .1], ...N_(t) }, { z: 1.55 })],
[7, 'Cô ra tới', (t, u) => cong14(t, u, D('sen14n', 1080, t, { tayT: [-86, -20] }, { xoay: -.3, nhin: [-.5, .1], lo: .9 }, 1.28, 1035) + tuiXach(970, 1040, .9) + D('tam14', 700, t, { tayP: [150, -20], gP: -1 }, { xoay: .3, nhin: [.5, .1], lo: 1.2, mieng: .3 }, 1.26, 1035))],
[7, 'Bà nắm quai', (t, u) => TAM('san14', t, u, { lo: 1.1, mieng: .1, nhin: [.8, 0], xoay: .2 })],
[7, 'Con ơi mới', (t, u) => TAM('san14', t, u, { lo: 1.2, mieng: .2, ...N_(t) })],
[7, 'người ta cười', (t, u) => cong14(t, u, D('sen14n', 1080, t, { tayT: [-86, -20] }, { xoay: -.3, nhin: [-.5, .1], lo: 1, mieng: .2 }, 1.28, 1035) + tuiXach(970, 1040, .9) + D('tam14', 700, t, { tayP: [150, -20], gP: -1 }, { xoay: .3, nhin: [.5, .1], lo: 1.2, mieng: .3, ...N_(t) }, 1.26, 1035))],
[7, 'Sen nhìn ra', (t, u) => duong14(t, u, '')],
[7, 'Rạp đã dỡ', (t, u) => san14(t, u, '', { loc: 1, y: 860, z: 1.35 })],
[7, 'Cô gỡ tay', (t, u) => SEI('san14', t, u, { lo: .9, mieng: 0, nhin: [-.3, .3] })],
[7, 'Mẹ ơi', (t, u) => SEI('san14', t, u, { lo: 1, mieng: .1, nhin: [-.2, .1], ...N_(t) }, { z: 1.55 })],
];
const tuan14 = (t, u, k) => luoi + ['Hai', 'Ba', 'Tư', 'Năm', 'Sáu'].map((s, i) => { const n = i === 2; return g(`translate(${320 + i * 320},460) scale(${n ? 1.1 : 1})`, hop(-140, -150, 280, 300, n ? (k > .5 ? '#4a2a30' : '#24564f') : '#1d3f4a', 22, 9, n ? (k > .5 ? '#ff9a86' : '#9be0ac') : '#4f7480') + chu(0, -50, 'Thứ', 50, KEM, 700, 'middle') + chu(0, 20, s, 78, KEM, 800, 'middle') + (n ? chu(0, 112, k > .5 ? 'hạn trả vàng' : 'Định nghỉ', k > .5 ? 37 : 48, k > .5 ? '#ff9a86' : '#9be0ac', 800, 'middle') : '')); }).join('');
const TAP = taoTap({ so: 4, ten: 'Món quà', tenTap: 'SỔ MỪNG · TẬP 4', moTen: 'Sen về', CANH, ket: ['TẬP 5', 'TRANG ĐẦU TIÊN'], GHEP2: ['giữa sân', 'cắt nhôm', 'nơ đỏ', 'cô dâu', 'xe đạp', 'dừng lại', 'đàn bà', 'chỗ vàng', 'nhà chồng', 'mẹ chồng', 'cô Nga', 'hai chỉ', 'xưởng cửa', 'giữ hộ', 'lau dầu', 'thứ tư', 'thứ mười', 'xe tải', 'bịt mắt', 'tấm bạt', 'lưỡi cắt', 'ngón tay', 'quấn băng', 'nước mắt', 'làm vốn', 'cân cam', 'chết lặng', 'bậc cửa', 'tháng giêng', 'phần phật', 'khắp sân', 'xin lỗi', 'mọi người', 'gật đầu', 'một hơi', 'cho qua', 'áo cưới', 'thử váy', 'trách cháu', 'mồng mười', 'nhà trai', 'tiệm vàng', 'khô khốc', 'tiền mừng', 'bà Tâm', 'cái hòm', 'trong lòng', 'quần áo', 'túi xách', 'mẹ đẻ', 'giấy tờ', 'để ý', 'cửa buồng', 'lắc đầu', 'hai đứa', 'cộng tiền', 'quai túi', 'bên cạnh', 'chân đê', 'vắng tanh', 'lỗ cọc', 'nước mưa'] });
const TIENG = [['sot_giay', 5, 'Lần này Định']];
const khung = TAP.khung, HET = TAP.HET;
