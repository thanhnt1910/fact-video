// Số tối thiểu, tập 2: Số in đậm. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const NHd = m9('nghian', { nham: .12 });
const trongDt = g('translate(4,-108)', hop(-24, -36, 48, 74, '#1b2a33', 7, 5) + hop(-18, -28, 36, 58, '#bfe0ee', 3));
const cho2 = { quat: 1, dem: 1, z: 1.16, y: 640 };
const haiCD = (t, u, a, b, ka, kb, o = {}) => banGo('#fdfaf0', '#dcd7c4') + g(`scale(1)`, lan_(ka, chu(300, 330, 'Đã trả', 70, XAM, 700) + chu(300, 470, a, 130, '#2f7a56', 800)) + lan_(kb, chu(300, 670, 'Đang nợ', 70, XAM, 700) + chu(300, 830, b, 140, '#c03a2c', 800))) + (kb > 0 ? g(`translate(1620,820) scale(${.9 * kb})`, p('M0,60V-120M-50,-70L0,-130L50,-70', 'none', '#c03a2c', 26)) : '') + gocToi;
const voi = (x, y, k = 1, m = '#aab6ba') => g(`translate(${x},${y}) scale(${k})`, p('M-120,-20H0Q50,-20 50,40V60', 'none', L, 62) + p('M-120,-20H0Q50,-20 50,40V60', 'none', m, 42) + hop(-60, -96, 60, 44, m, 8, 8) + p('M-70,-104H10', 'none', L, 20));
const beNuoc = (t, u, vao, ra, day) => '<rect width="1920" height="1080" fill="#e9e2cc"/>' + p('M0,930H1920V1080H0z', '#b9a07a', L, 9) + g(`translate(960,540) scale(${1 + .04 * u})`, p(`M-400,${330 - 460 * day}H400V350H-400z`, '#7fc0d8', 'none', 0) + p(`M-400,${330 - 460 * day + 8 * Math.sin(t * 3)}Q-200,${318 - 460 * day} 0,${330 - 460 * day}T400,${330 - 460 * day}`, 'none', '#4f93b0', 10) + p(`M-400,-190V360H400V-190`, 'none', L, 26) + p(`M-400,-190V360H400V-190`, 'none', '#a9a495', 12) + voi(-330, -290, vao) + p(`M${-330 + 50 * vao},${-240 + 0}V${320 - 460 * day}`, 'none', '#7fc0d8', 34 * vao) + g('translate(520,290)', voi(0, 0, ra) + p(`M${50 * ra},60V130`, 'none', '#7fc0d8', 34 * ra)) + chu(-190, -330, 'vòi chảy vào', 58, DEN, 800) + chu(620, 130, 'vòi chảy ra', 58, DEN, 800, 'middle')) + gocToi;
const ruaBat_s8t2 = (t, u, day = 0, nd = '') => quay(960, 560, 1.06 + .05 * u, R9 + '1340" fill="#cdd6bb"/>' + [...Array(7)].map((_, i) => p(`M${-300 + i * 340},-300V700`, 'none', '#bac4a6', 5)).join('') + p('M-500,700H2500V1700H-500z', '#a5733f', L, 9) + voi(960, 320, 1.5) + p(`M1035,410V${640 - 20 * day}`, 'none', '#7fc0d8', 34) + (nd || '') + `<path d="M560,620H1400L1320,900H640z" fill="#dfe9ec" stroke="${L}" stroke-width="12"/><ellipse cx="980" cy="620" rx="420" ry="${44}" fill="#8fd0de" stroke="${L}" stroke-width="10"/>` + [[780, 610], [900, 624], [1160, 612], [1100, 630], [850, 634]].map(([a, b]) => `<circle cx="${a}" cy="${b}" r="26" fill="#fff" opacity=".8"/>`).join('') + (day ? [600, 760, 1200, 1350].map((a, i) => p(`M${a},640q${10 * Math.sin(t * 3 + i)},${120 * day} 0,${420 * day}`, 'none', '#8fd0de', 34)).join('') : '')) + gocToi;
const pv = (t, u, ai, o = {}) => quay(960, 590, 1.08 + .05 * u, R9 + '1340" fill="#cfd8dc"/>' + hop(300, 190, 360, 300, '#a9d6e0', 4, 11) + p('M480,190V490', 'none', L, 7) + p('M-500,820H2500V1700H-500z', '#9aa4a6', L, 8) + D('nghia', 600, t, { chan: 'an', tayT: [-40, -40], tayP: [44, -40] }, { xoay: .4, nhin: [.6, 0], lo: .8, mieng: .1, ...o.n }, 1.3, 1080) + D(ai, 1320, t, { chan: 'an', tayT: [-50, -60], tayP: [50, -60], vat: hop(-44, -110, 88, 66, '#fdfaf0', 3, 5) }, { xoay: -.4, nhin: [-.6, .1], ...o.p }, 1.25, 1080) + hop(420, 830, 1100, 46, '#7d5636', 8, 10) + p('M500,876V1200M1440,876V1200', 'none', L, 26)) + gocToi;
const goi = (t, d = {}, o = {}) => ngoiGhe(860, t, { ...nghe9, ...o }, { xoay: -.1, nhin: [-.3, .1], ...d });
const CANH = [
// 1
[1, 'Tháng sáu chín', (t, u) => congTy(t, u, g('translate(960,1000)', '') + LUNG('nghia', 700, t, 1.3, 1030), { z: 1.08 })],
[1, 'Trên cổng có', (t, u) => khoaCan(t, u)],
[1, 'Chú bảo vệ', (t, u) => congTy(t, u, NGD(660, t, {}, { xoay: .4, nhin: [.6, 0], lo: .6 }) + DIBO('baove', 1330 - 180 * u, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: .5 }, 1.28, 1020), { z: 1.1 })],
[1, 'Chưa có lương', (t, u) => BV('cong11', t, u, { lo: .9, mieng: .1, noi: .5 * tieng_(t), nhin: [-.2, 0] }, { x: 960, z: 1.46 })],
[1, 'Nghĩa gật đầu', (t, u) => NGH('cong11', t, u, { lo: 1, mieng: .2, nhin: [.2, .4], noi: .5 * dang(t, 1, 'Chú ơi cháu', 'Chú nhìn cái') }, { x: 960, z: 1.46 })],
[1, 'Chú nhìn cái', (t, u) => congTy(t, u, xeCu10(470, 1000, 1) + g('translate(600,860)', p('M0,-40V0', 'none', L, 6) + comNho(0, 40, .9, 0)) + NGD(840, t, {}, { xoay: .3, nhin: [.5, .3], lo: 1 }) + D('baove', 1240, t, {}, { xoay: -.4, nhin: [-.6, .4], lo: .9, mieng: .1 }, 1.28, 1020), { z: 1.14 })],
[1, 'Chú kéo ra', (t, u) => congTy(t, u, D('baove', 1330, t, { tayT: [-80, -30] }, { xoay: -.3, nhin: [-.5, .5], mieng: -.3 }, 1.28, 1020) + g(`translate(${1130 - 90 * noi(u, 0, .6)},1010) scale(1.5)`, ghe11(0, 0, 1, '#4f7f98')), { z: 1.16, x: 1200, y: 640 })],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Nghĩa mất việc')), 1],
[2, 'Nghĩa mất việc', (t, u) => nha11(t, u, D('nghian', 740, t, {}, { lo: 1.2, mieng: .4, xoay: -.2, nhin: [-.5, .4] }, 1.3, 1020) + D('van', 1130, t, {}, { mieng: -.5, nhin: [-.4, 0] }, 1.25, 1020), cho2) + sangN()],
[2, 'Mồng năm vừa', (t, u) => cayRut(t, u, D('nghia', 770, t, { tayP: [96, -116], gP: -1 }, { xoay: .4, nhin: [.6, .3], lo: 1.1, mieng: .3 }, 1.35, 1040), { z: 1.16, y: 620 })],
[2, 'bỏ vào phong', (t, u) => pbCan(t, u, 'LƯƠNG', { mo: 1 - .8 * u })],
[2, 'Anh nghĩ chỉ', (t, u) => NGH('pho', t, u, { lo: 1, mieng: .1, nhin: [.2, .3] }, { x: 960, z: 1.5 })],
// 2
[3, 'Từ hôm ấy', (t, u) => phoDung(t, 7000 + 700 * u, GIO.som, xeCu10(960, 1000, 1.15) + g('translate(900,866) scale(1.15)', nguoi('nghia', { chanT: [70, 90], chanP: [90, 90], tayT: [120, -80], tayP: [130, -80], dau: { mu: '#4f7f98', xoay: .4, nhin: [.3, .2], lo: 1, mieng: .3 } })), 0, 1.08)],
[3, 'Hôm thì anh', (t, u) => congTy(t, u, AN9('nghia', 1290, t, {}, { lo: .9, mieng: .2 }, 1.05, 990) + D('baove', 1010, t, {}, { xoay: .3, nhin: [.5, .3], mieng: -.3 }, 1.25, 1020), { z: 1.16, x: 1240, y: 660 })],
[3, 'Hôm thì anh ra', (t, u) => cvien11(t, u, ngoiGhe(860, t, {}, { lo: .9, mieng: .2, nhin: [.5, .2] }))],
[3, 'Hôm mưa anh', (t, u) => gamCau(t, u, NGD(860, t, { tayT: [-20, -92], tayP: [26, -92], gT: 1, gP: -1, vat: trongDt }, { nhin: [0, .7], lo: .7, mieng: .1 }) + xeCu10(1330, 990, .95), { z: 1.1 })],
[3, 'Đúng mười hai', (t, u) => cvien11(t, u, ngoiGhe(860, t, { tayT: [-22, -66], tayP: [22, -66], vat: comNho(0, -60, .9) }, { nhin: [0, .7], mieng: -.2 }), { z: 1.24, y: 700, x: 880 })],
[3, 'Hôm nào cũng', (t, u) => hopCom11(t, u, { z: 1.02 })],
[3, 'Anh ăn hết', (t, u) => hopCom11(t, u, { com: 0, trung: 0, z: 1.08 })],
[3, 'Anh sợ mang', (t, u) => NGH('cvien', t, u, { lo: 1.1, mieng: .3, nhin: [.1, .5] }, { x: 960, z: 1.5 })],
[3, 'Năm rưỡi chiều', (t, u) => nha11(t, u, NGD(560 + 60 * u, t, {}, { lo: .5, mieng: -.2, xoay: .3, nhin: [.5, 0] }) + D('van', 1130, t, {}, { mieng: -.6, xoay: -.3, nhin: [-.5, 0], noi: .5 * dang(t, 3, 'hôm nay kho', 'Anh nói cũng') }, 1.25, 1020), { z: 1.12 })],
[3, 'Anh nói cũng', (t, u) => NGH('nha11', t, u, { lo: .9, mieng: 0, noi: .5 * tieng_(t), nhin: [-.5, .3] }, { x: 960, z: 1.5 })],
[3, 'Hóa ra nói', (t, u) => chu9([['Nói dối', 1, KEM, 150], ['mệt như đi làm', H(t, 3, 'cũng mệt như', .3), '#ffd36a', 130], ['không có chủ nhật', H(t, 3, 'Mà lại không', .3), '#ffb8a6', 120]], 340)],
// 3
[4, 'Tháng ấy anh', (t, u) => haiSo(t, 1, 'Đơn đã nộp', '23', H(t, 4, 'Có bốn nơi', .3), 'Gọi phỏng vấn', '4')],
[4, 'Nơi thứ nhất', (t, u) => pv(t, u, 'pv1', { p: { lo: .3, mieng: .3, noi: .4 * tieng_(t) } })],
[4, 'Nơi thứ hai', (t, u) => haiSo(t, 1, 'Lương họ trả', '9 triệu', H(t, 4, 'hôm sau họ', .3), 'Hôm sau', 'có người', KEM, '#ffb8a6')],
[4, 'Nơi thứ ba', (t, u) => pv(t, u, 'pv3', { p: { mieng: -.9, noi: .4 * tieng_(t) }, n: { lo: .2, mieng: -.6 } })],
[4, 'rồi không bao', (t, u) => cvien11(t, u, ngoiGhe(860, t, { tayT: [-20, -92], tayP: [26, -92], gT: 1, gP: -1, vat: trongDt }, { nhin: [0, .7], lo: 1, mieng: .2 }), { z: 1.3, y: 700, x: 880 })],
[4, 'Nơi thứ tư', (t, u) => pv(t, u, 'pv4', { p: { lo: .1, mieng: -.3 } })],
[4, 'Ba mươi sáu', (t, u) => m9('pv4')('vien', t, u, { lo: .2, mieng: -.2, noi: .5 * tieng_(t), nhin: [-.2, 0] }, { x: 960, z: 1.46 })],
[4, 'Nghĩa nói tôi', (t, u) => NGH('vien', t, u, { lo: .9, mieng: H(t, 4, 'Nói xong anh', .3) * .4 - .3, noi: .5 * dang(t, 4, 'tôi khỏe lắm', 'Nói xong anh'), nhin: [.2, .7 * H(t, 4, 'Nói xong anh', .3)] }, { x: 960, z: 1.5 })],
[4, 'Có một điều', (t, u) => cvien11(t, u, ngoiGhe(860, t, { tayT: [-34, -76], tayP: [34, -76], vat: hop(-44, -130, 88, 70, '#fdfcf6', 3, 5) + p('M-30,-112H30M-30,-92H16', 'none', '#aab3b0', 5) }, { nhin: [0, .7], lo: .5, mieng: -.3 }), { z: 1.2, y: 680, x: 880 })],
[4, 'và được duyệt', (t, u) => haiSo(t, 1, 'Trợ cấp thất nghiệp', '3 tháng', H(t, 4, 'nên mỗi tháng', .3), 'Mỗi tháng nhận', '3,6 triệu', '#9be0ac')],
// 4
[5, 'Ngày hai mươi', (t, u) => cvien11(t, u, ngoiGhe(860, t, { tayT: [-34, -76], tayP: [34, -76], vat: hop(-44, -130, 88, 70, '#fdfcf6', 3, 5) + hop(-44, -130, 88, 14, '#1f5a86', 2) }, { nhin: [0, .7], lo: .8, mieng: .1 }), { z: 1.2, y: 680, x: 880 })],
[5, 'Anh nhẩm lại', (t, u) => bang9([['Nợ cũ', '9.000.000', 1], ['Đã trả', '− 450.000', H(t, 5, 'Đã trả bốn', .3), '#9be0ac'], ['Rút tiền + phí', '15.600.000', H(t, 5, 'Rút mười lăm', .3)], ['Xăng, cơm', '2.000.000', H(t, 5, 'Thêm hai triệu', .3)]], 200)],
[5, 'Vậy là phải', (t, u) => haiSo(t, 1, 'Anh nhẩm', '26,15 triệu', H(t, 5, 'Trên giấy ghi', .3), 'Trên giấy', '26,67 triệu', KEM, '#ffb8a6')],
[5, 'Thừa ra năm', (t, u) => saoKe11(t, u, { ngay: '20/6', no: '26.671.000 đ', tt: '1.334.000 đ', lai: '521.000 đ', kl: 1, z: 1.08, y: 470 })],
[5, 'Nghĩa bực lắm', (t, u) => NGH('cvien', t, u, { lo: .9, mieng: .6, noi: .6 * dang(t, 5, 'Anh trả đúng', 'Anh gọi lên'), nhin: [.1, .2] }, { x: 960, z: 1.5 })],
[5, 'Anh gọi lên', (t, u) => cvien11(t, u, goi(t, { lo: .8, mieng: .2 }), { z: 1.24, y: 680, x: 880 })],
// 5
[6, 'Cô tổng đài', (t, u) => TD11(t, u, { noi: .5 * dang(t, 6, 'Dạ anh có', 'Thế sao lại') })],
[6, 'nên anh không bị', (t, u) => cvien11(t, u, goi(t, { lo: .9, mieng: .3, noi: .5 * dang(t, 6, 'Thế sao lại', 'Dạ vì anh') }), { z: 1.34, y: 660, x: 880 })],
[6, 'Dạ vì anh', (t, u) => TD11(t, u, {}, { z: 1.52 })],
[6, 'Khi chưa trả', (t, u) => haiSo(t, 1, 'Trả hết', 'không lãi', H(t, 6, 'thì không còn', .3), 'Trả tối thiểu', 'có lãi', '#9be0ac', '#ffb8a6')],
[6, 'Lãi được tính', (t, u) => { const k = H(t, 6, 'và tính ngược', 1.2); return luoi + p('M260,560H1660', 'none', KEM, 10) + [[300, '8/5', 'quẹt viện phí'], [860, '20/5', 'sao kê'], [1300, '5/6', 'trả tối thiểu'], [1620, '20/6', 'tính lãi']].map(([x, a, b]) => `<circle cx="${x}" cy="560" r="20" fill="#ffd36a" stroke="${L}" stroke-width="6"/>` + chu(x, 500, a, 60, KEM, 800, 'middle') + chu(x, 640, b, 46, '#bcd0d6', 700, 'middle')).join('') + (k > 0 ? p(`M1620,430Q960,${430 - 220 * k} ${1620 - 1320 * k},430`, 'none', '#ffb8a6', 16) + p(`M${1620 - 1320 * k + 44},386L${1620 - 1320 * k},432L${1620 - 1320 * k + 58},444`, 'none', '#ffb8a6', 16) + chuTo('lãi tính ngược lại', 960, 850, 100, '#ffb8a6') : chuTo('trên cả chỗ đã tiêu', 960, 850, 100)); }],
[6, 'Nghĩa hỏi lại', (t, u) => NGH('cvien', t, u, { lo: 1.2, mieng: .4, noi: .5 * tieng_(t), nhin: [.1, .1] }, { x: 960, z: 1.54 })],
[6, 'Dạ vâng ạ', (t, u) => TD11(t, u, {}, { x: 1000 })],
[6, 'thì có lãi ngay', (t, u) => haiSo(t, 1, 'Tiền mặt rút thẻ', '15 triệu', H(t, 6, 'thì có lãi', .3), 'Có lãi', 'ngay hôm rút', KEM, '#ffb8a6')],
[6, 'Anh hỏi câu', (t, u) => cvien11(t, u, goi(t, { lo: 1.1, mieng: .3, noi: .5 * tieng_(t) }), { z: 1.3, y: 680, x: 880 })],
[6, 'Dạ ba mươi', (t, u) => luoi + chuTo('30%', 960, 560, 340, '#ffb8a6') + chuTo('một năm', 960, 740, 110)],
[6, 'Anh có cần', (t, u) => TD11(t, u, { mieng: -.9 }, { z: 1.5 })],
[6, 'Nghĩa bảo không', (t, u) => cvien11(t, u, ngoiGhe(860, t, {}, { lo: 1.2, mieng: .4, nhin: [.6, 0] }), { z: 1.04 + .1 * u })],
[6, 'Số tối thiểu không', (t, u) => saoKe11(t, u, { ngay: '20/6', no: '26.671.000 đ', tt: '1.334.000 đ', khoanh: 1, z: 1.12, y: 470 })],
[6, 'Nó chỉ là', (t, u) => chu9([['Ít nhất', 1, KEM, 150], ['để chưa ai gọi đòi', H(t, 6, 'để người ta', .3), '#ffb8a6', 120]], 440)],
// 6
[7, 'Biết rồi thì', (t, u) => NHd('nha11', t, u, { lo: .6, mieng: 0, nhin: [.1, 0] }, { x: 960, z: 1.46 })],
[7, 'Anh định mồng', (t, u) => lichN(t, u, '5', 'THÁNG 7', lan_(H(t, 7, 'sẽ nói thật', .3), g('translate(1500,520) rotate(6)', hop(-250, -80, 500, 160, '#fff3cf', 10, 9) + chu(0, 28, 'NÓI THẬT', 84, '#a33c2c', 800, 'middle'))))],
[7, 'Tối mồng bốn', (t, u) => soiGuong11(t, u)],
[7, 'Nhưng vợ anh', (t, u) => nha11(t, u, D('nghian', 740, t, {}, { lo: .8, mieng: .1, xoay: .3, nhin: [.5, 0] }, 1.3, 1020) + D('van', 1100, t, {}, { mieng: -.7, xoay: -.3, nhin: [-.5, 0], noi: .5 * dang(t, 7, 'em có chuyện', 'Ngoài giờ dạy') }, 1.25, 1020), cho2) + sangN()],
[7, 'Ngoài giờ dạy', (t, u) => nha11(t, u, AN9('van', 960, t, {}, { mieng: -.3, lo: .6, nhin: [.3, .5] }, 1.25, 990) + [[620, 'be3'], [1240, 'be4'], [1430, 'be2']].map(([x, a], i) => g(`translate(${x},960) scale(.72)`, be_(nguoi(a, { chan: 'xep', tayT: [-50, -40], tayP: [50, -40 - 20 * Math.sin(t * 3 + i)], dau: { mieng: -.8, mi: chop(t + i), xoay: .3 - .3 * i } })))).join(''), { dem: 1, tu: 0, z: 1.08 }) + sangN()],
[7, 'mỗi tháng được', (t, u) => haiSo(t, 1, 'Trông trẻ buổi tối', '2,5 triệu', H(t, 7, 'Cô bế trẻ', .3), 'Bế trẻ', 'tới 9 giờ đêm', '#9be0ac', '#ffb8a6')],
[7, 'nên cái lưng', (t, u) => nha11(t, u, D('van', 900, t, { tayP: [60, -40], tayT: [-110, -160], nghieng: 10 }, { lo: 1.3, mieng: .6, mi: .2, nhin: [0, .6] }, 1.3, 1020), { dem: 1, z: 1.18, y: 660, x: 860 }) + sangN()],
[7, 'Cô nói giờ', (t, u) => VA('nha11d', t, u, { lo: .2, mieng: -.7, noi: .5 * tieng_(t), nhin: [-.2, 0] }, { x: 960, z: 1.48, sl: .5 })],
[7, 'Em muốn ngồi', (t, u) => VA('nha11d', t, u, { lo: .2, mieng: -.9, noi: .5 * tieng_(t), nhin: [.3, .2] }, { x: 960, z: 1.56, sl: .5 })],
[7, 'Bin nhảy cẫng', (t, u) => nha11(t, u, D('van', 1130, t, {}, { mieng: -1, xoay: -.3, nhin: [-.5, .4] }, 1.25, 1020) + BE(820, t, { tayT: [-70, -240], gT: 1, tayP: [70, -240], gP: -1 }, { mieng: -1, noi: .4, xoay: .4, nhin: [.5, -.4] }, 1, 1010 - 70 * Math.abs(Math.sin(t * 4))), cho2) + sangN()],
[7, 'Cả hai mẹ', (t, u) => baMat(t, u, ['bin', 'van'], i => ({ mieng: -.9, lo: .1, xoay: -.3, nhin: [-.6, 0] }), 'nha11d')],
[7, 'Anh nói ừ', (t, u) => NHd('nha11d', t, u, { lo: 1.3, mieng: -.1, noi: .4 * tieng_(t), nhin: [.4, .4] }, { x: 960, z: 1.56, sl: .5 })],
// 7
[8, 'Hôm sau mồng', (t, u) => cayRut(t, u, D('nghia', 560, t, {}, { lo: 1.1, mieng: .4, xoay: .4, nhin: [.6, 0] }, 1.35, 1040))],
[8, 'Nghĩa lấy tiền', (t, u) => bang9([['Trả tối thiểu', '− 1.334.000', 1, '#9be0ac'], ['Rút tiếp', '15.000.000', H(t, 8, 'Rồi anh rút', .3)], ['Phí rút', '600.000', H(t, 8, 'thêm sáu trăm', .3), '#ffb8a6']], 250)],
[8, 'Từ tháng này', (t, u) => chiaPB(t, u, [1, 1, 1], { mong: 1 })],
[8, 'Ngày hai mươi', (t, u) => saoKe11(t, u, { ngay: '20/7', no: '41.784.000 đ', tt: '2.089.000 đ', z: 1.06 })],
[8, 'Nghĩa lấy bút', (t, u) => cvien11(t, u, ngoiGhe(860, t, { tayT: [-34, -70], tayP: [30 + 6 * Math.sin(t * 6), -76], vat: hop(-44, -110, 88, 60, '#fdfcf6', 3, 5) + p('M30,-80l26,-44', 'none', '#2f5a9a', 8) }, { nhin: [0, .7], lo: .9, mieng: .2 }), { z: 1.3, y: 700, x: 880 })],
[8, 'Số thứ nhất', (t, u) => haiCD(t, u, 'gần 1.800.000', 'gần 42.000.000', 1, H(t, 8, 'Số thứ hai là', .3))],
[8, 'Hai tháng trước', (t, u) => haiSo(t, 1, 'Hai tháng trước', '9 triệu', H(t, 8, 'số thứ hai chỉ', .3), 'Bây giờ', '42 triệu', KEM, '#ffb8a6')],
// 8
[9, 'Tối ấy Vân', (t, u) => banN(t, u, g('translate(1180,740) rotate(8)', hop(-60, -110, 120, 200, '#7fa8c0', 26, 8)) + NB11('van', 1110, t, {}, { mieng: -.7, xoay: -.3, nhin: [-.5, .4] }) + NB11('bin', 790, t, { tayP: [40, -60] }, { mieng: -.4, nhin: [.1, .7] }, 1.02, 1040), hop(690, 776, 200, 22, '#fdfaf0', 3, 6) + hop(960, 770, 110, 28, '#c9705c', 3, 6), { dem: 1, z: 1.16, y: 650 }) + sangN()],
[9, 'Bin đọc to', (t, u) => BI('nha11d', t, u, { lo: .1, mieng: -.4, noi: .5 * tieng_(t), nhin: [0, .6] }, { x: 960, z: 1.46, sl: .5 })],
[9, 'Một cái bể', (t, u) => beNuoc(t, u, 1, 1, .5)],
[9, 'Bin nghĩ mãi', (t, u) => BI('nha11d', t, u, { lo: .7, mieng: .1, noi: .5 * dang(t, 9, 'Bố ơi thế', 'thế nếu vòi'), nhin: [-.5, -.3], xoay: -.1 }, { x: 960, z: 1.52, sl: .5 })],
[9, 'thế nếu vòi', (t, u) => beNuoc(t, u, 1.4, .6, .5 + .4 * u)],
[9, 'Nghĩa đang rửa', (t, u) => ruaBat_s8t2(t, u)],
[9, 'Anh nói thì', (t, u) => NHd('nha11d', t, u, { lo: 1.2, mieng: .2, noi: .5 * tieng_(t), nhin: [.1, .5] }, { x: 960, z: 1.52, sl: .4 })],
[9, 'Nước trong chậu', (t, u) => ruaBat_s8t2(t, u, Math.min(1, u * 1.8))],
[9, 'Phải một lúc', (t, u) => NHd('nha11d', t, u, { lo: 1.4, mieng: .5, nhin: [0, .8] }, { x: 960, z: 1.6, sl: .35 })],
];
const TAP = taoTap({ so: 2, ten: 'Số in đậm', tenTap: 'SỐ TỐI THIỂU · TẬP 2', moTen: 'Nghĩa mất việc', CANH, ket: ['TẬP 3', 'MÁY QUẸT THẺ'], GHEP2: ['phong bì', 'nhân viên', 'công viên', 'công ty', 'tín dụng', 'bảo vệ', 'phỏng vấn', 'trợ cấp', 'thất nghiệp', 'bảo hiểm', 'trứng cuộn', 'gầm cầu', 'điện thoại', 'sao kê', 'thanh toán', 'tối thiểu', 'tổng đài', 'phần trăm', 'hỗ trợ', 'chủ nhật', 'ổ khóa', 'sơ mi', 'ghế đá', 'đội ngũ', 'tiếng Anh'] });
const TIENG = [['go_cua', 1, 'Chú kéo ra', -22], ['tram', 5, 'Thừa ra năm', -18], ['tram', 6, 'Dạ ba mươi', -17], ['ting', 5, 'Anh gọi lên', -21], ['cham', 8, 'Số thứ nhất', -19], ['tram', 8, 'Số thứ hai là', -17], ['tram', 9, 'Nước trong chậu', -20]];
const khung = TAP.khung, HET = TAP.HET;
