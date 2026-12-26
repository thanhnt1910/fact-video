// Lần cuối, tập 6: Chậm năm phút
const KH6 = (t, u, a = {}, b = {}, bo = {}, ca = {}, o = {}) => AN17(t, u, [['toi17', 400, { xoay: .4, ...a }], ['toj17', 690, { xoay: .4, ...b }], ['bao17', 1180, { lo: .3, ...bo }], ['congan6', 1490, { ...ca }]], coc6(540) + coc6(820) + coc6(1060) + coc6(1350) + g('translate(940,790)', p('M-46,0Q-64,-60 0,-66Q64,-60 46,0z', '#8a4a3a', L, 7) + p('M46,-40L84,-58', 'none', L, 13) + p('M-46,-44q-40,4 -30,32', 'none', L, 8)), { dh: 0, may: 0, ...o });
const coc6 = x => p(`M${x - 24},752H${x + 24}L${x + 18},794H${x - 18}z`, '#fff', L, 6) + p(`M${x - 20},764H${x + 20}`, 'none', '#7fa04a', 7);
const PH6 = (t, u, s = {}, b = {}, c = {}, h = {}, tren = '', oS = {}) => phuong9(t, u, D('son9', 1420, t, { chan: 'an', tayT: [-60, -52], tayP: [54, -52], ...oS }, { xoay: -.3, nhin: [-.4, .2], ...s }, 1.3, 1108), tren + D('cuc17c', 360, t, { chan: 'an' }, { lo: 1, xoay: .3, nhin: [.4, .1], ...c }, 1.26, 1090) + D('bao17', 640, t, { chan: 'an' }, { lo: .8, xoay: .3, nhin: [.4, .1], ...b }, 1.3, 1090) + D('huy17m', 920, t, { chan: 'an' }, { lo: 1, xoay: .3, nhin: [.4, .2], ...h }, 1.3, 1090));
const SO6 = mk14('son9');
const COM6 = (t, u, b = {}, c = {}, h = {}, ha = {}, o = {}) => AN17(t, u, [['bao17', 400, b], ['huy17l', 760, { nhin: [-.3, .1], ...h }], ['cuc17c', 1140, c], ['ha17', 1500, ha]], khay(950, 794) + com17(560, 794, .9) + com17(1310, 794, .9), { dh: 2, dem: 1, ...o });
const kho6 = (t, u) => khoN(t, u, VACBAO('huy17l', 700 + 300 * u, t, { lo: .5 }));
const giao6 = (t, u) => quay(960, 620, 1.05 + .05 * u, S_('#0f1b2c', '#24384e', [...Array(9)].map((_, i) => { const h = 330 + 150 * ngau(i + 3); return hop(-360 + i * 300, 800 - h, 290, h, ['#1d2d40', '#233649', '#1a2838'][i % 3], 3, 8) + [0, 1, 2, 3].map(j => hop(-320 + i * 300 + (j % 2) * 130, 830 - h + 110 * Math.floor(j / 2), 80, 66, ngau(i * 7 + j) > .5 ? '#ffd98a' : '#16222f', 3, 6)).join(''); }).join('') + p('M-500,800H2500V1700H-500z', '#2a343d', L, 8) + p('M-500,1034H2500', 'none', '#f3eed8', 11, `stroke-dasharray="110 80" stroke-dashoffset="${(t * 420 % 190).toFixed(0)}"`)) + g('translate(0,0)', xmH6(960, 1010, 1.15, t))) + muaRoi14(t) + gocToi;
const xmH6 = (x, y, k, t) => g(`translate(${x},${y}) scale(${k})`, hop(-250, -400, 170, 160, '#d98a3c', 10, 9) + g('translate(20,-320)', nguoi('huy17l', { chanT: [80, 150], chanP: [100, 150], tayT: [140, -76], tayP: [150, -70], gT: -1, gP: -1, dau: { mu: '#c8564a', xoay: .7, nhin: [.6, 0], lo: .4, mi: Math.max(.2, chop(t)) } })) + banhXe(-190, -80, 80, t * 300) + banhXe(220, -80, 80, t * 300) + p('M-230,-200Q-200,-270 -90,-262L60,-256Q90,-190 140,-190L170,-330H214L226,-170Q230,-120 190,-110L120,-90H-120Q-220,-110 -230,-200z', '#4f7f98', L, 10) + p('M170,-330L120,-372', 'none', L, 13) + `<circle cx="206" cy="-290" r="24" fill="#ffe9a8" stroke="${L}" stroke-width="7"/>`);
const CANH = [
[1, 'Hai người cho', (t, u) => cua16(t, u, D7('toi17', 760, t, {}, { xoay: .2, mieng: -.3 }) + D7('toj17', 1100, t, {}, { xoay: -.2 }))],
[1, 'Lần này ông', (t, u) => cua16(t, u, D7('bao17', 960, t, {}, { lo: 0, mieng: -.1, nhin: [-.3, 0] }))],
[1, 'Trong nhà ấm', (t, u) => banGo('#a5733f', '#8f6233') + g(`translate(960,520) scale(${1.5 + .06 * u})`, p('M-90,40Q-126,-80 0,-92Q126,-80 90,40z', '#8a4a3a', L, 11) + p('M90,-40L170,-78', 'none', L, 24) + p('M90,-40L170,-78', 'none', '#8a4a3a', 12) + p('M-92,-50q-80,8 -56,64', 'none', L, 14) + `<circle cy="-104" r="15" fill="#8a4a3a" stroke="${L}" stroke-width="8"/>` + [-440, -270, 290, 460].map((a, i) => lan_(kep(u * 5 - i * .7), g(`translate(${a},40) scale(1.7)`, coc6(0).replace(/M(-?\d+),(\d+)/g, (m, x, y) => `M${x},${y - 794}`).replace(/L(-?\d+),(\d+)/g, (m, x, y) => `L${x},${y - 794}`)))).join('')) + gocToi],
[1, 'Cái chén thứ', (t, u) => KH6(t, u, { lo: .8 }, { lo: .8 })],
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Ba lần ông')), 1],
[2, 'Ba lần ông', (t, u) => nha17(t, u, D7('bao17', 900, t, {}, { lo: .8, nhin: [.4, .3] }) + D7('cuc17c', 1230, t, {}, { lo: .9, nhin: [-.3, .3] }, 1.26), { dh: 0, may: 0, ban: 0 })],
[2, 'Tới lần thứ', (t, u) => cc17(t, u, NC('bao17', 760, t, {}, { lo: .5, xoay: -.4, nhin: [-.5, 0] }) + NC('huy17m', 380, t, {}, { lo: 1, nhin: [.5, 0] }))],
[2, 'Và lần đầu', (t, u) => HUM17('ngoai17', t, u, { lo: 1.3, ...N_(t) })],
[2, 'Hai trăm sáu', (t, u) => chu17([['CÒN NỢ', 1, KEM, 90], ['260 TRIỆU', 1, '#ffb8a6', 190]])],
// 2
[3, 'Trước hôm ấy', (t, u) => PH6(t, u, { mieng: -.2 })],
[3, 'Bác Sơn hỏi', (t, u) => SO6('n17', t, u, { ...N_(t), nhin: [-.3, .1] })],
[3, 'Ba mươi ạ', (t, u) => HUM17('n17', t, u, { lo: .9, ...N_(t), nhin: [.4, .1] })],
[3, 'Bác quay sang', (t, u) => PH6(t, u, { ...N_(t) }, { nhin: [.4, 0] })],
[3, 'Có đứng ra', (t, u) => SO6('n17', t, u, { ...N_(t), nhin: [-.4, .1] }, { z: 1.46 })],
[3, 'Thế thì nợ', (t, u) => haiSo(t, 1, 'Người vay', 'Huy', H(t, 3, 'cậu này trả', .2) || .01, 'Người phải trả', 'Huy', KEM, '#9be0ac')],
[3, 'Ông bà không', (t, u) => chu17([['BỐ MẸ KHÔNG KÝ', 1, KEM, 110], ['không phải trả thay', H(t, 3, 'không có nghĩa', .2), '#9be0ac', 120]])],
[3, 'Bà Cúc nghe', (t, u) => CUC17('n17', t, u, { lo: 1.1, nhin: [.4, 0], ...N_(t) })],
[3, 'Rồi bà khóc', (t, u) => CUC17('n17', t, u, { lo: 1.5, mi: .4, mieng: .5, nhin: [0, .5] }, { z: 1.46 }) + khoc4(t)],
[3, 'Còn khoản vay', (t, u) => mayTinh(t, u, '182%/năm')],
[3, 'Lãi ấy gấp', (t, u) => bang9([['Lãi vay nóng', '182% / năm', 1, '#ffb8a6'], ['Luật cho tối đa', '20% / năm', 1, '#9be0ac'], ['Gấp', '9 lần', kep(u * 3 - .6)]], 190)],
[3, 'Tiền gốc thì', (t, u) => PH6(t, u, { ...N_(t) }, {}, {}, { nhin: [.3, .5] })],
[3, 'Còn đòi lãi', (t, u) => phuong9(t, u, D('congan6', 1200, t, { chan: 'an' }, { xoay: -.3, nhin: [-.4, 0], ...N_(t) }, 1.25, 1060) + D('bao17', 640, t, { chan: 'an' }, { xoay: .4, nhin: [.5, 0] }, 1.3, 1060)).replace('TƯ VẤN PHÁP LUẬT', 'CÔNG AN PHƯỜNG')],
// 3
[4, 'Hai người kia', (t, u) => KH6(t, u, { lo: .7, nhin: [0, .5] }, { lo: .7, nhin: [0, .5] })],
[4, 'Họ không khen', (t, u) => cua16(t, u, DIBO('toi17', 760 - 220 * u, t, {}, { xoay: -.7, nhin: [-.5, .2] }, 1.3, 1035) + DIBO('toj17', 1060 - 220 * u, t + .3, {}, { xoay: -.7, nhin: [-.5, .2] }, 1.3, 1035))],
[4, 'Đêm ấy ông', (t, u) => cap17(t, u, ['bao17', { ...N_(t) }], ['huy17m', { lo: .9, nhin: [-.4, .3] }], { dh: 0, may: 0, dem: 1 })],
[4, 'Ở nhà này', (t, u) => BA17('n17d', t, u, { lo: .5, ...N_(t), nhin: [.4, .1] })],
[4, 'Một chỗ ngủ', (t, u) => bang9([['1', 'một chỗ ngủ', 1, KEM], ['2', 'hai bữa cơm', H(t, 4, 'Hai bữa cơm', .2), KEM], ['3', 'cái ghế ở bàn thợ', H(t, 4, 'Và một cái', .2), '#ffd36a']], 190)],
[4, 'Còn tiền thì', (t, u) => BA17('n17d', t, u, { gian: .4, lo: .3, ...N_(t) }, { z: 1.46 })],
[4, 'Huy trả phòng', (t, u) => cua16(t, u, thungV(1330, 1010) + thungV(1560, 1010) + thungV(1440, 894) + D7('huy17l', 860, t, { tayT: [-60, -70], tayP: [60, -70], gT: 1, gP: -1, vat: g('translate(-105,10)', thungV(0, -20)) }, { lo: .5 }))],
[4, 'Ban ngày làm', (t, u) => kho6(t, u)],
[4, 'tối đi giao', (t, u) => giao6(t, u)],
[4, 'Chủ nhật Huy', (t, u) => tho17(t, u, { mieng: -.2, xoay: .3, nhin: [.4, .4] }, { dh: 0, ai2: 'huy17l' })],
[4, 'Mỗi tháng Huy', (t, u) => bang9([['Nợ', '260 triệu', 1, KEM], ['Mỗi tháng trả', '8 triệu', 1], ['Hết nợ sau', 'gần 3 năm', H(t, 4, 'gần ba năm', .2), '#9be0ac']], 190)],
// 4
[5, 'Khó nhất lại', (t, u) => tho17(t, u, { mieng: -.1 }, { dh: 0, ai2: 'huy17l', z: 1.14 })],
[5, 'Khó nhất là', (t, u) => CUC17('n17d', t, u, { lo: 1.1, nhin: [.3, .2] })],
[5, 'Có hôm thấy', (t, u) => cua16(t, u, D7('huy17l', 960, t, {}, { lo: .8, mohoi: (t * .4) % 1 || .01, nhin: [0, .4] }), { dem: 1 }) + muaRoi14(t)],
[5, 'bà không chịu', (t, u) => CUC17('n17d', t, u, { lo: 1.5, mieng: .4, nhin: [.4, .1] }, { z: 1.46 })],
[5, 'Sáng ra bà', (t, u) => nha17(t, u, p('M1000,250V210M930,250H1070', 'none', L, 11) + g('translate(1000,470) scale(1.35)', p('M-96,-150Q-60,-176 0,-150Q60,-176 96,-150L140,-20L96,0L84,-60V130H-84V-60L-96,0L-140,-20z', '#4f7f6a', L, 8) + hop(14, -40, 60, 66, '#38594b', 6, 6)) + D7('cuc17c', 700, t, { tayP: [160, -176], gP: 1, vat: '' }, { xoay: .4, nhin: [.6, -.1], lo: .6 }, 1.26) + g('translate(1040,440) rotate(-8)', hop(-34, -30, 60, 34, '#d98a72', 3, 5)), { dh: 0, may: 0, ban: 0 })],
[5, 'Tối bà mở', (t, u) => bep17(t, u, D7('cuc17c', 900, t, { tayT: [-20, -90], tayP: [24, -90], gT: 1, gP: -1, vat: hop(-54, -122, 108, 56, '#5f9fb0', 6, 5) }, { nhin: [0, .6], lo: .8 }, 1.26), { dem: 1 })],
[5, 'Hai trăm nghìn nằm', (t, u) => hopThuocx(t, u, { tien_: 1 })],
[5, 'Kèm một mẩu', (t, u) => hopThuocx(t, u, { tien_: 1, giay: 1, z: 1.04 })],
[5, 'Mẹ uống cả', (t, u) => hopThuocx(t, u, { tien_: 1, giay: 1, z: 1.14 })],
[5, 'Hôm sau chị', (t, u) => hopThuocx(t, u, { nua: 0 })],
[5, 'Chị đứng ở', (t, u) => bep17(t, u, D7('huy17l', 1080, t, { tayT: [-36, -60], tayP: [40, -60], gT: 1, gP: -1, chan: 'an' }, { nhin: [0, .8], lo: .2 }, 1.3, 1070) + chau10(1080, 960, 1.3, t) + D7('ha17', 560, t, {}, { xoay: .4, nhin: [.6, .1], lo: .3 }, 1.27), { noi_: 0 })],
[5, 'Rồi chị cầm', (t, u) => bep17(t, u, HAEM6(t, {}, {}), { noi_: 0 })],
[5, 'Chị bảo chị', (t, u) => HA17('bep17', t, u, { lo: .2, gian: .2, ...N_(t), nhin: [.4, 0] })],
[5, 'Huy nói vâng', (t, u) => HUL17('bep17', t, u, { mieng: -.4, lo: .2, ...N_(t), nhin: [-.3, .2] })],
// 5
[6, 'Tháng thứ tư', (t, u) => nha17(t, u, D7('huy17l', 900, t, { tayT: [-40, -110], tayP: [40, -110], gT: 1, gP: -1, vat: g('translate(0,-120)', dhHuy(0, 0, .72, t)) }, { mieng: -.5, nhin: [.3, .2] }), { dh: 0, may: 0 })],
[6, 'Đồ bỏ đi', (t, u) => banGo('#7d5636', '#6b482c') + g(`translate(720,470) scale(${2.4 + .1 * u})`, dhHuy(0, 0, 1, t)) + g('translate(1360,420) rotate(6)', hop(-190, -80, 380, 160, '#fff8d8', 6, 8) + chu(0, 28, '50 nghìn', 82, '#a8201c', 800, 'middle')) + gocToi],
[6, 'Huy tự sửa', (t, u) => tho17(t, u, { mieng: -.4, nhin: [.5, .3], xoay: .3 }, { dh: 0, ai2: 'huy17l', d2: { mieng: -.2 }, z: 1.14 })],
[6, 'Huy treo nó', (t, u) => nha17(t, u, D7('huy17l', 1010, t, { tayP: [172, -270], tayT: [130, -262], gT: 1, gP: 1 }, { xoay: .4, nhin: [.6, -.5], mieng: -.4 }), { dh: 2, may: 0, z: 1.12, x: 1120, y: 540 })],
[6, 'Nó bé quá', (t, u) => vetCan(t, u, 1)],
[6, 'Bữa cơm hôm', (t, u) => COM6(t, u, { mieng: -.2 }, { mieng: -.4 }, { mieng: -.2 }, { mieng: -.3 })],
[6, 'rồi hỏi Bà', (t, u) => BA17('n17d', t, u, { nhin: [.4, .1], lo: .2 })],
[6, 'Bà Cúc dừng', (t, u) => CUC17('n17d', t, u, { lo: .9, nhin: [-.4, .1] })],
[6, 'Chị Hà cũng', (t, u) => COM6(t, u, { nhin: [.5, 0] }, { lo: .8, nhin: [-.5, 0] }, { nhin: [-.4, .2] }, { lo: .7, nhin: [-.6, 0] }, { z: 1.12 })],
[6, 'Còn bao nhiêu', (t, u) => BA17('n17d', t, u, { ...N_(t), nhin: [.4, .1], lo: .3 }, { z: 1.46 })],
[6, 'Hai tay Huy', (t, u) => quay(960, 540, 1.03 + .05 * u, `<rect x="-300" y="-300" width="2600" height="1800" fill="#4f7f6a"/>` + p('M-300,430H2300V1500H-300z', '#a5733f', L, 13) + [-1, 1].map(s => g(`translate(${960 + s * 300},640) scale(${s},1)`, p('M440,-760Q340,-60 130,-50Q-60,-90 -170,-40Q-210,0 -150,30Q-190,60 -140,84Q-150,120 -80,124Q80,140 210,90Q500,40 660,-760z', '#d9a679', L, 13) + p('M410,-780L400,-290Q500,-240 600,-270L690,-780z', '#4f7f6a', L, 13) + p('M-150,30H0M-140,84H10', 'none', '#9d6c50', 8))).join('')) + gocToi],
[6, 'Còn hai trăm', (t, u) => HUL17('n17d', t, u, { lo: .2, mieng: -.1, ...N_(t), nhin: [-.3, 0] }, { z: 1.46 })],
[6, 'Ông gật đầu', (t, u) => haiSo(t, 1, 'Nợ lúc đầu', '260 triệu', 1, 'Còn lại', '228 triệu', KEM, '#9be0ac').replace(/font-size="130"/g, 'font-size="104"')],
[6, 'Vậy mà ông', (t, u) => COM6(t, u, { mieng: -.7 }, { mieng: -.6 }, { mieng: -.5 }, { mieng: -.5 })],
[6, 'Cái đồng hồ của', (t, u) => vetCan(t, u, 1)],
[6, 'Cả đời ông', (t, u) => tho17(t, u, { nhin: [.2, .7] }, { dh: 2 })],
[6, 'Nhưng cái này', (t, u) => BA17('n17', t, u, { mieng: -.5, nhin: [.4, -.4] })],
[6, 'Tối tối ông', (t, u) => nha17(t, u, hop(1000, 940, 220, 40, '#8f5530', 6, 9) + p('M1030,980V1100M1190,980V1100', 'none', L, 20) + D7('bao17', 1110, t, { tayP: [130, -222], tayT: [112, -214], gT: 1, gP: 1 }, { xoay: .4, nhin: [.5, -.2], mieng: -.3 }, 1.3, 940), { dh: 2, dem: 1, may: 0, z: 1.1, x: 1060, y: 560 })],
[6, 'Bà Cúc hỏi', (t, u) => CUC17('n17d', t, u, { mieng: -.4, ...N_(t), nhin: [.4, -.1] })],
[6, 'Ông bảo Để', (t, u) => BA17('n17d', t, u, { mieng: -.7, lo: 0, ...N_(t), nhin: [-.2, .1] }, { z: 1.5 })],
];
const TAP = taoTap({ so: 6, ten: 'Chậm năm phút', tenTap: 'LẦN CUỐI · TẬP CUỐI', moTen: 'Ba lần ông', CANH, ket: ['HẾT', 'LẦN CUỐI'], GHEP2: ['vay nóng', 'ông bảo', 'bà cúc', 'ấm trà', 'cái chén', 'thứ tư', 'công an', 'con trai', 'món nợ', 'bán nhà', 'đặt bút', 'con số', 'sáu mươi', 'bác sơn', 'tư vấn', 'pháp luật', 'giấy vay', 'bảo lãnh', 'nghĩa vụ', 'có tội', 'máy tính', 'chín lần', 'cho phép', 'tiền gốc', 'dọa nạt', 'nói chuyện', 'chén trà', 'chỗ ngủ', 'bữa cơm', 'bàn thợ', 'phòng trọ', 'váy hoa', 'làm kho', 'giao hàng', 'chủ nhật', 'đồng hồ', 'ba năm', 'nửa đêm', 'ướt sũng', 'túi áo', 'hộp thuốc', 'mẩu giấy', 'chị hà', 'còn nguyên', 'cửa bếp', 'em trai', 'rửa bát', 'treo tường', 'chợ trời', 'vết trắng', 'viền trắng', 'miếng cá', 'dừng đũa', 'bao nhiêu', 'hai mươi tám', 'gật đầu', 'năm phút', 'một phút', 'đuổi kịp'] });
const TIENG = [];
const khung = TAP.khung, HET = TAP.HET;
