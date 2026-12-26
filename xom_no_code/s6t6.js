// Ký hộ, tập 6 (tập cuối): Chữ ký thứ hai. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const bonNg = (t, d = {}) => NB('me9', 480, t, {}, { lo: .8, ...(d.me || {}) }) + NB('duyen', 780, t, {}, { lo: .8, ...(d.du || {}) }) + NB('quy', 1130, t, {}, { lo: 1, ...(d.qu || {}) }) + NB('thanh', 1430, t, {}, { lo: .4, ...(d.th || {}) });
const goi2 = (x, y, r, m) => g(`translate(${x},${y}) rotate(${r})`, hop(-230, -130, 460, 260, m, 70, 10) + p('M-170,-70Q0,-100 170,-70', 'none', '#b9c0ba', 6));
const quayPC = (t, u, nd, o = {}) => nen9(R9 + '1330" fill="#c9b89a"/>' + p('M-500,860H2500V1700H-500z', '#6b4a34', L, 8) + hop(180, 160, 620, 60, '#7d5636', 4, 9) + [0, 1, 2, 3, 4].map(i => hop(220 + i * 114, 60 + 20 * (i % 2), 70, 100 - 20 * (i % 2), ['#d5604a', '#e2b04a', '#7aa46a', '#5b93a8', '#e8e2cf'][i], 8, 6)).join('') + hop(1150, 90, 520, 230, '#3a4a42', 8, 10) + chu(1410, 190, 'NƯỚC ÉP', 66, '#fff8e4', 800, 'middle') + chu(1410, 270, 'TRÀ · CÀ PHÊ', 46, '#e8c48a', 700, 'middle') + nd + hop(300, 800, 1320, 46, '#fff0cf', 8, 10) + hop(330, 846, 1260, 360, '#7d5636', 4, 10) + cocTS(560, 800, .9) + cocTS(690, 800, .9, .6), 960, 590, o.z || 1.08, u);
const tiemV = (t, u, nd, o = {}) => nen9(R9 + '1330" fill="#e9d6a8"/>' + p('M-500,860H2500V1700H-500z', '#8a6a4a', L, 8) + hop(520, 130, 880, 160, '#b5402f', 14, 10) + chu(960, 244, 'TIỆM VÀNG', 104, '#ffe08a', 800, 'middle') + g('translate(0,70)', nd) + hop(280, 740, 1360, 60, '#cfe6ec', 8, 10) + hop(280, 800, 1360, 330, '#8c3a52', 0, 10) + [...Array(6)].map((_, i) => bong9(420 + i * 216, 900, .42)).join(''), 960, 590, o.z || 1.08, u);
const nhaMoi = (t, u, nd, { z = 1.06, x = 960, y = 560, noi_ = '', dem = 0 } = {}) => nen9(R9 + '1330" fill="#e6e0cd"/>' + hop(700, 150, 480, 400, '#a9d8ee', 4, 16, '#7a5a3c') + `<ellipse cx="${f1(860 + 12 * Math.sin(t * .4))}" cy="290" rx="80" ry="26" fill="#fff" opacity=".85"/><ellipse cx="${f1(1040 + 16 * Math.sin(t * .3))}" cy="410" rx="64" ry="20" fill="#fff" opacity=".75"/>` + p('M940,150V550', 'none', '#7a5a3c', 12) + hop(660, 550, 560, 34, '#a07848', 6, 9) + p('M-500,840H2500V1700H-500z', '#b08a5c', L, 8) + p('M700,850L560,1200H1300L1180,850z', '#cfa873', 'none', 0) + hop(150, 640, 250, 200, '#b9803f', 6, 9) + hop(180, 500, 200, 140, '#c9954f', 6, 9) + p('M150,700H400M180,560H380', 'none', '#7d5a30', 6) + noi_ + nd, x, y, z, u);
const tinQ = (t, u, m, tien_, dong, o = {}) => tin9(t, u, [['b', -230, [tien_], 1, '#e8f3ee', '#1f7a56', 54], ['b', -100, dong, 1, 0, 0, 40]], { gio: '08:00', ...o });
const xepThang = (t, k) => luoi + [...Array(4)].map((_, i) => lan_(i < k ? 1 : 0, hop(250 + i * 365, 330, 325, 300, '#143240', 24, 9) + chu(412 + i * 365, 440, 'tháng thứ', 48, KEM, 700, 'middle') + chu(412 + i * 365, 530, ['nhất', 'hai', 'ba', 'tư'][i], 80, '#8fd6a8', 800, 'middle') + chu(412 + i * 365, 600, '3 triệu', 44, '#ffd36a', 700, 'middle'))).join('');
const DEM_ = /^(Câu thứ hai|Mẹ định nói|Thành lắc đầu)/
const CANH = [
// 1
[1, 'Nửa đêm trong', (t, u) => bep9(t, u, bonNg(t), trungBan(t, 760) + giayBan(1180))],
[1, 'Thành hỏi ba', (t, u) => TN('nhame', t, u, { lo: .5, mieng: .1, noi: .5 * tieng_(t), nhin: [-.3, .1] }, { x: 1000, z: 1.44 })],
[1, 'Nợ còn bao', (t, u) => chu9([['Nợ còn bao nhiêu?', 1, KEM, 110], ['Ai trả?', H(t, 1, 'Ai trả Tháng', .3), KEM, 110], ['Khó thì báo ai trước?', H(t, 1, 'Tháng nào không', .3), KEM, 110]], 340)],
[1, 'Mẹ Duyên và', (t, u) => bep9(t, u, bonNg(t, { me: { nhin: [.7, 0], lo: 1.1 }, du: { nhin: [Math.sin(t * 1.4) * .7, 0], lo: 1.2 }, qu: { nhin: [-.6, 0], lo: 1.3 } }), trungBan(t, 760) + giayBan(1180), { z: 1.2, y: 640 })],
[1, 'Mà chưa ai', (t, u) => DN('nhame', t, u, { lo: 1.1, mieng: .3, nhin: [.2, .4] }, { x: 960, z: 1.46 })],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Duyên đứng tên')), 1],
[2, 'Duyên đứng tên', (t, u) => hopDong(t, u, { dong: [['Người vay', 'Duyên', 1], ['Số tiền', '120 triệu', H(t, 2, 'một trăm hai', .3)]], ky: 1 })],
[2, 'Quán đóng cửa', (t, u) => quanTS(t, u, '', { mo: 0, to_: 1, z: 1.12, y: 640 })],
[2, 'Mẹ bán đôi', (t, u) => doiBong(t, u, .95, { trong_: 1 })],
[2, 'Duyên thì mất', (t, u) => canHo(t, u, '', { z: 1.12 }) + '<rect width="1920" height="1080" fill="#3a4654" opacity=".4"/>'],
[2, 'Và ai cũng', (t, u) => luoi + ['quy', 'me9t', 'duyen'].map((a, i) => chanDung(a, 420 + i * 540, 470, 230, { lo: 1.1, mieng: .3, nhin: [.3 - .3 * i, .6], mi: chop(t + i) })).join('')],
// 2
[3, 'Câu thứ nhất', (t, u) => giay3(t, u, [['Nợ còn bao nhiêu?', 'Hơn 98 triệu, 28 tháng', H(t, 3, 'Nợ còn hơn', .3)]])],
[3, 'Câu thứ hai', (t, u) => QN('nhame', t, u, { lo: 1, mieng: .1, noi: .5 * dang(t, 3, 'Em trả Nhưng', 'Tháng nào cũng'), nhin: [-.3, .1] }, { x: 1020, z: 1.46 })],
[3, 'Tháng nào cũng', (t, u) => bang9([['Mỗi tháng đóng', '4,3 triệu', 1], ['Quý trả', '3 triệu', H(t, 3, 'Vậy là còn', .3)], ['Duyên bù', '1,3 triệu', H(t, 3, 'phần thiếu ấy', .3), '#8fd6a8']], 220)],
[3, 'Chị cho em', (t, u) => DN('nhame', t, u, { lo: .5, mieng: -.4, noi: .5 * tieng_(t), nhin: [.4, .1] }, { x: 900, z: 1.46 })],
[3, 'Mẹ định nói', (t, u) => MN('nhame', t, u, { lo: 1, mieng: .3, noi: .3 * (u < .3), nhin: [.4, .1] }, { x: 1000, z: 1.44 })],
[3, 'Thành lắc đầu', (t, u) => TN('nhame', t, u, { xoay: .3 * Math.sin(t * 5) * Math.exp(-3 * u), lo: .2, mieng: -.8, noi: .5 * dang(t, 3, 'Mẹ trả ba', 'Câu thứ ba'), nhin: [-.3, .1] }, { x: 960, z: 1.46 })],
[3, 'Câu thứ ba', (t, u) => bep9(t, u, bonNg(t, { me: { nhin: [.2, .7] }, du: { nhin: [.1, .7], lo: 1.1 }, qu: { nhin: [0, .7], lo: 1.2 } }), trungBan(t, 760) + giayBan(1180), { z: 1.14 })],
[3, 'Thành cầm bút', (t, u) => giay3(t, u, [['Nợ còn bao nhiêu?', 'Hơn 98 triệu, 28 tháng', 1], ['Ai trả?', 'Quý 3 triệu, Duyên bù 1,3 triệu', 1], ['Tháng nào khó?', 'Gọi trước mồng tám. Không giấu.', H(t, 3, 'Tháng nào khó', .3)]])],
[3, 'Quý ký Chữ', (t, u) => giay3(t, u, [['Nợ còn bao nhiêu?', 'Hơn 98 triệu, 28 tháng', 1], ['Ai trả?', 'Quý 3 triệu, Duyên bù 1,3 triệu', 1], ['Tháng nào khó?', 'Gọi trước mồng tám. Không giấu.', 1]], { ky: 1, ky2: em(kep(u * 1.6)), z: 1.1, y: 400 })],
[3, 'Thành dặn giấy', (t, u) => TN('nhame', t, u, { lo: .7, mieng: .1, noi: .5 * tieng_(t), nhin: [-.3, .2] }, { x: 960, z: 1.46 })],
[3, 'Với ngân hàng', (t, u) => hopDong(t, u, { dong: [['Người nợ', 'Duyên', 1, '#b5402f']], ky: 1 })],
[3, 'Nên mồng mười', (t, u) => ngay9(t, u, '10', 'ĐÓNG ĐỦ TRƯỚC')],
// 3
[4, 'Đêm ấy vợ', (t, u) => duongXe(t, u, 1)],
[4, 'Ghế giữa vẫn', (t, u) => quay(960, 540, 1.05 + .05 * u, R9 + '2200" fill="#2a3a46"/>' + hop(120, 420, 1680, 900, '#4a5f70', 60, 12) + p('M660,430V1080M1260,430V1080', 'none', '#33454f', 10) + goi2(960, 700, -6, '#dfe3dc')) + gocToi],
[4, 'Duyên nói em', (t, u) => buongLai(t, u, { lo: .5, nhin: [0, 0] }, { lo: 1, mieng: .2, noi: .5 * tieng_(t), nhin: [-.5, .1] }, { dem: 1, goi: 1 })],
[4, 'Thành nhìn đường', (t, u) => mat('thanh', 'dem', t, u, { lo: .8, mieng: .1, noi: .5 * dang(t, 4, 'Anh cũng có', 'Nói xong rồi'), nhin: [.1, 0], nham: .16 }, { sl: .5, z: 1.44 })],
[4, 'Nói xong rồi', (t, u) => buongLai(t, u, { lo: .8, noi: .5 * tieng_(t), nhin: [.2, 0] }, { lo: .8, mieng: -.1, nhin: [-.6, 0] }, { dem: 1, goi: 1, z: 1.1 })],
[4, 'Đi thêm một', (t, u) => duongXe(t, u, 1, { x0: 760, x1: 1420 })],
[4, 'Từ nay có', (t, u) => mat('thanh', 'dem', t, u, { lo: .2, mieng: -.4, noi: .5 * tieng_(t), nhin: [.4, 0], nham: .1 }, { sl: .5, z: 1.52 })],
[4, 'Về tới ngõ', (t, u) => phong12(t, u, DIBO('thanh', tron(1400, 1080, em(kep(u * 1.4))), t, { tayT: [-40, -90], tayP: [40, -90], gT: 1, gP: -1, vat: hop(-80, -150, 160, 100, '#dfe3dc', 34, 7) }, { xoay: -.4, nhin: [-.5, .2], lo: .1, mieng: -.4 }, 1.4, 1030), { z: 1.12 })],
[4, 'Đặt cạnh gối', (t, u) => quay(960, 520, 1.05 + .05 * u, R9 + '2200" fill="#2a3440"/>' + hop(130, 120, 1660, 1200, '#4a6a86', 40, 12) + goi2(600, 440, -3, '#dfe3dc') + goi2(tron(1500, 1200, em(kep(u * 1.8))), 440, 4, '#e8dcc6')) + gocToi],
// 4
[5, 'Tuần sau Quý', (t, u) => trongTS(t, u, D('quy', 760, t, { tayT: [-50, -70], tayP: [50, -70], gT: 1, gP: -1, vat: hop(-96, -170, 192, 130, '#aab6ba', 8, 8) + hop(-60, -140, 120, 50, '#5b6b73', 5, 5) }, { lo: .6, mieng: .1, nhin: [.3, .3] }, 1.35, 1010), { up: 1 })],
[5, 'được mười tám', (t, u) => bang9([['Bán máy móc', '18 triệu', 1], ['Trả tiền sữa', '12 triệu', H(t, 5, 'Cậu trả nốt', .3), '#ffb8a6'], ['Trả tiền thuê nhà', '6 triệu', H(t, 5, 'Còn sáu triệu', .3), '#ffb8a6']], 220)],
[5, 'Trong quán cậu', (t, u) => trongTS(t, u, '', { up: 0, z: 1.12 }) + '<rect width="1920" height="1080" fill="#23302c" opacity=".35"/>'],
[5, 'Tấm biển trà', (t, u) => luoi + bienTS(960, 480, 1.85 + .08 * u, 0)],
[5, 'Cậu lau sạch', (t, u) => banGo('#9a7a54', '#836643') + g('translate(960,520) rotate(-2) scale(1.7)', bienTS(0, 0, 1, 0) + g(`translate(${f1(tron(900, 0, em(kep(u * 1.3))))},0)`, p('M-450,-96L470,-90L460,96L-440,100z', '#e4e0d2', L, 9) + [...Array(5)].map((_, i) => p(`M-400,${-60 + i * 30}H-60M20,${-60 + i * 30}H400`, 'none', '#b4b0a2', 7)).join('') + p('M-140,-96V98M200,-92V96', 'none', '#b9803f', 8))) + gocToi],
[5, 'Duyên hỏi giữ', (t, u) => DN('quants', t, u, { lo: .6, mieng: .1, noi: .5 * tieng_(t), nhin: [.4, 0] }, { x: 880, z: 1.44 })],
[5, 'Quý đáp sau', (t, u) => QN('quants', t, u, { lo: .2, mieng: -.4, noi: .5 * tieng_(t), nhin: [-.4, 0] }, { x: 1040, z: 1.46 })],
[5, 'Cậu trả xe', (t, u) => quayPC(t, u, D('quy', 960, t, { chan: 'an', tayT: [-50, -80 + 12 * Math.sin(t * 7)], tayP: [44, -86 - 12 * Math.sin(t * 7)], gT: 1, gP: -1, vat: hop(-24, -150, 50, 80, '#cfd8da', 8, 6) }, { mieng: -.4, nhin: [0, .5], lo: .2 }, 1.4, 1060))],
[5, 'Lương tháng tám', (t, u) => bang9([['Lương pha chế', '8 triệu', 1, '#8fd6a8'], ['Tiền nhà, nghỉ hè', 'chủ lo', H(t, 5, 'có chủ lo', .3)]], 300)],
[5, 'Mồng tám tháng', (t, u) => sieuThi(t, u, D('duyen', 1010, t, camDt, { nhin: [0, .7], lo: .5, mieng: -.2 }, 1.5, 1060) + bangTen9(1044, 523))],
[5, 'Ba triệu Lời', (t, u) => tinQ(t, u, 1, '+3.000.000 đ', ['Quý trả chị,', 'tháng thứ nhất.'])],
// 5
[6, 'Tháng nào cũng', (t, u) => xepThang(t, 1 + (t > T_(6, 'Tháng thứ hai')) + (t > T_(6, 'Tháng thứ ba')) + (t > T_(6, 'Tháng thứ tư')))],
[6, 'Mồng năm tháng', (t, u) => ngay9(t, u, '5', 'THÁNG SÁU')],
[6, 'Chị ơi tháng', (t, u) => QN('tro12', t, u, { lo: 1.1, mieng: .3, noi: .4 * tieng_(t), nhin: [-.2, .2], nham: .35 }, { x: 1000, z: 1.46 })],
[6, 'Duyên dựa lưng', (t, u) => sieuThi(t, u, D('duyen', 1010, t, nghe9, { nhin: [-.2, -.1], lo: .2, mieng: -.5 }, 1.5, 1060) + bangTen9(1044, 523))],
[6, 'Cô bạn cùng', (t, u) => Q9('sieuthi', t, u, { lo: .2, mieng: -.2, noi: .5 * dang(t, 6, 'em chị gửi', 'Chị cười không'), nhin: [.4, 0] }, { x: 880, z: 1.44 })],
[6, 'Chị cười không', (t, u) => DN('sieuthi', t, u, { lo: .1, mieng: -.9, noi: .5 * dang(t, 6, 'không nó gọi', 'Cô bạn không'), nhin: [-.3, 0] }, { x: 1020, z: 1.46 })],
[6, 'Cô bạn không', (t, u) => Q9('sieuthi', t, u, { lo: .9, mieng: .2, xoay: .2, nhin: [.4, -.1], nham: 0 }, { x: 960, z: 1.46 })],
[6, 'Tối ấy Duyên', (t, u) => phong12(t, u, D('duyen', 760, t, { tayP: [80, -120 + 12 * Math.sin(t * 5)], gP: -1 }, { xoay: .4, nhin: [.5, 0], mieng: -.6, noi: .5 * tieng_(t) }, 1.35, 1010) + D('thanh', 1150, t, {}, { xoay: -.4, nhin: [-.5, 0], mieng: -.6 }, 1.35, 1010), { z: 1.12 })],
// 6
[7, 'Tới tháng chín', (t, u) => sanMe(t, u, DIBO('diman', tron(420, 700, em(kep(u * 1.3))), t, { tayP: [56, -30], vat: g('translate(66,30) scale(.5)', p('M-14,-80L-20,-20M14,-80L20,-20', 'none', '#e2a03a', 16) + p('M-60,-20Q-110,90 -40,150Q-20,190 0,200Q30,190 50,150Q110,80 60,-20Q0,-50 -60,-20z', '#b5502c', L, 11) + p('M-40,20Q-80,80 -30,120M40,20Q80,80 34,118', 'none', '#7a3018', 10) + `<circle cx="4" cy="212" r="26" fill="#b5502c" stroke="${L}" stroke-width="9"/>` + p('M-8,236q12,26 26,0z', '#e2392c', L, 6) + p('M28,206l24,10l-24,10z', '#f0b83a', L, 6)) }, { mieng: -.7 }, 1.3, 1010) + D('me9', 1260, t, {}, { xoay: -.3, nhin: [-.5, 0], mieng: -.6 }, 1.25, 1010))],
[7, 'Hôm ấy vợ', (t, u) => nhaMe(t, u, AN9('thanh', 330, t, {}, { xoay: .4, mieng: -.5 }) + AN9('duyen', 660, t, {}, { xoay: .2, mieng: -.4 }) + AN9('diman', 1200, t, {}, { xoay: -.2, mieng: -.6 }) + AN9('me9', 1540, t, {}, { xoay: -.4, mieng: -.4 }) + mamGa9(930, 990, 1.1), { lich: 0 })],
[7, 'Đang bữa dì', (t, u) => banGo('#b98a55', '#a07343') + g('translate(960,640) scale(2.2)', p('M-150,-40Q-130,90 0,90Q130,90 150,-40z', '#fff', L, 8) + `<ellipse cy="-40" rx="150" ry="40" fill="#fdfaf0" stroke="${L}" stroke-width="7"/>`) + g(`translate(960,${f1(tron(200, 510, em(kep(u * 2))))}) rotate(-20) scale(1.9)`, p('M-90,-10Q-96,-64 -30,-62Q30,-60 60,-24L130,6q16,-16 26,2q18,8 4,22q4,20 -16,14L52,8Q0,44 -50,34Q-86,24 -90,-10z', '#d8923c', L, 8) + p('M-60,-30q30,-18 60,-2', 'none', '#a5641f', 7)) + gocToi],
[7, 'Duyên này thằng', (t, u) => DM('nhame', t, u, { lo: .2, mieng: -.6, noi: .6 * tieng_(t), nhin: [-.4, 0], nham: 0 }, { x: 1020, z: 1.44 })],
[7, 'Mà nó chưa', (t, u) => luoi + g('translate(960,700) scale(.86)', xeTai9(0, 0, 0, 1)) + lan_(H(t, 7, 'ngân hàng không', .3), g('translate(960,500)', p('M-260,-190L260,190M260,-190L-260,190', 'none', '#e2553f', 34)))],
[7, 'Cháu đứng tên', (t, u) => DM('nhame', t, u, { lo: .1, mieng: -.9, noi: .6 * tieng_(t), nhin: [-.4, 0], nham: 0 }, { x: 1000, z: 1.58 })],
[7, 'Cả mâm bỗng', (t, u) => nhaMe(t, u, AN9('thanh', 330, t, {}, { xoay: .3, lo: .9, nhin: [.4, .1] }) + AN9('duyen', 660, t, {}, { lo: 1.2, nhin: [.1, .8], mieng: .2 }) + AN9('diman', 1200, t, {}, { xoay: -.3, mieng: -.4, nhin: [-.5, 0] }) + AN9('me9', 1540, t, {}, { xoay: -.4, lo: 1.2, mieng: .2, nhin: [-.5, .1] }) + mamGa9(930, 990, 1.1), { lich: 0, z: 1.16 })],
[7, 'Duyên nhìn cái', (t, u) => DN('nhame', t, u, { lo: 1.2, mieng: .3, nhin: [.1, .8], nham: .15 }, { x: 960, z: 1.48 })],
[7, 'Cả đời chị', (t, u) => DN('nhame', t, u, { lo: 1, mieng: .2, nhin: [.4, .1], nham: .05 }, { x: 960, z: 1.58 })],
[7, 'Rồi chị nói', (t, u) => DN('nhame', t, u, { lo: .2, mieng: .1, noi: .5 * dang(t, 7, 'Dì ơi cháu', 'Còn chữ ký'), nhin: [.4, 0], nham: 0 }, { x: 900, z: 1.48 })],
[7, 'Còn chữ ký', (t, u) => DN('nhame', t, u, { lo: .1, mieng: .2, noi: .5 * tieng_(t), nhin: [.4, 0], nham: 0 }, { x: 900, z: 1.66 })],
[7, 'Dì sầm mặt', (t, u) => DM('nhame', t, u, { lo: -1, mieng: .6, noi: .5 * dang(t, 7, 'Người trong nhà', 'Duyên đáp vì'), nhin: [-.4, 0], nham: .1 }, { x: 1020, z: 1.5 })],
[7, 'Duyên đáp vì', (t, u) => DN('nhame', t, u, { lo: .6, mieng: 0, noi: .5 * tieng_(t), nhin: [.4, 0], nham: 0 }, { x: 900, z: 1.52 })],
[7, 'Dì về sớm', (t, u) => congMe(t, u, DIBO('diman', tron(700, 380, u), t, {}, { xoay: -.7, lo: -.6, mieng: .5 }, 1.25, 1010))],
[7, 'Mẹ gắp cho', (t, u) => nhaMe(t, u, AN9('duyen', 700, t, {}, { xoay: .2, lo: 1, mieng: -.2, nhin: [.4, .3] }, 1.35, 980) + AN9('me9', 1180, t, { tayT: [-120, -96], gT: 1 }, { xoay: -.3, lo: .4, mieng: -.4, nhin: [-.5, .3] }, 1.35, 980) + mamGa9(930, 1010, .9), { lich: 0, z: 1.14 })],
[7, 'Mẹ bảo ăn', (t, u) => MN('nhame', t, u, { lo: .7, mieng: -.4, noi: .5 * tieng_(t), nhin: [-.4, .1], nham: .2 }, { x: 1020, z: 1.52 })],
// 7
[8, 'Cuối năm Quý', (t, u) => tiemV(t, u, D('quy', 760, t, { chan: 'an', tayP: [70, -60], gP: -1 }, { mieng: -.6, nhin: [.3, .6], xoay: .2 }, 1.35, 1010) + D('duyen', 1080, t, { chan: 'an', tayT: [-60, -60], gT: 1 }, { mieng: -.6, nhin: [-.2, .6], xoay: -.2 }, 1.35, 1010))],
[8, 'Hai chị em', (t, u) => doiBong(t, u, .95, { nho: .62 })],
[8, 'Đôi cũ người', (t, u) => luoi + lan_(.35, bong9(480, 500, 2) + bong9(760, 500, 2)) + bong9(1210, 520, 1) + bong9(1390, 520, 1) + chu(620, 740, 'đôi cũ', 60, XAM, 700, 'middle') + chu(1300, 740, 'đôi mới', 60, '#ffd36a', 700, 'middle')],
[8, 'Mẹ mắng tiền', (t, u) => MN('nhame', t, u, { lo: -.3, mieng: .1, noi: .5 * dang(t, 8, 'tiền đâu mà', 'Mắng xong mẹ'), nhin: [-.4, .1], nham: .05 }, { x: 1000, z: 1.46 })],
[8, 'Mắng xong mẹ', (t, u) => nhaMe(t, u, hop(1130, 330, 330, 430, '#8c5a3a', 14, 10) + hop(1160, 360, 270, 370, '#cfe6ec', 6, 5) + g('translate(1295,600) scale(.5)', dauNV('me9b', { mieng: -.7, mi: chop(t), nhin: [-.2, 0] })) + D('me9b', 800, t, { kP: [122, -146], tayP: [56, -224], gP: -1 }, { xoay: .5, nhin: [.6, 0], mieng: -.7 }, 1.35, 1010), { lich: 0, z: 1.12 })],
[8, 'Rồi mẹ búi', (t, u) => mat('me9b', 'nhame', t, u, { lo: .1, mieng: -.9, nhin: [.1, 0], nham: .15 }, { x: 960, z: 1.6 })],
// 8
[9, 'Sang đầu năm', (t, u) => lichNam(t, u)],
[9, 'Vợ chồng Duyên', (t, u) => banGo('#7a7460', '#6a6552') + soTK(960, 520, 1.55 + .05 * u, '60.000.000 đ') + gocToi],
[9, 'Họ tìm được', (t, u) => nhaMoi(t, u, D('duyen', 560, t, {}, { xoay: .4, nhin: [.5, -.2], mieng: -.6 }, 1.3, 1010) + D('thanh', 300, t, {}, { xoay: .4, nhin: [.5, -.2], mieng: -.6 }, 1.3, 1010))],
[9, 'Vẫn ngân hàng', (t, u) => nganHang(t, u, NGK('thanh', 480, t, { mieng: -.3 }) + NGK('duyen', 790, t, { mieng: -.3 }), { sau: ngan3(t, 'caunv', { nv: { mieng: -.4 } }) })],
[9, 'Cậu ấy hỏi', (t, u) => CN('nganhang', t, u, { lo: .2, mieng: -.2, noi: .5 * tieng_(t), nhin: [-.4, 0] }, { x: 1020, z: 1.46 })],
[9, 'Duyên đáp chị', (t, u) => DN('nganhang', t, u, { lo: .1, mieng: -.6, noi: .5 * tieng_(t), nhin: [.4, 0], nham: 0 }, { x: 900, z: 1.52 })],
[9, 'Hợp đồng lần', (t, u) => hopDong(t, u, { tieu: 'VAY MUA NHÀ', trang: 'trang 1 / 20' })],
[9, 'Duyên kéo ghế', (t, u) => nganHang(t, u, NGK('duyen', 700, t, { lo: .5, nhin: [.1, .9], mieng: 0 }) + p('M760,760l30,-40h170l-20,40z', '#fdfaf0', L, 6), { sau: ngan3(t, 'caunv', { nv: { mieng: -.3, nhin: [-.5, .3] } }), z: 1.2, x: 1000, y: 640 })],
[9, 'Chỗ nào không', (t, u) => DN('nganhang', t, u, { lo: .6, mieng: 0, noi: .5 * tieng_(t), nhin: [.4 * Math.sin(t), .5], nham: .1 }, { x: 900, z: 1.46 })],
[9, 'Cậu nhân viên rót', (t, u) => nganHang(t, u, NGK('thanh', 480, t, { lo: .2 }) + NGK('duyen', 790, t, { lo: .5, nhin: [.1, .9] }) + [0, 1, 2].map(i => cocNuoc9(960 + i * 62, 754)).join(''), { sau: D('caunv', 1330, t, { chan: 'an', tayT: [-90, -80], gT: 1 }, { xoay: -.4, nhin: [-.5, .4], mieng: -.3 }, 1.3, 1060) })],
[9, 'Lần trước chị', (t, u) => haiSo(t, 1, 'lần trước', '1 phút', H(t, 9, 'Lần này một', .3), 'lần này', '1 tiếng 30', '#ffb8a6', '#8fd6a8')],
[9, 'Chị ký Rồi', (t, u) => hopDong(t, u, { tieu: 'VAY MUA NHÀ', trang: 'trang 20 / 20', dong: [['Để làm gì', 'mua nhà để ở', 1, '#1f7a56']], ky: em(kep(u * 2.2)), ky2: 0 })],
[9, 'Thành ký xuống', (t, u) => hopDong(t, u, { tieu: 'VAY MUA NHÀ', trang: 'trang 20 / 20', dong: [['Để làm gì', 'mua nhà để ở', 1, '#1f7a56']], ky: 1, ky2: em(kep(u * 1.6)), z: 1.16, y: 380 })],
// 9
[10, 'Đầu tháng hai', (t, u) => duongXe(t, u, 0, { x0: 480, x1: 1200 })],
[10, 'Cửa sổ không', (t, u) => nhaMoi(t, u, '', { z: 1.2, y: 440 })],
[10, 'Thành lôi trong', (t, u) => nhaMoi(t, u, D('thanh', 640, t, { tayP: [104, -60], gP: -1 }, { xoay: .4, nhin: [.5, .6], lo: .8, mieng: .1 }, 1.35, 1010), { noi_: noi9(1080, 1010, 1.3, 0, 1 - kep(u * 2) > .01 && u < .45 ? 1 : 0) })],
[10, 'Anh định cất', (t, u) => nhaMoi(t, u, DIBO('thanh', tron(700, 560, u), t, { tayP: [104, -60], gP: -1 }, { xoay: -.3, lo: .8, mieng: .2 }, 1.35, 1010), { noi_: noi9(tron(1080, 940, u), 1010, 1.3) })],
[10, 'Duyên bảo anh', (t, u) => DN('canho', t, u, { lo: .2, mieng: -.6, noi: .5 * dang(t, 10, 'anh đặt cạnh', 'Anh bảo để'), nhin: [-.4, 0] }, { x: 1040, z: 1.46 })],
[10, 'Anh bảo để', (t, u) => TN('canho', t, u, { lo: .5, mieng: 0, noi: .5 * tieng_(t), nhin: [.4, .1] }, { x: 880, z: 1.44 })],
[10, 'Chị nói thì', (t, u) => DN('canho', t, u, { lo: .3, mieng: -.9, noi: .5 * tieng_(t), nhin: [-.4, .1], nham: .1 }, { x: 1020, z: 1.58 })],
[10, 'Thành đứng im', (t, u) => TN('canho', t, u, { lo: .8, mieng: .2, nhin: [.4, .1], nham: 0 }, { x: 900, z: 1.5 })],
[10, 'Mãi anh mới', (t, u) => TN('canho', t, u, { lo: 1.3, mieng: -.6, nhin: [.4, .2], nham: 0 }, { x: 900, z: 1.66 })],
[10, 'Người lái xe', (t, u) => nhaMoi(t, u, AN9('thanh', 720, t, { tayP: [30, -196], gP: -1 }, { lo: 1.2, mieng: -.9, nham: .6, nhin: [.2, .3] }, 1.4, 1010) + D('duyen', 1460, t, { tayT: [-14, -50], tayP: [20, -44], gT: 1, gP: -1 }, { xoay: -.4, nhin: [-.5, .4], mieng: -.8, lo: .6 }, 1.3, 1010), { noi_: noi9(1080, 960, 1.15) })],
[10, 'Điện thoại trên', (t, u) => quay(960, 540, 1.05 + .05 * u, R9 + '1200" fill="#a9d8ee"/><ellipse cx="600" cy="260" rx="260" ry="60" fill="#fff" opacity=".7"/>' + hop(-300, 640, 2600, 900, '#a07848', 0, 12) + g(`translate(${f1(960 + (u < .4 ? 5 * Math.sin(t * 60) : 0))},700) scale(1.5)`, hop(-260, -60, 520, 130, '#1b2a33', 26, 9) + hop(-236, -44, 472, 90, '#dff0f4', 10) + chu(0, 20, '+3.000.000 đ', 58, '#1f7a56', 800, 'middle'))) + gocToi],
[10, 'Ba triệu vừa', (t, u) => tinQ(t, u, 1, '+3.000.000 đ', ['Quý trả chị,', 'tháng thứ', 'mười bốn.'], { z: 1.2 })],
];
const lichNam = (t, u) => luoi + chu(960, 330, 'lần trả chậm', 70, KEM, 700, 'middle') + hop(260, 480, 1400, 60, '#143240', 30, 8) + hop(260, 480, 1400 * em(kep(u * 1.4)), 60, '#8fd6a8', 30, 8) + chu(260, 640, 'tháng 11', 54, '#ffb8a6', 700) + chu(1660, 640, 'hơn một năm', 54, '#8fd6a8', 700, 'end');
const TAP = taoTap({ so: 6, ten: 'Chữ ký thứ hai', tenTap: 'KÝ HỘ · TẬP CUỐI', moTen: 'Quán đóng cửa', CANH, ket: ['HẾT', 'KÝ HỘ'], GHEP2: ['đôi bông', 'bông tai', 'ngân hàng', 'nhân viên', 'trà sữa', 'hầu bao', 'hợp đồng', 'chữ ký', 'xe tải', 'cái gối', 'bóng gió', 'máy móc', 'tiền sữa', 'pha chế', 'nghỉ hè', 'mồng tám', 'mồng năm', 'mồng mười', 'lời nhắn', 'thu ngân', 'ổn định', 'đùi gà', 'gầm bàn', 'phăng phắc', 'tiệm vàng', 'thị trấn', 'trả chậm', 'căn hộ', 'cửa sổ', 'cây bàng', 'mảnh trời', 'vải bạt', 'cái nôi', 'bậu cửa', 'lối đi', 'nền nhà', 'một trăm', 'hai mươi', 'hai mươi tám', 'chín mươi', 'sáu mươi', 'mười tám', 'mười hai', 'mười bốn', 'bốn triệu', 'triệu ba', 'năm triệu', 'tiền cọc', 'tiền gốc'] });
const TIENG = [['sot_giay', 3, 'Tháng nào khó'], ['ting', 5, 'Mồng tám tháng', -20], ['rung', 6, 'Chị ơi tháng', -26], ['tram', 7, 'Cả mâm bỗng', -18], ['cham', 7, 'Còn chữ ký', -17], ['ting', 10, 'Điện thoại trên', -20], ['tram', 10, 'Mãi anh mới', -20]];
const khung = TAP.khung, HET = TAP.HET;
