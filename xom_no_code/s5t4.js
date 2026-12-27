// Trận sau, tập 4: Tiền của tổ. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const bangK4 = (L_) => luoi + L_.map(([a, b, k, m = '#ffb8a6'], i) => lan_(k, hop(400, 170 + i * 170, 1120, 136, '#143240', 24, 8) + chu(460, 262 + i * 170, a, 62, KEM, 700) + chu(1460, 264 + i * 170, b, 76, m, 800, 'end'))).join('');
const CT = (t, u, d = {}, o = {}) => mat('chuthau', 'congtrinh', t, u, { lo: .2, mieng: 0, nhin: [-.2, 0], nham: .12, ...d }, o);
const BA4 = (t, d = {}) => D('haitho', 660, t, d.ho || {}, { xoay: .4, nhin: [.6, 0], lo: -.8, mieng: .3, ...(d.h || {}) }, 1.16, 1010) + D('baytho', 420, t + 1, {}, { xoay: .4, nhin: [.6, 0], lo: -.5, mieng: .2, ...(d.b || {}) }, 1.16, 1010) + D('tu', 900, t + 2, {}, { xoay: .4, nhin: [.6, 0], lo: .2, mieng: .1, ...(d.t || {}) }, 1.16, 1010);
const chuNgoi = (t, d = {}, o = {}) => D('chuthau', 1420, t, { tayT: [-60, -70], tayP: [60, -70], ...o }, { xoay: -.3, nhin: [-.5, 0], ...d }, 1.16, 1000) + banCT(1420, 830, soNam(1500, 828));
const cuaNgoai = (t, u, d = {}, z = 1.2) => quay(960, 600, z + .05 * u, '<rect x="-400" y="-400" width="2800" height="1300" fill="#93a5aa"/>' + [...Array(30)].map((_, i) => p(`M${-380 + i * 96},-400V860`, 'none', '#7f9298', 7)).join('') + hop(1060, 130, 400, 740, '#3a4a50', 3, 12) + p('M1060,130L1240,190V900L1060,870z', '#8a5c30', L, 9) + p('M-400,870H2400V1500H-400z', '#a08a68', L, 8) + D('phu', 780, t, { tayT: [-14, -70], tayP: [18, -70], gT: 1, gP: -1, vat: g('translate(2,-60) scale(.55)', `<path d="M-86,10A86,92 0 0 1 86,10L104,20L-86,26z" fill="${MUTHO}" stroke="${L}" stroke-width="9"/>`) }, { lo: 1.1, mieng: .3, nhin: [.4, .4], ...d }, 1.35, 1030)) + nhan('#fff3dc') + gocToi;
const chanChan = (t, u) => quay(960, 620, 1.1 + .05 * u, '<rect x="-400" y="-400" width="2800" height="1700" fill="#0f1a2c"/>' + p('M200,760Q500,560 960,600T1760,760V1200H200z', '#2f4a63', L, 10) + g('translate(1240,560) rotate(-8)', hop(-230, -130, 460, 260, '#1b2a33', 22, 9) + tvBong(t, 0, 0, 400, { ts: '0 – 1', ph: 58 })) + canNV('phu', 720, 800, .62, { lo: .5, mieng: .2, nhin: [.7, .2], nham: .3 }, 6)) + sangLen(1100, 560, 520, '#8fd6a8', .3) + gocToi;
const matGoi = (t, u, ai, nen, d, x = 960, z = 1.44) => mat(ai, nen, t, u, d, { x, z });
const batMi_5 = (x, y, k = 1) => g(`translate(${x},${y}) scale(${k})`, p('M-150,-40Q-140,90 0,96Q140,90 150,-40z', '#d9483c', L, 9) + `<ellipse cy="-40" rx="150" ry="40" fill="#f3d99a" stroke="${L}" stroke-width="8"/>` + [0, 1, 2, 3].map(i => p(`M${-110 + i * 50},-44q16,-20 32,0t32,0`, 'none', '#d9a94a', 7)).join(''));
const DOI_ = [[/^(Hải nói to|Chủ thầu ngẩng|Bảy đứng chắn|Chủ thầu không|Hải đọc hai|Rồi Hải quay|Anh mở miệng|Chỉ có anh|Anh hỏi rất)/, 'nganhang']];
const DEM_ = /^(Con bảo con|Con bé nói|Hải đấm tay|Bảy bảo thôi|Anh Tư bảo|Hải đáp anh)/;
const CANH = [
// 1
[1, 'Sáng thứ tư', (t, u) => phongCT(t, u, BA4(t) + chuNgoi(t, { nhin: [-.2, .5], lo: 0 }))],
[1, 'Hải nói to', (t, u) => mat('haitho', 'congtrinh', t, u, { lo: -1, mieng: .4, noi: .8 * tieng_(t), nhin: [.4, 0], nham: .02 }, { x: 860, z: 1.46 })],
[1, 'Chủ thầu ngẩng', (t, u) => CT(t, u, { lo: .9, mieng: .1, nham: 0, noi: .5 * dang(t, 1, 'Tiền nào Tôi', 'Tổ có bốn') }, { x: 1040, z: 1.44 })],
[1, 'Tổ có bốn', (t, u) => phongCT(t, u, BA4(t, { h: { mieng: .1 } }) + chuNgoi(t, { lo: .9 }), { z: 1.14, x: 760 })],
[1, 'Người thứ tư', (t, u) => cuaNgoai(t, u)],
[1, 'Đó là Phú', (t, u) => PH('congtrinh', t, u, { mu: '', lo: 1.2, mieng: .4, nhin: [.3, .4] }, { z: 1.5 })],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Tháng trước Phú')), 1],
[2, 'Tháng trước Phú', (t, u) => luoi + g('translate(0,60)', phongBi(480, 440, 1, 1) + p('M740,420H880m-36,-36l38,36l-38,36', 'none', '#ffd36a', 12) + quaBong(1040, 420, 100) + p('M1190,420H1330m-36,-36l38,36l-38,36', 'none', '#ffd36a', 12) + lan_(H(t, 2, 'trả lại kịp', .3), phongBi(1580, 440, 1, 1)))],
[2, 'Không ai biết', (t, u) => PH('quannuoc', t, u, { lo: -.1, mieng: -.6, nhin: [.3, 0] }, { z: 1.44 })],
// 2
[3, 'Có trang sổ', (t, u) => soLong(t, u, 'Phú', [['được chơi tới', '40 triệu', 1, '#a33c2c'], ['thứ ba', '−2.000.000', noi(u, .3, .38)], ['thứ tư', '−4.000.000', noi(u, .5, .58)], ['thứ năm', '+1.000.000', noi(u, .7, .78), '#1f7a56']], {})],
[3, 'Có hôm trận', (t, u) => phongTho(t, u, ngoi('phu', 960, t, { dau: { lo: .5, nhin: [0, .5], mieng: .1 }, tayP: [40, -110], gP: -1, vat: g('translate(46,-120) rotate(6)', hop(-26, -44, 52, 88, '#1b2a33', 7, 5) + hop(-20, -36, 40, 72, '#bfe0ee', 4)) }, 1.25), { toi: 1, z: 1.14 })],
[3, 'Anh trùm chăn', (t, u) => chanChan(t, u)],
[3, 'Ban ngày đứng', (t, u) => congTrinh(t, u, THO('phu', 960, t, { nghieng: 3 * Math.sin(t * 1.3) }, { nham: .75, mi: .72, lo: .8, mieng: .3 }, 1.4, 1060), { z: 1.16 })],
[3, 'Một lần anh', (t, u) => congTrinh(t, u, g(`translate(${tron(1000, 1080, em(kep(u * 2)))},${tron(900, 960, em(kep(u * 2)))}) rotate(${24 * em(kep(u * 2))})`, g('translate(0,-250) scale(1.25)', nguoi('phu', { tayT: [-140, -240], tayP: [130, -250], gT: -1, gP: 1, dau: { mu: MUTHO, lo: 1.4, mieng: .8, nham: 0 } }))) + THO('tu', 720, t, { tayP: [150, -170], gP: -1 }, { xoay: .4, nhin: [.7, .1], lo: -.6, mieng: .4 }, 1.3, 1030), { z: 1.12 })],
[3, 'Anh Tư bảo', (t, u) => TU('congtrinh', t, u, { lo: .5, mieng: .2, noi: .5 * tieng_(t), nhin: [.3, 0] }, { x: 860, z: 1.46 })],
[3, 'Nhưng mày ngã', (t, u) => luoi + ['phu', 'hanh', 'bong7'].map((a, i) => lan_(i ? H(t, 3, i === 1 ? 'vợ mày ngã' : 'con mày ngã', .3) : 1, chanDung(a, 480 + i * 480, 450, 190, { lo: .9, mieng: .3 }, TENN[a]))).join('')],
[3, 'Phú gật Tối', (t, u) => PH('congtrinh', t, u, { lo: .5, mieng: 0, nhin: [0, .3 + .2 * Math.sin(t * 4)] }, { z: 1.44 })],
[3, 'Tới tuần cuối', (t, u) => luoi + chanDung('long', 470, 450, 190, { mieng: -.7 }, 'Long') + chuTo('22 triệu', 1250, 520, 200, '#ffb8a6')],
// 3
[4, 'Chiều thứ sáu', (t, u) => phongCT(t, u, D('phu', 820, t, { tayP: [120, -120], gP: -1 }, { xoay: .4, nhin: [.6, .2], lo: .3, mieng: 0 }, 1.16, 1010) + chuNgoi(t, { mieng: -.3 }, { tayT: [-130, -120], gT: 1, vat: phongBiT(-140, -124, .36, 4) }))],
[4, 'Ông mở cuốn', (t, u) => soKy(t, u, noi(u, .35, .8))],
[4, 'Lương của riêng', (t, u) => man(t, 'luc', giaoDien('16:50', 'Ngân hàng', '#1f7a56', bong(-206, -240, 412, ['Đã gửi cho Hạnh'], '#d7efe0', '#1f7a56', noi(u, .05, .2), 42) + lan_(noi(u, .2, .35), tien(-70, '8.000.000 đ', '#1f7a56', 60))), { z: 1.12 + .05 * u })],
[4, 'Lần này anh', (t, u) => PH('trotho', t, u, { lo: .2, mieng: -.4, nhin: [.2, .2] }, { x: 860, z: 1.42 })],
[4, 'Rồi anh ra', (t, u) => quanLong(t, u, D('phu', 700, t, { tayP: [130, -120], gP: -1, vat: g('translate(145,-130) scale(.4)', xap(0, 0, 6, M5, '', 1)) }, { xoay: .4, nhin: [.6, .2], lo: .1, mieng: 0 }, 1.22, 1010) + D('long', 1230, t, { tayT: [-90, -110], gT: 1 }, { xoay: -.4, nhin: [-.6, .2], mieng: -.8 }, 1.22, 1010), { tv: 0, z: 1.14 })],
[4, 'Tay anh không', (t, u) => PH('quannuoc', t, u, { lo: 0, mieng: 0, nhin: [.2, .3] }, { z: 1.48 })],
[4, 'Tháng trước việc', (t, u) => haiSo(t, 1, 'tháng trước', 'mất ngủ', H(t, 4, 'Tháng này nó', .3), 'tháng này', 'thói quen', '#ffb8a6', '#ffd36a')],
[4, 'Phong bì còn', (t, u) => banGo('#8f6a45', '#775637') + phongBi(600, 500, 1.4, 1) + chuTo('còn 14 triệu', 1370, 480, 120, '#ffd36a') + gocToi],
[4, 'Phú coi đấy', (t, u) => PH('trotho', t, u, { lo: -.2, mieng: -.7, nhin: [0, .5] }, { z: 1.46 })],
// 4
[5, 'Tối thứ bảy', (t, u) => quanLong(t, u, NGHE('phu', 960, t, { tayT: [-26, -96], tayP: [30, -96] }, { lo: .3, mieng: -.1, nham: .02 }, 1.35, 970), { ts: '0 – 0', ph: 2, z: 1.18 })],
[5, 'Phút mười hai', (t, u) => tvTo(t, u, t > T_(5, 'Phút ba mươi') ? { ts: '0 – 2', ph: 30 } : { ts: '0 – 1', ph: 12 })],
[5, 'Lần này không', (t, u) => PH('quannuoc', t, u, { lo: 1.2, mieng: .5, nham: 0, nhin: [0, -.1] }, { z: 1.46 })],
[5, 'Ba mươi sáu', (t, u) => banGo('#4d565a', '#41494d') + g('translate(960,470) rotate(-6) scale(1.8)', hop(-190, -90, 380, 220, '#d9c9a6', 8, 8) + p('M-190,-84L0,40L190,-84', 'none', L, 7) + p('M-190,126L-50,14M190,126L50,14', 'none', '#b09a70', 5)) + gocToi],
[5, 'Đêm ấy anh', (t, u) => PD(t, u, { lo: .7, mieng: .2, nham: .02, nhin: [.3, -.3] }, { z: 1.44 })],
[5, 'Nếu ngày mai', (t, u) => bangK4([['Đã mất', '−36 triệu', 1], ['Nếu mai thắng', '+36 triệu', noi(u, .1, .2), '#8fd6a8'], ['Sáng thứ hai', 'phát đủ', H(t, 5, 'sáng thứ hai', .3), '#ffd36a']])],
[5, 'Tối chủ nhật', (t, u) => soLong(t, u, 'Phú', [['chủ nhật', '36.000.000', noi(u, .3, .5), '#a33c2c']], { but: [880, 780] })],
[5, 'Long hỏi anh', (t, u) => LO_(t, u, { lo: .2, mieng: 0, nham: .05, noi: .4 * dang(t, 5, 'anh chắc chưa', 'Phú bảo'), nhin: [-.3, 0] }, { x: 1040, z: 1.46 })],
[5, 'Phú bảo chắc', (t, u) => PH('quannuoc', t, u, { lo: .1, mieng: .1, nham: 0, noi: .4 * tieng_(t), nhin: [.3, 0] }, { x: 880, z: 1.5 })],
[5, 'Đội anh chọn hòa', (t, u) => tvTo(t, u, { ts: '1 – 1', ph: 90 })],
[5, 'Mà hòa là', (t, u) => luoi + chuTo('HÒA = THUA', 960, 540, 200 + 16 * u, '#ffb8a6')],
// 5
[6, 'Phú không về', (t, u) => themNha(t, u, g('translate(960,830) scale(1.2)', nguoi('phu', { chan: 'coi', tayT: [-24, -60], tayP: [24, -60], dau: { lo: 1.2, mieng: .4, nhin: [0, .6], mi: Math.max(.2, chop(t)) } })))],
[6, 'Điện thoại rung', (t, u) => man(t, 'toi', goiAi('bong7', '21:52', 'Bống', 'đang gọi…', '', { mieng: -.8 }), { z: 1.14 + .05 * u })],
[6, 'Con bé nói', (t, u) => mat('bong7', 'bepque', t, u, { lo: .2, mieng: -.5, noi: .8 * tieng_(t), nhin: [.1, -.1], nham: .02 }, { z: 1.44 })],
[6, 'Con lấy áo', (t, u) => quay(960, 720, 1.16 + .05 * u, que(t, '<rect x="-400" y="-400" width="2800" height="2000" fill="#14233c" opacity=".55"/>' + chongG(960, 1000, 6, 1.05) + aoMuaGach(t, 965, 985, 1.02))) + mua5(t) + gocToi],
[6, 'Phú hỏi thế', (t, u) => PD(t, u, { lo: 1, mieng: .1, noi: .4 * tieng_(t), nhin: [.2, .1] }, { x: 880, z: 1.46 })],
[6, 'Con bảo con', (t, u) => mat('bong7', 'bepque', t, u, { lo: -.3, mieng: -.9, noi: .7 * tieng_(t), nhin: [0, 0] }, { x: 1000, z: 1.5 })],
[6, 'Phú bịt điện', (t, u) => themNha(t, u, g('translate(960,850) scale(1.7)', nguoi('phu', { chan: 'coi', tayT: [-14, -232 + 2 * Math.sin(t * 9)], tayP: [14, -232 + 2 * Math.sin(t * 9)], gT: 1, gP: -1, dau: { lo: 1.4, mi: 1, mohoi: 1 } })), 1.2)],
[6, 'Anh nợ Long', (t, u) => bangK4([['Nợ Long', '36 triệu', 1], ['Nợ tổ', '36 triệu', H(t, 6, 'Anh nợ tổ', .3)], ['Trong túi', '200 nghìn', H(t, 6, 'Trong túi còn', .3), '#ffd36a']])],
// 6
[7, 'Bảy giờ sáng', (t, u) => congTrinh(t, u, THO('phu', 460, t, { tayP: [20, -96], gP: -1 }, { xoay: .4, nhin: [.5, .3], lo: 1.1, mieng: .3 }) + THO('haitho', 940, t, {}, { xoay: -.4, nhin: [-.6, 0], mieng: -.6 }) + THO('baytho', 1240, t + 1, {}, { xoay: -.4, nhin: [-.6, 0], mieng: -.5 }) + THO('tu', 1530, t + 2, {}, { xoay: -.4, nhin: [-.6, 0], mieng: 0 }), { z: 1.06 })],
[7, 'Anh đã định', (t, u) => PD(t, u, { lo: 1.1, mieng: .3, noi: .3 * dang(t, 7, 'Anh em ơi', 'Nhưng Hải'), nhin: [0, 0] }, { z: 1.46 })],
[7, 'Nhưng Hải cười', (t, u) => congTrinh(t, u, THO('haitho', 960, t, { tayT: [-130, -96], gT: 1 }, { mieng: -1, lo: -.2, nhin: [-.3, 0] }, 1.55, 1130), { z: 1.14 })],
[7, 'Và câu ấy', (t, u) => PH('congtrinh', t, u, { lo: 1, mieng: 0, noi: .5 * dang(t, 7, 'Chủ thầu chưa', 'Nói xong'), nhin: [-.5, .2] }, { x: 1040, z: 1.48 })],
[7, 'Nói xong Phú', (t, u) => PH('congtrinh', t, u, { lo: .5, mieng: 0, nham: .4, nhin: [0, .3] }, { x: 960, z: 1.6 })],
[7, 'Vì cả ba', (t, u) => baMat(t, u, ['baytho', 'haitho', 'tu'], (i) => ({ mu: i === 2 ? '#d8dcd6' : MUTHO, lo: .6, mieng: .1, nhin: [0, 0], xoay: 0 }), 'congtrinh')],
// 7
[8, 'Trưa thứ hai', (t, u) => banGo('#5f8a74', '#557d69') + batMi_5(560, 480, 1.5) + batMi_5(tron(860, 1330, em(kep(u * 1.5 - .3))), 480, 1.5) + gocToi],
[8, 'Hải bảo anh', (t, u) => mat('haitho', 'trotho', t, u, { lo: .4, mieng: -.4, noi: .5 * tieng_(t), nhin: [.4, .1] }, { x: 860, z: 1.44 })],
[8, 'Phú cầm đũa', (t, u) => PH('trotho', t, u, { lo: 1.2, mieng: .4, nhin: [0, .7] }, { z: 1.46 })],
[8, 'Người mất tiền', (t, u) => phongTho(t, u, ngoi('phu', 640, t, { dau: { lo: 1.1, mieng: .4, nhin: [.3, .6] } }, 1.22) + ngoi('haitho', 1280, t, { tayT: [-90, -90 + 16 * Math.sin(t * 3)], gT: 1, dau: { xoay: -.4, mieng: -.4, nhin: [-.6, .2] } }, 1.22) + batMi_5(860, 960, .5) + batMi_5(1090, 970, .5), { z: 1.16, ngay: 1 })],
[8, 'Chiều Bảy giục', (t, u) => mat('baytho', 'congtrinh', t, u, { mu: MUTHO, lo: .4, mieng: 0, noi: .6 * tieng_(t), nhin: [.4, 0] }, { x: 860, z: 1.42 })],
[8, 'Phú ra góc', (t, u) => congTrinh(t, u, THO('phu', 1240, t, { tayP: [52, -226], gP: -1, vat: g('translate(56,-240) rotate(-10)', hop(-17, -34, 34, 68, '#1b2a33', 6, 5)) }, { lo: .7, mieng: 0, noi: .7 * dang(t, 8, 'Dạ chú cố', 'Đầu bên kia'), nhin: [-.6, 0] }, 1.35, 1040) + THO('haitho', 420, t, {}, { xoay: .4, nhin: [.6, 0] }, .95, 940) + THO('baytho', 640, t + 1, {}, { xoay: .4, nhin: [.6, 0] }, .95, 940), { z: 1.1 })],
[8, 'Đầu bên kia', (t, u) => man(t, 'toi', '<rect x="-230" y="-450" width="460" height="900" fill="#0a1116"/>', { z: 1.2 + .05 * u })],
[8, 'Quay vào anh', (t, u) => congTrinh(t, u, THO('phu', 760, t, { tayP: [70, -100], gP: -1, vat: g('translate(80,-108) rotate(8)', hop(-22, -40, 44, 80, '#0f171c', 6, 5)) }, { xoay: .4, nhin: [.7, 0], lo: 1.3, nham: 0, mieng: .4 }, 1.3, 1030) + THO('tu', 1230, t, {}, { xoay: -.4, nhin: [-.6, .4], lo: .4, mieng: .2 }, 1.3, 1030), { z: 1.14 })],
[8, 'Anh Tư nhìn', (t, u) => TU('congtrinh', t, u, { lo: .7, mieng: .3, nhin: [-.4, .5] }, { x: 1000, z: 1.5 })],
// 8
[9, 'Chiều thứ hai', (t, u) => luoi + chanDung('haitho', 500, 440, 210, { lo: 1, mieng: .3 }, 'Hải') + g('translate(1300,410)', hop(-250, -180, 500, 360, '#f1f3ee', 22, 10) + p('M-44,-140h88v96h96v88h-96v96h-88v-96h-96v-88h96z', '#d9483c', L, 9)) + lan_(H(t, 9, 'mỗi tuần đóng', .3), chu(1300, 710, 'tập chân, đóng theo tuần', 62, KEM, 700, 'middle'))],
[9, 'Sáng thứ ba', (t, u) => man(t, 'cam', nhanTin('08:10', 'Tiệm vàng', '#a5733f', [['b', -270, ['Anh chưa trả nốt', 'tiền cái nhẫn.'], noi(u, .1, .2)], ['b', -130, ['Hôm nay bên em', 'bán cho khách khác.'], noi(u, .4, .5)]]), { z: 1.14 + .05 * u })],
[9, 'Bảy bảo thôi', (t, u) => mat('baytho', 'trotho', t, u, { lo: .9, mieng: .3, noi: .4 * tieng_(t), nhin: [-.2, .4] }, { z: 1.46 })],
[9, 'Tối thứ ba', (t, u) => luoi + chanDung('tu', 500, 440, 210, { lo: .8, mieng: .2 }, 'Anh Tư') + chu(1280, 330, 'học phí, hạn cuối', 62, KEM, 700, 'middle') + chuTo('THỨ SÁU', 1280, 520, 160, '#ffb8a6')],
[9, 'Anh Tư bảo', (t, u) => TU('trotho', t, u, { lo: .4, mieng: -.2, noi: .4 * dang(t, 9, 'cứ học đi', 'Tắt máy'), nhin: [.2, .1] }, { x: 880, z: 1.44 })],
[9, 'Tắt máy anh', (t, u) => phongTho(t, u, ngoi('tu', 960, t, { dau: { lo: .9, mieng: .3, nhin: [0, .6] } }, 1.3), { toi: 1, z: 1.18 })],
[9, 'Hải đấm tay', (t, u) => mat('haitho', 'trotho', t, u, { lo: -1, mieng: .5, noi: .7 * tieng_(t), nhin: [.3, 0], nham: .02 }, { x: 900, z: 1.5 })],
[9, 'Phú bảo để', (t, u) => PH('trotho', t, u, { lo: 1.2, mieng: .1, noi: .5 * tieng_(t), nham: 0, nhin: [-.4, 0] }, { x: 1040, z: 1.46 })],
[9, 'Hải đáp anh', (t, u) => mat('haitho', 'trotho', t, u, { lo: .1, mieng: .1, noi: .6 * tieng_(t), nhin: [.4, 0] }, { x: 860, z: 1.46 })],
// 9
[10, 'Thế là sáng', (t, u) => phongCT(t, u, BA4(t, { h: { noi: .8 * tieng_(t) }, ho: { tayP: [130, -170 + 12 * Math.sin(t * 5)], gP: -1 } }) + chuNgoi(t, { lo: .7 }), { z: 1.1 })],
[10, 'Bảy đứng chắn', (t, u) => mat('baytho', 'congtrinh', t, u, { lo: -.8, mieng: .3, noi: .6 * tieng_(t), nhin: [.3, 0] }, { x: 880, z: 1.46 })],
[10, 'Chủ thầu không', (t, u) => CT(t, u, { lo: .5, mieng: .1, nhin: [-.3, .1] }, { x: 1040, z: 1.44 })],
[10, 'Năm ngoái bão', (t, u) => quay(960, 620, 1.1 + .05 * u, congTrinh(t, 0, '<rect x="-400" y="-400" width="2800" height="2000" fill="#22303f" opacity=".6"/>' + D('chuthau', 760, t, { tayP: [130, -120], gP: -1, vat: phongBiT(146, -124, .36, -6) }, { xoay: .4, mieng: -.4 }, 1.2, 1010) + D('tu', 1180, t, { tayT: [-100, -110], gT: 1 }, { xoay: -.4, mieng: -.4 }, 1.2, 1010), { z: 1 })) + mua5(t, 1.2)],
[10, 'Ông mở ngăn', (t, u) => phongCT(t, u, chuNgoi(t, { nhin: [-.1, .6], lo: .2 }, { tayP: [90, -60] }) + BA4(t, { h: { mieng: .1 } }), { z: 1.24, x: 1240 })],
[10, 'Ông xoay sổ', (t, u) => soKy(t, u, 0, .96)],
[10, 'Thứ sáu hai', (t, u) => soKy(t, u, H(t, 10, 'Bên dưới là', .8), 1.02)],
[10, 'Hải đọc hai', (t, u) => mat('haitho', 'congtrinh', t, u, { lo: .8 + .5 * u, mieng: .4, nham: 0, nhin: [.3 * Math.sin(t * 2), .5] }, { z: 1.46 })],
[10, 'Rồi Hải quay', (t, u) => mat('haitho', 'congtrinh', t, u, { xoay: -.8, lo: 1.2, mieng: .5, nham: 0, nhin: [-.8, 0] }, { x: 1080, z: 1.46 })],
[10, 'Phú đứng đó', (t, u) => cuaNgoai(t, u, { nhin: [.6, 0], lo: 1.3 }, 1.26)],
[10, 'Anh mở miệng', (t, u) => PH('congtrinh', t, u, { mu: '', lo: 1.4, mieng: .3 + .3 * Math.max(0, Math.sin(t * 2)), nham: 0, nhin: [.3, 0] }, { z: 1.52 })],
[10, 'Trong phòng không', (t, u) => phongCT(t, u, D('baytho', 420, t, {}, { xoay: -.3, lo: 1.1, mieng: .4, nhin: [-.6, 0] }, 1.16, 1010) + g('translate(720,900) scale(1.1)', nguoi('haitho', { chan: 'coi', tayT: [-26, -50], tayP: [26, -50], dau: { lo: 1.3, mieng: .5, nhin: [0, .6], mi: Math.max(.2, chop(t)) } })) + D('tu', 1010, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: .5, mieng: .2 }, 1.16, 1010) + chuNgoi(t, { lo: .6, mieng: .2, nhin: [-.6, 0] }), { z: 1.08 })],
[10, 'Chỉ có anh', (t, u) => TU('congtrinh', t, u, { mu: '', lo: .8, mieng: .3, nhin: [.3, 0] }, { x: 880, z: 1.4 + .1 * u })],
[10, 'Anh hỏi rất', (t, u) => TU('congtrinh', t, u, { mu: '', lo: 1, mieng: .3, noi: .4 * dang(t, 10, 'Lần này tiền', ''), nhin: [.1, 0] }, { z: 1.62 })],
];
const TAP = taoTap({ so: 4, ten: 'Tiền của tổ', tenTap: 'TRẬN SAU · TẬP 4', moTen: 'Tháng trước Phú', CANH, ket: ['TẬP SAU', 'ĐỐNG GẠCH'], GHEP2: ['thợ hồ', 'tiền công', 'chủ thầu', 'công trường', 'ba mươi sáu', 'ba mươi hai', 'mười bốn', 'hai mươi hai', 'hai mươi bảy', 'bốn mươi', 'phong bì', 'quán nước', 'nước mía', 'cá độ', 'thứ hai', 'thứ ba', 'thứ tư', 'thứ bảy', 'thứ sáu', 'chủ nhật', 'phút mười hai', 'phút ba mươi', 'phút bù giờ', 'giàn giáo', 'trùm chăn', 'cổ áo', 'trang sổ', 'tháng mười một', 'tháng mười hai', 'tiền mặt', 'thói quen', 'điềm lành', 'giờ nghỉ', 'bậc thềm', 'xây dở', 'điện thoại', 'áo mưa', 'chồng gạch', 'hai trăm nghìn', 'gói mì', 'cầm đũa', 'sợi mì', 'góc sân', 'màn hình', 'bệnh viện', 'tiệm vàng', 'cái nhẫn', 'học phí', 'bê tông', 'công trường', 'ngăn kéo', 'cuốn sổ', 'chữ ký', 'cánh cửa', 'hụt chân', 'ứng tiền'] });
const TIENG = [['cham', 1, 'Sáng thứ tư', -13], ['tram', 1, 'Đó là Phú', -18], ['tram', 3, 'Tới tuần cuối', -18], ['ting', 4, 'Lương của riêng', -21], ['sot_giay', 4, 'Ông mở cuốn'], ['tram', 5, 'Ba mươi sáu', -17], ['tram', 5, 'Mà hòa là', -15], ['rung', 6, 'Điện thoại rung'], ['cham', 8, 'Trưa thứ hai', -17], ['ting', 9, 'Sáng thứ ba', -21], ['cham', 9, 'Hải đấm tay', -11], ['sot_giay', 10, 'Ông xoay sổ'], ['tram', 10, 'Rồi Hải quay', -17]];
const khung = TAP.khung, HET = TAP.HET;
