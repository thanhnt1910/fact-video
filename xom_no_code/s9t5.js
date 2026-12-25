// Một chữ cho, tập 5: Con bò. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const HB = (t, u, d = {}, o = {}) => HAD('nha11', t, u, d, o), CQ = (t, u, d = {}, o = {}) => F_(CNH, 'que12', t, u, d, o), HV = (t, u, d = {}, o = {}) => F_(HAI, 'que12', t, u, d, o), HT = (t, u, d = {}, o = {}) => F_(m9('hai9t', { nham: .04 }), 'que12', t, u, d, o);
const BHX = m9('bh9', { nham: .12 });
const luc = t => .5 + .5 * Math.sin(t * 5);
const baoDem = (t, u, nd = '') => xuongM(t, u, nd + D('hai9', 640, t, { chan: 'an', tayT: [30, -92], tayP: [96 + 30 * Math.sin(t * 5), -92], gT: 1 }, { mieng: .1, lo: .5, nhin: [.3, .6], xoay: .3, mohoi: .5 }, 1.3, 1000) + banTho(800, 1010, 1.4, hop(-260, -236, 520, 28, '#e8c890', 4, 6) + baoTay(-30 + 30 * Math.sin(t * 5), -236, 1)), { dem: 1, ban: 0, o: 0, z: 1.12 });
const baThang = (ds) => (t, u) => luoi + p('M200,520H1720', 'none', KEM, 12) + ds(t).map(([a, b, k], i, A) => { const x = 330 + i * (1260 / (A.length - 1)); return lan_(k, `<circle cx="${x}" cy="520" r="22" fill="#ffd36a" stroke="${L}" stroke-width="7"/>` + chu(x, 440, a, 58, KEM, 700, 'middle') + chuTo(b, x, 640, 72, '#ffb8a6')); }).join('');
const CANH = [
// 1
[1, 'Bốn tháng nay', (t, u) => HX(t, u, { lo: -.4, mieng: .4 })],
[1, 'Anh thuộc từng', (t, u) => luoi + [['Mấy hôm nữa nhé.', 0], ['Cuối tuần tao chuyển.', .15], ['Tao có quên đâu.', .3]].map(([a, k], i) => lan_(kep((u - k) * 6), hop(400 + (i % 2) * 120, 230 + i * 200, 1000, 150, '#fdfaf0', 50, 9) + chu(900 + (i % 2) * 120, 330 + i * 200, a, 76, DEN, 800, 'middle'))).join('')],
[1, 'Trưa nay chị', (t, u) => nha12(t, u, NB12('nhan9', 740, t, {}, { lo: 1.2, mieng: .1, nhin: [.2, .6] }, 1.2) + NB12('hai9', 1180, t, {}, { lo: 1.3, mieng: .3 }) + banBep(batCom(960, 800, .9)), { z: 1.14, y: 640 })],
[1, 'Chín năm rồi', (t, u) => haiSo(t, 1, 'Món nợ cũ', '9 năm', H(t, 1, 'Mười lăm triệu', .3), 'Số tiền', '15 triệu')],
[1, 'Bạn anh khất', (t, u) => haiSo(t, 1, 'Bạn khất', '4 tháng', H(t, 1, 'Còn anh khất', .3), 'Anh khất', '9 năm', KEM, '#ffb8a6')],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Hải là người')), 1],
[2, 'Hải là người', (t, u) => ck12(t, u, 'Hải cho Toàn', { gui: 1 })],
[2, 'Vừa rồi chị', (t, u) => cuaXuong(t, u, 1)],
[2, 'Và Hải đã', (t, u) => HB(t, u, { lo: 1.2, mieng: .3 })],
[2, 'Mấy hôm nữa', (t, u) => bo4(t, u, H(t, 2, 'Mấy hôm nữa', 1))],
// 2
[3, 'Quay lại chín', (t, u) => luoi + chuTo('9 năm trước', 960, 560, 190, '#ffd36a')],
[3, 'Mơ sinh thiếu', (t, u) => vien11(t, u, longKinh(1000, 830, 1.25, t) + D('hai9t', 520, t, {}, { lo: 1.5, mieng: .5, xoay: .3, nhin: [.5, .4] }, 1.3, 1030))],
[3, 'Hải chạy khắp', (t, u) => phoDung(t, 5200 + 700 * u, GIO.mua, DIBO('hai9t', 960, t * 2, {}, { lo: 1.4, mieng: .5, xoay: .3 }, 1.35, 1030), u, 1.06)],
[3, 'Anh gọi về', (t, u) => vien11(t, u, D('hai9t', 960, t, nghe9, { lo: 1.3, mieng: .3 }, 1.4, 1040))],
[3, 'Sáng hôm sau', (t, u) => congVien9(t, u, D('nhan9t', 960, t, { tayT: [-30, -90], tayP: [30, -90], vat: goiB9(0, -96) }, { lo: .5, mieng: -.4 }, 1.4, 1030))],
[3, 'tiền gói trong', (t, u) => banGo('#a9b4b8', '#98a3a7') + g(`translate(960,560) scale(${2.6 + .12 * u})`, goiB9(0, 0)) + gocToi],
[3, 'Anh hỏi chị', (t, u) => baMat(t, u, ['hai9t', 'nhan9t'], i => i ? { lo: .1, mieng: -.7, ...(t > T_(3, 'Chị bảo chị') ? NOI2(t) : {}) } : { lo: 1.1, mieng: .2, ...(t < T_(3, 'Chị bảo chị') ? NOI2(t) : {}) }, 'pho')],
[3, 'Anh hứa ra', (t, u) => F_(m9('hai9t', { nham: .06 }), 'pho', t, u, { lo: .8, mieng: -.3, khoc: .3, ...NOI2(t) })],
[3, 'Ra Tết con', baThang(t => [['Ra Tết', 'con ốm', 1], ['Mùa hè', 'thuê xưởng', H(t, 3, 'Hè thuê xưởng', .2)], ['Năm sau', 'mua cưa', H(t, 3, 'Năm sau mua', .2)]])],
[3, 'Lần nào anh', (t, u) => HX(t, u, { lo: .8, mieng: .1, nhin: [.3, .3] })],
[3, 'Vì chị không', (t, u) => { const k = H(t, 3, 'Rồi nó rơi', 1.4); return luoi + ['Tiền thuốc', 'Tiền nhà', 'Tiền máy', 'Nợ chị'].map((a, i) => g(i === 3 ? `translate(${60 * k},${900 * k * k}) rotate(${26 * k} 960 780)` : '', hop(560, 170 + i * 190, 800, 150, i === 3 ? '#ffd3c8' : '#fdfaf0', 18, 9) + chu(640, 270 + i * 190, String(i + 1), 80, C10.do, 800) + chu(1010, 268 + i * 190, a, 74, DEN, 800, 'middle'))).join(''); }],
// 3
[4, 'Trong bếp Hường', (t, u) => nha12(t, u, D('hg9', 700, t, {}, { lo: .8, mieng: .1, xoay: .3, nhin: [.5, 0], ...NOI2(t) }, 1.3, 1030) + D('hai9', 1200, t, {}, { lo: 1.4, mieng: .3, nhin: [0, .7] }, 1.35, 1030), { tu: 0 })],
[4, 'Hải nói lúc', (t, u) => HB(t, u, { lo: 1.2, mieng: .2, nhin: [-.3, .4], ...NOI2(t) })],
[4, 'Rồi sao Rồi', (t, u) => F_(HG, 'nha11', t, u, { lo: .5, mieng: .2, ...NOI2(t) })],
[4, 'Rồi anh quên', (t, u) => HB(t, u, { lo: 1.4, mieng: .3, nhin: [0, .7], ...NOI2(t) })],
[4, 'Hường lắc đầu', (t, u) => F_(HG, 'nha11', t, u, { lo: .8, mieng: .3, xoay: u < .4 ? .2 * Math.sin(t * 3.4) : 0, ...NOI2(t) }, { z: 1.5 })],
[4, 'Bốn cái Tết', (t, u) => que9(t, u, canDao(380, 850, 1.1) + D('nhan9', 760, t, {}, { lo: .8, mieng: .1, xoay: .3, nhin: [.6, 0] }, 1.25, 1020) + LUNG('hai9r', 1330 + 60 * u, t, 1.3, 1020))],
[4, 'Hải nhớ lại', (t, u) => HB(t, u, { lo: 1.4, mieng: .4, nhin: [.3, -.3] })],
[4, 'Anh nhớ mình', (t, u) => bang9([['Giả vờ', 'ngủ', 1], ['Giả vờ', 'nghe điện thoại', H(t, 4, 'Giả vờ nghe', .2)], ['Giả vờ', 'đi mua đá', H(t, 4, 'Giả vờ đi', .2)]], 260)],
[4, 'Hóa ra anh', (t, u) => baMat(t, u, ['toan9', 'hai9'], i => ({ lo: 1.2, mieng: .3, xoay: i ? -.3 : .3, nhin: [i ? -.4 : .4, .2] }), 'nha11')],
[4, 'từ trước nó', (t, u) => HB(t, u, { lo: 1.5, mieng: .4, nhin: [0, .6] }, { z: 1.54 })],
// 4
[5, 'Sổ tiết kiệm', (t, u) => soTK9(t, u, H(t, 5, 'Anh rút hết', .2) > .5 ? '0 đ' : '10.000.000 đ', { m: H(t, 5, 'Anh rút hết', .2) > .5 ? '#d8402c' : '#2f5a9a' })],
[5, 'Vẫn thiếu năm', (t, u) => haiSo(t, 1, 'Đã có', '10 triệu', H(t, 5, 'thiếu năm', .2), 'Còn thiếu', '5 triệu', '#9be0ac', '#ffb8a6')],
[5, 'Anh nhận đóng', (t, u) => xuongM(t, u, tuBep(700, 1000, 1.15) + tuBep(1290, 1000, 1.15), { ban: 0, go: 0, o: 0 })],
[5, 'Ban ngày làm', (t, u) => haiSo(t, 1, 'Ban ngày', 'việc xưởng', H(t, 5, 'ban đêm làm', .2), 'Ban đêm', 'đóng tủ').replace(/font-size="130"/g, 'font-size="112"')],
[5, 'Mười đêm liền', (t, u) => baoDem(t, u)],
[5, 'Đêm thứ tư', (t, u) => xuongM(t, u, D('hg9', 1230 - 80 * u, t, { tayT: [-34, -84], tayP: [34, -84], vat: g('translate(0,-90)', batCom(0, 0, 1.3) + khoi(0, -50, t, 3, .5)) }, { lo: .6, mieng: .2, xoay: -.3, nhin: [-.5, .2] }, 1.28, 1020) + D('hai9', 560, t, {}, { lo: .8, mieng: .1, xoay: .3, nhin: [.5, 0], mohoi: .4 }, 1.33, 1030), { dem: 1, ban: 0, o: 0, z: 1.1 })],
[5, 'rồi ngồi xuống', (t, u) => baoDem(t, u, D('hg9', 1180, t, { chan: 'an', tayT: [-60, -92], tayP: [30, -90], gT: 1 }, { lo: .6, mieng: .2, xoay: -.3, nhin: [-.5, .5] }, 1.25, 990))],
[5, 'Cô vẫn chưa', (t, u) => F_(HG, 'xuong12d', t, u, { lo: .2, mieng: .4, nhin: [-.4, .4] })],
[5, 'Hải nói mình', (t, u) => F_(HAI, 'xuong12d', t, u, { lo: 1, mieng: .1, nhin: [.4, .1], ...NOI2(t) })],
[5, 'Hường bảo tiền', (t, u) => F_(HG, 'xuong12d', t, u, { lo: .4, mieng: -.3, nhin: [-.2, .3], ...NOI2(t) }, { z: 1.5 })],
// 5
[6, 'Cuối tháng bảy', (t, u) => que9(t, u, maiTon(u * 1.3) + thang12(900, 860, 470) + D('hai9', 900, t, { tayP: [70, -210 + 20 * luc(t)], gP: -1 }, { mieng: -.3, mohoi: .4, xoay: .3, nhin: [.3, -.2] }, 1, 640), { z: 1.08 })],
[6, 'Lợp xong anh', (t, u) => que9(t, u, D('hai9', 760, t, { tayT: [40, -110], tayP: [130, -110], vat: g('translate(118,-116)', hop(-70, -36, 140, 74, '#f3e3c0', 4, 6) + p('M-68,-34L0,4L68,-34', 'none', L, 5)) }, { lo: 1.1, mieng: .1, xoay: .3, nhin: [.4, .1] }, 1.35, 1030) + D('nhan9', 1200, t, { tayT: [-110, -90] }, { lo: 1, mieng: .1, xoay: -.3, nhin: [-.4, .3] }, 1.28, 1020), { z: 1.12 })],
[6, 'Mười lăm triệu', (t, u) => HV(t, u, { lo: 1.3, mieng: .2, nhin: [.1, .2], ...NOI2(t) })],
[6, 'Chị Nhàn cầm', (t, u) => CQ(t, u, { lo: 1.2, mieng: -.2, nhin: [0, .6], ...NOI2(t) })],
[6, 'Anh ra sau', (t, u) => chuongBo(t, u, D('hai9', 330, t, {}, { lo: .6, mieng: .1, xoay: .3, nhin: [.6, 0] }, 1.33, 1030))],
[6, 'Từ lâu rồi', (t, u) => HV(t, u, { lo: .7, mieng: 0, nhin: [.4, .1] })],
[6, 'Bác hàng xóm', (t, u) => chuongBo(t, u, D('bh9', 1560, t, { tayT: [-60, -110], gT: 1 }, { lo: .3, mieng: 0, xoay: -.4, nhin: [-.6, 0], ...NOI2(t) }, 1.25, 1000) + p('M1330,1040V700M1500,1040V700M1680,1040V700M1850,1040V700M1290,780H2000M1290,900H2000', 'none', L, 26) + p('M1330,1040V700M1500,1040V700M1680,1040V700M1850,1040V700M1290,780H2000M1290,900H2000', 'none', '#b98a5c', 14) + D('hai9', 560, t, {}, { lo: 1.2, mieng: .3, xoay: .4, nhin: [.6, 0] }, 1.33, 1030), { z: 1.04 })],
[6, 'Bán vội lúc', (t, u) => demBo(t, u)],
[6, 'vừa đúng mười', (t, u) => luoi + g('translate(560,700)', conBo(0, 0, 1.2)) + p('M960,560H1080M1040,515L1088,560L1040,605', 'none', KEM, 14) + chuTo('15 triệu', 1420, 590, 150, '#ffd36a')],
[6, 'Khóc suốt', (t, u) => F_(m9('nhan9t', { nham: .06 }), 'nha11d', t, u, { lo: 1.4, mieng: .8, khoc: 1, mi: .4 })],
[6, 'Chị có sẵn', (t, u) => chu9([['"Chị có sẵn."', 1, KEM, 170], ['chín năm trước', H(t, 6, 'Chín năm trước', .3), '#ffd36a', 90]], 470)],
// 6
[7, 'Hải ngồi xuống', (t, u) => que9(t, u, ngoiBac(t, { lo: 1.4, mieng: .3, nhin: [.4, .2], ...NOI2(t) }, { lo: .8, mieng: 0 }), { z: 1.24, y: 700 })],
[7, 'Chị Nhàn nhìn', (t, u) => CQ(t, u, { lo: .8, mieng: 0, xoay: .4, nhin: [.7, -.1] })],
[7, 'Chị có đòi', (t, u) => CQ(t, u, { lo: .8, mieng: -.2, nhin: [.3, 0], ...NOI2(t) })],
[7, 'Mà cứ thấy', (t, u) => que9(t, u, D('nhan9', 640, t, { tayP: [96, -110] }, { lo: 1, mieng: .1, xoay: .3, nhin: [.6, 0] }, 1.25, 1020) + DIBO('hai9r', 1200 + 260 * u, t * 1.6, {}, { lo: .8, mieng: .1, xoay: .5, nhin: [.7, 0] }, 1.3, 1020), { z: 1.08 })],
[7, 'Hải cúi gằm', (t, u) => HV(t, u, { lo: 1.5, mieng: .4, nhin: [0, .8], mi: .2 })],
[7, 'Chị nói tiếp', (t, u) => CQ(t, u, { lo: .8, mieng: -.1, ...NOI2(t) }, { z: 1.5 })],
[7, 'Chị buồn nhất', (t, u) => nha12(t, u, NB12('nhan9', 740, t, {}, { lo: 1.2, mieng: .2, nhin: [.5, 0] }, 1.2) + banBep(batCom(740, 800, .9) + batCom(1180, 800, .9) + diaRau(960, 800)) + ghe11(1180, 1030, 1, '#a5733f'), { z: 1.14, y: 640 })],
[7, 'Giá mà cậu', (t, u) => que9(t, u, ngoiBac(t, { lo: 1.3, mieng: .3, nhin: [.3, .5] }, { lo: .5, mieng: -.4, xoay: -.3, nhin: [-.5, 0], ...NOI2(t) }), { z: 1.3, y: 700 })],
[7, 'Trưa hôm ấy', (t, u) => nha12(t, u, NB12('nhan9', 740, t, { tayP: [110, -80], gP: -1 }, { mieng: -.9 }, 1.2) + NB12('hai9', 1180, t, { tayT: [-26, -100], gT: 1 }, { mieng: -.5, lo: .3 }) + banBep(batCom(740, 800, .9) + diaRau(960, 800) + diaRau(880, 800, .9, '#c98a4a')), { z: 1.14, y: 640 })],
[7, 'Anh ăn bốn', (t, u) => luoi + [0, 1, 2, 3].map(i => lan_(kep(u * 9 - i), batCom(420 + i * 360, 640, 3))).join('') + chuTo('4 bát', 960, 340, 130, '#ffd36a')],
// 7
[8, 'Trên đường về', (t, u) => ngoaiDuong(t, u, g(`translate(${-160 + 300 * u},0)`, xeCu10(960, 1000, 1.15) + g('translate(830,850) scale(1.1)', nguoi('hai9', { chanT: [70, 90], chanP: [90, 90], tayT: [70, -110], tayP: [80, -110], dau: { mu: '#c8553d', xoay: .4, nhin: [.5, 0], lo: .8, mieng: .1, mi: chop(t) } }))))],
[8, 'Người vay trốn', (t, u) => chu9([['Người vay trốn đi', 1, KEM, 110], ['vì tưởng người ta chỉ chờ tiền', H(t, 8, 'vì tưởng người', .3), '#ffd36a', 92]], 450)],
[8, 'Anh không còn', (t, u) => HX(t, u, { lo: .6, mieng: 0, nhin: [.3, -.1] })],
[8, 'Bốn mươi triệu', (t, u) => haiSo(t, 1, 'Số tiền', '40 triệu', H(t, 8, 'là ba năm', .3), 'Vợ nhịn ăn sáng', '3 năm')],
[8, 'Thương nhau là', (t, u) => haiSo(t, 1, 'Một chuyện', 'thương nhau', H(t, 8, 'Tiền phải trả', .3), 'Một chuyện', 'trả tiền', '#9be0ac', '#ffd36a').replace(/font-size="130"/g, 'font-size="112"')],
[8, 'Anh gọi hết', (t, u) => xuongM(t, u, D('hai9', 960, t, nghe9, { lo: .6, mieng: .1, noi: .5 * Math.abs(Math.sin(t * 5)) * (Math.sin(t * .9) > 0 ? 1 : 0) }, 1.35, 1030) + lan_(1, chuTo(Math.max(1, Math.round(9 * u)) + ' người', 1400, 420, 100, '#ffd36a')), { z: 1.14, go: 0 })],
[8, 'Tới người thứ', (t, u) => F_(m9('lx2', { nham: .1 }), 'bx', t, u, { lo: .3, mieng: 0, ...NOI2(t) })],
[8, 'Hải lấy cái', (t, u) => giaTui(t, u)],
[8, 'Đó là hai', (t, u) => canTui(t, u, 1)],
// 8
[9, 'Một giờ sáng', (t, u) => ruaXe(t, u, cuiRua(t, 660), { z: 1.04 })],
[9, 'Nước bắn ướt', (t, u) => ruaXe(t, u, cuiRua(t, 640), { z: 1.3, x: 740, y: 700 })],
[9, 'Người ấy ngẩng', (t, u) => TR(t, u, { lo: 1.6, mieng: .5, mohoi: .5 })],
[9, 'Nó nhìn trước', (t, u) => TR(t, u, { lo: 1.6, mieng: .6, xoay: .5 * Math.sin(u * 8), nhin: [.9 * Math.sin(u * 8), 0], mohoi: .5 }, { z: 1.5 })],
[9, 'Hải biết ngay', (t, u) => HRD(t, u, { lo: .8, mieng: .1 })],
[9, 'Hải không bước', (t, u) => ruaXe(t, u, D('hai9r', 420, t, {}, { lo: .8, mieng: .1, xoay: .3, nhin: [.5, 0] }, 1.35, 1030) + D('toan9k', 1240, t, {}, { lo: 1.6, mieng: .5, xoay: -.4, nhin: [-.6, 0] }, 1.33, 1020), { z: 1.08 })],
[9, 'Tao không tới', (t, u) => HRD(t, u, { lo: .8, mieng: -.1, ...NOI2(t) }, { z: 1.5 })],
[9, 'Mày ngồi xuống', (t, u) => HRD(t, u, { lo: .9, mieng: -.4, ...NOI2(t) }, { z: 1.56 })],
[9, 'Cái vòi nước', (t, u) => ruaXe(t, u, D('toan9k', 700, t, {}, { lo: 1.7, mieng: .6, khoc: .5 }, 1.33, 1000), { voi: 1, z: 1.12, y: 640 })],
[9, 'Nước cứ thế', (t, u) => ruaXe(t, u, '', { voi: 1, z: 1.5, x: 900, y: 800 })],
];
const TAP = taoTap({ so: 5, ten: 'Con bò', tenTap: 'MỘT CHỮ CHO · TẬP 5', moTen: 'Hải là người', CANH, ket: ['TẬP 6', 'CHO VÀ CHO VAY'], GHEP2: ['chị gái', 'món nợ', 'thợ mộc', 'bạn thân', 'liên lạc', 'ngập ngừng', 'lồng kính', 'cổng viện', 'tờ báo', 'nói dối', 'giả vờ', 'điện thoại', 'tiết kiệm', 'tủ bếp', 'phong bì', 'xin lỗi', 'chuồng bò', 'hàng xóm', 'hàng rào', 'ép giá', 'bậc cửa', 'bát cơm', 'lái xe', 'rửa xe', 'bến xe', 'túi vải', 'bán gà', 'ánh đèn', 'bánh xe', 'vòi nước', 'chị ruột', 'câu bạn', 'cuộc gọi'] });
const TIENG = [['tram', 1, 'Bạn anh khất', -17], ['cham', 3, 'Vì chị không', -18], ['cham', 4, 'Rồi anh quên', -18], ['tram', 6, 'vừa đúng mười', -17], ['tram', 6, 'Chị có sẵn', -18], ['cham', 9, 'Người ấy ngẩng', -17], ['cham', 9, 'Cái vòi nước', -17]];
const khung = TAP.khung, HET = TAP.HET;
