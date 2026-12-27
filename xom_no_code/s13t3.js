// Nghỉ là lỗ, tập 3: Khách tên Hiên
const HAO3 = [['k16a', 980, .7, { mi: .8, mieng: -.7 }], ['k16d', 1240, .7, { mi: .9, mieng: .3 }], ['k16c', 1480, .7, { mi: .8, mieng: -.4 }]];
const TOI3 = (t, u, nd, o = {}) => nha16(t, u, nd, { dem: 1, may: 0, ...o });
const GIUONG3 = (t, u, d = {}, dm = {}, om = {}, o = {}) => TOI3(t, u, giuong16(980, 930, 1.25, t, { mi: .8, ...d }).replace(/<path d="M300,-60V-330"[\s\S]*$/, '</g>') + D('hien16', 520, t, om, { xoay: .4, nhin: [.5, .5], lo: 1, mieng: .3, ...dm }, 1.27, 1035), o);
const VIEN3 = (t, u, nd = '', o = {}) => vien11(t, u, giuong16(1040, 900, 1.25, t, o.d) + nd, o);
const dtVo = (t, u) => app16(t, u, '22:0' + (3 + Math.floor(kep(u * 1.2, 0, .99) * 3)), 'Cuộc gọi nhỡ', g('translate(0,-120)', canNV_o('hien16', 100)) + chu(0, 60, 'Hiên', 64, DEN, 800, 'middle') + chu(0, 124, `gọi nhỡ (${1 + Math.floor(kep(u * 1.2, 0, .99) * 3)})`, 46, '#c8402c', 800, 'middle'));
const goi3 = { tayP: [57, -250], kP: [122, -152], vat: nghe9.vat };
const NOI_ = [[/phongN\('(\w+)'/, 'pho'], [/(bai16|cua16|SAU2)[\s\S]*dem: 1|COGAO/, 'dem'], [/bai16|SAU2|cua16/, 'pho'], [/dem: 0/, 'nha16'], [/HAI1|TOI2|VC6|KH5|BAN5|(khau16|nha16|NHA5)[\s\S]*dem: 1/, 'nha16d'], [/khau16|nha16|NHA5/, 'nha16'], [/show16|SHOW1/, 'congso'], [/kho16/, 'xuong'], [/sk16/, 'tiec'], [/hLang16|VIEN3|vien11/, 'vien16d']];
// cận cảnh: tay bé Gạo vuốt trên nệm ghế sau, phía trên là ô kính có nước mưa chảy
const soGhe = (t, u) => { const c = 'k' + (_id++), x = tron(1240, 760, em(kep(u * 1.25))) + 6 * Math.sin(t * 2); return quay(960, 540, 1.02 + .05 * u, R9 + '1340" fill="#18232f"/>' + `<clipPath id="${c}"><path d="M170,60Q190,20 260,20H1660Q1730,20 1750,60L1810,430Q1815,480 1760,480H160Q105,480 110,430z"/></clipPath><g clip-path="url(#${c})">` + R9 + '700" fill="#22364c"/>' + [...Array(9)].map((_, i) => `<circle cx="${(i * 260 - t * 70 % 260) + 60}" cy="${190 + 130 * ngau(i)}" r="${34 + 30 * ngau(i + 7)}" fill="${i % 3 ? '#ffd98a' : '#ff9a76'}" opacity=".32"/>`).join('') + [...Array(26)].map((_, i) => { const y = (ngau(i + 3) * 520 + t * (90 + 120 * ngau(i))) % 560 - 40, X = 130 + i * 66; return p(`M${X},${y - 90}q${8 * Math.sin(i)},50 0,90`, 'none', '#a9cbe0', 7, 'stroke-linecap="round" opacity=".55"') + `<circle cx="${X}" cy="${y}" r="9" fill="#cfe6f4" opacity=".8"/>`; }).join('') + '</g>' + p('M170,60Q190,20 260,20H1660Q1730,20 1750,60L1810,430Q1815,480 1760,480H160Q105,480 110,430z', 'none', L, 16) + p('M-200,600Q960,540 2120,600V1500H-200z', '#3d5272', L, 11) + p('M380,585L330,1300M960,570V1300M1540,585L1590,1300', 'none', '#2c3d58', 9) + p('M-200,640Q960,580 2120,640', 'none', '#5b7396', 7, 'stroke-dasharray="26 18"') + tayX(x, 780, 'gao16', { k: 1.05, r: 14 })) + gocToi; };
// ngõ vào xóm ban đêm: cổng có chữ XÓM NỢ, hai dãy nhà, đèn đường
const ngoXom3 = (t, u) => quay(960, 560, 1.03 + .1 * u, S_('#0f1b2c', '#2a3d52', [[-300, 640], [1500, 2300]].map(([a, b], s) => [0, 1, 2].map(i => { const w = 420 - i * 110, x = s ? b - 60 - i * 330 - w : a + i * 330, y = 250 + i * 110; return hop(x, y, w, 860 - y, ['#6f5a4a', '#4f6570', '#75604c'][i], 0, 10) + p(`M${x - 30},${y + 10}L${x + w / 2},${y - 110}L${x + w + 30},${y + 10}z`, ['#7a3f34', '#3d5668', '#7a3f34'][i], L, 10) + hop(x + w * .3, y + 90, w * .36, 120, i === 1 ? '#22303c' : '#f0c56a', 3, 9); }).join('')).join('') + p('M640,860H1280L1900,1700H20z', '#46525c', L, 9) + p('M-500,860H640L300,1330H-500zM1280,860H2500V1330H1620z', '#35424c', L, 9) + hop(470, 330, 60, 640, '#8d9aa0', 0, 11) + hop(1390, 330, 60, 640, '#8d9aa0', 0, 11) + hop(420, 200, 1080, 190, '#2f6f78', 14, 12) + chu(960, 338, 'XÓM NỢ', 124, '#ffe9b0', 800, 'middle') + sangLen(960, 470, 620, '#ffcf7e', .32))) + gocToi;
const CANH = [
[1, 'Mười một giờ', (t, u) => duong16(t, u, { dem: 1, mua: 1 })],
[1, 'Điện thoại của', (t, u) => xe16(t, u, { nhin: [.5, .4] }, { dem: 1, mua: 1, dt_: 2, dung: 1 })],
[1, 'Điểm đón đầu', (t, u) => cuoc16(t, u, { don: 'Đầu Xóm Nợ', den: 'Bệnh viện nhi', khach: 'Hiên', k: [1, H(t, 1, 'Điểm đến bệnh', .2), H(t, 1, 'Tên khách', .2)] })],
[1, 'Anh nhìn lại', (t, u) => TA('xe16d', t, u, { mi: 0, lo: .9, nhin: [.1, .5], mieng: .2 })],
[1, 'Rồi nhìn lại', (t, u) => soiChu6(t, u, 'điểm đón', 'Đầu Xóm Nợ')],
[1, 'Đó là xóm', (t, u) => ngoXom3(t, u)],
[1, 'Và Hiên là', (t, u) => TA('xe16d', t, u, { mi: 0, lo: 1.4, mieng: .5, nhin: [0, 0] }, { z: 1.5 })],
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Anh Thái vay')), 1],
[2, 'Anh Thái vay', (t, u) => luoi + chanDung('thai16', 560, 460, 210, { mieng: -.2 }) + chu(1290, 340, 'vay mua ô tô', 64, KEM, 700, 'middle') + chuTo('400 triệu', 1290, 530, 170, '#ffb8a6')],
[2, 'Mỗi ngày chạy', (t, u) => dongHo16(t, u, '300.000 đ', 'mỗi ngày, chạy hay không')],
[2, 'Vì thế anh', (t, u) => TAM6('xe16', t, u, { lo: .6, mieng: .1 })],
[2, 'Con gái anh', (t, u) => cua16(t, u, BAC6(960, t, {}, { mieng: -.2, nhin: [-.6, 0] }))],
[2, 'từ tháng ba', (t, u) => haiSo(t, 1, 'Bắt đầu chờ', 'tháng 3', H(t, 2, 'tới tận tháng', .2) || .01, 'Vẫn chờ', 'tháng 11', KEM, '#ffb8a6')],
// 2
[3, 'Mọi chuyện bắt', (t, u) => nha16(t, u, D('hien16', 660, t, { tayP: [150, -150], gP: 1 }, { xoay: .4, nhin: [.5, .5], lo: .7 }, 1.27, 1035) + G6(960, t, {}, { lo: .6, mieng: .3, mi: .4 }, .92, 1035))],
[3, 'Chị Hiên cho', (t, u) => GIUONG3(t, u, { mi: .6 }, {}, { tayP: [110, -90], gP: 1, vat: hop(96, -120, 60, 44, '#eef5f5', 8, 5) })],
[3, 'Mười giờ đêm', (t, u) => luoi + g(`translate(960,470) rotate(-90) scale(${1.3 + .05 * u})`, hop(-46, -330, 92, 560, '#fff', 46, 12) + `<circle cy="250" r="78" fill="#d8402c" stroke="${L}" stroke-width="12"/>` + hop(-18, tron(60, -210, kep(u * 1.6)), 36, 200 - tron(60, -210, kep(u * 1.6)), '#d8402c', 14)) + chuTo('gần 40°', 960, 800, 150, '#ffb8a6')],
[3, 'Nó nói mê', (t, u) => GO('nha16d', t, u, { mi: .9, lo: .8, mieng: .3, ...N_(t) }, { goc: 10 })],
[3, 'Nó bảo mẹ', (t, u) => bien16(t, u, '', { z: 1.2 }) + nhan('#8fa0c0', .8)],
[3, 'Chị Hiên gọi', (t, u) => omDt6(t, u, 'hien16')],
[3, 'Chuông đổ hết', (t, u) => HIE6('nha16d', t, u, { lo: 1.3, mieng: .5, nhin: [.3, 0] })],
[3, 'Chị gọi lần', (t, u) => dtVo(t, u)],
[3, 'Lúc ấy anh', (t, u) => xe16(t, u, { nhin: [.1, -.1] }, { dem: 1, sau: HAO3 })],
[3, 'Máy rung trong', (t, u) => TA('xe16d', t, u, { nhin: [.2, .7], lo: .4, mieng: .1 })],
[3, 'Anh nghĩ chắc', (t, u) => TA('xe16d', t, u, { nhin: [.3, -.2], mieng: 0, ...N_(t) }, { z: 1.46 })],
[3, 'Lát xong cuốc', (t, u) => xemDt6(t, u, 'thai16', ['Hiên', '3 cuộc gọi nhỡ'], { nen: 'dem' })],
[3, 'Xong cuốc ấy', (t, u) => TA('xe16d', t, u, { xoay: .3, nhin: [.5, -.2], mieng: .1 })],
// 3
[4, 'Ngoài trời mưa', (t, u) => cua16(t, u, '', { dem: 1, truoc: muaRoi14(t) })],
[4, 'Đêm mưa thế', (t, u) => cua16(t, u, xm9(420, 1030, .9, 0) + D('hien16', 960, t, { tayT: [-60, -90], tayP: [60, -90] }, { xoay: -.4, nhin: [-.6, .3], lo: 1, mieng: .3 }, 1.27, 1000), { dem: 1, truoc: muaRoi14(t) })],
[4, 'Chị Hiên mở', (t, u) => HIE6('nha16d', t, u, { nhin: [0, .7], lo: 1 }, { mau: '#8fdcf2', sl: .4 })],
[4, 'Chị bấm vào', (t, u) => app16(t, u, '22:46', 'Đặt xe', hop(-206, -240, 412, 110, '#fff', 16, 5) + chu(-180, -170, 'Từ: Đầu Xóm Nợ', 40, DEN, 700) + hop(-206, -110, 412, 110, '#fff', 16, 5) + chu(-180, -40, 'Đến: Bệnh viện nhi', 40, DEN, 700) + g(`scale(${1 - .05 * (u > .5 && u < .7)})`, nut(120, 'ĐẶT XE', '#1f8a4c')))],
[4, 'Đây là lần', (t, u) => HIE6('nha16d', t, u, { nhin: [0, .7], lo: .8, mieng: .1 }, { mau: '#8fdcf2', sl: .4, z: 1.48 })],
[4, 'Màn hình quay', (t, u) => app16(t, u, '22:47', 'Đang tìm xe', vongQuay(t, -40, 90) + chu(0, 160, 'Xin chờ một chút', 42, XAM, 700, 'middle'))],
[4, 'Tài xế của', (t, u) => datXe(t, u, 1)],
[4, 'Chị nhìn cái', (t, u) => HIE6('nha16d', t, u, { mi: 0, lo: 1.2, mieng: .3, nhin: [0, .6] }, { mau: '#8fdcf2', sl: .4 })],
[4, 'Nhìn cái biển', (t, u) => luoi + g(`translate(960,430) scale(${1 + .06 * u})`, hop(-480, -150, 960, 300, '#fff', 26, 16) + chu(0, 52, '51K · 407.18', 150, DEN, 800, 'middle'))],
[4, 'Cái biển số ấy', (t, u) => soNo6(t, u, [['Xe 407.18, tháng 9', '800.000', 1], ['Xe 407.18, tháng 10', '800.000', 1], ['Xe 407.18, tháng 11', '800.000', 1]], 'TIỀN GỬI XE')],
[4, 'Cả thành phố', (t, u) => luoi + [...Array(15)].map((_, i) => oto16(330 + (i % 5) * 315, 330 + Math.floor(i / 5) * 230, .3 * em(kep(u * 4 - i * .12)), 0, { m: MAU16[i % 7] })).join('')],
[4, 'Vậy mà cái', (t, u) => luoi + chanDung('thai16', 960, 430, 250, { mieng: -.1 }) + chuTo('đúng xe ấy', 960, 830, 110, '#ffd36a')],
[4, 'chỉ vì nó', (t, u) => luoi + p('M560,640H1360', 'none', '#ffd36a', 12, 'stroke-dasharray="30 24"') + oto16(420, 700, .62) + chanDung('hien16', 1500, 600, 130) + chuTo('gần nhất', 960, 380, 130, '#ffd36a')],
[4, 'Dưới góc màn', (t, u) => xemDt6(t, u, 'hien16', ['Còn 6 phút', 'HỦY CHUYẾN'], { nen: 'phong' })],
[4, 'Chị không bấm', (t, u) => HIE6('nha16d', t, u, { lo: .9, mieng: .2, nhin: [-.2, .1] }, { mau: '#8fdcf2', sl: .4, z: 1.48 })],
// 4
[5, 'Chiếc xe dừng', (t, u) => duong16(t, u, { dem: 1, mua: 1, x0: 300, x1: 960, chay: u < .7 })],
[5, 'Anh Thái lao', (t, u) => duong16(t, u, { dem: 1, mua: 1, x0: 620, x1: 620, chay: 0, ng: 0, truoc: DIBO('thai16', 1080 + 340 * u, t * 1.6, {}, { lo: 1.2, mieng: .4 }, 1.3, 1040) })],
[5, 'Anh hỏi con', (t, u) => TA('xe16d', t, u, { mi: 0, lo: 1.5, mieng: .5, ...N_(t) })],
[5, 'Chị Hiên nói', (t, u) => HIE6('xe16d', t, u, { lo: 1, mieng: .3 })],
[5, 'Bốn mươi độ', (t, u) => HIE6('xe16d', t, u, { lo: 1.1, mieng: .3, ...N_(t) }, { z: 1.5 })],
[5, 'Chị mở cửa', (t, u) => gheSau16(t, u)],
[5, 'Trong xe chỉ', (t, u) => xe16(t, u, { lo: 1.2, mieng: .4 }, { dem: 1, mua: 1, dt_: 2, sau: [['hien16', 1230, .78, { nhin: [0, .7], lo: 1 }]] })],
[5, 'Đi được một', (t, u) => gheSau16(t, u, {}, { mi: .35, lo: .4 }, { z: 1.4, x: 1040, y: 800 })],
[5, 'Con bé sờ', (t, u) => soGhe(t, u)],
[5, 'rồi thì thào', (t, u) => GO('xe16d', t, u, { mi: .4, mieng: -.1 }, { goc: 8 })],
[5, 'Con được đi', (t, u) => GO('xe16d', t, u, { mi: .3, mieng: -.4, ...N_(t) }, { goc: 8, z: 1.48 })],
[5, 'Anh Thái cầm', (t, u) => TA('xe16d', t, u, { lo: 1.5, mieng: .7, nhin: [0, -.1], mi: .3 })],
[5, 'Đường phía trước', (t, u) => `<g filter="url(#mo)">` + duong16(t, u, { dem: 1, mua: 1, z: 1 }) + '</g>' + g(`rotate(${-60 + 60 * (1 + Math.sin(t * 4))} 960 1200)`, p('M960,1200V260', 'none', L, 30))],
[5, 'Con bé lại', (t, u) => luoi + chanDung('gao16', 560, 470, 230, { lo: .3, mi: .4, mieng: -.4 }) + chuTo('“Xe bố êm thật”', 1310, 510, 100, '#ffd36a')],
// 5
[6, 'Bác sĩ khám', (t, u) => VIEN3(t, u, D('somi', 560, t, { tayP: [120, -90], gP: 1 }, { xoay: .4, nhin: [.5, .4], ...N_(t) }, 1.34, 1035))],
[6, 'Phải truyền nước', (t, u) => luoi + g(`translate(960,470) scale(${1.25 + .08 * u})`, p('M0,-400V-300', 'none', L, 16) + hop(-110, -300, 220, 330, '#dff0f2', 40, 14) + hop(-94, -160 + 60 * u, 188, 174 - 60 * u, '#8fc7dc', 24) + p('M0,30V110', 'none', L, 22) + hop(-26, 100, 52, 110, '#eef7f8', 20, 10) + `<circle cx="0" cy="${120 + 70 * ((t * .9) % 1)}" r="9" fill="#5aa7c4"/>` + p('M0,210Q0,330 160,400', 'none', L, 12))],
[6, 'Con bé ngủ', (t, u) => GIUONG1(t, u, 'gao16', { mi: 1, mieng: 0 })],
[6, 'Hai vợ chồng', (t, u) => hLang16(t, u)],
[6, 'Đúng lúc ấy', (t, u) => cuoc16(t, u, { gio: '00:36', don: 'Cổng bệnh viện', den: 'Sân bay', tien_: '380.000 đ', k: [1, 1, 1, H(t, 6, 'Ba trăm tám', .2)] })],
[6, 'Hôm nay anh', (t, u) => bang9([['Hôm nay được', '600.000 đ', 1], ['Cần cho đủ', '700.000 đ', H(t, 6, 'Còn thiếu một', .2)], ['Còn thiếu', '100.000 đ', H(t, 6, 'Còn thiếu một', .3), '#ffb8a6']], 280)],
[6, 'Anh nhìn cái', (t, u) => QV(t, u, 'phongtoi', 'thai16', 'hien16', { lo: .8, mieng: .1, nhin: [-.5, .3] })],
[6, 'rồi nhìn vợ', (t, u) => TAM6('vien16d', t, u, { nhin: [.6, 0], lo: .9, mieng: .2 })],
[6, 'Anh nói nhỏ', (t, u) => TAM6('vien16d', t, u, { nhin: [.4, .1], lo: .8, ...N_(t) }, { z: 1.48 })],
[6, 'Chị Hiên không', (t, u) => HIE6('vien16d', t, u, { lo: .8, mieng: .2, nhin: [-.1, .4] })],
[6, 'Từ sân bay', (t, u) => cau16(t, u, { sang: 0 })],
[6, 'Bốn mươi phút của', (t, u) => haiSo(t, 1, 'Anh hẹn', '40 phút', H(t, 6, 'thành ba tiếng', .2) || .01, 'Anh đi', '3 tiếng', KEM, '#ffb8a6')],
[6, 'Lúc hai giờ', (t, u) => VIEN3(t, u, D('hien16', 540, t, {}, { xoay: .4, nhin: [.5, .4], lo: .8 }, 1.27, 1035), { d: { mi: .1, lo: .5 } })],
[6, 'Bố đâu rồi', (t, u) => luoi + chanDung('gao16', 560, 470, 230, { lo: .6, mieng: .2 }) + chuTo('“Bố đâu rồi mẹ?”', 1310, 510, 100, '#ffd36a')],
[6, 'Chị bảo bố', (t, u) => HIE6('vien16d', t, u, { lo: .8, mieng: -.2, nhin: [-.3, .3], ...N_(t) }, { z: 1.48 })],
// 6
[7, 'Gần bốn giờ', (t, u) => hLang(t, u, DIBO('thai16m', 400 + 420 * u, t, { tayP: [70, -60], gP: -1, vat: g('translate(80,-40) scale(.5)', hop(-70, -80, 140, 110, '#eef5f5', 14, 9) + p('M-60,-80Q0,-150 60,-80', 'none', L, 9)) }, {}, 1.32, 1035))],
[7, 'Hai mẹ con', (t, u) => VIEN3(t, u, '', { z: 1.25, x: 1000, y: 740 }).replace(/<g transform="translate\(-215,-44\)/, m => g('translate(-212,-122) rotate(-90) scale(.42)', dauNV('hien16', { mi: 1, lo: .5, mieng: .2 })) + m)],
[7, 'Anh ngồi xuống', (t, u) => TAM6('vien16d', t, u, { nhin: [0, .7], lo: .7, mieng: .1 }, { mau: '#8fdcf2', sl: .4 })],
[7, 'Trong danh sách', (t, u) => app16(t, u, '03:50', 'Lịch sử cuốc xe', [['Đầu xóm → BV nhi', '23:04', 1]].map(([a, b], i) => hop(-206, -250, 412, 130, '#fff3d6', 14, 5) + chu(-184, -196, a, 38, DEN, 800) + chu(-184, -146, b, 34, XAM, 700)).join('') + lan_(H(t, 7, 'Khách trả tám', .2), chu(-190, -30, 'Khách trả', 40, XAM, 700) + chu(196, 26, '80.000 đ', 62, DEN, 800, 'end')) + lan_(H(t, 7, 'Anh nhận năm', .2), chu(-190, 130, 'Anh nhận', 40, XAM, 700) + chu(196, 186, '52.000 đ', 62, '#1f8a4c', 800, 'end')), { z: 1.16 })],
[7, 'Vợ anh trả', (t, u) => TAM6('vien16d', t, u, { lo: 1.1, mieng: .4, nhin: [.2, .3] })],
[7, 'Và người ta', (t, u) => haiSo(t, 1, 'Vợ trả', '80.000 đ', 1, 'Chồng nhận', '52.000 đ') + lan_(H(t, 7, 'hai mươi tám', .2), chuTo('mất 28.000 đ', 960, 760, 110, '#ffb8a6'))],
[7, 'Dưới con số', (t, u) => danhGia(t, u, 5 * kep(u * 1.8))],
[7, 'Bên cạnh còn', (t, u) => TAM6('vien16d', t, u, { lo: .7, mieng: .1, nhin: [0, .6] }, { mau: '#8fdcf2', sl: .4, z: 1.48 })],
[7, 'Khách tên Hiên', (t, u) => hLang16(t, u, {}, { nhin: [0, .7], lo: 1 }, { ta: 0, z: 1.2, y: 640 })],
[7, 'Tài xế lái', (t, u) => danhGia(t, u, 5, [['Tài xế lái rất êm.', 1], ['Nhưng không ở lại.', H(t, 7, 'Nhưng không ở', .3)]])],
];
const TAP = taoTap({ so: 3, ten: 'Khách tên Hiên', tenTap: 'NGHỈ LÀ LỖ · TẬP 3', moTen: 'Anh Thái', CANH, ket: ['HẾT TẬP 3', 'TẬP 4: HAI GIÂY'], GHEP2: ['mười một giờ', 'điện thoại', 'bệnh viện nhi', 'bệnh viện', 'điểm đón', 'điểm đến', 'tên khách', 'bốn trăm triệu', 'ba trăm nghìn', 'con gái', 'tháng ba', 'tháng mười một', 'uống thuốc', 'lau người', 'bốn mươi độ', 'nói mê', 'sóng to', 'khách say', 'vành đai', 'túi quần', 'xe máy', 'ứng dụng', 'màn hình', 'tài xế', 'biển số', 'thuộc lòng', 'tiền gửi xe', 'gần nhất', 'hủy chuyến', 'đầu ngõ', 'đèn pha', 'màn mưa', 'cầm ô', 'cửa sau', 'chỗ của khách', 'gạt nước', 'cửa kính', 'thì thào', 'xe của bố', 'vô lăng', 'viêm họng', 'truyền nước', 'hành lang', 'ghế nhựa', 'sân bay', 'ba tiếng', 'mua cháo', 'hộp cháo', 'giường hẹp', 'danh sách', 'năm ngôi sao', 'nhận xét', 'chị Hiên', 'anh Thái', 'vợ chồng', 'mẹ con', 'bốn mươi phút'] });
const TIENG = [];
const khung = TAP.khung, HET = TAP.HET;
