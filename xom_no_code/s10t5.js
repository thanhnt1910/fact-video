// Hẹn ba năm, tập 5: Quay máy lại. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const MUB = (x, t, o = {}, d = {}) => D('mu13', x, t, o, { mu: '#23262d', xoay: -.4, nhin: [-.6, .1], ...d }, 1.4, 1040);
const NOM = { xoay: .3, nhin: [.5, .1] };
const NG_5 = (t, u, d = {}, o = {}) => mat('nam13k', 'ga13', t, u, { nham: .1, lo: 1, mieng: .2, ...d }, o);
const MU_5 = (t, u, d = {}, o = {}) => mat('mu13', 'ga13', t, u, { mu: '#23262d', nham: .3, ...d }, o);
const TOI = (t, u, d = {}, o = {}) => mat('luc13k', 'toi13', t, u, { nham: .3, lo: 1.4, mieng: .4, ...d }, o) + '<rect width="1920" height="1080" fill="#0a1422" opacity=".08"/>' + sangLen(700, 620, 420, '#8fd0ff', .3);
const TROC = { tv: 0, tl: 0, tu: 0, gi: 0, ban: 0, chieu: 1, vet: 1, dem: 1 };
const quayN = (nd, t, u) => goiHinh(t, u, nd, '', { ten: '', gio: '22:04' });   // hình trong khung gọi khi quay máy
const CANH = [
[1, 'Mười giờ đêm', (t, u) => gaSau(t, u, D('nam13k', 760, t, {}, { lo: 1.1, mieng: .2, ...NOM }, 1.35, 1040) + vali13(590, 1035, 1))],
[1, 'Người đàn ông', (t, u) => gaSau(t, u, vali13(560, 1035, 1) + D('nam13k', 730, t, {}, { lo: 1.1, mieng: .2, ...NOM }, 1.35, 1040) + MUB(1160, t, { tayT: [-140, -106], gT: 1 }, N_(t)))],
[1, 'Cậu chỉ cần', (t, u) => banGo('#2a3646', '#243040') + g(`translate(960,480) rotate(-5) scale(${3 + .15 * u})`, hoChieu(0, 0)) + gocToi],
[1, 'rồi bước lên', (t, u) => gaSau(t, u, '', { x: 1500, z: 1.4, y: 650 })],
[1, 'Từ ngày mai', (t, u) => haiSo(t, 1, 'Mỗi ngày', '2 triệu', H(t, 1, 'cậu là người', .3), 'Giấy tờ', 'không có', '#ffd36a', '#ff9a86')],
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Nam sang Nhật')), 1],
[2, 'Nam sang Nhật', (t, u) => bang9([['Nam đi Nhật', '3 năm', 1], ['Nhà vay', '150 triệu', H(t, 2, 'nhà vay một', .3), '#ffb8a6']], 330)],
[2, 'Xưởng ít việc', (t, u) => xuongCom(t, u, CN13('nam13x', 960, t, {}, { lo: 1, nhin: [0, .5] }), { chay: 0 })],
[2, 'Rồi cậu nhìn', (t, u) => tamKinh(t, u, 1)],
[2, 'Bố mẹ cũng', (t, u) => cGoiNha(t, u, { bo: { mieng: -.8 }, me: { mieng: -.8 } })],
[2, 'Đêm nay cậu', (t, u) => NG_5(t, u, { lo: 1.3 })],
// 2
[3, 'Người chỉ đường', (t, u) => phong13(t, u, AN13('luc13k', 1080, t, {}, { lo: .9 }, 1.45, 990) + AN13('nam13k', 660, t, {}, { lo: .7, xoay: .3, nhin: [.5, 0] }, 1.4, 990))],
[3, 'Hôm Nam gọi', (t, u) => haiDau(t, u, 'nam13k', 'luc13k', { lo: 1.2, mieng: .3 }, { lo: .9, mieng: .1, nhin: [.5, 0] })],
[3, 'Lực chỉ nói', (t, u) => haiDau(t, u, 'nam13k', 'luc13k', { lo: 1.2, mieng: .3 }, { lo: .9, mieng: .1, nhin: [.5, 0], ...N_(t) })],
[3, 'Suốt hai ngày', (t, u) => phong13(t, u, AN13('nam13k', 960, t, dtCam, { nhin: [0, .6], lo: .5 }, 1.45, 990), { luc_: 0 })],
[3, 'Hai triệu một', (t, u) => chu9([['2 triệu × 25 ngày', 1, KEM, 110], ['= 50 triệu', H(t, 3, 'năm mươi triệu', .3), '#ffd36a', 160], ['4 tháng: hết nợ', H(t, 3, 'Bốn tháng là', .3), '#9be0ac', 110]], 330)],
[3, 'Cho bố đi', (t, u) => nhaT(t, u, D('thuan13', 960, t, {}, { mieng: -.9, lo: 0 }, 1.25, 1030) + D('man13', 1220, t, {}, { mieng: -.9, lo: 0 }, 1.18, 1030), { tv: 0, tl: 0, tu: 0 })],
[3, 'Phép tính đẹp', (t, u) => NAK('phong13', t, u, { lo: .2, mieng: -.5, nhin: [.3, -.3] })],
[3, 'Đẹp y như', (t, u) => tuongPhan(t, u, DONG35(1, 1, 1))],
[3, 'Mà cậu lại', (t, u) => tuongPhan(t, u, [['35 × 36', 1, 420, 180], ['đã trừ hết chưa?', H(t, 3, 'phép tính ấy', 1), 680, 130, '#ffb8a6']])],
// 3
[4, 'Người đội mũ', (t, u) => MU_5(t, u, { lo: .8, mieng: .1, ...N_(t) })],
[4, 'còn tiền giới', (t, u) => bang9([['Tiền giới thiệu', '20 triệu', 1, '#ffb8a6'], ['Trừ dần', 'vào lương', H(t, 4, 'trừ dần vào', .3)]], 330)],
[4, 'Nam hỏi có', (t, u) => NG_5(t, u, N_(t))],
[4, 'Hắn cười Làm', (t, u) => MU_5(t, u, { lo: 0, mieng: -.9, ...N_(t) }, { z: 1.46 })],
[4, 'Tự nhiên Nam', (t, u) => NG_5(t, u, { doi: 1, lo: .8, nhin: [.4, -.2] })],
[4, 'Bốn mươi triệu', (t, u) => baMat(t, u, ['cuong13', 'mu13'], i => ({ mieng: -.7, lo: .1, ...(i ? { mu: '#23262d' } : {}) }), 'ga13')],
[4, 'Cũng là giữ', (t, u) => haiSo(t, 1, 'Cường', 'giữ chỗ', H(t, 4, 'cũng là giữ hộ', .3), 'Người đội mũ', 'giữ hộ', '#ffd36a', '#ffb8a6')],
[4, 'Tay cậu thò', (t, u) => gaSau(t, u, vali13(560, 1035, 1) + D('nam13k', 730, t, { tayP: [44, -70], gP: -1 }, { lo: 1, nhin: [0, .6] }, 1.35, 1040) + MUB(1200, t), { z: 1.14, x: 860 })],
[4, 'Chìa khóa nhà', (t, u) => canKhoa(t, u, ['#2f4f7a', '#284569'])],
[4, 'Bố đưa cho', (t, u) => sanBay(t, u, D('thuan13t', 740, t, { tayP: [130, -104], gP: -1, vat: g('translate(150,-122) scale(.34)', chiaKhoa13(0, 0)) }, { xoay: .3, nhin: [.5, .3], lo: .9, mieng: -.3 }, 1.38, 1050) + D('nam13k', 1180, t, {}, { xoay: -.3, nhin: [-.5, .4], lo: .4 }, 1.38, 1050))],
[4, 'Đúng lúc ấy', (t, u) => man(t, 'luc', goiAi('luc13k', '22:07', 'Anh Lực', 'đang gọi…', '', { mieng: -.3 }), { z: 1.16 + .05 * u })],
// 4
[5, 'Lực nói rất', (t, u) => TOI(t, u, N_(t))],
[5, 'Chưa anh', (t, u) => NG_5(t, u, N_(t))],
[5, 'Đừng lên', (t, u) => TOI(t, u, { lo: 1.7, ...N_(t) }, { z: 1.5 })],
[5, 'Hôm qua anh', (t, u) => nhaDo13(t, u, D('luc13', 1240, t, {}, { lo: 1.3, mieng: .5 }, .6, 422))],
[5, 'Chân anh sưng', (t, u) => TOI(t, u, { mieng: .7, ...N_(t) })],
[5, 'Ba tháng nay', (t, u) => haiSo(t, 1, 'Làm', '3 tháng', H(t, 5, 'họ mới trả', .3), 'Được trả', '1 tháng', KEM, '#ff9a86')],
[5, 'Họ bảo không', (t, u) => MU_5(t, u, { lo: .1, mieng: -.4, ...N_(t) })],
[5, 'Hôm em gọi', (t, u) => baMat(t, u, ['luc13k', 'mu13'], i => i ? { mu: '#23262d', lo: .8, xoay: -.4, nhin: [-.7, 0] } : { lo: 1.3, mieng: .3, nhin: [.5, .2] }, 'toi13')],
[5, 'Nam hỏi anh', (t, u) => NG_5(t, u, { doi: 1, lo: 1.3, ...N_(t) })],
[5, 'Anh cũng không', (t, u) => TOI(t, u, { lo: 1.7, mieng: .8, khoc: 1, mi: .3, ...N_(t) })],
[5, 'Con bé nhà', (t, u) => banGo('#1b2736', '#172231') + g(`translate(960,500) rotate(-4) scale(${1.5 + .08 * u})`, hop(-140, -270, 280, 540, '#22384a', 34, 11) + hop(-122, -250, 244, 500, '#dff0f4', 24, 6) + anhBe13(0, 10, 1.2)) + gocToi],
[5, 'Người đội mũ', (t, u) => gaSau(t, u, D('nam13k', 660, t, { tayP: [130, -120], gP: -1 }, { doi: 1, lo: 1.3, mieng: .5, ...NOM }, 1.35, 1040) + vali13(960, 960 - 60 * u, 1) + MUB(1220, t, { tayT: [-150, -130 - 30 * u], gT: 1 }, { lo: 1 }))],
[5, 'Nam giật lại', (t, u) => gaSau(t, u, vali13(850, 1000, 1) + D('nam13k', 700, t, { tayP: [106, -110], tayT: [60, -90], gP: -1, gT: -1, nghieng: -10 }, { lo: 1.6, mieng: .6, ...NOM }, 1.35, 1040) + MUB(1260, t, {}, { doi: 1, lo: 1 }))],
[5, 'Chẳng biết lấy', (t, u) => ngoaiDem13(t, u, t2 => vali13(980, 960, .8) + DIBO('nam13k', 960, t2 * 1.7, { tayT: [40, -90], tayP: [66, -90], gT: -1, gP: -1, nghieng: 8 }, { lo: 1.5, mieng: .5, mohoi: (t * .8) % 1 || .01 }, 1.35, 1010))],
[5, 'chạy thẳng vào', (t, u) => gaSang(t, u, D('nvct13', 1420, t, {}, { xoay: -.4, nhin: [-.6, 0], doi: 1 }, 1.25, 1020) + vali13(560 + 260 * u, 990, .8) + DIBO('nam13k', 540 + 260 * u, t * 1.4, { tayT: [40, -90], tayP: [66, -90], gT: -1, gP: -1 }, { lo: 1.4, mieng: .5 }, 1.3, 1030))],
// 5
[6, 'Chuyến tàu cuối', (t, u) => tauDem(t, u, NGOITAU13(t, 960))],
[6, 'Cửa kính tối', (t, u) => tauDem(t, u, '', { x: 960, y: 400, z: 1.7, bong_: g('translate(960,560) scale(.95)', dauNV('nam13k', { lo: 1.2, mieng: .3, mi: Math.max(.15, chop(t)), nhin: [0, .1] }), 'opacity=".5"') })],
[6, 'Cậu nghĩ mình', (t, u) => mat('nam13k', 'tau13', t, u, { lo: 1.3, mieng: .3, nhin: [.3, .4] })],
[6, 'thì chủ nhật', (t, u) => gocT(t, u, NGOIT('thuan13n', 1430, t, {}, { lo: .9, mieng: 0, nhin: [0, .1] }, 1.08, 990) + D('man13', 1620, t, {}, { lo: .9, mieng: 0 }, 1.03, 1000))],
[6, 'Về tới phòng', (t, u) => haiSo(t, 1, 'Nhật Bản', '12 giờ đêm', H(t, 6, 'Ở Việt Nam', .3), 'Việt Nam', '10 giờ đêm')],
[6, 'Hôm ấy không', (t, u) => man(t, 'luc', goiAi('man13', '00:01', 'Mẹ', 'đang gọi…', '', { mieng: -.8 }), { z: 1.16 + .05 * u })],
// 6
[7, 'Bà Mận nghe', (t, u) => MAN('nhaTd', t, u, { doi: 1, lo: 1.2, mieng: .2, ...N_(t) })],
[7, 'Bà chưa kịp', (t, u) => quayN(mat('man13', 'nhaTd', t, u, { doi: 1, lo: 1.1, mieng: -.3 }, { z: 1.75, x: 960 }), t, u)],
[7, 'Nam không ngồi', (t, u) => phong13(t, u, AN13('nam13k', 1080, t, dtCam, { lo: .6, mieng: 0, nhin: [0, .5], ...N_(t) }, 1.45, 990), { luc_: 0 })],
[7, 'Rồi cậu quay', (t, u) => quayN(phong13(t, 0, '', { luc_: 0, dem: 0, x: 440 + 300 * em(kep(u)), y: 560, z: 1.5 }), t, u)],
[7, 'Đây là chỗ', (t, u) => quayN(phong13(t, 0, '', { luc_: 0, dem: 0, x: 1010, y: 820, z: 1.7 }), t, u)],
[7, 'Đây là cái', (t, u) => quayN(phong13(t, 0, '', { luc_: 0, dem: 0, x: 1500, y: 560, z: 1.6 }), t, u)],
[7, 'Đây là nửa', (t, u) => canMi(t, u)],
[7, 'Đây là tờ', (t, u) => toLuong(t, u, { tren: '21.000.000', duoi: '11.000.000' })],
[7, 'Công ty chẳng', (t, u) => goiHinh(t, u, mat('nam13k', 'phong13d', t, u, { lo: 1.4, mieng: .3, ...N_(t) }, { z: 1.4 }), F_(m9('man13', {}), 'nhaTd', t, 0, { lo: 1.2, mieng: .3 }), { ten: 'Nam', gio: '22:06' })],
[7, 'Con nói dối', (t, u) => NAK('phong13d', t, u, { lo: 1.6, mieng: .5, khoc: .5, mi: .3, ...N_(t) }, { z: 1.5 })],
[7, 'Bên kia im', (t, u) => MAN('nhaTd', t, u, { lo: 1.5, mieng: .4, khoc: .5, nhin: [0, .3] })],
[7, 'Rồi cậu nói', (t, u) => NAK('phong13d', t, u, { lo: 1.2, mieng: .1, ...N_(t) })],
// 7
[8, 'Màn hình rung', (t, u) => quayN(mat('man13', 'nhaTd', t + .3 * Math.sin(t * 9), u, { lo: 1.4, mieng: .3 }, { z: 1.7 }), t, u)],
[8, 'Tờ lịch Cái', (t, u) => quayN(nhaT(t, 0, g('translate(1440,900) scale(1.4)', gheNhua(0, 0)), { ...TROC, x: 1500, y: 600, z: 1.3 }), t, u)],
[8, 'Rồi bức tường', (t, u) => quayN(nhaT(t, 0, '', { ...TROC, x: 640 - 200 * em(kep(u)), y: 560, z: 1.3 }), t, u)],
[8, 'Rồi manh chiếu', (t, u) => quayN(nhaT(t, 0, AN9('thuan13n', 700, t, { nghieng: -14 + 10 * u, tayT: [-86, -20], gT: 1 }, { lo: 1.4, mieng: .4, nhin: [.3, -.2] }, 1.15, 960), { ...TROC, x: 780, y: 760, z: 1.4 }), t, u)],
[8, 'Ông nói xe', (t, u) => THO13('nhaTd', t, u, { lo: 1.3, mieng: .3, ...N_(t) })],
[8, 'Con biết rồi', (t, u) => NAK('phong13d', t, u, { lo: 1.4, mieng: -.1, khoc: .5, ...N_(t) })],
[8, 'Ngọc thò đầu', (t, u) => quayN(nhaT(t, 0, AN9('thuan13n', 700, t, {}, { lo: .8, mieng: 0, xoay: .3, nhin: [.5, 0] }, 1.15, 960) + D('ngoc13n', 1160 - 120 * em(kep(u * 2.5)), t, {}, { lo: 1.1, mieng: 0, xoay: -.15, ...N_(t) }, 1.12, 1020), { ...TROC, x: 960, y: 680, z: 1.32 }), t, u)],
[8, 'Tự nhiên bà', (t, u) => MAN('nhaTd', t, u, { lo: .8, mieng: -1, khoc: .6, mi: .3 })],
[8, 'Cả nhà này', (t, u) => MAN('nhaTd', t, u, { lo: .5, mieng: -.9, ...N_(t) }, { z: 1.48 })],
[8, 'Bốn người cùng', (t, u) => goiHinh(t, u, nhaT(t, 0, AN9('thuan13n', 760, t, {}, { mieng: -1, lo: .2 }, 1.3, 980) + AN9('man13', 1090, t, {}, { mieng: -1, lo: .2 }, 1.25, 980) + AN9('ngoc13n', 1380, t, {}, { mieng: -1, lo: 0 }, 1.15, 980), { ...TROC, x: 1060, z: 1.2, y: 640 }), F_(m9('nam13k', {}), 'phong13', t, 0, { mieng: -1 }), { gio: '22:15', ten: 'Nhà' })],
[8, 'Ông Thuận chờ', (t, u) => THO13('nhaTd', t, u, { lo: .9, mieng: 0 })],
[8, 'Nợ thì còn', (t, u) => THO13('nhaTd', t, u, { lo: 1.2, mieng: .1, ...N_(t) }, { z: 1.48 })],
[8, 'ở bên ấy', (t, u) => baMat(t, u, ['thuan13n', 'man13', 'ngoc13n'], i => ({ lo: .8, mieng: 0, nhin: [0, 0], ...(i ? {} : N_(t)) }), 'nhaTd')],
[8, 'Nam lật mặt', (t, u) => phong13(t, u, AN13('nam13k', 960, t, { tayT: [-34, -86], tayP: [34, -86], gT: 1, gP: -1, vat: hop(-42, -140, 84, 62, '#e8a33a', 5, 6) }, { nhin: [0, .7], lo: .7 }, 1.5, 990), { luc_: 0 })],
[8, 'Ở trang cuối', (t, u) => soTay13(t, u, H(t, 8, 'Tư vấn tiếng', .4))],
];
const TAP = taoTap({ so: 5, ten: 'Quay máy lại', tenTap: 'HẸN BA NĂM · TẬP 5', moTen: 'Nam sang Nhật', CANH, ket: ['TẬP 6', 'HẸN BA NĂM'], GHEP2: ['cửa sau', 'nhà ga', 'đàn ông', 'lưỡi trai', 'hộ chiếu', 'giữ hộ', 'xe tải', 'giấy tờ', 'bố mẹ', 'tấm kính', 'căn nhà', 'làm chui', 'chỉ đường', 'cùng phòng', 'đầu dây', 'phép tính', 'tường bếp', 'chữa lưng', 'sốt ruột', 'giới thiệu', 'tự nhiên', 'môi giới', 'giữ chỗ', 'túi áo', 'răng cưa', 'chìa khóa', 'sân bay', 'gọi cửa', 'điện thoại', 'trùm chăn', 'đi viện', 'báo cảnh sát', 'thùng xe', 'soát vé', 'cửa kính', 'mất tích', 'chủ nhật', 'tờ lịch', 'đồng hồ', 'Việt Nam', 'nghe máy', 'hốt hoảng', 'rèm xanh', 'gói mì', 'tờ lương', 'nói dối', 'im lặng', 'màn hình', 'bức tường', 'vệt trắng', 'manh chiếu', 'khung hình', 'nghỉ học', 'nước mắt', 'chậm rãi', 'đàng hoàng', 'sổ tay', 'tư vấn', 'tiếng Việt', 'Tư vấn', 'để dành', 'công ty', 'cái ghế'] });
const TIENG = [['ting', 4, 'điện thoại rung', -15]];
const khung = TAP.khung, HET = TAP.HET;
