// Không đồng, tập 1: Căn phòng trống. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const khoCuoi = { tl: 0, mg: 0, tv: 0 }, coTL = { mg: 0, tv: 0 }, coMG = { tv: 0 };
const gacT = (t, u, nd, o) => gac(t, u, nd, { ...khoCuoi, ...o });
const dem1 = (t, u, nd, o = {}) => gac(t, u, nd, { dem: 1, ...o }) + sangLen(960, 760, 760, '#ffcf7e', .42);
const giayChieu = (n = 7) => [[560, 955, -8], [690, 1000, 5], [830, 985, -4], [960, 1004, 6], [1090, 988, -5], [1230, 1000, 4], [1370, 955, 9]].slice(0, n).map(a => giay10(...a, 1.05)).join('');
const cuaPhong = (t, u, nd, z = 1.12, them = '') => gac(t, u, nd, { ...khoCuoi, cuaMo_: 1, z, x: 760, y: 600, them });
const nonBe = { mu: '#4f7f98' };
const xopDa = (x, y, k = 1, mo = 1) => g(`translate(${x},${y}) scale(${k})`, hop(-160, -170, 320, 170, '#f2f5f3', 12, 9) + p('M-150,-60H150', 'none', '#cfd8d6', 6) + (mo ? `<path d="M-146,-168H146V-120H-146z" fill="#8fb0b8"/>` + p('M-90,-126q30,-50 90,-30q60,-20 90,26z', '#b5655a', L, 6) + p('M-40,-140q30,-14 60,0', 'none', '#e6a79a', 7) + g('translate(196,-60) rotate(76)', hop(-160, -26, 320, 44, '#f2f5f3', 8, 8)) : hop(-172, -204, 344, 44, '#f2f5f3', 8, 9)));
const rau10 = (x, y, k = 1) => g(`translate(${x},${y}) scale(${k})`, `<ellipse rx="150" ry="44" fill="#fff" stroke="${L}" stroke-width="8"/>` + p('M-100,-6Q-70,-50 -10,-30Q50,-60 100,-8Q40,22 -100,-6z', '#6f9a4f', L, 6) + p('M-70,-14L-10,-22L50,-12M-20,-34L30,-2', 'none', '#4d7a38', 6));
const soiGuong = (t, u, d) => quay(960, 540, 1.02 + .05 * u, R9 + '2200" fill="#e0c99c"/>' + hop(520, 60, 880, 900, '#b98a62', 30, 13) + hop(560, 100, 800, 820, '#cfe6ea', 12, 8) + `<clipPath id="sg${_id}"><rect x="564" y="104" width="792" height="812"/></clipPath><g clip-path="url(#sg${_id++})">` + canNV('dat', 960, 850, 1.32, { mi: chop(t), ...d }, 1.5 * Math.sin(t)) + `<g transform="translate(960,850) scale(1.32) rotate(${1.5 * Math.sin(t)})">${tocLech}</g>` + p('M620,820L900,140', 'none', '#ffffff', 26, 'opacity=".22"') + '</g>') + gocToi;
const tocLech = p('M88,-352Q126,-340 122,-262L118,-196L100,-206L104,-260L78,-296z', NV.dat.toc, L, 6) + p('M-92,-340l-6,40l16,-18z', NV.dat.da, 'none', 0);
const khoDt = (t, u, m, s) => m;
const xeDuong = (t, u, nd, o = {}) => phoDung(t, o.x ?? 5000, GIO.nang, nd, u, o.z ?? 1.08);
const xeCho = (x, y, k = 1) => xeCu10(x, y, k) + doLap(x - 80 * k, y - 10 * k, k * .95);
const DDT = (t, x, o = {}, d = {}, z = 1.35, y = 1060) => D('dat', x, t, o, d, z, y);
const LDT = (t, x, o = {}, d = {}, z = 1.3, y = 1060) => D('linh', x, t, o, d, z, y);
const CANH = [
// 1
[1, 'Đầu tháng mười', (t, u) => dem1(t, u, hai10(t, { nhin: [.3, .6], lo: .9, mieng: .2 }, { nhin: [-.3, .6], lo: .9, mieng: .2 }) + giayChieu(), { z: 1.04 })],
[1, 'Trước mặt họ', (t, u) => bayTo(t, u)],
[1, 'Linh đọc từng', (t, u) => LI('gacdem', t, u, { lo: .7, mieng: .1, noi: .45 * tieng_(t), nhin: [-.1, .7] }, { x: 960, z: 1.4 })],
[1, 'Sáu trăm bốn', (t, u) => mayTinh(t, u, H(t, 1, 'Năm trăm ba', .01) ? '537.000' : '642.000', { nho: 'mỗi tháng' })],
[1, 'Nghe món nào', (t, u) => dem1(t, u, NG10('dat', 780, t, { tayT: [-20, -80], tayP: [20, -80], gT: 1, gP: -1, vat: hop(-24, -118, 48, 66, '#33404c', 6, 5) + hop(-18, -112, 36, 18, '#cfe0c4', 2) }, { nhin: [.1, .7], xoay: .2, lo: .5 }) + NG10('linh', 1130, t, {}, { nhin: [-.4, .5], xoay: -.3, lo: .6 }) + giayChieu(), { z: 1.14 })],
[1, 'Đạt bấm dấu', (t, u) => mayTinh(t, u, '=', { z: 1.04, nho: '' })],
[1, 'Mỗi tháng bảy', (t, u) => mayTinh(t, u, '7.252.000', { z: 1.1, nho: 'mỗi tháng' })],
[1, 'Linh nhìn con', (t, u) => LI('gacdem', t, u, { lo: 1.3, mieng: .3, nhin: [-.1, .7], nham: .05 }, { x: 960, z: 1.5 })],
[1, 'Cô đứng gội', (t, u) => haiSo(t, 1, 'Lương của Linh', '7.000.000', H(t, 1, 'lương được đúng', .3), 'Phải trả mỗi tháng', '7.252.000', KEM, '#ffb8a6')],
[1, 'Mà trong bảy', (t, u) => bayTo(t, u, 7, 1)],
[1, 'tới tận tối', (t, u) => baMat(t, u, ['dat', 'linh'], i => ({ lo: 1.2, mieng: .3, xoay: i ? -.4 : .4, nhin: [i ? -.6 : .6, 0] }), 'gacdem')],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Giữa ngõ trên')), 1],
[2, 'Giữa ngõ trên', (t, u) => gacT(t, u, D('dat', 800, t, { tayT: [-60, -60] }, { mieng: -.6, xoay: .2 }, 1.2, 1010) + D('linh', 1100, t, {}, { mieng: -.6, xoay: -.2 }, 1.2, 1010))],
[2, 'Chồng đi lắp', (t, u) => luoi + chanDung('dat', 620, 460, 250, { mieng: -.6, mi: chop(t) }, 'Đạt, lắp điều hòa') + lan_(H(t, 2, 'vợ gội đầu', .3), chanDung('linh', 1300, 460, 250, { mieng: -.6, mi: chop(t + 1) }, 'Linh, gội đầu'))],
[2, 'Hồi dọn về', (t, u) => gacT(t, u, '', { z: 1.08 })],
[2, 'Cũng chẳng có', (t, u) => gacT(t, u, '', { z: 1.24, x: 960, y: 760 })],
// 2
[3, 'Cưới xong tiền', (t, u) => chieuCoi(t, u, hy(1420, 300, 2.2) + [0, 1, 2, 3].map(i => lan_(noi(u, .08 + i * .12, .2 + i * .12), g(`translate(${470 + i * 190},${640 - 50 * (i % 2)}) rotate(${-8 + i * 6}) scale(1.7)`, toTien(0, 0, 0, '#6fa3b8', '500.000')))).join('') + g('translate(430,250) rotate(-7)', hop(-200, -110, 400, 220, C10.do, 10, 9) + hy(0, 0, 1.3, '#ffe08a')))],
[3, 'hai vợ chồng', (t, u) => chu9([['Còn đúng', 1, KEM, 110], ['4.000.000 đ', 1, '#ffd36a', 200]], 380)],
[3, 'Bà Hòa mẹ', (t, u) => luoi + chanDung('hoa', 960, 440, 290, { mieng: -.2, mi: Math.max(.18, chop(t)) }, 'Bà Hòa, mẹ của Linh')],
[3, 'Bà leo hai', (t, u) => cuaPhong(t, u, D('hoa', 330, t, {}, { xoay: .4, nhin: [.6, .2], lo: .9, mieng: .3, nham: .1 }, 1.25, 1020) + D('linh', 120, t, {}, { xoay: .4, nhin: [.5, .1], mieng: -.2 }, 1.2, 1000))],
[3, 'Trong phòng có', (t, u) => quay(960, 560, 1.02 + .04 * u, R9 + '1340" fill="#e0c99c"/>' + p('M-500,800H2500V1700H-500z', '#b08a62', L, 8) + lan_(1, quat10(420, 800, 1.7, t)) + lan_(H(t, 3, 'hai cái va', .25), vaLi(880, 806, '#7a5f8f', 1.6) + vaLi(1130, 800, '#4f7f98', 1.25)) + lan_(H(t, 3, 'và một cái', .25), g('translate(1600,690) scale(1.1)', p('M-90,-330Q0,-380 90,-330V130Q0,170 -90,130z', C10.chieu, L, 9) + p('M-90,-250Q0,-290 90,-250M-90,60Q0,96 90,60', 'none', C10.do, 12) + hy(0, -90, .95)))) + gocToi],
[3, 'Bà không bước', (t, u) => HO('hanhlang', t, u, { lo: 1, mieng: .3, nhin: [.3, .3] }, { x: 960, z: 1.4 })],
[3, 'Con gái tôi', (t, u) => HO('hanhlang', t, u, { lo: 1.2, mieng: .3, noi: .4 * dang(t, 3, 'Con gái tôi', 'Đạt đứng ngay'), nhin: [.5, .3] }, { x: 940, z: 1.56 })],
[3, 'Đạt đứng ngay', (t, u) => cuaPhong(t, u, D('dat', 170, t, { tayT: [-26, -96], tayP: [26, -96], gT: 1, gP: -1, vat: g('translate(0,-108)', hop(-52, -50, 104, 78, '#eef2f1', 22, 7) + hop(-56, -60, 112, 20, '#c8553d', 10, 6) + hop(-14, -74, 28, 14, '#33404c', 5, 4)) }, { xoay: .3, lo: 1.2, mieng: .1, nhin: [.4, 0] }, 1.3, 1020) + D('hoa', 460, t, {}, { xoay: .4, nhin: [.6, .3], lo: .8, mieng: .3 }, 1.25, 1040), 1.24)],
[3, 'Anh cười bảo', (t, u) => DAT('hanhlang', t, u, { lo: 1, mieng: -.4, noi: .5 * dang(t, 3, 'dạ con sắm', 'Bà về quê'), nhin: [-.3, 0], mohoi: .5 }, { x: 980, z: 1.44 })],
[3, 'Bà về quê', (t, u) => xeDuong(t, u, g('translate(1050,1010)', xeKhach(300 * u, 0, t * 200, 1)), { x: 5200, z: 1.04 })],
[3, 'Còn câu hỏi', (t, u) => gacT(t, u, '', { z: 1.16, y: 720 }) + `<rect width="1920" height="1080" fill="#0c1822" opacity=".35"/>` + chuTo('“Ngồi đất à?”', 960, 480, 150, '#fff3cf')],
// 3
[4, 'Thật ra hai', (t, u) => gacT(t, u, hai10(t, { mieng: -.8, noi: .3 * tieng_(t) }, { mieng: -.9 }, {}, { tayT: [-40, -80 - 12 * Math.sin(t * 2)] }) + g('translate(955,1010) scale(.9)', rau10(0, 0, .7)), { z: 1.1 })],
[4, 'đếm tiền cũng', (t, u) => chieuCoi(t, u, hy(960, 520, 3.2) + [0, 1, 2, 3, 4].map(i => toTien(560 + i * 200, 860 - 20 * (i % 2), -6 + i * 3, ['#c9705c', '#6fa3b8', '#8fae6a'][i % 3], ['200.000', '500.000', '100.000'][i % 3], 1.3)).join(''))],
[4, 'Một tối Linh', (t, u) => gacT(t, u, NG10('dat', 900, t, {}, { mieng: -.3, nhin: [0, -.2], xoay: .1 }, 1.25, 985) + g('', D('linh', 1130, t, { tayT: [-96, -178 - 6 * Math.sin(t * 6)], tayP: [-40, -190], vat: keoBep(-112, -196 - 6 * Math.sin(t * 6), -70, .62) }, { xoay: -.4, nhin: [-.6, .5], mieng: -.2, lo: .2 }, 1.15, 960)), { z: 1.2, y: 640, dem: 1 }) + sangLen(1000, 600, 800, '#ffcf7e', .38)],
[4, 'Cô chỉ được', (t, u) => LI('tiemtoc', t, u, { lo: .3, mieng: -.2, nhin: [.5, -.2] }, { x: 900, z: 1.38 })],
[4, 'chứ mơ thành', (t, u) => tiemToc(t, u, D('thocat', 700, t, { tayP: [70, -170], gP: -1, vat: keoBep(80, -196, 20, .6) }, { mieng: -.6 }, 1.3, 1060) + D('linh', 1240, t, {}, { xoay: -.4, nhin: [-.6, -.1], mieng: -.3 }, 1.25, 1060))],
[4, 'Cắt xong tóc', (t, u) => soiGuong(t, u, { lo: .2, mieng: -.1, nhin: [.3, -.5] })],
[4, 'Anh soi gương', (t, u) => soiGuong(t, u, { lo: -.1, mieng: -.9, nhin: [0, 0], noi: .4 * dang(t, 4, 'đẹp', 'Hôm sau anh') })],
[4, 'Hôm sau anh', (t, u) => xeDuong(t, u, DIBO('dat', 760 + 260 * u, t, {}, { mu: '#4f7f98', mieng: -.5 }, 1.35, 1010), { x: 4700 + 60 * u })],
[4, 'Phòng không có', (t, u) => gacT(t, u, xopDa(960, 960, 1.5, 0), { z: 1.1 })],
[4, 'Một trưa tháng', (t, u) => gacT(t, u, xopDa(960, 960, 1.5, 1) + `<ellipse cx="960" cy="985" rx="${200 + 140 * u}" ry="26" fill="#a9d6e0" opacity=".7"/>` + sangLen(1700, 340, 700, '#ffe6a0', .5), { z: 1.16, y: 660 })],
[4, 'Linh đi làm', (t, u) => gacT(t, u, xopDa(1160, 985, 1.2, 1) + D('linh', 830, t, { tayP: [96, -110], gP: -1 }, { xoay: .4, nhin: [.6, .7], lo: 1.2, mieng: .5 }, 1.25, 1010), { z: 1.12 })],
[4, 'Miếng thịt mua', (t, u) => gacT(t, u, xopDa(960, 960, 1.5, 1) + [0, 1, 2].map(i => p(`M${870 + i * 90},${690 + 8 * Math.sin(t * 2 + i)}q24,-34 0,-64t0,-64`, 'none', '#8aa05a', 9, 'opacity=".7"')).join(''), { z: 1.4, x: 960, y: 800 })],
[4, 'Cô đem đổ', (t, u) => banGo('#c7a866', '#b0914f') + rau10(700, 600, 2.1) + diaTrung(1300, 600, 2, t) + gocToi],
[4, 'Cô bảo không', (t, u) => LI('gac', t, u, { lo: .7, mieng: -.5, noi: .5 * dang(t, 4, 'không sao đâu', 'Đạt nghe hai'), nhin: [-.4, .1] }, { x: 980, z: 1.44 })],
[4, 'Đạt nghe hai', (t, u) => DAT('gac', t, u, { lo: 1.3, mieng: .4, nhin: [.2, .7], nham: .2 }, { x: 940, z: 1.48 })],
// 4
[5, 'Chủ nhật hai', (t, u) => dienMay(t, u, DIBO('dat', 760 + 60 * u, t, {}, { mieng: -.3, nhin: [.5, 0] }, 1.3, 1060) + DIBO('linh', 1040 + 60 * u, t + .5, {}, { mieng: -.4, nhin: [.5, 0] }, 1.25, 1060), { bang: 0 })],
[5, 'Cái tủ lạnh', (t, u) => '<rect width="1920" height="1080" fill="#e4edf0"/>' + p('M0,900H1920V1080H0z', '#c3ced2', L, 8) + tuLanh(620, 960, 1.9) + g('translate(1260,470) rotate(-4)', hop(-330, -150, 660, 300, '#ffe08a', 16, 11) + chu(0, 40, '7.200.000 đ', 88, '#a33c2c', 800, 'middle')) + gocToi],
[5, 'Linh kéo tay', (t, u) => dienMay(t, u, D('dat', 860, t, {}, { xoay: .3, nhin: [.5, .1], lo: .5 }, 1.4, 1080) + D('linh', 1130, t, { tayT: [-104, -96], gT: 1 }, { xoay: -.4, nhin: [-.5, -.1], noi: .5 * tieng_(t), lo: .3 }, 1.35, 1080), { z: 1.14, bang: 0 })],
[5, 'mỗi tháng một', (t, u) => bang9([['Để dành mỗi tháng', '1.500.000', 1], ['Tới tháng tám', 'đủ mua', H(t, 5, 'tới tháng tám', .3), '#8fd6a8']], 340)],
[5, 'Đạt nhẩm tính', (t, u) => DAT('dienmay', t, u, { lo: .6, mieng: .1, nhin: [.2, -.5], noi: .5 * dang(t, 5, 'Tháng tám thì', 'Cậu nhân viên') }, { x: 960, z: 1.42 })],
[5, 'Cậu nhân viên', (t, u) => dienMay(t, u, D('dat', 560, t, {}, { xoay: .3, nhin: [.6, 0] }, 1.3, 1070) + D('linh', 790, t, {}, { xoay: .3, nhin: [.6, 0] }, 1.25, 1070) + D('nvdm', tron(1500, 1220, em(kep(u * 2))), t, { tayT: [-84, -120], gT: 1 }, { xoay: -.4, nhin: [-.5, 0], mieng: -.8 }, 1.3, 1070), { bang: 0 })],
[5, 'Anh chị trả', (t, u) => ND_('dienmay', t, u, { lo: .2, mieng: -.8, noi: .6 * tieng_(t), nhin: [-.3, 0] }, { x: 980, z: 1.44 })],
[5, 'Trả trước không', (t, u) => haiSo(t, 1, 'Trả trước', '0 ĐỒNG', H(t, 5, 'lãi suất không', .25), 'Lãi suất', '0%')],
[5, 'Mỗi tháng có', (t, u) => haiSo(t, 1, 'Mỗi tháng', '600.000', H(t, 5, 'chỉ bằng một', .25), 'Chỉ bằng', '1 bữa nhậu')],
[5, 'Đạt không nhậu', (t, u) => DAT('dienmay', t, u, { lo: .3, mieng: -.1, nhin: [.3, .2] }, { x: 940, z: 1.46 })],
[5, 'Chỉ cần cái', (t, u) => luoi + g(`translate(620,500) rotate(-5) scale(${1.05 + .04 * u})`, hop(-300, -190, 600, 380, '#cfe6dc', 22, 11) + hop(-264, -110, 170, 220, '#f3f0e6', 6, 6) + `<g transform="translate(-179,90) scale(.32)">${dauNV('dat', { mi: 0 })}</g>` + chu(-60, -100, 'CĂN CƯỚC', 52, '#a33c2c', 800) + p('M-60,-40H250M-60,20H210M-60,80H240', 'none', '#8aa79c', 14)) + lan_(H(t, 5, 'mười lăm phút', .25), chuTo('15 PHÚT', 1390, 560, 170, '#ffd36a'))],
[5, 'Tới lúc ký', (t, u) => toGop(t, u, 'TRẢ GÓP TỦ LẠNH', [['Tiền máy', '600.000 đ', 1], ['Bảo hiểm khoản vay', '30.000 đ', H(t, 5, 'ba mươi nghìn', .25), '#b5402f'], ['Phí thu hộ', '12.000 đ', H(t, 5, 'mười hai nghìn', .25), '#b5402f'], ['Mỗi tháng', '642.000 đ', 1, '#b5402f']], { ky: -1 })],
[5, 'Lãi thì vẫn', (t, u) => ND_('dienmay', t, u, { lo: .1, mieng: -.9, noi: .5 * tieng_(t), nhin: [-.3, .1] }, { x: 960, z: 1.5 })],
[5, 'Đạt gật đầu', (t, u) => toGop(t, u, 'TRẢ GÓP TỦ LẠNH', [['Tiền máy', '600.000 đ', 1], ['Bảo hiểm khoản vay', '30.000 đ', 1, '#b5402f'], ['Phí thu hộ', '12.000 đ', 1, '#b5402f'], ['Mỗi tháng', '642.000 đ', 1, '#b5402f']], { ky: em(kep(u * 2.4 - .5)), z: 1.05 })],
[5, 'Trả mười hai', (t, u) => bang9([['42.000 × 12 tháng', '504.000 đ', 1, '#ffb8a6'], ['Lãi suất', '0%', H(t, 5, 'Lãi đúng là', .3), '#8fd6a8']], 340)],
[5, 'Chỉ có tiền', (t, u) => the0(t, u, '0%', 'nhưng thêm 504.000 đ')],
// 5
[6, 'Tối ấy tủ', (t, u) => gac(t, u, D('linh', 1190, t, { tayP: [90, -140], gP: -1 }, { xoay: .4, nhin: [.5, 0], mieng: -.6 }, 1.2, 1000) + D('dat', 820, t, {}, { xoay: .3, nhin: [.6, 0], mieng: -.6 }, 1.25, 1010), { ...coTL })],
[6, 'Hai vợ chồng', (t, u) => gac(t, u, NG10('dat', 760, t, {}, { xoay: .5, nhin: [.8, -.1], mieng: -.6 }) + NG10('linh', 1070, t, {}, { xoay: .4, nhin: [.8, -.1], mieng: -.8 }), { ...coTL, dem: 1, tlo: { mo: 1, sang: 1, nd: hop(-70, -106, 34, 36, '#f0ead8', 14, 4) + hop(-28, -106, 34, 36, '#f0ead8', 14, 4) + hop(34, -260, 34, 88, '#7fb5c8', 8, 5) } }) + sangLen(1470, 580, 620, '#fff0b8', .75)],
[6, 'Trong tủ mới', (t, u) => '<rect width="1920" height="1080" fill="#22303f"/>' + quay(960, 540, 1.02 + .05 * u, hop(420, -60, 1080, 1300, '#dfe9ec', 40, 14) + hop(480, 0, 960, 1300, '#fff8dc', 20, 8) + `<circle cx="960" cy="60" r="44" fill="#fffbe6" stroke="#e8d79a" stroke-width="6"/>` + p('M484,420H1436M484,860H1436', 'none', '#a9bcc4', 14) + g('translate(720,410) scale(2.2)', hop(-28, -120, 56, 120, '#7fb5c8', 12, 5) + hop(-14, -146, 28, 28, '#4f7f98', 5, 4)) + [1040, 1190].map(x => `<ellipse cx="${x}" cy="796" rx="52" ry="64" fill="#f3e2c4" stroke="${L}" stroke-width="8"/>`).join('')) + sangLen(960, 80, 900, '#fff3c0', .5) + gocToi],
[6, 'Linh cười sáng', (t, u) => LI('gacdem', t, u, { lo: 0, mieng: -1, noi: .4 * dang(t, 6, 'sáng như nhà', 'Cô chụp ảnh'), nhin: [.4, -.1] }, { x: 960, z: 1.46, sl: .7, mau: '#fff0b8' })],
[6, 'Cô chụp ảnh', (t, u) => tin9(t, u, [['a', -270, ['Tủ lạnh nhà con', 'đây mẹ ơi'], 1, 0, 0, 40], ['b', -60, ['Được đấy'], H(t, 6, 'nhắn lại hai', .3), 0, 0, 56]], { gio: '20:40', ten: 'Mẹ' })],
[6, 'Đạt đọc hai', (t, u) => DAT('gacdem', t, u, { lo: .2, mieng: -.8, nhin: [0, .7] }, { x: 960, z: 1.46, sl: .5 })],
// 6
[7, 'Ở tiệm mỗi', (t, u) => goiDau(t, u, 0)],
[7, 'Dầu gội ngấm', (t, u) => tayNut(t, u)],
[7, 'Tối về cô', (t, u) => gac(t, u, NG10('linh', 960, t, { tayT: [-30, -26 + 8 * Math.sin(t * 6)], tayP: [30, -26 - 8 * Math.sin(t * 6)], gT: 1, gP: -1 }, { nhin: [0, .7], lo: .7, mieng: .2 }, 1.15, 940) + chau10(960, 1040, 1, t), { ...coTL, ch: 0, dem: 1 }) + sangLen(960, 640, 800, '#ffcf7e', .35)],
[7, 'Áo của Đạt', (t, u) => chauTren(t, u, 0)],
[7, 'Giữa tháng tư', (t, u) => gac(t, u, D('dat', 180, t, {}, { xoay: .5, nhin: [.7, .3], lo: 1, mieng: .2 }, 1.2, 1000) + NG10('linh', 1130, t, { tayT: [-30, -26 + 8 * Math.sin(t * 6)], tayP: [30, -26 - 8 * Math.sin(t * 6)], gT: 1, gP: -1 }, { xoay: .5, nhin: [.3, .7], lo: 1, mieng: .4 }, 1.15, 940) + chau10(1140, 1040, 1, t), { ...coTL, ch: 0, cuaMo_: 1, z: 1.06, x: 900 })],
[7, 'Nước trong chậu', (t, u) => chauTren(t, u, 1)],
[7, 'Anh kéo tay', (t, u) => tayNut(t, u, 0, 1)],
[7, 'Linh giấu tay', (t, u) => LI('gac', t, u, { lo: 1, mieng: -.4, noi: .5 * dang(t, 7, 'em không đau', 'Hôm sau có'), nhin: [-.5, .3] }, { x: 1000, z: 1.46 })],
[7, 'Hôm sau có', (t, u) => gac(t, u, D('dat', 720, t, { tayT: [-96, -140], gT: 1 }, { xoay: -.3, nhin: [-.5, .1], mieng: -.7 }, 1.25, 1010) + D('linh', 1010, t, {}, { xoay: -.3, nhin: [-.6, .1], mieng: .2, lo: .9 }, 1.2, 1010), { ...coMG })],
[7, 'Cũng lãi suất', (t, u) => haiSo(t, 1, 'Lãi suất', '0%', H(t, 7, 'Mỗi tháng năm', .25), 'Mỗi tháng', '537.000')],
[7, 'Linh mắng chồng', (t, u) => LI('gac', t, u, { lo: -.9, mieng: .5, noi: .7 * tieng_(t), nhin: [-.4, 0], nham: .02 }, { x: 980, z: 1.46 })],
[7, 'Rồi cô úp', (t, u) => gac(t, u, NG10('linh', 640, t, { tayT: [-80, -120], tayP: [10, -150], gP: 1, nghieng: -20 }, { mi: 1, lo: 1, mieng: .3, xoay: -.4 }, 1.15, 930) + D('dat', 900, t, {}, { xoay: -.4, nhin: [-.6, .3], lo: .8, mieng: -.2 }, 1.25, 1010), { ...coMG, z: 1.2, x: 700, y: 680 })],
[7, 'Từ bé tới', (t, u) => LI('gac', t, u, { mi: .8, lo: 1.1, mieng: -.4, nhin: [0, .4] }, { x: 960, z: 1.5 }) + le(960, 1.5, t)],
// 7
[8, 'Vậy là có', (t, u) => luoi + g('translate(560,520) scale(1.25)', tuLanh(0, 210, .95)) + g('translate(1360,520) scale(1.25)', mayGiat(0, 210, 1.1, t)) + lan_(H(t, 8, 'Tủ lạnh đóng', .25), chuTo('ngày 3', 560, 190, 100, '#ffd36a')) + lan_(H(t, 8, 'Máy giặt đóng', .25), chuTo('ngày 12', 1360, 190, 100, '#ffd36a'))],
[8, 'Mỗi lần đóng', (t, u) => DN10(t, u, [[-60, ['Đã nhận', '642.000 đ', 'cảm ơn anh Đạt'], 1, '#e8f3ee', DEN, 44], [140, ['Đã nhận', '537.000 đ'], H(t, 8, 'rồi mấy hôm', .3), '#e8f3ee', DEN, 44]], { gio: '12:05' })],
[8, 'Chưa lần nào', (t, u) => haiSo(t, 1, 'Mồng ba', '642.000', 1, 'Ngày mười hai', '537.000') + lan_(noi(u, .15, .3), chuTo('+', 960, 480, 180, '#ffb8a6')) + lan_(H(t, 8, 'Mà cũng chẳng', .3), chuTo('= ?', 960, 730, 200, '#ffb8a6'))],
[8, 'Cuối tháng tư', (t, u) => DN10(t, u, [[-210, ['Cảm ơn anh Đạt', 'đã thanh toán', 'đúng hạn'], 1, '#e8f3ee', DEN, 46], [60, ['Hạn mức mới', '30.000.000 đ'], H(t, 8, 'Hạn mức mua', .3), '#fff3cf', '#a33c2c', 54]], { gio: '19:20' })],
[8, 'Đạt giơ điện', (t, u) => gac(t, u, D('dat', 800, t, { tayP: [96, -170], gP: -1, vat: hop(82, -230, 40, 68, '#11181f', 5, 4) + hop(87, -224, 30, 54, '#ffe9b8', 2) }, { xoay: .4, nhin: [.6, 0], mieng: -.9 }, 1.3, 1020) + D('linh', 1130, t, {}, { xoay: -.3, nhin: [-.5, 0], mieng: -.3, lo: .3 }, 1.25, 1020), { ...coMG, z: 1.12 })],
[8, 'Em thấy chưa', (t, u) => DAT('gac', t, u, { lo: .1, mieng: -.9, noi: .6 * tieng_(t), nhin: [.4, 0] }, { x: 940, z: 1.46 })],
[8, 'Người đi vay', (t, u) => chu9([['Người đi vay: lời khen', 1, KEM, 100], ['Người cho vay: lời mời', H(t, 8, 'Với người cho', .3), '#ffb8a6', 118]], 440)],
// 8
[9, 'Đầu tháng năm', (t, u) => xeDuong(t, u, `<circle cx="1500" cy="180" r="90" fill="#ffe28a" stroke="${L}" stroke-width="8"/>` + g(`translate(${620 + 340 * u},1000)`, xeCho(0, 0, 1.1) + g('translate(-60,-130) scale(1.1)', nguoi('dat', { chanT: [70, 90], chanP: [90, 90], tayT: [120, -80], tayP: [130, -80], dau: { mu: '#4f7f98', xoay: .6, nhin: [.6, 0], lo: .3 } }))), { x: 4600 + 260 * u })],
[9, 'Anh đi cái', (t, u) => luoi + xeCu10(760, 850, 1.7) + caGo(1450, 470, 1.35, 5 * Math.sin(t * 1.6))],
[9, 'Một buổi trưa', (t, u) => xeDuong(t, u, xeCho(900, 1000, 1.15) + khoi(690, 880, t, 7, 1.4) + D('dat', 1180, t, {}, { xoay: -.4, nhin: [-.5, .5], lo: 1.2, mieng: .5, mohoi: .7 }, 1.3, 1010), { x: 5000 })],
[9, 'Sau xe còn', (t, u) => luoi + doLap(780, 780, 1.75) + lan_(H(t, 9, 'và một nhà', .3), hop(1230, 330, 440, 250, '#eef2f1', 40, 10) + chu(1450, 440, 'Khách', 60, DEN, 800, 'middle') + chu(1450, 520, 'đang chờ', 60, '#b5402f', 800, 'middle'))],
[9, 'Đạt dắt bộ', (t, u) => xeDuong(t, u, xeCho(940, 1000, 1.1) + DIBO('dat', 925, t, { tayP: [120, -120], tayT: [90, -100] }, { lo: 1, mieng: .5, mohoi: 1, mu: '#4f7f98' }, 1.3, 1010), { x: 5000 + 700 * u })],
[9, 'Tới một chỗ', (t, u) => phoBien(t, u, p('M900,890H1900V1100H820z', '#2c363d', 'none', 0, 'opacity=".35"') + xeCho(1500, 1010, .95) + g('translate(1120,960) scale(1.2)', nguoi('dat', { chan: 'coi', tayT: [-26, -60], tayP: [30, -60], tho: Math.sin(t * 3), dau: { mi: .8, lo: .8, mieng: .5, mohoi: 1 } })), { z: 1.2, x: 1200, y: 700, xb: 1330 })],
[9, 'Rồi anh ngẩng', (t, u) => DAT('pho', t, u, { lo: .5, mieng: .3, nhin: [.1, -.8], nham: 0, mohoi: 1 }, { x: 960, z: 1.46 })],
[9, 'Bóng râm ấy', (t, u) => phoBien(t, u, '', { z: 1.02 + .14 * u, xb: 960, kb: 1.08, y: 520 })],
[9, 'Đạt mừng quá', (t, u) => luoi + g('translate(420,560)', tuLanh(0, 220, 1)) + g('translate(960,560)', mayGiat(0, 220, 1.2, t)) + g('translate(1530,560)', xm9(0, 210, 1)) + [420, 960, 1530].map((x, i) => lan_(i < 2 ? 1 : 1, chuTo('0', x, 250, 210, '#ffd36a'))).join('')],
[9, 'Anh đứng dậy', (t, u) => tiemXM(t, u, DIBO('dat', 760 + 300 * u, t, {}, { mieng: -.7 }, 1.35, 1060))],
[9, 'Hai số không', (t, u) => luoi + chuTo('0', 560, 560, 420, '#ffb8a6') + chuTo('0', 1360, 560, 420, '#ffd36a') + lan_(H(t, 9, 'Nhưng một số', .3), chu(560, 720, 'tiền trả trước', 80, KEM, 800, 'middle')) + lan_(H(t, 9, 'còn một số', .3), chu(1360, 720, 'tiền lãi', 80, KEM, 800, 'middle'))],
[9, 'Đạt chỉ nhìn', (t, u) => the0(t, u, '0', 'TRẢ TRƯỚC 0 ĐỒNG', { z: 1.04 })],
];
const TAP = taoTap({ so: 1, ten: 'Căn phòng trống', tenTap: 'KHÔNG ĐỒNG · TẬP 1', moTen: 'Họ mới cưới', CANH, ket: ['TẬP 2', 'HAI SỐ KHÔNG'], GHEP2: ['trả góp', 'tủ lạnh', 'máy giặt', 'điều hòa', 'hợp đồng', 'gội đầu', 'tiệm tóc', 'vợ chồng', 'nhân viên', 'phần trăm', 'bảo hiểm', 'thu hộ', 'hạn mức', 'xe máy', 'điện thoại', 'va li', 'siêu thị', 'điện máy', 'tài chính', 'lãi suất'] });
const TIENG = [['sot_giay', 1, 'Trước mặt họ', -21], ['phim', 1, 'Sáu trăm bốn', -20], ['phim', 1, 'Đạt bấm dấu', -18], ['tram', 1, 'Mỗi tháng bảy', -17], ['go_cua', 3, 'Bà leo hai', -21], ['tram', 3, 'Còn câu hỏi', -19], ['sot_giay', 5, 'Đạt gật đầu', -19], ['ting', 6, 'nhắn lại hai', -20], ['ting', 8, 'Mỗi lần đóng', -21], ['ting', 8, 'Cuối tháng tư', -19], ['tram', 9, 'Bóng râm ấy', -18]];
const khung = TAP.khung, HET = TAP.HET;
