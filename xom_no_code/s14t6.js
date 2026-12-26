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
[1, 'Hai người cho', (t, u) => nhaNgoai6(t, u, DIBO('toi17', 250 + 520 * u, t, {}, { lo: .2 }, 1.02, 985) + DIBO('toj17', -10 + 520 * u, t + .4, {}, { lo: .2 }, 1.02, 1000), { trongNha: '' })],
[1, 'Lần này ông', (t, u) => cua16(t, u, D7('bao17', 960, t, {}, { lo: 0, mieng: -.1, nhin: [.1, .1] }, 1.2, 1000), { z: 1.16, y: 620 }) + lung('toj17', 330, 760, 1.05, t, 3) + lung('toi17', 1610, 780, 1.1, t, -3)],
[1, 'Trong nhà ấm', rotTra6],
[1, 'Cái chén thứ', (t, u) => KH6(t, u, { lo: .8, nhin: [.7, 0] }, { lo: .8, nhin: [.7, 0] }, {}, { mieng: -.2 })],
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Ba lần ông')), 1],
[2, 'Ba lần ông', baLan6],
[2, 'Tới lần thứ', datBut6],
[2, 'Và lần đầu', (t, u) => HUM17('ngoai17', t, u, { lo: 1.3, ...N_(t) })],
[2, 'Hai trăm sáu', (t, u) => chu17([['CÒN NỢ', 1, KEM, 90], [Math.round(260 * em(u * 2.5)) + ' TRIỆU', 1, '#ffb8a6', 190]])],
// 2
[3, 'Trước hôm ấy', (t, u) => PH6(t, u, { mieng: -.2, ...N_(t) })],
[3, 'Bác Sơn hỏi', (t, u) => phuong9(t, u, D('son9', 1130, t, { chan: 'an', tayT: [-60, -30], tayP: [54, -30] }, { ...N_(t), xoay: -.3, nhin: [-.5, .1] }, 1.5, 1130), '', { z: 1.24, x: 1080, y: 560 }) + lung('huy17m', 400, 700, 1.2, t, 3)],
[3, 'Ba mươi ạ', (t, u) => HUM17('n17', t, u, { lo: .9, ...N_(t), nhin: [.4, .1] })],
[3, 'Bác quay sang', (t, u) => nen9(R9 + '1500" fill="#cfdcd6"/>' + hop(160, 120, 340, 300, '#a9d6e0', 4, 11, '#8a6242') + p('M330,120V420', 'none', '#8a6242', 9) + hop(1240, 90, 520, 380, '#f3ead2', 4, 10) + [0, 1, 2].map(i => p(`M1290,${170 + i * 90}H1700`, 'none', '#b7ab92', 14)).join('') + D('bao17', 760, t, { chan: 'an', tayT: [-50, -24], tayP: [50, -24] }, { lo: .8, xoay: .2, nhin: [.5, .1] }, 1.5, 1190) + D('cuc17c', 330, t, { chan: 'an', tayT: [-44, -24], tayP: [44, -24] }, { lo: 1.1, xoay: .3, nhin: [.6, .1] }, 1.44, 1180) + hop(-300, 850, 2500, 500, '#8a6a4a', 0, 11), 960, 560, 1.04, u) + lung('son9', 1500, 760, 1.25, t, -4)],
[3, 'Có đứng ra', giayVay6],
[3, 'Thế thì nợ', (t, u) => haiSo(t, 1, 'Người vay', 'Huy', H(t, 3, 'cậu này trả', .4) || .01, 'Người phải trả', 'Huy', KEM, '#9be0ac') + (H(t, 3, 'cậu này trả', .4) > 0 ? p(`M760,440H${760 + 400 * H(t, 3, 'cậu này trả', .6)}`, 'none', '#ffd36a', 16) + p('M1120,400L1166,440L1120,480', 'none', '#ffd36a', 16, `opacity="${H(t, 3, 'cậu này trả', .8)}"`) : '')],
[3, 'Ông bà không', (t, u) => SO6('cc17', t, u, { ...N_(t), nhin: [-.4, .1], mieng: -.3 }, { z: 1.4 })],
[3, 'Bà Cúc nghe', (t, u) => CUC17('n17', t, u, { lo: 1.1, nhin: [.4, 0], ...N_(t) })],
[3, 'Rồi bà khóc', namTay6],
[3, 'Bà cứ tưởng', (t, u) => them17(t, u, NB17('cuc17c', 800, t, {}, { lo: 1.4, mieng: .4, xoay: .2, nhin: [.3, .5] }, 1.45, 905) + NB17('bao17', 1120, t, { tayT: [-130, -120], gT: 1 }, { lo: .9, xoay: -.4, nhin: [-.5, .2] }, 1.5, 905), { z: 1.1 }).replaceAll('PHÒNG CÔNG CHỨNG', 'TƯ VẤN PHÁP LUẬT').replace('#8a3a3a', '#2f6b7a')],
[3, 'Còn khoản vay', (t, u) => mayTinh6(t, u, '182%/năm')],
[3, 'Lãi ấy gấp', cot6],
[3, 'Tiền gốc thì', (t, u) => bang9([['Tiền gốc', 'vẫn phải trả', 1, '#ffd36a'], ['Lãi 182% / năm', 'trái luật', H(t, 3, 'Còn đòi lãi', .1) || em(u * 4 - 1.6), '#ffb8a6']], 300)],
[3, 'đòi bằng dọa', (t, u) => phuong9(t, u, D('congan6', 1200, t, { chan: 'an', tayT: [-50, -24], tayP: [50, -24] }, { xoay: -.3, nhin: [-.4, 0], ...N_(t) }, 1.25, 1060) + D('bao17', 640, t, { chan: 'an', tayT: [-50, -24], tayP: [50, -24] }, { xoay: .4, nhin: [.5, 0] }, 1.3, 1060)).replace('TƯ VẤN PHÁP LUẬT', 'CÔNG AN PHƯỜNG').replace('#2f6b7a', '#4f6b3a')],
// 3
[4, 'Hai người kia', uongHet6],
[4, 'Họ không khen', (t, u) => ngo6(t, u, g(`translate(${960},${1010 - 150 * u}) scale(${1.02 - .4 * u})`, lung('toi17', -210, -390 + 9 * S1(t * 6), .62, t) + lung('toj17', 200, -390 + 9 * S1(t * 6 + 2), .62, t) + [-210, 200].map((x, i) => [-1, 1].map(s => p(`M${x + s * 44},-20V${330 - 50 * Math.max(0, S1(t * 6 + i * 2 + (s > 0 ? 3.14 : 0)))}`, 'none', L, 74) + p(`M${x + s * 44},-20V${330 - 50 * Math.max(0, S1(t * 6 + i * 2 + (s > 0 ? 3.14 : 0)))}`, 'none', '#23262b', 58)).join('')).join('')))],
[4, 'Đêm ấy ông', (t, u) => cap17(t, u, ['bao17', { ...N_(t) }], ['huy17m', { lo: .9, nhin: [-.4, .3] }], { dh: 0, may: 0, dem: 1 })],
[4, 'Ở nhà này', (t, u) => BA17('n17d', t, u, { lo: .5, ...N_(t), nhin: [.4, .1] })],
[4, 'Một chỗ ngủ', baThu6],
[4, 'Còn tiền thì', dongHop6],
[4, 'Huy trả phòng', choDo6],
[4, 'Ban ngày làm', (t, u) => kho6(t, u)],
[4, 'tối đi giao', (t, u) => giao6(t, u)],
[4, 'Chủ nhật Huy', (t, u) => tho17(t, u, { mieng: -.2, xoay: .3, nhin: [.4, .4], ...N_(t) }, { dh: 0, ai2: 'huy17l' })],
[4, 'học tháo đồng', thaoRang6],
[4, 'Mỗi tháng Huy', traDan6],
// 4
[5, 'Khó nhất lại', (t, u) => nha17(t, u, thungV(1330, 1000) + thungV(1560, 1000) + thungV(1450, 884) + anCom6('huy17l', 860, t, { mieng: .1 }) + banBep(khay(1130, 794, 1.1)), { dh: 0, ban: 0, z: 1.2, x: 930, y: 640 })],
[5, 'Khó nhất là', (t, u) => cuaSo6(t, u, g('translate(330,0)', '') + D7('cuc17c', 620, t, { tayT: [-30, -70], tayP: [40, -70] }, { lo: 1.2, xoay: .6, nhin: [.7, -.1], mieng: .3 }, 1.75, 1240))],
[5, 'Có hôm thấy', (t, u) => cua16(t, u, D7('huy17l', 960, t, {}, { lo: .8, mohoi: (t * .4) % 1 || .01, nhin: [0, .4] }), { dem: 1 }) + muaRoi14(t)],
[5, 'bà không chịu', (t, u) => CUC17('n17d', t, u, { lo: 1.5, mieng: .4, nhin: [.4, .1] }, { z: 2.1 })],
[5, 'Sáng ra bà', tuiAo6],
[5, 'Tối bà mở', (t, u) => bep17(t, u, D7('cuc17c', 900, t, { tayT: [-20, -90], tayP: [24, -90], gT: 1, gP: -1, vat: hop(-54, -122, 108, 56, '#5f9fb0', 6, 5) }, { nhin: [0, .6], lo: .8 }, 1.26), { dem: 1 })],
[5, 'Hai trăm nghìn nằm', (t, u) => hopThuocx(t, u, { tien_: 1, z: 1 + .12 * u })],
[5, 'Kèm một mẩu', giay6],
[5, 'Hôm sau chị', (t, u) => nha17(t, u, DIBO('ha17', 1560 - 380 * em(u * 1.5), t, u > .6 ? { chanT: [-30, 218], chanP: [30, 218], tayT: [-60, -30], tayP: [60, -30] } : {}, { xoay: -.7, nhin: [-.6, 0], mieng: -.4 }, 1.27, 1035) + D7('cuc17c', 620, t, {}, { xoay: .4, nhin: [.6, 0], mieng: -.7 }, 1.26), { dh: 0, ban: 0 })],
[5, 'Chị đếm thuốc', demThuoc6],
[5, 'Chị đứng ở', (t, u) => bep17(t, u, D7('huy17l', 1120, t, { tayT: [-36 + 14 * S1(t * 5), -50], tayP: [40 + 14 * S1(t * 5), -50], gT: 1, gP: -1, chan: 'an', vat: ' ' }, { nhin: [0, .8], lo: .2 }, 1.3, 1050) + chau10(1120, 950, 1.3, t), { noi_: 0, z: 1.18, x: 1010 }) + lung('ha17', 360, 720, 1.25, t, 4)],
[5, 'Rồi chị cầm', rua6],
[5, 'Chị bảo chị', (t, u) => HA17('bep17', t, u, { lo: .2, gian: .2, ...N_(t), nhin: [.4, 0] })],
[5, 'Huy nói vâng', (t, u) => '<rect width="1920" height="1080" fill="#e6e6cc"/>' + hop(520, 50, 880, 470, '#bfe6f2', 6, 18, '#8a5a34') + p('M960,50V520', 'none', '#8a5a34', 14) + `<circle cx="760" cy="${250}" r="150" fill="#8fbf7a"/><circle cx="1180" cy="280" r="170" fill="#7fae6c"/>` + hop(-20, 560, 1960, 40, '#a5733f', 0, 10) + sangLen(960, 260, 900, '#fff3c0', .5) + lung('huy17l', 640, 650, 1.3, t, 6 + 8 * lap(kep(u * 1.4)) * 1) + lung('ha17', 1300, 660, 1.26, t, -7) + gocToi],
// 5
[6, 'Tháng thứ tư', (t, u) => cua16(t, u, DIBO('huy17l', 700 + 330 * em(u * 1.3), t, { ...(u > .7 ? { chanT: [-30, 218], chanP: [30, 218] } : {}), tayT: [-40, -100], tayP: [40, -100], gT: 1, gP: -1, vat: g('translate(0,-118)', dhHuy(0, 0, .74, t)) }, { mieng: -.7, xoay: .3, nhin: [.3, .1] }, 1.38, 1035), { z: 1.14, x: 900 })],
[6, 'Đồ bỏ đi', (t, u) => banGo('#7d5636', '#6b482c') + g(`translate(720,480) rotate(${-12 + 8 * u}) scale(${2.5 + .1 * u})`, dhHuy(0, 0, 1, t)) + lan_(em(u * 3 - .8), g(`translate(1370,${420}) rotate(${6 + 4 * S1(t * 2.2)})`, p('M-190,-60Q-330,-160 -420,-40', 'none', '#6b5a44', 7) + hop(-190, -80, 380, 160, '#fff8d8', 6, 8) + chu(0, 28, '50 nghìn', 82, '#a8201c', 800, 'middle'))) + gocToi],
[6, 'Huy tự sửa', sauCN6],
[6, 'Huy treo nó', (t, u) => nha17(t, u, D7('huy17l', 1010, t, { tayP: [172, -270 - 6 * S1(t * 3)], tayT: [130, -262], gT: 1, gP: 1 }, { xoay: .4, nhin: [.6, -.5], mieng: -.4 }), { dh: 2, may: 0, z: 1.12, x: 1120, y: 540 })],
[6, 'Nó bé quá', (t, u) => vetCan(t, u, 1)],
[6, 'Bữa cơm hôm', comTren6],
[6, 'Bà Cúc dừng', (t, u) => nha17(t, u, anCom6('cuc17c', 1000, t, { lo: 1, xoay: -.4, nhin: [-.7, 0] }, {}, 1.6, 1190, 0) + g('translate(0,60)', banBep(khay(700, 790, 1.3))), { dh: 0, dem: 1, ban: 0, z: 1.12, x: 940, y: 620 })],
[6, 'Chị Hà cũng', (t, u) => COM6(t, u, { nhin: [.5, 0] }, { lo: .8, nhin: [-.5, 0] }, { nhin: [-.4, .2] }, { lo: .7, nhin: [-.6, 0] })],
[6, 'Còn bao nhiêu', (t, u) => nha17(t, u, D7('bao17', 1010, t, { chan: 'an', tayT: [-56, -20], tayP: [56, -20] }, { ...N_(t), lo: .3, xoay: -.2, nhin: [-.3, .1] }, 1.55, 1180) + g('translate(0,60)', banBep(com17(1300, 794, 1.2) + khay(820, 794, 1.2))), { dh: 2, dem: 1, ban: 0, z: 1.16, x: 1120, y: 560 }) + lung('huy17l', 420, 760, 1.25, t, 4)],
[6, 'Hai tay Huy', (t, u) => banTren6(['#8a4a3a', '#743c2f', '#c08a52', '#a5733f'], g('translate(960,330)', com17(0, 0, 2) + p('M150,-20L420,-60M150,6L420,-30', 'none', L, 20) + p('M150,-20L420,-60M150,6L420,-30', 'none', '#d9a05a', 10)) + tayX(1040, 640, 'huy17l', { k: 1.15, r: 10 + .6 * S1(t * 2) }) + tayX(880, 640, 'huy17l', { s: -1, k: 1.15, r: 10 + .6 * S1(t * 2 + 1) }))],
[6, 'Còn hai trăm', (t, u) => quay(960, 540, 1.02 + .06 * u, '<rect x="-300" y="-300" width="2600" height="1800" fill="#8fa08a"/><rect x="-300" y="-300" width="2600" height="1000" fill="#c9b083"/>' + p('M-300,700H2300', 'none', L, 9) + hop(150, 90, 560, 480, '#22375a', 4, 18, '#8a5a34') + p('M430,90V570M150,330H710', 'none', '#8a5a34', 13) + sangLen(1300, 200, 900, '#ffdf9a', .5) + D7('huy17l', 1230, t, { chan: 'an', tayT: [-50, -40], tayP: [50, -40], vat: ' ' }, { lo: .3, mieng: -.1, noi: .5 * tieng_(t), xoay: -.35, nhin: [-.5, 0] }, 2.4, 1530)) + gocToi],
[6, 'Ông gật đầu', (t, u) => haiSo(t, 1, 'Nợ lúc đầu', '260 triệu', 1, 'Còn lại', Math.round(260 - 32 * em(u * 2)) + ' triệu', KEM, '#9be0ac').replace(/font-size="130"/g, 'font-size="104"') + g('translate(360,640)', hop(0, 0, 1200, 74, '#1d4a4a', 37, 8) + hop(0, 0, 1200 * (1 - .123 * em(u * 2)), 74, '#c8604c', 37, 8))],
[6, 'Vậy mà ông', (t, u) => nha17(t, u, anCom6('bao17', 720, t, { mieng: -.9, noi: .3 * Math.abs(S1(t * 5)) }, {}, 1.42, 1110) + anCom6('huy17l', 1190, t + 1.2, { mieng: -.7, nhin: [-.3, .3] }, {}, 1.38, 1110) + g('translate(0,20)', banBep(khay(955, 794, 1.3))), { dh: 0, dem: 1, ban: 0, z: 1.14, x: 950, y: 640 })],
[6, 'Cái đồng hồ của', mat5p6],
[6, 'Cả đời ông', (t, u) => tuongDH6(t, u, D7('bao17', 960, t, { tayT: [-44, -120], tayP: [44, -120], gT: 1, gP: -1, vat: g('translate(0,-134)', `<circle r="34" fill="#d9b04a" stroke="${L}" stroke-width="6"/>` + mat17(26, 210, 0)) }, { nhin: [0, .7], lo: -.2 }, 1.7, 1200))],
[6, 'Nhưng cái này', (t, u) => quay(960, 540, 1.1 - .06 * u, '<rect x="-300" y="-300" width="2600" height="1800" fill="#c9b083"/>' + sangLen(1200, 300, 900, '#ffe9a8', .5) + vet17(1220, 90, 1.4) + dhHuy(1220, 380, 1.45, t) + hop(260, 150, 330, 300, '#22375a', 4, 13, '#8a5a34') + p('M425,150V450', 'none', '#8a5a34', 9)) + lung('bao17', 700, 700, 1.35, t, 7) + gocToi],
[6, 'Tối tối ông', (t, u) => nha17(t, u, hop(1000, 940, 220, 40, '#8f5530', 6, 9) + p('M1030,980V1100M1190,980V1100', 'none', L, 20) + D7('bao17', 1110, t, { tayP: [130, -222 + 5 * S1(t * 4)], tayT: [112, -214], gT: 1, gP: 1 }, { xoay: .4, nhin: [.5, -.2], mieng: -.3 }, 1.3, 940), { dh: 2, dem: 1, may: 0, z: 1.02, x: 960, y: 610 })],
[6, 'vặn cho nó', vanKim6],
[6, 'Bà Cúc hỏi', (t, u) => bep17(t, u, D7('cuc17c', 760, t, { tayT: [-26, -96], tayP: [30, -96], gT: 1, gP: -1, vat: `<ellipse cy="-108" rx="54" ry="42" fill="#fff" stroke="${L}" stroke-width="6"/><ellipse cy="-108" rx="38" ry="28" fill="#eef4f6" stroke="#4f86a8" stroke-width="4"/>` }, { mieng: -.4, ...N_(t), xoay: .4, nhin: [.6, -.2] }, 1.7, 1190), { dem: 1, noi_: 1, z: 1.12, x: 1000, y: 580 })],
[6, 'Ông bảo Để', (t, u) => quay(960, 540, 1.02 + .05 * u, '<rect x="-300" y="-300" width="2600" height="1800" fill="#b99f70"/>' + sangLen(1300, 260, 1000, '#ffe9a8', .6) + vet17(1480, -60, 1.9) + dhHuy(1480, 330, 1.9, t) + D7('bao17', 760, t, { tayT: [-70, -20], tayP: [120, -170], gP: 1 }, { mieng: -.9, lo: -.1, xoay: .2, nhin: [.1, .2] }, 2.5, 1500)) + gocToi],
[6, 'Để nó tự', bongNha6],
];
const TAP = taoTap({ so: 6, ten: 'Chậm năm phút', tenTap: 'LẦN CUỐI · TẬP CUỐI', moTen: 'Và lần đầu', CANH, ket: ['HẾT', 'LẦN CUỐI'], GHEP2: ['vay nóng', 'ông bảo', 'bà cúc', 'ấm trà', 'cái chén', 'thứ tư', 'công an', 'con trai', 'món nợ', 'bán nhà', 'đặt bút', 'con số', 'sáu mươi', 'bác sơn', 'tư vấn', 'pháp luật', 'giấy vay', 'bảo lãnh', 'nghĩa vụ', 'có tội', 'máy tính', 'chín lần', 'cho phép', 'tiền gốc', 'dọa nạt', 'nói chuyện', 'chén trà', 'chỗ ngủ', 'bữa cơm', 'bàn thợ', 'phòng trọ', 'váy hoa', 'làm kho', 'giao hàng', 'chủ nhật', 'đồng hồ', 'ba năm', 'nửa đêm', 'ướt sũng', 'túi áo', 'hộp thuốc', 'mẩu giấy', 'chị hà', 'còn nguyên', 'cửa bếp', 'em trai', 'rửa bát', 'treo tường', 'chợ trời', 'vết trắng', 'viền trắng', 'miếng cá', 'dừng đũa', 'bao nhiêu', 'hai mươi tám', 'gật đầu', 'năm phút', 'một phút', 'đuổi kịp'] });
const TIENG = [];
const khung = TAP.khung, HET = TAP.HET;
