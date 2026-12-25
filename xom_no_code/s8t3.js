// Số tối thiểu, tập 3: Máy quẹt thẻ. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const NHd = m9('nghian', { nham: .12 }), NHt = m9('nghia', { nham: .08 });
const MU_5 = '#f2c230';
const hoaDon = (t, u, kg, kk = 0, z = 1) => banGo('#8f86a8', '#7d7496') + g(`translate(960,500) rotate(-3) scale(${z + .05 * u})`, hop(-390, -430, 800, 900, '#cbc6d4', 4, 6) + hop(-400, -440, 800, 900, '#fffdf4', 4, 9) + chu(0, -340, 'HÓA ĐƠN', 84, DEN, 800, 'middle') + p('M-350,-300H350', 'none', '#b9b4a4', 6) + chu(-350, -200, 'Mặt hàng', 48, XAM, 700) + chu(350, -120, '1 bộ loa', 84, DEN, 800, 'end') + lan_(kg, chu(-350, -20, 'Giá tiền', 48, XAM, 700) + chu(350, 76, '15.450.000 đ', 96, '#a33c2c', 800, 'end')) + p('M-350,130H350', 'none', '#b9b4a4', 6) + chu(-350, 200, 'Người mua ký', 48, XAM, 700) + (kk ? `<path d="M-40,300q40,-110 60,-10t60,-40t50,40t70,-50t60,30" fill="none" stroke="#2f5a9a" stroke-width="11" stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="${100 - 100 * kk}"/>` : '')) + gocToi;
const cocTien = (x, y, k = 1, m = 0) => g(`translate(${x},${y}) scale(${k})`, [0, 1, 2, 3, 4, 5].map(i => toTien(i % 2 * 8, -i * 13, (i % 3 - 1) * 2, m ? '#8fa9a0' : '#6fa3b8', '500.000', 1)).join(''));
const tiemHai = (t, u, dn = {}, dk = {}, o = {}, tay = {}) => tiemK(t, u, D('kien', 1200, t, tay, { xoay: -.3, nhin: [-.5, .1], ...dk }, 1.3, 1000) + tuKinh11(pos11(930, 726, .32) + (o.vat || '')) + D('nghia', 560, t, o.tn || {}, { xoay: .35, nhin: [.6, .1], lo: .9, mieng: .2, ...dn }, 1.35, 1060), { z: o.z || 1.08 });
const cotDien = (t, u, nd = '', z = 1.08, x = 960) => phoDung(t, 5600, GIO.chieu, hop(1180, -200, 74, 1230, '#8f8f88', 6, 10) + hop(1120, 380, 200, 250, '#fdf6d0', 3, 7) + chu(1220, 450, 'RÚT TIỀN', 36, '#c0392b', 800, 'middle') + chu(1220, 500, 'TỪ THẺ', 36, '#c0392b', 800, 'middle') + chu(1220, 556, 'phí 3%', 38, DEN, 800, 'middle') + p('M1140,590H1300', 'none', '#8f8a70', 7) + nd, u, z);
const giayDan = (t, u, k) => '<rect width="1920" height="1080" fill="#9a9a92"/>' + [0, 1, 2, 3].map(i => p(`M${240 + i * 480},0V1080`, 'none', '#8a8a82', 10)).join('') + g(`translate(960,500) rotate(-2) scale(${1 + .06 * u})`, hop(-560, -400, 1120, 800, '#fdf6d0', 4, 10) + chu(0, -240, 'RÚT TIỀN TỪ', 100, '#c0392b', 800, 'middle') + chu(0, -120, 'THẺ TÍN DỤNG', 116, '#c0392b', 800, 'middle') + lan_(k, chu(0, 50, 'phí 3%', 130, DEN, 800, 'middle')) + chu(0, 210, 'Gọi số ở dưới', 64, XAM, 700, 'middle') + p('M-300,280H300', 'none', '#8f8a70', 26) + [[-540, -380], [540, -380]].map(([a, b]) => g(`translate(${a},${b}) rotate(${a > 0 ? 40 : -40})`, hop(-60, -22, 120, 44, '#d9cfa0', 2, 0, L, 'opacity=".8"'))).join('')) + gocToi;
const doanTre = (t, u, x0 = 300, z = .82) => D('cogiao', x0 + 980 + 120 * u, t, {}, { mieng: -.6, xoay: -.3, nhin: [-.5, .4] }, 1.2, 1000) + ['be3', 'be2', 'be4', 'bin', 'be3', 'be2'].map((a, i) => BEDI(x0 + i * 150 + 120 * u, t + i * .33, {}, { mu: MU_5, mieng: -.7 - .1 * (i % 3), xoay: .3, nhin: [.4, 0] }, z, 1000 + (i % 2) * 14, a)).join('');
const ghe2 = (t, u, dn = {}, db = {}, o = {}) => cvien11(t, u, ngoiGhe(800, t, { tayT: [-22, -66], tayP: [22, -66], vat: comNho(0, -60, .9), ...o.tn }, { xoay: .3, nhin: [.6, .2], lo: 1.2, mieng: .4, ...dn }) + BE(o.x || 1090, t, o.tb || {}, { mu: MU_5, xoay: -.3, nhin: [-.6, 0], ...db }, .93, 1010), { z: o.z || 1.2, y: 700, x: 940 });
const mam11_5 = [[760, '#f0c24a'], [960, '#6f9a4f'], [1160, '#fff']].map(([x, m]) => `<ellipse cx="${x}" cy="800" rx="80" ry="20" fill="#eef4f5" stroke="${L}" stroke-width="7"/><ellipse cx="${x}" cy="794" rx="52" ry="12" fill="${m}"/>`).join('');
const baBan = (t, u, dn = {}, db = {}, dv = {}, o = {}) => banN(t, u, NB11('nghian', 610, t, {}, { ...dn }) + NB11('bin', 960, t, {}, { ...db }, 1.02, 1040) + NB11('van', 1310, t, o.tv || {}, { ...dv }), o.do ?? mam11_5, { dem: 1, z: o.z || 1.12, y: 640 }) + sangN();
const CANH = [
// 1
[1, 'Trên tờ hóa', (t, u) => hoaDon(t, u, H(t, 1, 'giá mười lăm', .3))],
[1, 'Nghĩa ký tên', (t, u) => hoaDon(t, u, 1, Math.min(1, u * 1.6), 1.06)],
[1, 'Anh nhận về', (t, u) => banGo('#8f86a8', '#7d7496') + g(`translate(960,560) scale(${2.4 + .1 * u})`, cocTien(-70, 20) + cocTien(80, 40)) + gocToi],
[1, 'Không có bộ', (t, u) => tiemK(t, u, tuKinh11(pos11(960, 726, .34)), { z: 1.04 })],
[1, 'Tối nay là', (t, u) => lichN(t, u, '5', 'THÁNG 8')],
[1, 'Ở nhà vợ', (t, u) => banN(t, u, NB11('van', 960, t, {}, { mieng: -.4, nhin: [-.5, 0] }), [700, 950, 1200].map(x => pbNgang(x, 806, 1.3, 0)).join(''), { dem: 1, z: 1.16, y: 650 }) + sangN()],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Nghĩa mất việc')), 1],
[2, 'Nghĩa mất việc', (t, u) => cvien11(t, u, ngoiGhe(860, t, {}, { lo: 1.1, mieng: .3, nhin: [.3, .4] }), { z: 1.14, y: 660 })],
[2, 'Hai lần anh', (t, u) => banGo('#b98a5c', '#a3764b') + g(`translate(960,520) scale(${1 + .05 * u})`, PB(-300, 0, -6, 'THÁNG 6', 1.35) + PB(310, 60, 5, 'THÁNG 7', 1.35)) + gocToi],
[2, 'Vợ anh tin', (t, u) => VA('nha11d', t, u, { lo: .1, mieng: -.8, nhin: [-.2, 0] }, { x: 960, z: 1.46, sl: .5 })],
[2, 'Đây là lần', (t, u) => tiemHai(t, u, { nhin: [.4, .6] }, {}, { z: 1.12 })],
// 2
[3, 'Chiều hôm ấy', (t, u) => cayRut(t, u, D('nghia', 770, t, { tayP: [96, -116], gP: -1 }, { xoay: .4, nhin: [.6, .3], lo: .7, mieng: .1 }, 1.35, 1040), { z: 1.1 })],
[3, 'Máy kêu tạch', (t, u) => manATM(t, u, [['Giao dịch', -40, 110, '#b5402f'], ['BỊ TỪ CHỐI', 120, 150, '#b5402f']], { do_: 1 })],
[3, 'Anh thử mười', (t, u) => bang9([['15.000.000', 'từ chối', 1, '#ffb8a6'], ['10.000.000', 'từ chối', 1, '#ffb8a6'], ['5.000.000', 'từ chối', H(t, 3, 'Năm triệu', .2), '#ffb8a6']], 250)],
[3, 'Phía sau có', (t, u) => cayRut(t, u, D('nghia', 800, t, {}, { xoay: -.3, nhin: [-.6, .2], lo: 1.2, mieng: .3 }, 1.35, 1040) + D('lx1', 470, t, {}, { xoay: .3, nhin: [.6, -.1], lo: -.6, mieng: .6 }, 1.32, 1050) + D('lx2', 220, t, {}, { xoay: .3, nhin: [.6, 0], lo: -.3, mieng: .3 }, 1.3, 1050), { z: 1.08, x: 800 })],
[3, 'gọi lên tổng', (t, u) => phoDung(t, 5000, GIO.chieu, D('nghia', 960, t, nghe9, { lo: 1, mieng: .3, xoay: -.1, nhin: [-.2, .1] }, 1.4, 1040), u, 1.1)],
[3, 'Dạ hạn mức', (t, u) => TD11(t, u)],
[3, 'nhưng tiền mặt', (t, u) => bang9([['Hạn mức thẻ', '60 triệu', 1], ['Được rút tiền mặt', '30 triệu', 1], ['Anh đã rút', '30 triệu', H(t, 3, 'Anh đã rút', .3), '#ffb8a6']], 250)],
[3, 'Phần còn lại', (t, u) => TD11(t, u, { mieng: -.9 }, { z: 1.52 })],
[3, 'Mua hàng thì', (t, u) => haiSo(t, 1, 'Mua hàng', 'được', H(t, 3, 'mà cầm tiền', .3), 'Cầm tiền', 'không', '#9be0ac', '#ffb8a6')],
[3, 'Lúc ấy là', (t, u) => luoi + dongHo(960, 440, 260, 990 + 3 * u) + chu(960, 800, 'còn một tiếng', 70, KEM, 800, 'middle')],
[3, 'Còn một tiếng', (t, u) => NGH('pho', t, u, { lo: 1.3, mieng: .5, nhin: [.3, .1], mohoi: 1 }, { x: 960, z: 1.52 })],
// 3
[4, 'Nghĩa dắt xe', (t, u) => phoDung(t, 5000 + 400 * u, GIO.chieu, xeCu10(1010, 1000, 1.1) + DIBO('nghia', 880, t, { tayP: [120, -110], tayT: [90, -90] }, { lo: 1.1, mieng: .4, nhin: [.3, .4] }, 1.3, 1010), 0, 1.1)],
[4, 'Tới một cái', (t, u) => cotDien(t, u, xeCu10(620, 1000, 1.05) + D('nghia', 900, t, {}, { xoay: .4, nhin: [.6, -.2], lo: .9, mieng: .2 }, 1.3, 1010), 1.1)],
[4, 'Trên cột có', (t, u) => giayDan(t, u, H(t, 4, 'phí ba phần', .3))],
[4, 'Mảnh giấy ấy', (t, u) => cotDien(t, u, g(`translate(${500 + 700 * u},1000)`, xeCu10(0, 0, 1.05) + g('translate(-55,-122) scale(1.05)', nguoi('nghia', { chanT: [70, 90], chanP: [90, 90], tayT: [120, -80], tayP: [130, -80], dau: { mu: '#4f7f98', xoay: .6, nhin: [.6, 0], lo: .3 } }))), 1.04)],
[4, 'Lạ thật hôm', (t, u) => NHt('pho', t, u, { lo: .9, mieng: .3, nhin: [.4, -.3], xoay: .2 }, { x: 960, z: 1.5 })],
[4, 'Người ta chỉ', (t, u) => cotDien(t, u, LUNG('nghia', 960, t, 1.35, 1060), 1.2)],
[4, 'Địa chỉ nằm', (t, u) => cuon11(t, u, LUNG('nghia', 700, t, 1.25, 1030), { hoi: 1, ngay: 1, z: 1.08 })],
[4, 'Chủ tiệm tên', (t, u) => KI('tiemk', t, u, { mieng: -.7, lo: .2, nhin: [.1, 0] }, { x: 960, z: 1.46 })],
[4, 'Anh Kiên rót', (t, u) => tiemHai(t, u, {}, { mieng: -.7 }, { vat: g('translate(700,800)', hop(-22, -56, 44, 56, '#e7f4f7', 6, 6) + hop(-17, -36, 34, 32, '#d8b25a', 4)) }, { tayT: [-110, -80], gT: 1 })],
[4, 'Anh cứ coi', (t, u) => luoi + g('translate(480,560)', the11(0, 0, .8, -6)) + p('M760,560H1020M970,510L1025,560L970,610', 'none', '#ffd36a', 18) + lan_(H(t, 4, 'rồi em trả', .3), cocTien(1370, 590, 1.9)) + lan_(1, chu(480, 800, 'quẹt như mua hàng', 60, KEM, 800, 'middle')) + lan_(H(t, 4, 'rồi em trả', .3), chu(1370, 800, 'nhận tiền mặt', 60, KEM, 800, 'middle'))],
[4, 'Ai cũng làm', (t, u) => KI('tiemk', t, u, { mieng: -.9, lo: 0, noi: .5 * tieng_(t), nhin: [-.2, 0] }, { x: 960, z: 1.5 })],
[4, 'Nghĩa hỏi thế', (t, u) => NHt('tiemk', t, u, { mieng: .2, lo: .8, noi: .5 * tieng_(t), nhin: [.3, 0] }, { x: 960, z: 1.46 })],
[4, 'Anh Kiên cười', (t, u) => KI('tiemk', t, u, { mieng: -1, lo: .1, noi: .5 * dang(t, 4, 'Nếu đúng thì'), nhin: [-.3, .1] }, { x: 960, z: 1.58 })],
// 4
[5, 'Tối ấy phong', (t, u) => pbCan(t, u, 'LƯƠNG', { mo: 1 })],
[5, 'Vân chia tiền', (t, u) => banN(t, u, NB11('van', 720, t, { tayP: [80, -40 + 8 * Math.sin(t * 3)] }, { mieng: -.5, nhin: [.2, .7] }) + NB11('bin', 1160, t, { tayT: [-20, -150], tayP: [26, -150], gT: 1, gP: -1, vat: g('translate(4,-168)', hop(-60, -26, 120, 60, '#f3e3c0', 4, 5) + p('M-58,-24L0,8L58,-24', 'none', '#b99f6c', 4)) }, { mieng: .6, mi: .4 }, 1.05, 1045), [620, 860].map(x => pbNgang(x, 806, 1.3)).join(''), { dem: 1, z: 1.18, y: 650 }) + sangN()],
[5, 'Vân nhấc một', (t, u) => banN(t, u, NB11('van', 960, t, { tayP: [70, -230], gP: -1, vat: g('translate(76,-262)', toTien(0, 0, -8, '#8fa9a0', '500.000', .55)) }, { lo: .5, mieng: .1, noi: .4 * dang(t, 5, 'tiền tháng này', 'Nghĩa giật mình'), xoay: .2, nhin: [.5, -.4] }), [700, 860].map(x => pbNgang(x, 806, 1.3)).join(''), { dem: 1, z: 1.24, y: 640 }) + sangN()],
[5, 'Nghĩa giật mình', (t, u) => m9('nghian', { nham: -.05 })('nha11d', t, u, { lo: 1.2, mieng: .3, noi: .5 * dang(t, 5, 'chắc kế toán', 'Vân gật đầu'), nhin: [-.4, .2] }, { x: 960, z: 1.52, sl: .5 })],
[5, 'Vân gật đầu', (t, u) => VA('nha11d', t, u, { lo: .2, mieng: -.6, nhin: [0, .6] }, { x: 960, z: 1.46, sl: .5 })],
[5, 'Rồi cô lại', (t, u) => nha11(t, u, LUNG('van', 1420, t, 1.2, 1010), { dem: 1, z: 1.24, x: 1420, y: 560, moTu: 1 }) + sangN(1300, 400, 800)],
[5, 'Cô khóa lại', (t, u) => VA('nha11d', t, u, { lo: .1, mieng: -.95, nhin: [.5, .1], xoay: .2 }, { x: 960, z: 1.52, sl: .5 })],
[5, 'Nghĩa nhìn thấy', (t, u) => NHd('nha11d', t, u, { lo: .8, mieng: .1, nhin: [.6, 0] }, { x: 960, z: 1.46, sl: .5 })],
[5, 'Anh đang có', (t, u) => chu9([['Đang giấu vợ', 1, KEM, 140], ['nên không dám hỏi', H(t, 5, 'nên không dám', .3), '#ffb8a6', 130]], 440)],
// 5
[6, 'Giữa tháng tám', (t, u) => cvien11(t, u, ngoiGhe(860, t, {}, { lo: .9, mieng: .2, nhin: [.5, .1] }))],
[6, 'Anh mở hộp', (t, u) => hopCom11(t, u, { z: 1.02 })],
[6, 'Từ cổng công', (t, u) => cvien11(t, u, doanTre(t, u, 260), { ghe: 0, z: 1.08 })],
[6, 'Lớp hè cho', (t, u) => cvien11(t, u, doanTre(t, u, 420), { ghe: 0, z: 1.22, x: 1100, y: 680 })],
[6, 'Nghĩa cúi mặt', (t, u) => NGH('cvien', t, u, { lo: 1.3, mieng: .4, nhin: [0, .9] }, { x: 960, z: 1.52 })],
[6, 'Bố ơi', (t, u) => m9('bin', { nham: -.05 })('cvien', t, u, { lo: .3, mieng: -.9, noi: .6, mu: MU_5, nhin: [-.1, 0] }, { x: 960, z: 1.5 })],
[6, 'Bin đứng trước', (t, u) => ghe2(t, u, { nhin: [.6, .1] }, { mieng: .1, lo: .4 })],
[6, 'Nó nhìn bố', (t, u) => BI('cvien', t, u, { lo: .6, mieng: .2, mu: MU_5, nhin: [-.4, .1 + .6 * H(t, 6, 'nhìn hộp cơm', .3)] }, { x: 960, z: 1.54 })],
[6, 'nhìn cái thẻ', (t, u) => '<rect width="1920" height="1080" fill="#9fc0d6"/>' + p('M1300,-20C1240,300 1260,800 1340,1100', 'none', '#6f93ac', 16) + g(`translate(900,560) scale(${1 + .05 * u})`, g('translate(20,-120) rotate(9) scale(3.6)', deo(0, -10, 1)) + hop(-300, 60, 640, 500, '#8fb2ca', 20, 12) + p('M-280,110H320', 'none', '#6f93ac', 8, 'stroke-dasharray="26 16"')) + gocToi],
// 6
[7, 'Nghĩa cố cười', (t, u) => NGH('cvien', t, u, { lo: 1.2, mieng: -.5, noi: .5 * dang(t, 7, 'Bố đi giao', 'Bin nhìn quanh'), nhin: [.4, .3] }, { x: 960, z: 1.5 })],
[7, 'Bin nhìn quanh', (t, u) => ghe2(t, u, {}, { xoay: .4 * Math.sin(t * 2), nhin: [.8 * Math.sin(t * 2), 0], lo: .5, mieng: .2 }, { z: 1.06 })],
[7, 'Trẻ con tám', (t, u) => BI('cvien', t, u, { lo: .7, mieng: .2, mu: MU_5, nhin: [-.4, .1] }, { x: 960, z: 1.5 })],
[7, 'Bố nó đang', (t, u) => cvien11(t, u, ngoiGhe(860, t, { tayT: [-22, -66], tayP: [22, -66], vat: comNho(0, -60, .9) }, { lo: 1.2, mieng: .3, nhin: [0, .7] }), { z: 1, vitN: 1 })],
[7, 'Nó móc túi', (t, u) => hopCom11(t, u, { banh: H(t, 7, 'đặt lên nắp', .3) > .5, z: 1.04 })],
[7, 'Bố ăn thêm', (t, u) => BI('cvien', t, u, { lo: .3, mieng: -.6, mu: MU_5, noi: .5 * tieng_(t), nhin: [-.4, 0] }, { x: 960, z: 1.52 })],
[7, 'Cô giáo gọi', (t, u) => cvien11(t, u, ngoiGhe(800, t, { tayT: [-22, -66], tayP: [22, -66], vat: comNho(0, -60, .9) }, { xoay: .3, nhin: [.6, .1], lo: 1.1, mieng: .3 }) + BEDI(1150 + 260 * Math.sin(Math.PI * Math.min(1, u * 1.1)), t * 1.5, {}, { mu: MU_5, xoay: u < .5 ? .4 : -.4, nhin: [u < .5 ? .5 : -.5, 0] }, 1, 1010), { z: 1.12 })],
[7, 'ghé vào tai', (t, u) => ghe2(t, u, { xoay: 0, nhin: [.2, .4] }, { xoay: -.4, noi: .3 * tieng_(t), lo: .4 }, { x: 960, z: 1.4, tb: { tayT: [-70, -150], gT: 1, nghieng: -6 } })],
[7, 'Con không nói', (t, u) => BI('cvien', t, u, { lo: .8, mieng: .1, mu: MU_5, noi: .45 * tieng_(t), nhin: [-.3, .1] }, { x: 960, z: 1.6 })],
[7, 'Nghĩa ngồi yên', (t, u) => cvien11(t, u, ngoiGhe(700, t, { tayT: [-22, -66], tayP: [22, -66], vat: comNho(0, -60, .9) }, { xoay: .4, nhin: [.7, 0], lo: 1.3, mieng: .4 }) + ['be2', 'be4', 'bin'].map((a, i) => BEDI(1420 + i * 130 + 260 * u, t + i * .3, {}, { mu: MU_5, xoay: .4, nhin: [.6, 0] }, .8, 990, a)).join(''), { z: 1.06 })],
[7, 'Miếng trứng nằm', (t, u) => hopCom11(t, u, { banh: 1, z: 1.12 })],
[7, 'Đó là hôm', (t, u) => NGH('cvien', t, u, { lo: 1.5, mieng: .6, nhin: [0, .6] }, { x: 960, z: 1.56 }) + le(960, 1.56, t)],
// 7
[8, 'Tối ấy cả', (t, u) => baBan(t, u, { lo: .8, mieng: .1 }, { mieng: -.2, nhin: [0, .6] }, { mieng: -.7, xoay: -.3, nhin: [-.6, 0], noi: .5 * dang(t, 8, 'hôm nay đi', 'Bin đang nhai') })],
[8, 'Bin đang nhai', (t, u) => BI('nha11d', t, u, { lo: .7, mieng: .2, nhin: [-.7 * H(t, 8, 'Nó nhìn sang', .3), 0], xoay: -.2 * H(t, 8, 'Nó nhìn sang', .3) }, { x: 960, z: 1.5, sl: .5 })],
[8, 'Nghĩa thấy tim', (t, u) => m9('nghian', { nham: -.05 })('nha11d', t, u, { lo: 1.4, mieng: .4, nhin: [.6, .1], mohoi: 1 }, { x: 960, z: 1.52 + .02 * Math.sin(t * 9), sl: .5 })],
[8, 'Bin nói dạ', (t, u) => BI('nha11d', t, u, { lo: .5, mieng: .1, noi: .5 * tieng_(t), nhin: [.4, .2] }, { x: 960, z: 1.54, sl: .5 })],
[8, 'Con vịt thế', (t, u) => VA('nha11d', t, u, { lo: .1, mieng: -.6, noi: .5 * tieng_(t), nhin: [-.4, 0] }, { x: 960, z: 1.46, sl: .5 })],
[8, 'Con vịt nó', (t, u) => cvien11(t, u, '', { vitN: 1, ghe: 0, z: 1.5, x: 1240, y: 690 })],
[8, 'Vân bật cười', (t, u) => baBan(t, u, { lo: 1.2, mieng: .3, nhin: [.5, .3] }, { nhin: [0, .8], mieng: .1 }, { mieng: -1, xoay: -.3, nhin: [-.6, 0] }, { z: 1.18 })],
[8, 'Bin lắc đầu', (t, u) => BI('nha11d', t, u, { lo: .9, mieng: .2, nhin: [0, .8], xoay: .2 * Math.sin(t * 7) * (1 - noi(u, .3, .6)) }, { x: 960, z: 1.56, sl: .5 })],
[8, 'Nghĩa từng nghĩ', (t, u) => NHd('nha11d', t, u, { lo: 1.2, mieng: .4, nhin: [.2, .5] }, { x: 960, z: 1.5, sl: .4 })],
[8, 'Bây giờ có', (t, u) => baMat(t, u, ['nghian', 'bin'], i => ({ lo: 1.1, mieng: .3, xoay: i ? -.3 : .3, nhin: [i ? -.6 : .6, .1] }), 'nha11d')],
// 8
[9, 'Ngày hai mươi', (t, u) => saoKe11(t, u, { ngay: '20/8', no: '56.380.000 đ', tt: '2.819.000 đ', z: 1.04 })],
[9, 'Hạn mức của', (t, u) => luoi + chu(960, 260, 'Thẻ được nợ tới 60 triệu', 72, KEM, 700, 'middle') + hop(260, 420, 1400, 200, '#143240', 30, 10) + `<rect x="272" y="432" width="${1376 * .94 * noi(u, 0, .5)}" height="176" rx="22" fill="#d8553a"/>` + chu(900, 550, 'đang nợ 56,4', 90, '#fff', 800, 'middle') + lan_(H(t, 9, 'Tháng sau có', .3), chuTo('còn trống chưa tới 4 triệu', 960, 790, 100, '#ffb8a6'))],
[9, 'Sáng hôm sau', (t, u) => cvien11(t, u, ngoiGhe(860, t, { tayT: [-30, -70], tayP: [34, -66], vat: g('translate(0,-40)', hop(-84, -40, 168, 100, '#5a4030', 10, 7) + p('M-84,-8H84', 'none', '#3a281c', 6)) }, { nhin: [0, .8], lo: .8, mieng: .1 }), { z: 1.26, y: 700, x: 880 })],
[9, 'Đó là cái', (t, u) => hopLeCan(t, u, 0, 0)],
[9, 'Bên trong có', (t, u) => hopLeCan(t, u, 1, 1)],
[9, 'Cho bố mua', (t, u) => banGo('#c9c4b2', '#b7b2a0') + g(`translate(960,500) rotate(3) scale(${1.9 + .08 * u})`, hop(-330, -210, 660, 420, '#fffbe6', 6, 7) + [0, 1, 2].map(i => p(`M-300,${-70 + i * 110}H300`, 'none', '#bcd3dc', 4)).join('') + `<text x="-280" y="-20" font-size="96" font-weight="700" fill="#2f5a9a" transform="rotate(-3)">Cho bố</text><text x="-250" y="110" font-size="112" font-weight="700" fill="#2f5a9a" transform="rotate(3)">mua nước</text>`) + gocToi],
[9, 'Nghĩa đếm', (t, u) => cvien11(t, u, ngoiGhe(860, t, { tayT: [-34, -74], tayP: [34, -74], vat: g('translate(0,-70)', hopLe(0, 0, .3, 1)) }, { nhin: [0, .8], lo: 1.2, mieng: .4 }), { z: 1.36, y: 700, x: 880 })],
[9, 'Một trăm tám', (t, u) => chu9([['183.000 đồng', 1, '#ffd36a', 190]], 580)],
[9, 'Trong bốn tháng', (t, u) => haiSo(t, 1, 'Ngân hàng cho vay', 'phải trả', H(t, 9, 'mà không đòi', .3), 'Con cho', 'không đòi', '#ffb8a6', '#9be0ac')],
[9, 'Anh ôm cái', (t, u) => cvien11(t, u, ngoiGhe(860, t, { tayT: [28, -120], tayP: [-28, -106], gT: 1, gP: -1, vat: g('translate(0,-92)', hopLe(0, 0, .3, 0)) }, { mi: 1, lo: 1.6, mieng: .8, nhin: [0, .9] }), { z: 1.34 - .24 * u, y: 680, x: 880 })],
];
const TAP = taoTap({ so: 3, ten: 'Máy quẹt thẻ', tenTap: 'SỐ TỐI THIỂU · TẬP 3', moTen: 'Nghĩa mất việc', CANH, ket: ['TẬP 4', 'THẺ THỨ HAI'], GHEP2: ['hóa đơn', 'phong bì', 'công viên', 'công ty', 'tín dụng', 'điện thoại', 'giao dịch', 'từ chối', 'tổng đài', 'hạn mức', 'tiền mặt', 'cột điện', 'địa chỉ', 'nhẹ nhàng', 'kế toán', 'quần áo', 'trứng cuộn', 'nhân viên', 'thất nghiệp', 'bánh quy', 'thình thịch', 'sao kê', 'lì xì', 'tiền lẻ', 'phần trăm', 'mũ vàng', 'hồ nước'] });
const TIENG = [['sot_giay', 1, 'Nghĩa ký tên'], ['tram', 3, 'Máy kêu tạch', -17], ['tram', 3, 'Năm triệu Vẫn', -19], ['tram', 6, 'Bố ơi', -20], ['sot_giay', 5, 'Vân chia tiền'], ['cham', 5, 'Cô khóa lại', -20], ['tram', 9, 'Hạn mức của', -19], ['cham', 9, 'Đó là cái', -20]];
const khung = TAP.khung, HET = TAP.HET;
