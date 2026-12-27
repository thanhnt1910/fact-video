// Không đồng, tập 3: Người tên Trang. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const demG = (t, u, nd, o = {}) => gac(t, u, nd, { dem: 1, ...o }) + sangLen(960, 740, 760, '#ffcf7e', .36);
const phongTam = (t, u) => quay(960, 540, 1.03 + .05 * u, R9 + '2200" fill="#9fb8bf"/>' + [...Array(12)].map((_, i) => p(`M${-100 + i * 190},-100V1200`, 'none', '#8ba6ae', 5)).join('') + [...Array(8)].map((_, i) => p(`M-300,${i * 160}H2300`, 'none', '#8ba6ae', 5)).join('') + hop(540, 60, 840, 1300, '#dfe9ec', 6, 13) + hop(600, 120, 720, 900, '#c3dbe2', 6, 7) + `<g opacity=".45">` + g('translate(960,1000) scale(1.7)', nguoi('dat', { chan: 'an', tayT: [-40, -240], tayP: [40, -240 + 10 * Math.sin(t * 5)], dau: { mi: 1 } })) + '</g>' + hop(600, 120, 720, 900, '#dff0f4', 6, 0, L, 'opacity=".45"') + [...Array(26)].map((_, i) => p(`M${640 + i * 26},${140 + ((t * 700 + i * 137) % 820)}v54`, 'none', '#ffffff', 7, 'opacity=".7"')).join('') + `<circle cx="1270" cy="640" r="18" fill="#5b6b73" stroke="${L}" stroke-width="7"/>`) + gocToi;
const tinTrang = (t, u, k1 = 1, k2 = 1, z = 1.16) => tin9(t, u, [['b', -270, ['Anh Đạt ơi, tháng', 'này anh chuyển', 'cho em nhé'], k1, 0, 0, 42], ['b', -40, ['Vẫn 1.500.000 ạ'], k2, '#fff3cf', '#a33c2c', 46]], { gio: '23:04', ten: 'Trang', z });
const quet = (t, x, o = {}, d = {}) => D('linh', x, t, { tayT: [-10, -130 + 6 * Math.sin(t * 3)], tayP: [56, -84 + 6 * Math.sin(t * 3)], gT: 1, gP: -1, vat: g(`rotate(${6 * Math.sin(t * 3)})`, p('M-34,-196L130,196', 'none', L, 16) + p('M-34,-196L130,196', 'none', '#c79a5b', 8) + p('M104,176L176,214L150,262L82,232z', '#e2b04a', L, 7)), ...o }, { nhin: [.2, .7], ...d }, 1.25, 1040);
const thoCat = (t, x, dd = {}) => ghe10(x + 190, 1010, 1) + D('khach', x + 190, t, { chan: 'an', tayT: [-40, -30], tayP: [40, -30] }, { nhin: [0, .1] }, 1.05, 985) + D('thocat', x, t, { tayP: [120, -214 + 5 * Math.sin(t * 7)], gP: -1, vat: keoBep(134, -226 + 5 * Math.sin(t * 7), 70, .6) }, { xoay: .4, nhin: [.6, .1], mieng: -.2, ...dd }, 1.3, 1060);
const DK = (t, u, ten, o = {}) => toGop(t, u, 'ĐĂNG KÝ LỚP CẮT TÓC', [['Học phí', '18.000.000 đ', 1], ['Mỗi tháng', '1.500.000 đ', 1, '#b5402f'], ['Khai giảng', 'giữa tháng 10', 1], ['Học viên', ten, 1, '#1f4f9a']], { ng: 'Người đóng', ...o });
const DEM_ = /^(Bà bảo tiền)/;
const CANH = [
// 1
[1, 'Cuối tháng tám', (t, u) => phongTam(t, u)],
[1, 'Điện thoại của', (t, u) => demG(t, u, NG10('linh', 700, t, {}, { xoay: .2, nhin: [.3, .3], lo: .3 }) + g('translate(1120,985)', p('M-46,-10L-30,-34H50L34,-10z', '#11181f', L, 5) + p('M-34,-13L-22,-31H42L30,-13z', '#cfeaf4', 'none', 0)) + sangLen(1120, 940, 260, '#cfeaf4', .8), { z: 1.12, y: 680 })],
[1, 'Linh không định', (t, u) => LI('gacdem', t, u, { lo: .5, mieng: .1, nhin: [.3, .7] }, { x: 940, z: 1.44, sl: .6, mau: '#cfeaf4' })],
[1, 'Anh Đạt ơi', (t, u) => tinTrang(t, u, 1, H(t, 1, 'Vẫn một triệu', .25))],
[1, 'Tên người gửi', (t, u) => chu9([['TRANG', 1, '#ffb8a6', 300]], 580)],
[1, 'Tiếng nước trong', (t, u) => demG(t, u, NG10('linh', 760, t, {}, { xoay: .4, nhin: [.7, 0], lo: 1.1, mieng: .3 }, 1.15), { z: 1.2, y: 700, x: 860 })],
[1, 'Trong danh bạ', (t, u) => LI('gacdem', t, u, { lo: 1.2, mieng: .4, nhin: [-.2, .3], nham: 0 }, { x: 960, z: 1.5, sl: .5, mau: '#cfeaf4' })],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Đạt lắp điều')), 1],
[2, 'Đạt lắp điều', (t, u) => luoi + chanDung('dat', 620, 460, 250, { mieng: -.6, mi: chop(t) }, 'Đạt, lắp điều hòa') + lan_(H(t, 2, 'Linh gội đầu', .3), chanDung('linh', 1300, 460, 250, { mieng: -.6, mi: chop(t + 1) }, 'Linh, gội đầu'))],
[2, 'Mới cưới nửa', (t, u) => gac(t, u, hai10(t, { mieng: -.2, lo: .4 }, { mieng: -.2, lo: .4 }))],
[2, 'Mỗi tháng đóng', (t, u) => haiSo(t, 1, 'Năm món, mỗi tháng', '5 triệu', H(t, 2, 'mà chưa ai', .3), 'Tổng cộng', 'chưa ai cộng', '#ffd36a', '#ffb8a6')],
[2, 'Rồi sang tháng', (t, u) => bayTo(t, u, 7, .92)],
// 2
[3, 'Tháng bảy Linh', (t, u) => phoDung(t, 5200, GIO.nang, D('linh', 640, t, { tayP: [60, -40], vat: g('translate(66,-34)', hop(-40, 0, 80, 60, '#5aa79a', 8, 6) + p('M-20,0Q0,-34 20,0', 'none', L, 7)) }, { xoay: .4, nhin: [.7, 0], mieng: -.5 }, 1.25, 1000) + D('dat', 1260, t, { tayT: [-30, -80], tayP: [30, -80] }, { xoay: .3, nhin: [.5, .4], lo: .9, mieng: .3 }, 1.3, 1010), u, 1.06)],
[3, 'Bộ máy khoan', (t, u) => luoi + [0, 1].map(i => khoanTay(400 + i * 480, 330, 1.05)).join('') + lan_(H(t, 3, 'mà thợ thì', .3), [0, 1, 2, 3, 4].map(i => chanDung(['tho', 'baytho', 'haitho', 'giaohang', 'dat'][i], 330 + i * 315, 680, 115, { lo: i === 4 ? 1 : .2, mi: chop(t + i) })).join('')) + chuTo('2 bộ', 1500, 360, 120, '#ffd36a')],
[3, 'Anh phải đợi', (t, u) => DAT('pho', t, u, { lo: 1, mieng: .3, nhin: [.3, .5], mohoi: .5 }, { x: 960, z: 1.42 })],
[3, 'Khách chờ lâu', (t, u) => mat('khach', 'canho', t, u, { lo: -1, mieng: .6, noi: .9 * tieng_(t), nhin: [-.4, .1], nham: 0 }, { x: 980, z: 1.44 })],
[3, 'Đạt cúi đầu', (t, u) => canHo(t, u, D('khach', 1240, t, { tayT: [-40, -110], tayP: [40, -110], gT: 1, gP: -1 }, { xoay: -.4, nhin: [-.6, 0], lo: -.8, mieng: .4 }, 1.3, 1040) + D('dat', 700, t, { nghieng: 14, tayT: [-30, -60], tayP: [40, -60] }, { nhin: [.2, .9], lo: 1.2, mieng: .4, nham: .5 }, 1.3, 1040), { bang: 0, vach: 0 })],
[3, 'Có lần anh', (t, u) => gac(t, u, hai10(t, { noi: .5 * tieng_(t), mieng: -.2 }, { nhin: [-.6, 0], xoay: -.4, lo: .3 }), { z: 1.14 })],
[3, 'thì được nhận', (t, u) => haiSo(t, 1, 'Có đồ nghề riêng', 'việc ngoài', H(t, 3, 'một buổi tối', .3), 'Một buổi tối', '+ mấy trăm', '#ffd36a', '#8fd6a8')],
[3, 'Kể xong anh', (t, u) => DAT('gac', t, u, { lo: .8, mieng: -.7, noi: .5 * dang(t, 3, 'để sau vậy', 'Tuần ấy Linh'), nhin: [.3, .2] }, { x: 940, z: 1.44 })],
[3, 'Tuần ấy Linh', (t, u) => cuaHangDC(t, u, D('linh', 960, t, {}, { xoay: .3, nhin: [.5, -.3], mieng: -.2 }, 1.35, 1060))],
[3, 'Bộ đồ nghề', (t, u) => '<rect width="1920" height="1080" fill="#d5cdb4"/>' + p('M0,820H1920V1080H0z', '#a99a84', L, 8) + boDoNghe(720, 660, 1.35) + g('translate(1500,360) rotate(5)', hop(-300, -115, 600, 230, '#ffe08a', 16, 11) + chu(0, 34, '8.400.000 đ', 84, '#a33c2c', 800, 'middle')) + gocToi],
[3, 'Đang có trả', (t, u) => the0(t, u, '0%', 'chỉ tới hết tháng')],
[3, 'Mỗi tháng bảy', (t, u) => toGop(t, u, 'TRẢ GÓP ĐỒ NGHỀ', [['Giá', '8.400.000 đ', 1], ['Mỗi tháng', '747.000 đ', 1, '#b5402f'], ['Người mua', 'Linh', 1]], { ky: H(t, 3, 'Cô ký rồi', .6), kys: 1 })],
[3, 'rồi gửi lại', (t, u) => cuaHangDC(t, u, hop(1080, 800, 900, 400, '#7d5636', 4, 10) + boDoNghe(1320, 730, .62, 0) + D('linh', 820, t, { tayP: [100, -120], gP: -1 }, { xoay: .4, nhin: [.6, .2], mieng: -.7 }, 1.35, 1060), { z: 1.1 })],
[3, 'Cô định để', (t, u) => ngay9(t, u, '10', 'CUỐI THÁNG')],
// 3
[4, 'Cũng tháng bảy', (t, u) => tiemToc(t, u, thoCat(t, 1150) + quet(t, 620))],
[4, 'Quét tới bên', (t, u) => tiemToc(t, u, thoCat(t, 1180) + quet(t, 860, {}, { xoay: .5, nhin: [.8, -.1], lo: .1 }), { z: 1.18, x: 1040, y: 640 })],
[4, 'Người ta cắt', (t, u) => { const k = Math.sin(t * 7) > .3 ? 1 : 0; return luoi + keoBep(620, 560, 20 - 14 * k, 2.6) + chu(620, 830, 'tay thợ chính', 60, KEM, 700, 'middle') + chanDung('linh', 1300, 440, 230, { xoay: -.5, nhin: [-.8, 0], lo: .1, mi: chop(t) }) + chu(1300, 830, 'tay Linh cũng nhúc nhích', 60, '#ffd36a', 700, 'middle'); }],
[4, 'Tay cầm cái', (t, u) => tiemToc(t, u, quet(t, 960, {}, { xoay: .5, nhin: [.8, -.1], lo: .3 }), { z: 1.2, y: 650 })],
[4, 'Đạt đứng nhìn', (t, u) => mat('dat', 'pho', t, u, { lo: .8, mieng: -.1, nhin: [-.2, .1], nham: .05 }, { x: 960, z: 1.46 })],
[4, 'Mấy hôm sau', (t, u) => lopToc(t, u, D('trang', 1130, t, { tayT: [-90, -110], gT: 1 }, { xoay: -.4, nhin: [-.6, 0], mieng: -.6 }, 1.35, 1060) + D('dat', 740, t, {}, { xoay: .4, nhin: [.6, 0], mieng: -.2 }, 1.4, 1070))],
[4, 'Cô giáo tên', (t, u) => luoi + chanDung('trang', 960, 440, 290, { mieng: -.6, mi: chop(t) }, 'Trang, cô dạy cắt tóc')],
[4, 'Khóa mới khai', (t, u) => bang9([['Khai giảng', 'giữa tháng 10', 1], ['Buổi học', 'tối', H(t, 4, 'học buổi tối', .25)], ['Học phí', '18 triệu', H(t, 4, 'Học phí mười', .25), '#ffb8a6']], 240)],
[4, 'Trang bảo em', (t, u) => TG('tiemtoc', t, u, { lo: .1, mieng: -.6, noi: .5 * tieng_(t), nhin: [-.3, 0] }, { x: 980, z: 1.44 })],
[4, 'Nhưng phải giữ', (t, u) => lopToc(t, u, ghe10(960, 1010, 1.25, 'LINH'), { z: 1.1 })],
[4, 'Đạt điền tên', (t, u) => DK(t, u, 'Linh', { ky: em(kep(u * 2 - .4)) })],
[4, 'Anh dặn Trang', (t, u) => DAT('tiemtoc', t, u, { lo: .3, mieng: -.6, noi: .5 * dang(t, 4, 'em đừng gọi', 'Anh muốn cô'), nhin: [.4, 0] }, { x: 940, z: 1.44 })],
[4, 'Anh muốn cô', (t, u) => DAT('tiemtoc', t, u, { lo: .1, mieng: -1, noi: .4 * tieng_(t), nhin: [.3, -.1] }, { x: 960, z: 1.52 })],
// 4
[5, 'Từ tháng tám', (t, u) => chu9([['7 MÓN', 1, '#ffd36a', 300]], 560)],
[5, 'Người chồng tưởng', (t, u) => luoi + chanDung('dat', 620, 380, 210, { mi: chop(t), lo: .3 }) + chanDung('linh', 1300, 380, 210, { mi: chop(t + 1), lo: .3 }) + chuTo('6 món?', 620, 800, 140, '#ffb8a6') + lan_(H(t, 5, 'Người vợ cũng', .3), chuTo('6 món?', 1300, 800, 140, '#ffb8a6'))],
[5, 'Lương Linh vừa', (t, u) => banGo('#8f6a45', '#775637') + toTien(700, 560, -8, '#6fa3b8', '500.000', 2.2) + toTien(1180, 580, 6, '#c9705c', '200.000', 2.2) + gocToi],
[5, 'Để có tiền', (t, u) => hopCom10(t, u, 0)],
[5, 'Đồng nghiệp hỏi', (t, u) => LI('tiemtoc', t, u, { lo: .6, mieng: -.6, noi: .5 * dang(t, 5, 'em đang giảm', 'Đạt thì nhận'), nhin: [-.4, .1] }, { x: 980, z: 1.44 })],
[5, 'Đạt thì nhận', (t, u) => maiNha(t, u, cucNong(1160, 960, 1.15) + D('dat', 760, t, { tayP: [104, -96 + 6 * Math.sin(t * 8)], tayT: [40, -70], gP: -1 }, { xoay: .4, nhin: [.6, .5], lo: .7, mohoi: 1, mu: '#4f7f98' }, 1.25, 980))],
[5, 'xuống tới đất', (t, u) => phoDung(t, 5600, GIO.nang, cucNong(1220, 1010, 1) + AN9('dat', 820, t, { tayT: [-60, -10], tayP: [40, -190], nghieng: -5 }, { mi: .75, lo: 1.2, mieng: .5, mohoi: 1 }, 1.25, 1000), u, 1.14)],
[5, 'Tối về Linh', (t, u) => demG(t, u, hai10(t, { nhin: [.5, .1], lo: .5, noi: .4 * dang(t, 5, 'anh khỏe', 'Anh hỏi lại') + .4 * dang(t, 5, 'em ăn gì', 'Cô bảo em ăn') }, { nhin: [-.5, .1], lo: .5, noi: .4 * dang(t, 5, 'hôm nay anh', 'Anh bảo anh') }), { z: 1.16, y: 680 })],
[5, 'Cô bảo em ăn', (t, u) => LI('gacdem', t, u, { lo: .9, mieng: -.6, noi: .4 * tieng_(t), nhin: [-.4, .2] }, { x: 980, z: 1.46, sl: .4 })],
[5, 'Trong tủ lạnh', (t, u) => '<rect width="1920" height="1080" fill="#22303f"/>' + quay(960, 540, 1.02 + .05 * u, hop(420, -60, 1080, 1300, '#dfe9ec', 40, 14) + hop(480, 0, 960, 1300, '#fff8dc', 20, 8) + `<circle cx="960" cy="60" r="44" fill="#fffbe6" stroke="#e8d79a" stroke-width="6"/>` + p('M484,420H1436M484,860H1436', 'none', '#a9bcc4', 14) + g('translate(720,410) scale(2.2)', hop(-28, -120, 56, 120, '#7fb5c8', 12, 5) + hop(-14, -146, 28, 28, '#4f7f98', 5, 4)) + [1040, 1190].map(x => `<ellipse cx="${x}" cy="796" rx="52" ry="64" fill="#f3e2c4" stroke="${L}" stroke-width="8"/>`).join('')) + sangLen(960, 80, 900, '#fff3c0', .5) + gocToi],
// 5
[6, 'Rồi tới đêm', (t, u) => demG(t, u, NG10('linh', 760, t, {}, { xoay: .4, nhin: [.7, -.1], lo: .6, mieng: .1 }, 1.15) + D('dat', 1200, t, { tayP: [46, -128], gP: -1, vat: p('M18,-206Q44,-222 66,-204L72,-92H22z', '#8fb6c8', L, 6) + p('M24,-108H70', 'none', '#e8f1f3', 6) }, { xoay: -.3, nhin: [-.5, .3] }, 1.25, 1010), { z: 1.1 })],
[6, 'Linh hỏi giọng', (t, u) => LI('gacdem', t, u, { lo: .3, mieng: 0, noi: .4 * dang(t, 6, 'Trang là ai', 'Đạt giật mình'), nhin: [.3, 0], nham: .05 }, { x: 940, z: 1.5, sl: .4 })],
[6, 'Đạt giật mình', (t, u) => demG(t, u, NG10('linh', 760, t, {}, { xoay: .4, nhin: [.7, -.1], lo: .6, mieng: .1 }, 1.15) + g(`translate(1330,${tron(700, 985, kep(u * 4))})`, p('M-90,-10Q-40,-44 10,-20Q60,-46 96,-6Q20,24 -90,-10z', '#8fb6c8', L, 7)) + D('dat', 1200, t, { tayT: [-50, -120], tayP: [50, -130], gT: 1, gP: -1 }, { lo: 1.3, mieng: .5, nhin: [-.5, .2], xoay: -.3, nham: 0 }, 1.25, 1010), { z: 1.1 })],
[6, 'Anh nghĩ tới', (t, u) => lopToc(t, u, ghe10(960, 1010, 1.25, 'LINH'), { z: 1.1 }) + '<rect width="1920" height="1080" fill="#fff4d0" opacity=".14"/>'],
[6, 'Anh nói vội', (t, u) => DAT('gacdem', t, u, { lo: 1.1, mieng: -.4, noi: .6 * dang(t, 6, 'à đồng nghiệp', 'Linh gật đầu'), nhin: [-.5, .2], mohoi: .6, nham: 0 }, { x: 980, z: 1.46, sl: .4 })],
[6, 'Linh gật đầu', (t, u) => LI('gacdem', t, u, { lo: .7, mieng: .1, nhin: [.2, .4] }, { x: 960, z: 1.44, sl: .4 })],
[6, 'Công ty của', (t, u) => luoi + [...Array(11)].map((_, i) => { const a = ['dat', 'tho', 'baytho', 'haitho', 'giaohang', 'thoson', 'tu', 'nvdm', 'thanh', 'phu', 'chuthau'][i]; return chanDung(a, i < 6 ? 260 + i * 280 : 400 + (i - 6) * 280, i < 6 ? 300 : 590, 112, { mi: chop(t + i), mieng: -.4 }); }).join('') + lan_(H(t, 6, 'Không có ai', .3), chuTo('không ai tên Trang', 960, 850, 110, '#ffb8a6'))],
[6, 'Cô không hỏi', (t, u) => LI('gacdem', t, u, { lo: 1.1, mieng: .3, nhin: [.5, .3] }, { x: 960, z: 1.5, sl: .3 })],
[6, 'Đêm ấy cô', (t, u) => quay(960, 600, 1.02 + .12 * u, '<rect x="-300" y="-200" width="2520" height="1480" fill="#3a4558"/>' + mayGiat(1330, 1010, 2.6, t) + g('translate(640,880) rotate(-16)', hop(-240, -220, 480, 250, '#e8ead8', 60, 11)) + g('translate(620,760) rotate(74) scale(.86)', dauNV('linh', { mi: Math.max(.05, chop(t)), lo: 1.1, mieng: .3, nhin: [0, -.4] }))) + nhan('#7f92b8', .8) + sangLen(1300, 300, 800, '#cfe0f4', .3) + gocToi],
// 6
[7, 'Đạt cũng có', (t, u) => DAT('gac', t, u, { lo: .9, mieng: .2, nhin: [.3, .5] }, { x: 940, z: 1.44 })],
[7, 'Hôm trước anh', (t, u) => bienLai10(t, u, [['Người nộp', 'Linh', 1], ['Số tiền', '747.000 đ', H(t, 7, 'Nộp tiền bảy', .25), '#b5402f'], ['Nội dung', '.........', H(t, 7, 'Không ghi mua', .25)]])],
[7, 'Hôm sau anh', (t, u) => gac(t, u, D('linh', 1130, t, { tayT: [-30, -90], tayP: [30, -90 + 8 * Math.sin(t * 5)], gT: 1, gP: -1, vat: `<ellipse cx="0" cy="-104" rx="50" ry="16" fill="#fff" stroke="${L}" stroke-width="6"/>` }, { xoay: .3, nhin: [.2, .7], lo: .3 }, 1.3, 1020) + D('dat', 740, t, {}, { xoay: .4, nhin: [.6, 0], noi: .5 * dang(t, 7, 'tháng này em', 'Linh đang rửa'), lo: .5 }, 1.3, 1020), { z: 1.12 })],
[7, 'Linh đang rửa', (t, u) => gac(t, u, D('linh', 1000, t, { tayT: [-30, -90], tayP: [30 + (t < T_(7, 'tay khựng') ? 14 * Math.sin(t * 6) : 0), -90 + (t < T_(7, 'tay khựng') ? 10 * Math.cos(t * 6) : 0)], gT: 1, gP: -1, vat: `<ellipse cx="0" cy="-104" rx="50" ry="16" fill="#fff" stroke="${L}" stroke-width="6"/>` }, { lo: 1.2, mieng: .3, noi: .5 * dang(t, 7, 'em gửi cho', 'Đạt ừ một'), nhin: [-.4, .5], xoay: -.2 }, 1.5, 1090), { z: 1.3, x: 1000, y: 620 })],
[7, 'Đạt ừ một', (t, u) => phoDung(t, 5600, GIO.dem, D('dat', 760, t, nghe9, { noi: .4 * dang(t, 7, 'anh gọi về', 'Bà bảo'), lo: .7, nhin: [.3, .2] }, 1.35, 1010), u, 1.12)],
[7, 'Bà bảo tiền', (t, u) => HO('nhame', t, u, { lo: .4, mieng: .1, noi: .5 * tieng_(t), nhin: [-.2, -.1] }, { x: 960, z: 1.46 })],
[7, 'Vậy là trong', (t, u) => luoi + chanDung('dat', 560, 330, 190, { xoay: .4, nhin: [.7, 0], lo: .9, mieng: .2, mi: chop(t) }) + chanDung('linh', 1360, 330, 190, { xoay: -.4, nhin: [-.7, 0], lo: .9, mieng: .2, mi: chop(t + 1) }) + chu(560, 660, '“đồng nghiệp anh”', 70, '#ffb8a6', 800, 'middle') + chu(1360, 660, '“em gửi cho mẹ”', 70, '#ffb8a6', 800, 'middle')],
[7, 'Và cả hai', (t, u) => luoi + boDoNghe(560, 500, .95) + ghe10(1360, 780, 1.45, 'LINH') + chu(560, 800, 'quà cho Đạt', 64, '#ffd36a', 800, 'middle') + chu(1360, 860, 'quà cho Linh', 64, '#ffd36a', 800, 'middle')],
// 7
[8, 'Tối chủ nhật', (t, u) => demG(t, u, hai10(t, { xoay: .4, nhin: [.6, .1], lo: .8, mieng: .2 }, { xoay: -.5, nhin: [-.7, 0], lo: -.6, mieng: .4 }) + g('translate(955,1005) scale(.8)', rau10(0, 0, .7)), { z: 1.12, y: 660 })],
[8, 'Mỗi tháng anh', (t, u) => LI('gacdem', t, u, { lo: -.8, mieng: .4, noi: .7 * tieng_(t), nhin: [-.4, 0], nham: 0 }, { x: 980, z: 1.5, sl: .45 })],
[8, 'Đạt đỏ mặt', (t, u) => DAT('gacdem', t, u, { lo: -.6, mieng: .5, noi: .7 * dang(t, 8, 'Còn em bảy', 'Cả hai cùng'), nhin: [.4, 0], nham: 0 }, { x: 940, z: 1.5, sl: .45, mau: '#ff9a6e' })],
[8, 'Cả hai cùng', (t, u) => baMat(t, u, ['dat', 'linh'], i => ({ lo: .9, mieng: .3, noi: .5 * (1 - H(t, 8, 'cùng thôi', .4)), xoay: i ? -.4 : .4, nhin: [(i ? -.7 : .7) * (1 - H(t, 8, 'cùng thôi', .4)), .5 * H(t, 8, 'cùng thôi', .4)] }), 'gacdem')],
[8, 'Nói ra thì', (t, u) => chu9([['nói ra: mất bất ngờ', 1, '#ffd36a', 110], ['không nói: mất ...', H(t, 8, 'mà không nói', .3), '#ffb8a6', 110]], 440)],
[8, 'Lúc ấy không', (t, u) => demG(t, u, NG10('dat', 700, t, {}, { xoay: -.5, nhin: [-.7, .2], lo: 1, mieng: .3 }) + NG10('linh', 1220, t, {}, { xoay: .5, nhin: [.7, .2], lo: 1, mieng: .3 }), { z: 1.08 })],
[8, 'Linh nói anh', (t, u) => LI('gacdem', t, u, { lo: .8, mieng: .5, noi: .6 * tieng_(t), nhin: [-.3, .1] }, { x: 1000, z: 1.46, sl: .45 })],
[8, 'Đạt nói em', (t, u) => DAT('gacdem', t, u, { lo: -.3, mieng: .5, noi: .6 * tieng_(t), nhin: [.4, .1] }, { x: 920, z: 1.46, sl: .45 })],
[8, 'Anh đứng dậy', (t, u) => demG(t, u, D('dat', 860, t, {}, { xoay: .6 * Math.sin(t * 1.6), nhin: [.7 * Math.sin(t * 1.6), 0], lo: -.3, mieng: .3 }, 1.3, 1010) + NG10('linh', 1200, t, {}, { xoay: .4, nhin: [.6, .3], lo: .9, mieng: .3 }), { z: 1.08 })],
[8, 'Bên trái là', (t, u) => demG(t, u, D('dat', H(t, 8, 'Bên phải là', .5) * 560 + 690, t, {}, { xoay: H(t, 8, 'Bên phải là', .4) > .5 ? .5 : -.5, nhin: [H(t, 8, 'Bên phải là', .4) > .5 ? .6 : -.6, .2], lo: .4, mieng: .4 }, 1.3, 1010), { z: 1.12, ch: 1 })],
[8, 'Phòng bây giờ', (t, u) => demG(t, u, NG10('dat', 780, t, {}, { xoay: -.5, nhin: [-.6, .2], lo: .8, mieng: .3 }) + NG10('linh', 1130, t, {}, { xoay: .5, nhin: [.6, .2], lo: .8, mieng: .3 }), { z: 1.0 })],
[8, 'Hồi chỉ có', (t, u) => gac(t, u, hai10(t, { mieng: -.8 }, { mieng: -.9 }), { tl: 0, mg: 0, tv: 0, z: 1.1 })],
// 8
[9, 'Đêm đó hai', (t, u) => namLung(t, u)],
[9, 'Ở giữa là', (t, u) => chieuCoi(t, u, hy(960, 520, 4.4, C10.do), 1.1).replace(gocToi, '') + nhan('#7f92b8', .85) + gocToi],
[9, 'Linh nghĩ anh', (t, u) => LI('gacdem', t, u, { lo: 1.3, mieng: .5, nhin: [.5, .2] }, { x: 960, z: 1.5, sl: .12 }) + lan_(noi(u, .55, .7), le(960, 1.5, t))],
[9, 'Đạt nghĩ cô', (t, u) => DAT('gacdem', t, u, { lo: 1.3, mieng: .4, nhin: [-.5, .2] }, { x: 960, z: 1.5, sl: .12 })],
[9, 'Chắc cô ấy', (t, u) => namLung(t, u, { lo: 1.4, mieng: .5 }, {}, { z: 1.12 })],
[9, 'Cái tủ lạnh', (t, u) => gac(t, u, '', { dem: 1, z: 1.3, x: 1360, y: 600 })],
[9, 'Mồng ba tới', (t, u) => ngay9(t, u, '3', 'ĐÓNG TIỀN')],
[9, 'Suốt tháng chín', (t, u) => gac(t, u, D('dat', 660, t, {}, { xoay: -.4, nhin: [-.6, .2], lo: .6, mieng: .2 }, 1.25, 1010) + D('linh', 1230, t, {}, { xoay: .4, nhin: [.6, .2], lo: .6, mieng: .2 }, 1.2, 1010))],
[9, 'Ăn chưa khóa', (t, u) => chu9([['“Ăn chưa?”', 1, KEM, 110], ['“Khóa cửa chưa?”', H(t, 9, 'Khóa cửa chưa', .25), KEM, 110], ['“Đóng tiền chưa?”', H(t, 9, 'Đóng tiền chưa', .25), '#ffb8a6', 110]], 330)],
[9, 'Rồi một buổi', (t, u) => tiemToc(t, u, D('linh', 960, t, nghe9, { nhin: [-.2, .2], lo: .7 }, 1.4, 1060), { z: 1.1 })],
[9, 'Giọng anh lạ', (t, u) => mat('dat', 'chieu', t, u, { lo: 1.4, mieng: .6, noi: .5 * tieng_(t), nhin: [.1, .3], nham: 0, mohoi: .6 }, { x: 960, z: 1.5 })],
[9, 'Em ơi mất', (t, u) => chu9([['“Em ơi, mất rồi.”', 1, '#ffb8a6', 190]], 560)],
];
const TAP = taoTap({ so: 3, ten: 'Người tên Trang', tenTap: 'KHÔNG ĐỒNG · TẬP 3', moTen: 'Mới cưới nửa', CANH, ket: ['TẬP 4', 'BẢY TỜ GIẤY'], GHEP2: ['trả góp', 'tủ lạnh', 'máy giặt', 'điều hòa', 'gội đầu', 'tiệm tóc', 'vợ chồng', 'phần trăm', 'xe máy', 'điện thoại', 'đồ nghề', 'dụng cụ', 'cửa hàng', 'đồng nghiệp', 'biên lai', 'học phí', 'khai giảng', 'đăng ký', 'bất ngờ', 'hối hận', 'sinh nhật', 'danh bạ', 'phòng tắm', 'cục nóng', 'tất niên', 'giảm cân', 'máy khoan', 'máy hút'] });
const TIENG = [['rung', 1, 'Điện thoại của'], ['tram', 1, 'Tên người gửi', -18], ['sot_giay', 3, 'Mỗi tháng bảy'], ['sot_giay', 4, 'Đạt điền tên'], ['tram', 6, 'Không có ai', -19], ['sot_giay', 7, 'Hôm trước anh'], ['tram', 7, 'Vậy là trong', -19], ['tram', 9, 'Linh nghĩ anh', -20], ['rung', 9, 'Rồi một buổi'], ['tram', 9, 'Em ơi mất', -16]];
const khung = TAP.khung, HET = TAP.HET;
