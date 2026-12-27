// Trận sau, tập 3: Phút bù giờ. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const chayCT = (t, u, d = {}) => congTrinh(t, u, DIBO('phu', tron(520, 1250, u), t * 1.7, { tayP: [18, -104], gP: -1, tayT: [-18, -92], gT: 1, vat: phongBiT(6, -112, .5, -8) }, { mu: '', lo: 1, mieng: .5, ...d }, 1.35, 1030), { z: 1.1 });
const bangK = (t, L_) => luoi + L_.map(([a, b, k, m = '#ffb8a6'], i) => lan_(k, hop(400, 170 + i * 170, 1120, 136, '#143240', 24, 8) + chu(460, 262 + i * 170, a, 62, KEM, 700) + chu(1460, 264 + i * 170, b, 76, m, 800, 'end'))).join('');
const cuaPhongTho = (t, u, d = {}, dk = {}, vat = '') => phongTho(t, u, hop(1180, 60, 420, 800, '#cfe0d8', 4, 12) + D('khoa', 1390, t, { tayT: [-120, -120], gT: 1, vat: vat || phongBiT(-130, -126, .34, 5) }, { xoay: -.4, nhin: [-.6, .1], lo: .4, mieng: -.1, ...dk }, 1.2, 1000) + D('phu', 830, t, { tayP: [80, -84], gP: -1 }, { xoay: .4, nhin: [.6, .1], lo: .5, mieng: .1, ...d }, 1.22, 1010), { z: 1.12, x: 1080 });
const namTho = (t, u, nd = '', ngay = 0) => phongTho(t, u, ngoi('baytho', 420, t, { dau: { lo: 0, mieng: -.6, xoay: .2, nhin: [.3, .1] } }) + ngoi('haitho', 940, t, { tayP: [70, -120], gP: -1, vat: g('translate(86,-140) rotate(6)', hop(-26, -44, 52, 88, '#1b2a33', 7, 5) + hop(-20, -36, 40, 72, '#bfe0ee', 4)), dau: { lo: .3, mieng: .1, nhin: [.3, .5] } }) + ngoi('tu', 1480, t, { dau: { lo: .2, mieng: 0, xoay: -.2, nhin: [-.3, .1] } }) + nd, { z: 1.1, ngay });
const vongAi = (t, u, ai, ten, them) => luoi + chanDung(ai, 500, 440, 210, { mieng: -.4 }, ten) + them;
const nhan5 = (x, y, s) => g(`translate(${x},${y}) scale(${s})`, '<circle r="90" fill="none" stroke="' + L + '" stroke-width="40"/><circle r="90" fill="none" stroke="#e9bf55" stroke-width="24"/>' + p('M-34,-128L0,-166L34,-128L0,-88z', '#dff4fa', L, 9));
const xemBong = (t, u, o = {}) => quanLong(t, u, NGHE('tu', 330, t, {}, { xoay: .5, nhin: [.7, .1], lo: .4, mieng: .2, ...(o.tu || {}) }) + NGHE('phu', 760, t + 1, { ...(o.pT || {}) }, { lo: 1, mieng: .4, nham: .02, ...(o.phu || {}) }) + NGHE('haitho', 1170, t + 2, { ...(o.kT || {}) }, { lo: .3, mieng: -.1, ...(o.hai || {}) }) + NGHE('baytho', 1570, t + 3, { ...(o.kT || {}) }, { lo: .1, mieng: -.6, ...(o.bay || {}) }), { ts: '0 – 0', ph: 45, z: 1.05, ...(o.q || {}) });
// phạt xa: bóng tới, đập lưng, lăn qua vạch
const banThang = (t, u) => '<rect width="1920" height="1080" fill="#4a9a55"/>' + quay(960, 540, 1.02 + .08 * u, [0, 1, 2, 3, 4, 5].map(i => `<rect x="${-100 + i * 400}" y="-100" width="200" height="1300" fill="#3f8a4a"/>`).join('') + p('M1500,120V800', 'none', '#f3f7ef', 16) + p('M1500,120H1800V800H1500', 'none', L, 26) + p('M1500,120H1800V800H1500', 'none', '#f3f7ef', 14) + [...Array(7)].map((_, i) => p(`M${1540 + i * 42},126V794`, 'none', '#dfe9dc', 4)).join('') + [...Array(12)].map((_, i) => p(`M1506,${170 + i * 54}H1796`, 'none', '#dfe9dc', 4)).join('') + g('translate(900,560) scale(2.3)', `<ellipse cy="60" rx="50" ry="14" fill="#000" opacity=".25"/>` + hop(-34, -30, 68, 84, '#f1f3ee', 16, 8) + `<circle cy="-54" r="27" fill="#c98e63" stroke="${L}" stroke-width="8"/>`) + (() => { const k = kep(u * 1.25), x = k < .45 ? tron(150, 830, k / .45) : tron(830, 1620, (k - .45) / .55), y = k < .45 ? tron(260, 520, k / .45) : tron(520, 700, (k - .45) / .55); return quaBong(x, y, 52); })()) + gocToi;
const oPhut = (t, u, s, phu = '') => luoi + `<circle cx="960" cy="450" r="260" fill="#10222c" stroke="#ffd36a" stroke-width="14"/>` + chuTo(s, 960, 530, 210, '#ffd36a') + (phu ? chu(960, 820, phu, 66, KEM, 700, 'middle') : '');
Object.assign(NV, { cauthu: { ...NV.tho, da: '#c9966c', da2: '#8f6249', toc: '#2a211c', ao: '#eef0ea', ao2: '#b9bfb9', quan: '#33507a' } });
const DOI_ = [[/^(Nợ Long|Phú thở ra|Trước anh nợ|Nhỡ Long|Nhỡ công|Anh ta bảo$)/, 'hem15']];
const DEM_ = /^(Tối thứ sáu$|Phú bảo đủ|Đấy là lần|Phú nghĩ tới|Phú muốn nói|Nhưng anh nghĩ)/;
const CANH = [
// 1
[1, 'Bảy giờ kém', (t, u) => chayCT(t, u)],
[1, 'Trong đó là', (t, u) => luoi + ['tu', 'baytho', 'haitho'].map((a, i) => chanDung(a, 300 + i * 270, 440, 110, { mieng: -.1 }, TENN[a])).join('') + chu(1390, 330, 'trong phong bì', 60, KEM, 700, 'middle') + chuTo('36 triệu', 1390, 510, 170, '#8fd6a8')],
[1, 'Nhưng mười phút', (t, u) => banGo('#8f6a45', '#775637') + phongBi(600, 500, 1.4, 1) + chu(1330, 340, 'mười phút trước', 60, KEM, 700, 'middle') + chuTo('thiếu 14 triệu', 1390, 490, 104, '#ffb8a6') + gocToi],
[1, 'Và suốt hai', (t, u) => PH('congtrinh', t, u, { mu: '', lo: 1.1, mieng: .3, nham: .02, nhin: [-.3, .1] }, { z: 1.44 })],
[1, 'Ai nhìn vào', (t, u) => congTrinh(t, u, THO('tu', 420, t, {}, { lo: .2 }) + THO('baytho', 800, t + 1, {}, { mieng: -.7 }) + THO('haitho', 1120, t + 2, {}, { mieng: -.7 }) + THO('phu', 1480, t + 3, {}, { mu: '', mieng: -.5, lo: .4 }), { z: 1.08 })],
[1, 'Sau này anh', (t, u) => PD(t, u, { lo: .8, mieng: .2, nhin: [0, .3] }, { z: 1.46 })],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Phú là tổ')), 1],
[2, 'Phú là tổ', (t, u) => luoi + chanDung('phu', 560, 500, 200, { lo: 1, mieng: .3 }, 'Phú') + lan_(noi(u, .2, .35), chu(1280, 400, 'nợ cá độ', 62, KEM, 700, 'middle') + chuTo('14 triệu', 1280, 580, 170, '#ffb8a6'))],
[2, 'Tối thứ sáu', (t, u) => chieu(t, u, phongBi(600, 560, 1.3, 1) + xap(1060, 700, 13) + chuTo('14 triệu', 1330, 330, 140, '#ffd36a'))],
[2, 'Sáng thứ hai', (t, u) => congTrinh(t, u, baThoCho(t), { z: 1.1 })],
// 2
[3, 'Tối thứ sáu', (t, u) => TU('trotho', t, u, { lo: .2, mieng: .1, noi: .5 * tieng_(t), nhin: [.3, .3] }, { x: 860, z: 1.44 })],
[3, 'Phú bảo đủ', (t, u) => PH('trotho', t, u, { lo: 1, mieng: -.1, nham: .05, noi: .4 * dang(t, 3, 'Phú bảo đủ', 'Đấy là lần'), nhin: [-.5, .3] }, { x: 1040, z: 1.46 })],
[3, 'Sáng thứ bảy', (t, u) => quanSang(t, u, D('phu', 700, t, { tayP: [130, -120], gP: -1, vat: g('translate(145,-130) scale(.4)', xap(0, 0, 5, M5, '', 1)) }, { xoay: .4, nhin: [.6, .2], lo: .7, mieng: .1 }, 1.22, 1010) + D('long', 1230, t, { tayT: [-90, -110], gT: 1 }, { xoay: -.4, nhin: [-.6, .2], mieng: -.7 }, 1.22, 1010), { z: 1.14 })],
[3, 'Long gạch hết', (t, u) => soLong(t, u, 'Phú', [['còn nợ', '14.000.000', 1]], { but: [tron(480, 1400, em(kep(u * 1.7))), 440] }) + g('rotate(-1.4 960 470)', p(`M440,384H${440 + 1040 * em(kep(u * 1.7))}`, 'none', '#d3392c', 11, 'stroke-linecap="round"'))],
[3, 'lật sang trang', (t, u) => soLong(t, u, 'Phú', [], { k: noi(u, .25, .7), but: [tron(560, 830, noi(u, .25, .7)), 330] })],
[3, 'Nợ Long thế', (t, u) => PH('quannuoc', t, u, { lo: .2, mieng: -.4, nhin: [.2, -.2] }, { z: 1.42 })],
[3, 'Anh chỉ đổi', (t, u) => luoi + chanDung('phu', 960, 440, 170, { lo: 1, mieng: .3 }, 'Phú') + g('', chanDung('long', 330, 440, 140, { mieng: -.8 }, 'Long'), `opacity="${1 - .7 * noi(u, .2, .45)}"`) + p('M770,440H500m40,-40l-42,40l42,40', 'none', '#8fa7b3', 11, `opacity="${1 - .8 * noi(u, .2, .45)}"`) + lan_(noi(u, .35, .55), p('M1150,440H1330m-40,-40l42,40l-42,40', 'none', '#ffb8a6', 13) + [['tu', 'Anh Tư'], ['baytho', 'Bảy'], ['haitho', 'Hải']].map(([a, n], i) => chanDung(a, 1510, 200 + i * 245, 96, { mieng: -.2 }, n)).join(''))],
[3, 'Trước anh nợ', (t, u) => LO_(t, u, { mieng: -.8 }, { z: 1.42 })],
[3, 'Giờ anh nợ', (t, u) => namTho(t, u)],
[3, 'Mà ba người', (t, u) => PH('trotho', t, u, { lo: 1, mieng: .3, nhin: [-.5, .2] }, { x: 1040, z: 1.44 })],
// 3
[4, 'Trưa hôm đó', (t, u) => cuaPhongTho(t, u)],
[4, 'Khoa đưa một', (t, u) => banGo('#8f6a45', '#775637') + phongBiT(620, 470, 1.5, -4) + chuTo('450 nghìn', 1300, 400, 140, '#8fd6a8') + lan_(H(t, 4, 'Trừ cả tháng', .3), chu(1300, 540, 'còn 9,1 triệu', 72, KEM, 700, 'middle')) + gocToi],
[4, 'Hồi mùa hè', (t, u) => mat('khoa', 'quan', t, u, { lo: -.1, mieng: -.9, nhin: [.2, 0] }, { z: 1.38 }) + nhan('#ffe9bd', .5)],
[4, 'Giờ cậu gầy', (t, u) => mat('khoa', 'trotho', t, u, { lo: .6, mieng: 0, nham: .3, nhin: [0, .2] }, { z: 1.4 })],
[4, 'Ban ngày sửa', (t, u) => banGo('#4d5b63', '#3f4c54') + hop(560, 250, 380, 560, '#1b2a33', 40, 12) + hop(590, 300, 320, 440, '#5f8fa0', 10, 6) + hop(620, 330, 130, 110, '#2f7a54', 8, 6) + hop(780, 330, 100, 180, '#c9a24a', 8, 6) + p('M620,560H880M620,600H800', 'none', '#b9d6de', 8) + g(`translate(${1010 + 26 * Math.sin(t * 4)},${430 + 12 * Math.sin(t * 5)}) rotate(28)`, hop(0, -18, 420, 36, '#c2503f', 16, 8) + hop(-90, -8, 92, 16, '#cfd8da', 2, 6)) + nhan('#dff0ff') + gocToi],
[4, 'Phú hỏi trả', (t, u) => PH('trotho', t, u, { lo: .3, mieng: 0, noi: .5 * tieng_(t), nhin: [.4, 0] }, { x: 860, z: 1.44 })],
[4, 'Khoa đáp gần', (t, u) => mat('khoa', 'trotho', t, u, { lo: .3, mieng: -.4, noi: .5 * tieng_(t), nhin: [-.3, 0] }, { x: 1040, z: 1.46 })],
[4, 'Phú cầm bốn', (t, u) => haiSo(t, 1, 'Khoa trả một tháng', '450 nghìn', noi(u, .2, .35), 'Phú làm một ngày', '450 nghìn', '#8fd6a8', '#ffd36a')],
[4, 'Anh nghĩ trả', (t, u) => PH('trotho', t, u, { lo: .2, mieng: .2, nhin: [.3, .4] }, { z: 1.46 })],
[4, 'Anh không để', (t, u) => PD(t, u, { lo: 1, mieng: .2, nham: .02 }, { z: 1.44 })],
// 4
[5, 'Chiều Hải nằm', (t, u) => namTho(t, u, '', 1)],
[5, 'Mẹ Hải mổ', (t, u) => vongAi(t, u, 'haitho', 'Hải', g('translate(1300,430)', hop(-250, -190, 500, 380, '#f1f3ee', 22, 10) + p('M-44,-150h88v106h106v88h-106v106h-88v-106h-106v-88h106z', '#d9483c', L, 9)) + chu(1300, 730, 'viện phí của mẹ', 68, KEM, 700, 'middle'))],
[5, 'Bảy thì sang', (t, u) => vongAi(t, u, 'baytho', 'Bảy', nhan5(1300, 470, 1.6) + chu(1300, 780, 'tháng giêng cưới', 68, KEM, 700, 'middle'))],
[5, 'Còn anh Tư', (t, u) => vongAi(t, u, 'tu', 'Anh Tư', g('translate(1300,430) scale(1.5)', p('M-180,-30L0,-110L180,-30L0,50z', '#23405a', L, 8) + p('M-100,10V90Q0,140 100,90V10', '#2f5577', L, 8) + p('M150,-20V80', 'none', '#ffd36a', 9) + `<circle cx="150" cy="92" r="15" fill="#ffd36a" stroke="${L}" stroke-width="6"/>`) + chu(1300, 730, 'con gái học năm cuối', 68, KEM, 700, 'middle'))],
[5, 'Mười hai triệu', (t, u) => bangK(t, [['Hải', '12 triệu', 1, '#ffd36a'], ['Bảy', '12 triệu', noi(u, .1, .2), '#ffd36a'], ['Anh Tư', '12 triệu', noi(u, .2, .3), '#ffd36a']])],
[5, 'Hải quay sang', (t, u) => mat('haitho', 'trotho', t, u, { lo: .5, mieng: 0, noi: .5 * tieng_(t), nhin: [.4, 0] }, { x: 860, z: 1.44 })],
[5, 'Phú bảo bảy', (t, u) => PH('trotho', t, u, { lo: .8, mieng: 0, noi: .4 * dang(t, 5, 'bảy giờ như', 'Nói xong'), nhin: [-.5, .3] }, { x: 1040, z: 1.46 })],
[5, 'Nói xong anh', (t, u) => quay(960, 600, 1.08 + .06 * u, '<rect x="-400" y="-400" width="2800" height="2000" fill="#8fa5a5"/>' + [...Array(14)].map((_, i) => p(`M${-300 + i * 180},-400V1500M-400,${-200 + i * 130}H2400`, 'none', '#7d9494', 6)).join('') + p('M1290,-100V380H1110V440', 'none', L, 40) + p('M1290,-100V380H1110V440', 'none', '#b9c4c8', 24) + p(`M1110,450V900`, 'none', '#cfeaf2', 34, 'opacity=".85"') + p(`M1100,450V900M1120,450V900`, 'none', '#fff', 5, `stroke-dasharray="40 30" stroke-dashoffset="${-t * 400}"`) + D('phu', 900, t, { tayT: [40, -190 + 8 * Math.sin(t * 5)], tayP: [90, -190 + 8 * Math.sin(t * 5)], gT: 1, gP: -1 }, { lo: 1, mieng: .3, nham: .9, mohoi: 1, nhin: [.2, .5] }, 1.6, 1200)) + nhan('#dff0f4') + gocToi],
// 5
[6, 'Tối thứ bảy', (t, u) => quanLong(t, u, longBan3(t) + D('phu', 680, t, {}, { xoay: .4, nhin: [.6, 0], lo: .8, mieng: 0, noi: .4 * tieng_(t) }, 1.2, 1010), { ts: '0 – 0', ph: 1, z: 1.12 })],
[6, 'Mười bốn triệu', (t, u) => soLong(t, u, 'Phú', [['tối nay', '14.000.000', noi(u, .3, .6), '#a33c2c']], { but: [900, 780] })],
[6, 'Long dừng bút', (t, u) => LO_(t, u, { lo: .2, mieng: .2, nham: .05, nhin: [-.3, 0] }, { z: 1.46 })],
[6, 'Bốn anh em', (t, u) => xemBong(t, u, { q: { ph: 14 } })],
[6, 'Anh Tư không', (t, u) => TU('quannuoc', t, u, { xoay: .5, lo: .5, mieng: .2, nhin: [.8, .1] }, { x: 860, z: 1.44 })],
[6, 'Thua trận này', (t, u) => bangK(t, [['Nợ Long', '14 triệu', 1], ['Nợ tổ', '14 triệu', H(t, 6, 'nợ tổ mười', .3)], ['Cộng lại', '28 triệu', H(t, 6, 'Phú tính rồi', .3)]])],
[6, 'Anh tính cả', (t, u) => quay(960, 640, 1.08 + .05 * u, '<rect x="-400" y="-400" width="2800" height="1300" fill="#14203a"/>' + [...Array(24)].map((_, i) => `<circle cx="${ngau(i) * 1920}" cy="${ngau(i + 7) * 400}" r="4" fill="#cdd9ee"/>`).join('') + p('M-400,850H2400V1500H-400z', '#2b3038', L, 8) + g(`translate(${tron(1500, 900, u)},840)`, hop(-430, -330, 860, 290, '#7a5a8f', 30, 11) + [0, 1, 2, 3, 4].map(i => hop(-380 + i * 145, -290, 118, 110, '#ffe39a', 10, 7)).join('') + hop(330, -290, 84, 200, '#bfe0ee', 10, 7) + [-260, 250].map(a => `<circle cx="${a}" cy="-30" r="62" fill="#20272d" stroke="${L}" stroke-width="10"/><circle cx="${a}" cy="-30" r="24" fill="#8b9aa0"/>`).join(''))) + gocToi],
[6, 'Hết hiệp một', (t, u) => tvTo(t, u, { ts: '0 – 0', ph: 45 })],
[6, 'Phút bảy mươi', (t, u) => '<rect width="1920" height="1080" fill="#4a9a55"/>' + quay(960, 540, 1.04 + .06 * u, [0, 1, 2, 3, 4].map(i => `<rect x="${i * 400}" y="-100" width="200" height="1300" fill="#3f8a4a"/>`).join('') + p('M1250,-100V900', 'none', L, 60) + p('M1250,-100V900', 'none', '#f3f7ef', 42) + (() => { const k = kep(u * 2.4), k2 = kep((u - .42) * 2); return quaBong(k < 1 ? tron(200, 1165, k) : tron(1165, 420, k2), k < 1 ? tron(820, 430, k) : tron(430, 900, k2), 66); })()) + gocToi],
[6, 'Hải kêu lên', (t, u) => mat('haitho', 'quannuoc', t, u, { lo: .8, mieng: .1, noi: .7 * tieng_(t), nhin: [.4, -.1] }, { x: 860, z: 1.44 })],
[6, 'Phú không kêu', (t, u) => PH('quannuoc', t, u, { lo: 1.3, mieng: .5, nham: 0, mohoi: 1, nhin: [0, -.1] }, { z: 1.48 })],
[6, 'Phút chín mươi', (t, u) => tvTo(t, u, { ts: '0 – 0', ph: 90 })],
[6, 'Hòa là anh', (t, u) => luoi + chuTo('HÒA = THUA', 960, 540, 200 + 16 * u, '#ffb8a6')],
// 6
[7, 'Trọng tài cho', (t, u) => oPhut(t, u, '+4\'', 'bù giờ')],
[7, 'Phút thứ nhất', (t, u) => tvTo(t, u, { ts: '0 – 0', ph: 91 })],
[7, 'Phút thứ hai', (t, u) => '<rect width="1920" height="1080" fill="#3f8a4a"/>' + quay(960, 560, 1.06 + .05 * u, g('translate(960,640) rotate(82) scale(1.3)', nguoi('cauthu', { tayT: [-70, -60], tayP: [60, -150], gP: 1, dau: { nham: .9, mi: .9, lo: 1.2, mieng: .6 } })) + `<circle cx="1420" cy="800" r="0"/>` + quaBong(380, 800, 54)) + gocToi],
[7, 'Phú nghĩ tới', (t, u) => mat('haitho', 'trotho', t, u, { lo: 1.3, mieng: .5, nhin: [0, .1] }, { z: 1.44 }) + '<rect width="1920" height="1080" fill="#0d1a2e" opacity=".35"/>'],
[7, 'Phút thứ ba', (t, u) => banThang(t, u)],
[7, 'Cả quán gào', (t, u) => tvTo(t, u, { ts: '1 – 0', ph: 93, vao: 1 })],
[7, 'Bảy ôm lấy', (t, u) => quanLong(t, u, g('translate(560,960)', '') + D('baytho', 1130, t, { tayP: [150, -170], gP: -1, tayT: [-130, -300 + 8 * Math.sin(t * 6)], gT: -1 }, { xoay: .3, mieng: -1, lo: -.3 }, 1.15, 1000) + D('haitho', 1370, t, { tayP: [130, -300 + 8 * Math.sin(t * 6)], gP: 1, tayT: [-120, -160], gT: 1 }, { xoay: -.3, mieng: -1, lo: -.3 }, 1.15, 1000) + NGHE('phu', 560, t, { tayT: [-14, -232 + 3 * Math.sin(t * 11)], tayP: [14, -232 + 3 * Math.sin(t * 11)], gT: 1, gP: -1 }, { mi: 1, lo: 1 }, 1.25, 960), { ts: '1 – 0', ph: 93, z: 1.1 })],
[7, 'Bảy cười bảo', (t, u) => mat('baytho', 'quannuoc', t, u, { lo: -.2, mieng: -.9, noi: .6 * tieng_(t), nhin: [-.4, 0] }, { x: 1040, z: 1.42 })],
[7, 'Chỉ có anh', (t, u) => TU('quannuoc', t, u, { lo: .5, mieng: .2, xoay: .3, noi: .4 * dang(t, 7, 'mày để bao', 'Phú lau'), nhin: [.6, .1] }, { x: 860, z: 1.48 })],
[7, 'Phú lau mặt', (t, u) => PH('quannuoc', t, u, { lo: .9, mieng: -.2, noi: .4 * dang(t, 7, 'có hai trăm', ''), nhin: [-.5, .1] }, { x: 1040, z: 1.46 })],
// 7
[8, 'Nhưng thắng rồi', (t, u) => luoi + chanDung('phu', 470, 440, 190, { lo: .8, mieng: .2 }, 'Phú') + chuTo('+14 triệu', 1250, 440, 170, '#8fd6a8') + lan_(H(t, 8, 'sáng thứ hai', .3), chu(1250, 590, 'thứ hai mới đưa', 76, '#ffb8a6', 700, 'middle'))],
[8, 'Cả ngày chủ', (t, u) => phoDung(t, 5200 + 50 * t, GIO.ngay, DIBO('phu', 940, t, {}, { lo: .8, mieng: .2, xoay: -.5, nhin: [-.7, 0] }, 1.2, 985), u, 1.14)],
[8, 'Nhỡ Long đóng', (t, u) => PH('quannuoc', t, u, { lo: 1.2, mieng: .4, nham: .02, nhin: [.5 * Math.sin(t * 1.4), 0] }, { z: 1.46 })],
[8, 'Lần nào thấy', (t, u) => quanSang(t, u, longBan3(t, 960), { z: 1.06 })],
[8, 'Tối Hạnh gọi', (t, u) => HA(t, u, { lo: -.1, mieng: -.7, noi: .5 * dang(t, 8, 'em may đủ', 'Rồi chị'), nhin: [0, 0] }, { x: 860, z: 1.42 })],
[8, 'Rồi chị bảo', (t, u) => HA(t, u, { lo: .7, mieng: .1, noi: .5 * tieng_(t), nhin: [.2, .1] }, { x: 1000, z: 1.5 })],
[8, 'Phú muốn nói', (t, u) => PH('trotho', t, u, { lo: 1.1, mieng: .1 + .3 * dang(t, 8, 'Anh mở miệng', 'Nhưng anh'), nhin: [0, .3] }, { z: 1.46 })],
[8, 'Anh chỉ bảo', (t, u) => man(t, 'toi', goiVideo5('Hạnh', '21:30'), { z: 1.14 + .05 * u })],
// 8
[9, 'Sáng thứ hai', (t, u) => quanSang(t, u, longBan3(t, 1220, { nhin: [0, .5] }) + xap(1180, 850, 6, M5, '', .45) + NGHE('phu', 640, t, {}, { xoay: .4, nhin: [.6, .1], lo: 1, mieng: .3, nham: .02 }, 1.25, 960), { z: 1.14 })],
[9, 'Long đếm mười', (t, u) => demT5(t, u, 1 + Math.floor(u * 13), '14 triệu')],
[9, 'Anh ta bảo', (t, u) => LO_(t, u, { mieng: -.7, noi: .5 * tieng_(t), nhin: [-.3, 0] }, { x: 1060, z: 1.46 })],
[9, 'Người như anh', (t, u) => soLong(t, u, 'Phú', [['được chơi tới', '40 triệu', 1, '#a33c2c']], { but: [860, 780] })],
[9, 'Phú không nghe', (t, u) => phoDung(t, 5200 + 260 * t, GIO.ngay, DIBO('phu', 940, t * 1.7, { tayP: [18, -104], gP: -1, tayT: [-18, -92], gT: 1, vat: phongBiT(6, -112, .5, -8) }, { lo: 1, mieng: .5 }, 1.25, 985), u, 1.16)],
[9, 'Bảy giờ anh', (t, u) => congTrinh(t, u, THO('phu', 560, t, { tayP: [130, -120], gP: -1, vat: phongBiT(146, -124, .36, -6) }, { mu: '', xoay: .4, nhin: [.6, .1], mieng: -.3, lo: .4 }) + THO('haitho', 980, t, { tayT: [-100, -112], gT: 1 }, { xoay: -.4, nhin: [-.5, .3], mieng: -.6 }) + THO('baytho', 1290, t + 1, {}, { xoay: -.3, mieng: -.6 }) + THO('tu', 1590, t + 2, {}, { xoay: -.3, lo: .4, mieng: .1 }), { z: 1.06 })],
[9, 'Hải đếm xong', (t, u) => congTrinh(t, u, DIBO('haitho', tron(700, 1300, u), t, { tayP: [20, -90], gP: -1, vat: phongBiT(20, -96, .36, 0) }, { mu: MUTHO, mieng: -.6 }, 1.3, 1030), { z: 1.1 })],
[9, 'Bảy hôn cái', (t, u) => congTrinh(t, u, THO('baytho', 960, t, { tayT: [-22, -218], tayP: [22, -218], gT: 1, gP: -1, vat: phongBiT(0, -226, .42, 0) }, { mi: 1, mieng: -.8 }, 1.6, 1150), { z: 1.14 })],
[9, 'Không ai thiếu', (t, u) => PH('congtrinh', t, u, { mu: '', lo: .3, mieng: -.4, nhin: [.3, 0] }, { z: 1.42 })],
[9, 'Anh Tư nhận', (t, u) => congTrinh(t, u, THO('tu', 960, t, { tayP: [30, tron(-120, -226, em(kep(u * 1.5 - .4)))], gP: -1, tayT: [-50, -100], gT: 1, vat: g(`translate(28,${tron(-140, -246, em(kep(u * 1.5 - .4)))}) scale(.3) rotate(-10)`, toTien(0, 0, 0, M5, '500.000', 1.2)) }, { lo: .3, mieng: .1, nhin: [0, .5] }, 1.6, 1150), { z: 1.14 })],
[9, 'Anh hỏi tiền', (t, u) => banGo('#a9b0a0', '#98a08f') + toTien(960, 470, -5, M5, '500.000', 3.6) + `<ellipse cx="1190" cy="600" rx="${90 + 20 * u}" ry="56" fill="#c9cf62" opacity=".75"/><ellipse cx="1110" cy="560" rx="34" ry="22" fill="#c9cf62" opacity=".7"/>` + gocToi],
[9, 'Phú đứng im', (t, u) => PH('congtrinh', t, u, { mu: '', lo: 1.3, mieng: .3, nham: 0, nhin: [-.3, 0] }, { z: 1.48 })],
[9, 'Anh Tư gấp', (t, u) => TU('congtrinh', t, u, { lo: .4, mieng: .2, noi: .4 * dang(t, 9, 'Tao không hỏi', ''), nhin: [.2, 0] }, { x: 900, z: 1.48 })],
[9, 'Nhưng lần sau', (t, u) => TU('congtrinh', t, u, { lo: .7, mieng: .3, noi: .5 * tieng_(t), nhin: [.1, 0] }, { x: 960, z: 1.62 })],
// 9
[10, 'Trưa ấy Hải', (t, u) => mat('haitho', 'congtrinh', t, u, { mu: MUTHO, lo: -.2, mieng: -.9, noi: .5 * dang(t, 10, 'Mẹ nộp viện', 'Hải mua'), nhin: [.2, 0] }, { z: 1.4 })],
[10, 'Hải mua bốn', (t, u) => '<rect width="1920" height="1080" fill="#7e6a52"/>' + p('M0,760H1920V1080H0z', '#a5733f', L, 8) + [0, 1, 2, 3].map(i => mia(480 + i * 320, 800, 2.1)).join('') + gocToi],
[10, 'Phú cầm cái', (t, u) => congTrinh(t, u, THO('phu', 960, t, { tayP: [44 + 3 * Math.sin(t * 15), -120 + 2 * Math.sin(t * 18)], gP: -1, vat: g(`translate(${50 + 3 * Math.sin(t * 15)},${-112 + 2 * Math.sin(t * 18)})`, mia(0, 0, .42)) }, { lo: 1, mieng: .1, nhin: [.2, .5] }, 1.55, 1140), { z: 1.14 })],
[10, 'Anh tự hứa', (t, u) => luoi + phongBiT(960, 440, 1.8, -3) + lan_(noi(u, .2, .35), p('M640,240L1280,680M1280,240L640,680', 'none', '#e8604c', 30, 'stroke-linecap="round"'))],
[10, 'Lời hứa ấy', (t, u) => luoi + [...Array(9)].map((_, i) => lan_(noi(u, i * .06, .05 + i * .06), hop(300 + i * 150, 390, 120, 120, i === 8 ? '#a33c2c' : '#2a5a4a', 18, 8) + chu(360 + i * 150, 474, String(i + 1), 66, '#fff', 800, 'middle'))).join('')],
[10, 'Vì tới ngày', (t, u) => PD(t, u, { lo: .4, mieng: 0, nhin: [.2, -.3] }, { z: 1.42 })],
[10, 'Anh chỉ còn', (t, u) => banThang(t, .4 + .6 * u) + '<rect width="1920" height="1080" fill="#ffdf9a" opacity=".16"/>'],
[10, 'Người ta tưởng', (t, u) => PH('trotho', t, u, { lo: .1, mieng: -.3, nhin: [.3, -.1] }, { x: 860, z: 1.44 })],
[10, 'Anh nghĩ vậy', (t, u) => luoi + [['mượn', 0, '#ffd36a'], ['thắng', .18, '#8fd6a8'], ['trả đủ', .36, '#8fd6a8']].map(([s, a, m], i) => lan_(i ? noi(u, a, a + .1) : 1, hop(300 + i * 460, 360, 400, 180, '#143240', 26, 8) + chu(500 + i * 460, 476, s, 82, m, 800, 'middle'))).join('')],
[10, 'Trang sổ mới', (t, u) => quay(960, 440, 1.3 + .12 * u, soLong(t, u, 'Phú', [['được chơi tới', '40 triệu', 1, '#a33c2c']], { but: [1080, 780], z: 1.1 }))],
[10, 'Và cuối tháng', (t, u) => chieu(t, u, phongBiT(960, 480, 2.3 + .2 * u, 3) + '<rect x="-200" y="-200" width="2400" height="1600" fill="#0d1a2e" opacity=".3"/>')],
];
function baThoCho(t) { return THO('tu', 560, t, {}, { lo: .2 }) + THO('baytho', 960, t + 1, {}, { mieng: -.2 }) + THO('haitho', 1360, t + 2, {}, { mieng: -.1 }); }
function longBan3(t, x = 1200, d = {}) { return D('long', x, t, { tayT: [-60, -70], tayP: [60, -70] }, { mieng: -.3, nhin: [-.3, .2], xoay: -.2, ...d }, 1.2, 1010) + banNho(x, 860, soNam(x - 60, 858)); }
function demT5(t, u, n, c) { return banGo('#8a6440', '#755233') + xap(700, 640, n) + chuTo(c, 1330, 480, 160, '#ffd36a') + mia(1640, 900, 1.2) + gocToi; }
function goiVideo5(ten, gio) { return goiAi('hanh', gio, ten, 'đang nói chuyện', '', { mieng: -.4 }); }
const TAP = taoTap({ so: 3, ten: 'Phút bù giờ', tenTap: 'TRẬN SAU · TẬP 3', moTen: 'Phú là tổ', CANH, ket: ['TẬP SAU', 'TIỀN CỦA TỔ'], GHEP2: ['thợ hồ', 'tiền công', 'chủ thầu', 'công trường', 'ba mươi sáu', 'mười bốn', 'mười lăm', 'mười hai', 'bốn mươi', 'phong bì', 'quán nước', 'nước mía', 'cá độ', 'thứ hai', 'thứ bảy', 'thứ sáu', 'chủ nhật', 'phút bảy mươi', 'phút chín mươi', 'phút thứ nhất', 'phút thứ hai', 'phút thứ ba', 'bốn trăm rưỡi', 'chín triệu mốt', 'hai trăm', 'viện phí', 'khớp gối', 'cột dọc', 'trọng tài', 'đá phạt', 'xe đêm', 'cái nhẫn', 'mười phút', 'phòng trọ', 'điện thoại', 'móng tay', 'ngày công', 'vòi nước', 'lưng áo', 'trang sổ', 'tháng mười một', 'tháng mười', 'chín ngày', 'trộn vữa', 'công an', 'tổ trưởng', 'năm cuối', 'đại học'] });
const TIENG = [['tram', 1, 'Nhưng mười phút', -18], ['sot_giay', 3, 'Long gạch hết'], ['cham', 4, 'Trưa hôm đó', -14], ['sot_giay', 6, 'Mười bốn triệu'], ['cham', 6, 'Phút bảy mươi', -13], ['tram', 6, 'Hòa là anh', -17], ['coi', 7, 'Trọng tài cho', -26], ['bup', 7, 'Cả quán gào'], ['tram', 9, 'Anh hỏi tiền', -17], ['tram', 10, 'Lời hứa ấy', -19], ['tram', 10, 'Và cuối tháng', -17]];
const khung = TAP.khung, HET = TAP.HET;
