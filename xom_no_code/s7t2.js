// Không đồng, tập 2: Hai số không. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const coMG = { tv: 0 };
const nenChu = (nd) => luoi + nd;
const tiemKy = (t, u, dD = {}, dN = {}, o = {}, z = 1.1) => tiemXM(t, u, D('nvxe', 1240, t, { chan: 'an', tayT: [-60, -40] }, { xoay: -.4, nhin: [-.6, .2], ...dN }, 1.35, 1060) + D('dat', 720, t, { chan: 'an', tayP: [70, -40], ...o }, { xoay: .4, nhin: [.6, .2], ...dD }, 1.4, 1070) + banTiep(giay10(930, 842, 0, 1.5)), { z });
const hdXe = (t, u, o = {}, k = 1) => toGop(t, u, 'TRẢ GÓP XE MÁY', [['Giá xe', '30.000.000 đ', 1], ['Trả trước', '0 đ', 1], ['Lãi', '1,5% một tháng', 1, '#b5402f'], ['Mỗi tháng', '1.712.000 đ', 1, '#b5402f'], ...(o.bh !== undefined ? [['Bảo hiểm mất xe', '☐', 1]] : [])], o);
const doiXe = (x, y, k = 1, t = 0, d = {}, l = {}) => g(`translate(${x},${y}) scale(${k})`, g('translate(-150,-150) scale(1.05)', nguoi('linh', { chanT: [70, 100], chanP: [96, 100], tayT: [110, -80], tayP: [124, -76], tho: Math.sin(t * 2), dau: { xoay: .5, nhin: [.5, 0], mieng: -.8, mi: chop(t), ...l } })) + xm9(0, 0, 1.12, 0) + g('translate(-10,-150) scale(1.1)', nguoi('dat', { chanT: [70, 100], chanP: [96, 100], tayT: [116, -86], tayP: [130, -86], tho: Math.sin(t * 2 + 1), dau: { xoay: .6, nhin: [.6, 0], mieng: -.8, mi: chop(t + 1), ...d } })));
const veHo = (t, u, nd) => quay(960, 560, 1.03 + .04 * u, (() => { const [d, f] = grad('#e8966a', '#ffe2a8'); return d + `<rect x="-500" y="-500" width="3000" height="1500" fill="${f}"/>`; })() + p('M-500,520Q-200,420 200,470T900,440T1600,480T2500,440V620H-500z', '#5f7f6a', L, 7) + p('M-500,600H2500V840H-500z', '#8fb8c0', L, 7) + [...Array(12)].map((_, i) => { const x = ((i * 260 - t * 60) % 2600 + 2600) % 2600 - 300; return p(`M${x},${650 + (i % 3) * 55}h${90 + 30 * (i % 2)}`, 'none', '#ffe9c4', 8, 'opacity=".7"'); }).join('') + p('M-500,840H2500V1700H-500z', '#8f8a86', L, 9) + [0, 1, 2, 3, 4, 5].map(i => { const x = ((i * 480 - t * 330) % 2880 + 2880) % 2880 - 400; return p(`M${x},850V420`, 'none', L, 34) + p(`M${x},850V420`, 'none', '#7a5636', 20) + `<circle cx="${x}" cy="330" r="130" fill="#6d9a62" stroke="${L}" stroke-width="9"/><circle cx="${x - 40}" cy="290" r="50" fill="#83b176"/>`; }).join('') + nd + nhan('#ffe0c0')) + gocToi;
const hopQua = (x, y, k = 1, mo = 0) => g(`translate(${x},${y}) scale(${k})`, hop(-130, -90, 260, 150, '#5aa79a', 10, 9) + p('M0,-90V60', 'none', '#ffe08a', 20) + g(mo ? 'translate(40,-140) rotate(16)' : '', hop(-144, -124, 288, 48, '#4a9083', 8, 9) + p('M0,-124V-76', 'none', '#ffe08a', 20) + p('M0,-124Q-60,-190 -70,-140Q-50,-116 0,-124Q60,-190 70,-140Q50,-116 0,-124z', '#ffe08a', L, 6)));
const dtVo = (t, u) => man(t, 'luc', '<rect x="-230" y="-450" width="460" height="900" fill="#c9b7b0"/>' + `<g filter="url(#nhoe)">` + `<ellipse cx="0" cy="-60" rx="150" ry="180" fill="#6b4a3a"/><ellipse cx="0" cy="0" rx="110" ry="140" fill="#d8aa86"/><rect x="-190" y="160" width="380" height="300" fill="#7f9a92"/></g><filter id="nhoe"><feGaussianBlur stdDeviation="26"/></filter>` + p('M-230,-300L-60,-120L-120,60L40,180L-30,450M-60,-120L120,-240L230,-190M40,180L230,120M-120,60L-230,140', 'none', '#f4fbff', 6), { z: 1.14 + .05 * u });
const anhChong = (t, u, z = 1.14) => man(t, 'luc', '<rect x="-230" y="-450" width="460" height="900" fill="#e0c99c"/>' + `<clipPath id="ac7"><rect x="-226" y="-446" width="452" height="892" rx="30"/></clipPath><g clip-path="url(#ac7)">` + canNV('dat', 0, 230, .92, { mieng: -1, lo: 0, nhin: [0, 0], mi: 0 }) + `<g transform="translate(0,230) scale(.92)">${tocLech2}</g></g>` + gioDt('20:15'), { z: z + .05 * u });
const tocLech2 = p('M88,-352Q126,-340 122,-262L118,-196L100,-206L104,-260L78,-296z', NV.dat.toc, L, 6) + p('M-92,-340l-6,40l16,-18z', NV.dat.da, 'none', 0);
const lichNgay = (t, u, k) => luoi + chu(960, 150, 'MỖI THÁNG', 70, CAT, 800, 'middle') + [['3', 'tủ lạnh', '642.000'], ['7', 'xe máy', '1.712.000'], ['12', 'máy giặt', '537.000'], ['20', 'điện thoại', '1.262.000'], ['25', 'tivi', '852.000']].map(([n, s], i) => g(`translate(${288 + i * 336},${460}) scale(${1 + .02 * u})`, hop(-145, -210, 290, 420, '#fdfaf0', 20, 10) + hop(-145, -210, 290, 90, C10.do, 20, 9) + chu(0, -144, 'NGÀY', 48, '#fff', 800, 'middle') + chu(0, 80, n, 190, k(i) ? DEN : '#c9c8bd', 800, 'middle') + (k(i) ? chu(0, 172, s, 52, '#a33c2c', 800, 'middle') : ''))).join('');
const soi5 = (x, y, r, m) => `<ellipse cx="${x}" cy="${y}" rx="${r}" ry="${r * .7}" fill="${m}" stroke="${L}" stroke-width="8"/><ellipse cx="${x - r * .3}" cy="${y - r * .3}" rx="${r * .3}" ry="${r * .14}" fill="#fff" opacity=".4"/>`;
const soCT = (t, u, dong, z = 1) => banGo('#c7a866', '#b0914f') + g(`translate(960,480) rotate(-1.2) scale(${z + .05 * u})`, hop(-520, -390, 1040, 800, '#5aa79a', 14, 10) + hop(-492, -366, 984, 752, '#fdfaf0', 6, 6) + chu(0, -270, 'Sổ chi tiêu', 72, '#3c776d', 800, 'middle') + dong.map(([a, b, k, m = DEN], i) => lan_(k, chu(-440, -130 + i * 128, a, 58, XAM, 700) + chu(440, -128 + i * 128, b, 66, m, 800, 'end') + p(`M-440,${-94 + i * 128}H440`, 'none', '#cfd9d2', 5))).join('')) + gocToi;
const vi10 = (t, u) => banGo('#8f6a45', '#775637') + g(`translate(960,520) scale(${1.1 + .06 * u})`, p('M-330,-150H330Q360,-150 360,-120V170Q360,200 330,200H-330Q-360,200 -360,170V-120Q-360,-150 -330,-150z', '#5d3f2c', L, 13) + toTien(-60, -140, -4, '#c98a5a', '50.000', 1.5) + p('M-360,-60H360V170Q360,200 330,200H-330Q-360,200 -360,170z', '#7a5338', L, 11) + p('M-330,-30H330V170H-330z', 'none', '#a57a56', 5, 'stroke-dasharray="16 12"')) + gocToi;
const DOI_ = [[/^(Linh đứng trước|Anh vỗ vào)/, 'pho']];
const CANH = [
// 1
[1, 'Đầu tháng năm', (t, u) => tiemKy(t, u)],
[1, 'Đạt cầm bút', (t, u) => hdXe(t, u, { bh: 0 })],
[1, 'Cô nhân viên', (t, u) => NX('tiemxm', t, u, { lo: .2, mieng: -.4, noi: .5 * dang(t, 1, 'anh có mua', 'Đạt cười'), nhin: [-.3, .1] }, { x: 980, z: 1.44 })],
[1, 'Đạt cười xe', (t, u) => DAT('tiemxm', t, u, { lo: -.1, mieng: -.9, noi: .5 * dang(t, 1, 'Xe anh khóa', 'Cô gật đầu'), nhin: [.4, 0] }, { x: 940, z: 1.44 })],
[1, 'Cô gật đầu', (t, u) => toGop(t, u, 'TRẢ GÓP XE MÁY', [['Giá xe', '30.000.000 đ', 1], ['Trả trước', '0 đ', 1], ['Lãi', '1,5% một tháng', 1], ['Mỗi tháng', '1.712.000 đ', 1], ['Bảo hiểm mất xe', 'không', 1, '#a9b0ae']], { ky: H(t, 1, 'Đạt ký tên', .6), dau: p(`M-530,${230}H${-530 + 1040 * em(kep(u * 3))}`, 'none', C10.do, 13) })],
[1, 'Bốn tháng sau', (t, u) => chu9([['“Xe anh khóa hai lần,', 1, KEM, 110], ['mất sao được em.”', 1, '#ffb8a6', 120]], 430)],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Đạt đi lắp')), 1],
[2, 'Đạt đi lắp', (t, u) => luoi + chanDung('dat', 620, 460, 250, { mieng: -.6, mi: chop(t) }, 'Đạt, lắp điều hòa') + lan_(H(t, 2, 'Linh gội đầu', .3), chanDung('linh', 1300, 460, 250, { mieng: -.6, mi: chop(t + 1) }, 'Linh, gội đầu'))],
[2, 'Họ mới cưới', (t, u) => gac(t, u, hai10(t, { mieng: -.5 }, { mieng: -.6 }), { tl: 0, mg: 0, tv: 0 })],
[2, 'Cái tủ lạnh', (t, u) => gac(t, u, hai10(t, { mieng: -.5 }, { mieng: -.6 }), { ...coMG, z: 1.06 })],
[2, 'Rồi xe của', (t, u) => phoBien(t, u, xeCu10(960, 1010, 1.05) + khoi(760, 890, t, 7, 1.3) + D('dat', 700, t, {}, { xoay: .4, nhin: [.6, -.6], lo: .9, mieng: .2 }, 1.25, 1010), { xb: 1400, z: 1.06 })],
// 2
[3, 'Đạt cần xe', (t, u) => tiemXM(t, u, D('dat', 960, t, {}, { lo: .6, nhin: [.4, .4], mieng: .1 }, 1.4, 1060), { z: 1.1 })],
[3, 'Không có xe', (t, u) => luoi + doLap(700, 800, 1.7) + hop(1240, 300, 420, 420, '#efdcae', 6, 10) + p('M1200,310L1450,150L1700,310z', '#a9523f', L, 10) + hop(1390, 500, 120, 220, '#6e4a28', 4, 8) + chu(1450, 830, 'nhà khách', 70, KEM, 800, 'middle')],
[3, 'Cái xe anh', (t, u) => '<rect width="1920" height="1080" fill="#e8ecea"/>' + p('M0,830H1920V1080H0z', '#c9cfcf', L, 8) + xm9(700, 900, 1.75) + g('translate(1420,400) rotate(4)', hop(-340, -120, 680, 240, '#ffe08a', 16, 11) + chu(0, 36, '30.000.000 đ', 82, '#a33c2c', 800, 'middle')) + gocToi],
[3, 'Cô nhân viên', (t, u) => NX('tiemxm', t, u, { lo: .1, mieng: -.8, noi: .5 * dang(t, 3, 'hôm nay anh', 'Mỗi tháng chỉ'), nhin: [-.3, 0] }, { x: 980, z: 1.42 })],
[3, 'Mỗi tháng chỉ', (t, u) => haiSo(t, 1, 'Hôm nay đưa', '0 đ', 1, 'Mỗi tháng', 'hơn 1,7 triệu')],
[3, 'Đạt hỏi lãi', (t, u) => tiemKy(t, u, { noi: .5 * dang(t, 3, 'lãi cũng không', 'Cô đáp'), mieng: -.3 }, { mieng: -.3 })],
[3, 'Cô đáp dạ', (t, u) => NX('tiemxm', t, u, { lo: .2, mieng: -.7, noi: .5 * tieng_(t), nhin: [-.3, .1] }, { x: 960, z: 1.48 })],
[3, 'Còn lãi thì', (t, u) => haiSo(t, 1, 'Trả trước', '0 ĐỒNG', 1, 'Lãi', '1,5% / tháng', '#ffd36a', '#ffb8a6')],
[3, 'Một phẩy rưỡi đạt', (t, u) => DAT('tiemxm', t, u, { lo: .4, mieng: 0, nhin: [.2, -.4] }, { x: 940, z: 1.46 })],
[3, 'Mỗi tháng một', (t, u) => hdXe(t, u, { ky: 1 })],
[3, 'Nếu lúc ấy', (t, u) => mayTinh(t, u, H(t, 3, 'anh sẽ thấy', .01) ? '41.088.000' : '×24', { nho: '1.712.000 × 24 tháng' })],
[3, 'Cho một cái', (t, u) => haiSo(t, 1, 'Giá xe', '30 triệu', 1, 'Trả tất cả', '41 triệu', KEM, '#ffb8a6') + g('translate(0,60)', xm9(560, 900, .95) + xm9(1360, 900, .95))],
// 3
[4, 'Một phẩy rưỡi', (t, u) => haiSo(t, 1, 'Lãi một tháng', '1,5%', H(t, 4, 'sao lại ra', .25), 'Hai năm trả thêm', '11 triệu', KEM, '#ffb8a6')],
[4, 'Vì người ta', (t, u) => luoi + g('translate(0,-30)', chu(960, 130, 'LÃI TÍNH TRÊN 30 TRIỆU, THÁNG NÀO CŨNG VẬY', 54, CAT, 800, 'middle') + p('M200,820H1740', 'none', KEM, 8) + [...Array(24)].map((_, i) => { const k = noi(u, .02 + i * .014, .1 + i * .014); return hop(214 + i * 63, 820 - 560 * k, 46, 560 * k, '#c8453a', 5, 4); }).join('') + chu(214, 890, 'tháng 1', 46, KEM, 700) + chu(1730, 890, 'tháng 24', 46, KEM, 700, 'end'))],
[4, 'Dù Đạt đã', (t, u) => luoi + g('translate(0,-30)', chu(560, 130, 'Đạt còn nợ', 54, '#8fd6a8', 800, 'middle') + chu(1300, 130, 'Vẫn tính lãi trên', 54, '#ffb8a6', 800, 'middle') + p('M200,820H1740', 'none', KEM, 8) + [...Array(24)].map((_, i) => hop(214 + i * 63, 260, 46, 560, '#c8453a', 5, 4, L, 'opacity=".45"') + (h => hop(214 + i * 63, 820 - h, 46, h, '#6fbf8c', 5, 4))(560 * (1 - i / 24))).join('') + chu(214, 890, 'tháng 1', 46, KEM, 700) + chu(1730, 890, 'tháng 24', 46, KEM, 700, 'end'))],
[4, 'Tháng thứ hai', (t, u) => haiSo(t, 1, 'Tháng 24, còn nợ', '1,25 triệu', H(t, 4, 'Mà vẫn đóng', .25), 'Vẫn đóng lãi của', '30 triệu', '#8fd6a8', '#ffb8a6')],
[4, 'Kiểu tính ấy', (t, u) => chu9([['LÃI PHẲNG', 1, '#ffd36a', 220]], 520) + lan_(H(t, 4, 'nó cao gần', .3), chuTo('thật ra cao gần gấp đôi', 960, 710, 100, '#ffb8a6'))],
[4, 'Trong hợp đồng', (t, u) => hdXe(t, u, { z: 1.06 })],
[4, 'Anh cũng ngại', (t, u) => tiemXM(t, u, D('khach', 250, t, {}, { xoay: .4, nhin: [.6, 0], lo: .1 }, 1.3, 1060) + D('sv', 480, t, {}, { xoay: .4, nhin: [.6, 0], lo: .2 }, 1.3, 1060) + D('dat', 860, t, {}, { xoay: -.2, nhin: [-.7, .1], lo: .9, mieng: .2, mohoi: .5 }, 1.45, 1080), { z: 1.1 })],
// 4
[5, 'Chiều ấy Đạt', (t, u) => phoDung(t, 5200, GIO.ngay, g(`translate(${tron(420, 760, em(kep(u * 1.5)))},1000)`, g('', xm9(0, 0, 1.12, 0)) + g('translate(-20,-150) scale(1.1)', nguoi('dat', { chanT: [70, 100], chanP: [96, 100], tayT: [116, -86], tayP: [130, -86], dau: { xoay: .6, nhin: [.6, 0], mieng: -.8 } }))) + D('linh', 1290, t, {}, { xoay: -.4, nhin: [-.7, .1], mieng: -.2, lo: -.1 }, 1.25, 1000), u, 1.06)],
[5, 'Linh đứng trước', (t, u) => LI('tiemtoc', t, u, { lo: -.4, mieng: -.1, noi: .3, nhin: [-.3, .2], nham: 0 }, { x: 980, z: 1.44 })],
[5, 'Anh vỗ vào', (t, u) => DAT('pho', t, u, { lo: -.1, mieng: -1, noi: .5 * dang(t, 5, 'Em lên thử', 'Hai vợ chồng'), nhin: [.4, .1] }, { x: 940, z: 1.42 })],
[5, 'Hai vợ chồng', (t, u) => veHo(t, u, doiXe(900 + 60 * u, 1000 + 3 * Math.sin(t * 11), 1.05, t))],
[5, 'Gió thổi tóc', (t, u) => mat('linh', 'chieu', t, u, { lo: 0, mieng: -.9, nhin: [.3, 0], nham: .3 }, { x: 960, z: 1.42 })],
[5, 'Linh hỏi đắt', (t, u) => veHo(t, u, doiXe(880, 1050 + 3 * Math.sin(t * 11), 1.35, t, { noi: .8 * dang(t, 5, 'không đồng em', 'Còn cái xe') }, { noi: .6 * dang(t, 5, 'đắt không anh', 'Đạt nói to') }))],
[5, 'không đồng em', (t, u) => mat('dat', 'chieu', t, u, { lo: 0, mieng: -1, noi: .9 * tieng_(t), nhin: [-.4, 0] }, { x: 960, z: 1.44 })],
[5, 'Còn cái xe', (t, u) => luoi + xeCu10(700, 880, 1.6) + g('translate(1400,480)', xanh200(0, -170, -6, 1.1) + xanh200(20, -50, 4, 1.1) + xanh200(-10, 70, -3, 1.1) + xanh200(20, 190, 5, 1.1))],
[5, 'Anh giữ lại', (t, u) => '<rect width="1920" height="1080" fill="#6f7f86"/>' + sangLen(960, 480, 900, '#fff0d2', .4) + caGo(960, 440, 2.1 + .1 * u, 4 * Math.sin(t * 1.7), 0) + gocToi],
[5, 'Đó là một', (t, u) => banGo('#a5733f', '#8f6034') + caGo(960, 440, 2.4 + .1 * u, 12, 0) + [...Array(9)].map((_, i) => p(`M${460 + ngau(i) * 1000},${700 + ngau(i + 5) * 160}q18,-26 40,-6`, 'none', '#e2bd85', 9)).join('') + gocToi],
// 5
[6, 'Điện thoại của', (t, u) => dtVo(t, u)],
[6, 'Mà học cắt', (t, u) => tiemToc(t, u, D('linh', 960, t, { ...camDt }, { nhin: [.1, .7], lo: .9, mieng: .2 }, 1.4, 1060), { z: 1.1 })],
[6, 'Sinh nhật Linh', (t, u) => gac(t, u, D('dat', 780, t, { tayT: [20, -110], tayP: [96, -110], gT: 1, gP: -1, vat: hopQua(66, -100, .42) }, { xoay: .4, nhin: [.6, 0], mieng: -.8 }, 1.3, 1020) + D('linh', 1130, t, {}, { xoay: -.4, nhin: [-.6, .3], lo: -.2, mieng: -.5 }, 1.25, 1020), { ...coMG, z: 1.12 })],
[6, 'Điện thoại mới', (t, u) => luoi + g(`translate(620,500) rotate(-5) scale(${1.02 + .05 * u})`, hop(-160, -310, 320, 620, '#11181f', 44, 12) + hop(-138, -284, 276, 568, '#a9d6e0', 26) + p('M-138,120Q-40,0 40,90T138,60V284H-138z', '#5aa79a', 'none', 0)) + chuTo('15 TRIỆU', 1290, 540, 170, '#ffd36a')],
[6, 'Linh giật mình', (t, u) => LI('gac', t, u, { lo: .8, mieng: .5, noi: .6 * dang(t, 6, 'tiền đâu ra', 'Đạt bảo'), nhin: [-.4, 0], nham: 0 }, { x: 1000, z: 1.44 })],
[6, 'Đạt bảo anh', (t, u) => DAT('gac', t, u, { lo: .2, mieng: -.6, noi: .5 * dang(t, 6, 'anh được thưởng', 'Còn lại góp'), nhin: [.4, 0] }, { x: 940, z: 1.42 })],
[6, 'Còn lại góp', (t, u) => haiSo(t, 1, 'Trả trước', '3.000.000', 1, 'Rồi mỗi tháng', '1.262.000')],
[6, 'Lần này là', (t, u) => manNH(t, u, [['Khách hàng', 'Đạt', 1], ['Đang trả góp', '3 món', H(t, 6, 'Anh có ba', .25)], ['Trả đúng hẹn', 'đủ cả 3', H(t, 6, 'nhưng món nào', .25), '#1f7a56'], ['Kết quả', 'DUYỆT', H(t, 6, 'rồi duyệt ngay', .25), '#1f7a56']], { tieu: 'Hồ sơ trả góp' })],
[6, 'Trên giấy anh', (t, u) => DAT('gac', t, u, { lo: .1, mieng: -.6, nhin: [.2, 0] }, { x: 960, z: 1.46 })],
[6, 'Tấm ảnh đầu', (t, u) => anhChong(t, u)],
[6, 'Cô đặt làm', (t, u) => LI('gac', t, u, { lo: 0, mieng: -.9, nhin: [0, .7] }, { x: 960, z: 1.46 })],
// 6
[7, 'Giữa tháng sáu', (t, u) => nhaMe(t, u, D('hoa', 960, t, nghe9, { noi: .5 * dang(t, 7, 'Cuối tháng mẹ', 'Đạt cúp máy'), mieng: -.5, nhin: [-.3, 0] }, 1.35, 1040), { z: 1.1, lich: '15' })],
[7, 'Đạt cúp máy', (t, u) => gac(t, u, D('dat', 960, t, {}, { xoay: .6 * Math.sin(t * 1.4), nhin: [.7 * Math.sin(t * 1.4), 0], lo: .4 }, 1.25, 1020), { ...coMG, z: 1.06 })],
[7, 'Bức tường đối', (t, u) => gac(t, u, '', { ...coMG, z: 1.12 + .14 * u, x: 960, y: 480 }) + lan_(noi(u, .1, .3), p('M700,250H1220V570H700z', 'none', '#fff8e4', 9, 'stroke-dasharray="34 24"'))],
[7, 'Anh nhớ câu', (t, u) => mat('hoa', 'hanhlang', t, u, { lo: 1, mieng: .3, noi: .4 * dang(t, 7, 'Con gái tôi', 'Linh bảo'), nhin: [.4, .3] }, { x: 960, z: 1.5 })],
[7, 'Linh bảo mẹ', (t, u) => LI('gac', t, u, { lo: .3, mieng: -.3, noi: .5 * dang(t, 7, 'mẹ lên thăm', 'Đạt đáp'), nhin: [-.4, 0] }, { x: 1000, z: 1.42 })],
[7, 'Đạt đáp buổi', (t, u) => DAT('gac', t, u, { lo: .6, mieng: -.1, noi: .5 * tieng_(t), nhin: [.4, 0] }, { x: 940, z: 1.42 })],
[7, 'Đó là lý', (t, u) => gac(t, u, hai10(t, { xoay: -.4, nhin: [-.6, .3], lo: .9, mieng: .2 }, { xoay: -.4, nhin: [-.6, 0], lo: .5 }), { ...coMG, z: 1.14 })],
[7, 'Hai hôm trước', (t, u) => gac(t, u, D('dat', 700, t, { tayP: [70, -230], gP: -1 }, { xoay: .4, nhin: [.6, -.5], mieng: -.5 }, 1.2, 1000), { xem: 1, z: 1.08 })],
[7, 'Không phần trăm', (t, u) => toGop(t, u, 'TRẢ GÓP TIVI', [['Giá', '9.600.000 đ', 1], ['Lãi', '0%', 1, '#1f7a56'], ['Mỗi tháng', '852.000 đ', 1, '#b5402f']], { ky: em(kep(u * 1.8)) })],
// 7
[8, 'Bà Hòa đẩy', (t, u) => gac(t, u, DIBO('hoa', 260 + 220 * em(kep(u * 1.3)), t, {}, { mieng: -.3, nhin: [.6, -.1], lo: .1 }, 1.25, 1020) + D('dat', 1010, t, {}, { xoay: -.4, nhin: [-.6, 0], mieng: -.4, lo: .5 }, 1.25, 1020) + D('linh', 1240, t, {}, { xoay: -.4, nhin: [-.6, 0], mieng: -.7 }, 1.2, 1020), { cuaMo_: 1, z: 1.06, x: 900 })],
[8, 'Bà mở tủ', (t, u) => gac(t, u, D('hoa', 1130, t, { tayP: [80, -150], gP: -1 }, { xoay: .4, nhin: [.6, .1], mieng: -.5 }, 1.25, 1020), { tlo: { mo: 1, sang: 1, nd: hop(-70, -106, 60, 36, '#c8553d', 8, 4) + hop(20, -260, 34, 88, '#7fb5c8', 8, 5) + hop(-60, -222, 50, 50, '#6f9a5a', 14, 5) }, z: 1.1, x: 1080 })],
[8, 'Rồi bà quay', (t, u) => HO('gac', t, u, { lo: .1, mieng: -.8, noi: .5 * dang(t, 8, 'Ừ thế này', 'Đạt cười'), nhin: [-.3, 0] }, { x: 960, z: 1.46 })],
[8, 'Đạt cười không', (t, u) => DAT('gac', t, u, { lo: -.1, mieng: -1, noi: .35, nhin: [.3, 0] }, { x: 960, z: 1.46 })],
[8, 'Tối đó ba', (t, u) => gac(t, u, NG10('dat', 620, t, {}, { xoay: .2, nhin: [.3, -.6], mieng: -.4 }, 1.1) + NG10('linh', 960, t, {}, { nhin: [0, -.6], mieng: -.4 }, 1.08) + NG10('hoa', 1300, t, { nghieng: H(t, 8, 'Bà Hòa ngủ', .6) * 9 }, { mi: H(t, 8, 'Bà Hòa ngủ', .4) > .5 ? 1 : .15, nhin: [-.3, -.5], mieng: 0 }, 1.1), { dem: 1, xem: 1, z: 1.06 }) + sangLen(960, 380, 760, '#a9e0f0', .4)],
[8, 'Đạt vặn nhỏ', (t, u) => '<rect width="1920" height="1080" fill="#3a4558"/>' + tivi10(960, 480, 2.6 + .1 * u, 1, t) + gocToi],
[8, 'Nửa đêm điện', (t, u) => DN10(t, u, [[-120, ['Khoản trả góp', 'xe máy của anh', 'sắp tới hạn'], 1, '#f8d9d2', '#a33c2c', 46], [110, ['1.712.000 đ'], 1, '#fff3cf', '#a33c2c', 60]], { gio: '00:10', nen: 'toi' })],
[8, 'Anh úp vội', (t, u) => gac(t, u, g('translate(960,985)', hop(-30, -14, 60, 14, '#11181f', 5, 4)) + NG10('dat', 780, t, { tayP: [130, -12], gP: 1 }, { xoay: .4, nhin: [.5, .6], lo: 1, mieng: .2 }, 1.15), { dem: 1, z: 1.2, y: 720 })],
[8, 'Trong bóng tối', (t, u) => HO('gacdem', t, u, { lo: .8, mieng: .1, nhin: [-.3, 0], nham: 0, mi: 0 }, { x: 960, z: 1.5, sl: .08 }) + '<rect width="1920" height="1080" fill="#0a1220" opacity=".3"/>'],
// 8
[9, 'Lúc này hai', (t, u) => lichNgay(t, u, i => H(t, 9, ['Mồng ba đóng', 'Mồng bảy đóng', 'Mười hai máy', 'Hai mươi điện', 'Hai mươi lăm'][i], .1) > .5)],
[9, 'Cứ đóng xong', (t, u) => DAT('xuong', t, u, { lo: 1, mieng: .4, nhin: [0, .6], mohoi: .6 }, { x: 960, z: 1.42 })],
[9, 'Người ta sợ', (t, u) => luoi + soi5(560, 520, 330, '#7f8a90') + lan_(H(t, 9, 'chứ có ai', .3), [[1130, 620, 74], [1290, 560, 66], [1440, 640, 80], [1590, 570, 62], [1350, 720, 70]].map((a, i) => soi5(...a, ['#b9a68a', '#9fb0ae', '#c2a07f', '#aab39a', '#b7aeb6'][i])).join(''))],
[9, 'Cộng lại là', (t, u) => mayTinh(t, u, '5.005.000', { nho: 'năm món, mỗi tháng' })],
[9, 'Đạt chưa cộng', (t, u) => phoDung(t, 4800, GIO.nang, xm9(1020, 1000, 1.1, 0) + doLap(950, 985, 1) + D('dat', 720, t, {}, { xoay: .2, nhin: [.2, .4], lo: .6, mohoi: .7 }, 1.3, 1010), u, 1.08)],
[9, 'mùa này đi', (t, u) => vi10(t, u)],
// 9
[10, 'Sáng hôm về', (t, u) => gac(t, u, D('hoa', 330, t, { tayP: [70, -40], vat: g('translate(78,-20)', hop(-46, 0, 92, 78, '#7a5f8f', 10, 7) + p('M-24,0Q0,-44 24,0', 'none', L, 8)) }, { xoay: .4, nhin: [.5, 0], mieng: -.1 }, 1.25, 1020) + D('dat', 800, t, {}, { xoay: -.4, nhin: [-.6, 0], mieng: -.5 }, 1.25, 1020) + D('linh', 1060, t, {}, { xoay: -.4, nhin: [-.6, 0], mieng: -.5 }, 1.2, 1020), { cuaMo_: 1, z: 1.1, x: 840 })],
[10, 'Bà nhìn khắp', (t, u) => gac(t, u, '', { z: 1.16, x: tron(700, 1220, em(u)), y: 580 })],
[10, 'Rồi bà hỏi', (t, u) => HO('hanhlang', t, u, { lo: .9, mieng: .1, noi: .4 * dang(t, 10, 'Thế hai đứa', 'Linh nhìn Đạt'), nhin: [.4, 0] }, { x: 940, z: 1.52 })],
[10, 'Linh nhìn Đạt', (t, u) => baMat(t, u, ['dat', 'linh'], i => { const k = H(t, 10, 'Đạt nhìn cái', .3); return i ? { xoay: -.5, nhin: [-.8, 0], lo: .8, mieng: .2 } : { xoay: -.5 * k, nhin: [-.7 * k, -.5 * k], lo: 1, mieng: .3 }; }, 'gac')],
[10, 'Dạ có chứ', (t, u) => DAT('gac', t, u, { lo: 1.1, mieng: -.4, noi: .5 * dang(t, 10, 'Dạ có chứ', 'Anh nói thế'), nhin: [-.5, .1], mohoi: .6 }, { x: 960, z: 1.48 })],
[10, 'Tối ấy Linh', (t, u) => soCT(t, u, [['Tiền lương', '17.000.000', 1], ['Ăn, ở, mua sắm', '11.995.000', 1], ['Trả góp', '5.005.000', 1, '#b5402f'], ['Để ra', '0', H(t, 10, 'thấy không để', .3), '#b5402f']])],
[10, 'Cô gấp sổ', (t, u) => LI('gacdem', t, u, { lo: 1, mieng: .2, nhin: [-.5, .3] }, { x: 960, z: 1.44, sl: .4 })],
[10, 'Mà ngay trong', (t, u) => toGop(t, u, 'TRẢ GÓP', [['Món hàng', '?', 1], ['Người mua', 'Linh', 1]], { ky: em(kep(u * 1.8 - .2)), kys: 1 })],
[10, 'Đạt cũng vậy', (t, u) => bayTo(t, u, 7, .98)],
];
const TAP = taoTap({ so: 2, ten: 'Hai số không', tenTap: 'KHÔNG ĐỒNG · TẬP 2', moTen: 'Họ mới cưới', CANH, ket: ['TẬP 3', 'NGƯỜI TÊN TRANG'], GHEP2: ['trả góp', 'tủ lạnh', 'máy giặt', 'điều hòa', 'hợp đồng', 'gội đầu', 'tiệm tóc', 'vợ chồng', 'nhân viên', 'phần trăm', 'bảo hiểm', 'thu hộ', 'hạn mức', 'xe máy', 'điện thoại', 'lãi phẳng', 'tài chính', 'lãi suất', 'móc khóa', 'cá gỗ', 'chi tiêu', 'mẹ vợ', 'con rể', 'nhắc nợ'] });
const TIENG = [['sot_giay', 1, 'Cô gật đầu'], ['tram', 1, 'Bốn tháng sau', -18], ['cham', 3, 'Nếu lúc ấy', -20], ['tram', 3, 'Cho một cái', -18], ['tram', 4, 'Kiểu tính ấy', -20], ['sot_giay', 7, 'Không phần trăm'], ['rung', 8, 'Nửa đêm điện'], ['tram', 8, 'Trong bóng tối', -18], ['cham', 9, 'Cộng lại là', -20], ['tram', 10, 'Linh nhìn Đạt', -19], ['sot_giay', 10, 'Mà ngay trong'], ['tram', 10, 'Đạt cũng vậy', -17]];
const khung = TAP.khung, HET = TAP.HET;
