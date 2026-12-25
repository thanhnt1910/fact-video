// Không đồng, tập 6: Trả một lần. [mục, cụm chữ mở cảnh, vẽ(t,u)]
const demG = (t, u, nd, o = {}) => gac(t, u, nd, { dem: 1, ...o }) + sangLen(960, 740, 760, '#ffcf7e', .36);
const coT = { tv: 0, lo: 1 };
NV.linhbe = { ...NV.linh, ao: '#e2a0b4', ao2: '#b87488' };
const queDem6 = (t, u, nd, sang = 1, z = 1.08, toi6 = 0) => quay(960, 580, z + .05 * u, '<rect x="-500" y="-500" width="3000" height="1500" fill="#1c2c44"/>' + [...Array(30)].map((_, i) => `<circle cx="${ngau(i) * 2200 - 100}" cy="${ngau(i + 9) * 330 - 60}" r="${2 + 2 * ngau(i + 3)}" fill="#fff3cf" opacity=".7"/>`).join('') + p('M-500,560Q300,500 960,560T2500,540V900H-500z', '#23384a', L, 6) + p('M90,470H560V820H90z', '#6e6148', L, 9) + p('M40,482L170,330H480L612,482z', '#574034', L, 10) + hop(230, 560, 190, 140, '#2a2620', 4, 10, '#33261c') + (toi6 > 0 ? p('M196,530H454V730H196z', 'none', '#ffb8a6', 10, `stroke-dasharray="26 18" opacity="${toi6}"`) : '') + p('M760,360H1720V820H760z', '#8a7450', L, 9) + p('M690,372L850,170H1640L1790,372z', '#6e3a2e', L, 10) + hop(1010, 450, 380, 260, sang ? '#ffe9a8' : '#4a3a2c', 4, 12, '#4d3524') + (sang ? tivi10(1200, 610, .42, 1, t) + [1090, 1300].map(x => `<circle cx="${x}" cy="680" r="34" fill="#3a2c22"/>`).join('') : p('M1200,450V710M1010,580H1390', 'none', '#33261c', 9)) + p('M-500,820H2500V1700H-500z', '#4c5a3e', L, 8) + (sang ? sangLen(1200, 560, 620, '#ffe9a8', .5) : '') + [...Array(22)].map((_, i) => hop(-300 + i * 118, 700, 30, 230, '#8f7146', 6, 7)).join('') + p('M-400,760H2400M-400,850H2400', 'none', L, 20) + p('M-400,760H2400M-400,850H2400', 'none', '#8f7146', 10) + nd + nhan('#a9b8d8', .7)) + gocToi;
const nhaXua = (t, u, nd, z = 1.1) => quay(960, 600, z + .05 * u, R9 + '1340" fill="#8a7a5c"/>' + p('M-500,820H2500V1700H-500z', '#6e4a34', L, 8) + hop(700, 560, 520, 270, '#7d5636', 6, 11) + g('translate(960,440) scale(.86)', hop(-250, -170, 500, 340, '#3a2f2a', 26, 12) + hop(-214, -138, 370, 276, '#a9d6e0', 30, 7) + `<circle cx="${-40 + 24 * Math.sin(t)}" cy="0" r="34" fill="#e2b08a"/>` + `<circle cx="202" cy="-90" r="20" fill="#b9c4c8" stroke="${L}" stroke-width="6"/><circle cx="202" cy="-30" r="20" fill="#b9c4c8" stroke="${L}" stroke-width="6"/>` + p('M0,-170L-90,-290M0,-170L90,-290', 'none', L, 9)) + sangLen(960, 440, 700, '#a9e0f0', .4) + nd + nhan('#c8b8a8', .75)) + gocToi;
const phongBi6 = (t, u, day = 1, s = 'ĐỢI ĐÃ', z = 1) => banGo('#b9925f', '#a47f4e') + g(`translate(960,500) rotate(-3) scale(${z + .06 * u})`, [...Array(Math.round(day * 6))].map((_, i) => toTien(-120 + i * 46, -230 - (i % 2) * 14, -6 + i * 3, i % 2 ? '#6fa3b8' : '#c9705c', i % 2 ? '500.000' : '200.000', 1.3)).join('') + hop(-520, -220, 1040, 480, '#e8d3a0', 14, 12) + p('M-514,-214L0,60L514,-214', 'none', '#b99a5c', 9) + hop(-300, 60, 600, 140, '#fff8e4', 6, 7) + chu(0, 158, s, 88, '#a33c2c', 800, 'middle')) + gocToi;
const cavet = (t, u) => banGo('#c7a866', '#b0914f') + g(`translate(960,490) rotate(-2) scale(${1 + .05 * u})`, hop(-600, -340, 1200, 680, '#f3e8b8', 18, 11) + hop(-570, -310, 1140, 620, 'none', 12, 5, '#c8a04a') + chu(0, -210, 'ĐĂNG KÝ XE MÁY', 80, '#8f2a24', 800, 'middle') + chu(-500, -70, 'Chủ xe', 54, XAM, 700) + chu(500, -68, 'Đạt', 66, DEN, 800, 'end') + chu(-500, 60, 'Màu sơn', 54, XAM, 700) + chu(500, 62, 'Đỏ', 66, DEN, 800, 'end') + p('M-500,-30H500M-500,100H500', 'none', '#d8cd98', 5) + g('translate(330,220) rotate(-12)', '<circle r="86" fill="none" stroke="#c8453a" stroke-width="9"/>' + chu(0, 14, 'BẢN GỐC', 30, '#c8453a', 800, 'middle'))) + gocToi;
const veXe = (t, u) => banGo('#8f7a62', '#7c6852') + g(`translate(960,480) rotate(4) scale(${1 + .06 * u})`, hop(-380, -210, 760, 420, '#cfe0c4', 10, 11) + p('M-200,-206V206', 'none', '#7f9a78', 7, 'stroke-dasharray="18 14"') + chu(90, -90, 'VÉ GỬI XE', 72, '#2f5a4c', 800, 'middle') + chu(90, 90, '5.000 đ', 112, '#a33c2c', 800, 'middle') + g('rotate(-90)', chu(0, -270, 'SỐ 8', 60, '#2f5a4c', 800, 'middle'))) + gocToi;
const quayTra = (t, u, dD = {}, dN = {}, nd = '') => nen9(R9 + '1340" fill="#d8dfe0"/>' + hop(520, 120, 880, 130, '#c63d33', 14, 10) + chu(960, 212, 'CÔNG TY TÀI CHÍNH', 78, '#fff', 800, 'middle') + p('M-500,840H2500V1700H-500z', '#b9c2c4', L, 8) + D('nvxe', 1240, t, { chan: 'an', tayT: [-60, -40] }, { xoay: -.4, nhin: [-.6, .1], mieng: -.4, ...dN }, 1.35, 1060) + D('dat', 700, t, { chan: 'an', tayP: [70, -40] }, { xoay: .4, nhin: [.6, .1], ...dD }, 1.4, 1070) + hop(420, 820, 1080, 40, '#a5733f', 8, 10) + hop(450, 860, 1020, 400, '#7d5636', 4, 9) + nd, 960, 580, 1.1, u);
const catToc = (t, u, dL = {}, z = 1.24) => demG(t, u, NG10('dat', 890, t, {}, { nhin: [0, -.1], lo: .1, mieng: -.4, mi: .6 }, 1.2) + D('linh', 1130, t, { tayT: [-110, -196 + 4 * Math.sin(t * 5)], gT: 1, tayP: [40, -110], vat: g(`translate(-118,${-210 + 4 * Math.sin(t * 5)}) rotate(-60) scale(.6)`, p('M-6,0L-26,-120M6,0L26,-120', 'none', L, 18) + p('M-6,0L-26,-120M6,0L26,-120', 'none', '#e8f1f3', 11) + `<circle cx="-22" cy="26" r="20" fill="none" stroke="${L}" stroke-width="15"/><circle cx="22" cy="26" r="20" fill="none" stroke="${L}" stroke-width="15"/>`) }, { xoay: -.4, nhin: [-.5, .5], mieng: -.3, ...dL }, 1.2, 1000), { ...coT, z, y: 650 });
const con1 = i => i !== 2 ? 1 : 0;
const CANH = [
// 1
[1, 'Cuối tháng hai', (t, u) => cauThang(t, u, DIBO('hoa', 700 + 200 * u, t, { tayP: [70, -40], vat: g('translate(78,-20)', hop(-46, 0, 92, 78, '#7a5f8f', 10, 7) + p('M-24,0Q0,-44 24,0', 'none', L, 8)) }, { lo: .3, mieng: -.4 }, 1.2, 1000))],
[1, 'Trên gác hai', (t, u) => gac(t, u, D('dat', 700, t, {}, { xoay: .4, nhin: [.6, -.7], lo: 1.2, mieng: .4 }, 1.3, 1010), { ...coT, z: 1.14, y: 540 })],
[1, 'Anh thì thầm', (t, u) => DAT('gac', t, u, { lo: 1.2, mieng: .1, noi: .4 * dang(t, 1, 'hay anh chạy', 'Linh nhìn chồng'), nhin: [.4, .1] }, { x: 940, z: 1.46 })],
[1, 'Linh nhìn chồng', (t, u) => LI('gac', t, u, { lo: .6, mieng: 0, noi: .5 * dang(t, 1, 'Mượn hôm nay', 'Tiếng dép đã'), nhin: [-.4, 0] }, { x: 980, z: 1.46 })],
[1, 'Tiếng dép đã', (t, u) => gac(t, u, D('dat', 900, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: 1.2, mieng: .4 }, 1.25, 1020) + D('linh', 1160, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: 1, mieng: .3 }, 1.2, 1020), { ...coT, z: 1.08 })],
[1, 'Cánh cửa mở', (t, u) => gac(t, u, D('hoa', 330, t, {}, { xoay: .4, nhin: [.5, -.2], mieng: -.2 }, 1.25, 1010) + D('dat', 900, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: 1.3, mieng: .4 }, 1.25, 1020) + D('linh', 1160, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: 1.1, mieng: .3 }, 1.2, 1020), { ...coT, cuaMo_: 1, z: 1.08 })],
[1, 'Bà Hòa nhìn', (t, u) => gac(t, u, '', { ...coT, z: 1.4, y: 420 })],
[1, 'Rồi bà nhìn', (t, u) => HO('gac', t, u, { lo: .5, mieng: 0, nhin: [.4, 0], nham: 0 }, { x: 960, z: 1.5 })],
// 1b
[2, 'Đây là Xóm', (t, u) => xomDem(t, T_(2, 'Đây là Xóm'), T_(2, 'Đạt và Linh')), 1],
[2, 'Đạt và Linh', (t, u) => gac(t, u, hai10(t, { mieng: -.4 }, { mieng: -.4 }))],
[2, 'Một phần vì', (t, u) => haiSo(t, 1, 'Một phần', 'vì thương', H(t, 2, 'một phần vì sợ', .3), 'Một phần', 'vì sợ', '#ffd36a', '#ffb8a6')],
[2, 'Rồi xe bị', (t, u) => gocCay(t, u, omThang(1140, t), { z: 1.18, x: 1080, y: 680 })],
[2, 'Họ đã bán', (t, u) => gac(t, u, '', { ...coT, z: 1.04 })],
// 2
[3, 'Đạt đứng thẳng', (t, u) => gac(t, u, D('hoa', 430, t, {}, { xoay: .4, nhin: [.6, 0], lo: .4 }, 1.25, 1020) + D('dat', 900, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: .6 }, 1.32, 1020) + D('linh', 1160, t, {}, { xoay: -.4, nhin: [-.6, 0], lo: .9, mieng: .2 }, 1.2, 1020), { ...coT, cuaMo_: 1, z: 1.12 })],
[3, 'Mẹ ơi tivi', (t, u) => DAT('gac', t, u, { lo: 1, mieng: 0, noi: .7 * tieng_(t), nhin: [-.3, 0], nham: 0 }, { x: 960, z: 1.46 })],
[3, 'Con nói dối', (t, u) => DAT('gac', t, u, { lo: 1.4, mieng: .4, noi: .6 * tieng_(t), nhin: [-.2, .4] }, { x: 960, z: 1.58 })],
[3, 'Linh nắm lấy', (t, u) => gac(t, u, D('dat', 830, t, { tayP: [96, -20] }, { xoay: -.4, nhin: [-.6, .3], lo: 1.1, mieng: .3 }, 1.3, 1020) + D('linh', 1090, t, { tayT: [-96, -24] }, { xoay: -.4, nhin: [-.6, 0], lo: 1.2, mieng: .3 }, 1.24, 1020), { ...coT, z: 1.26, y: 660 })],
[3, 'Bà Hòa không', (t, u) => HO('gac', t, u, { lo: .6, mieng: -.3, nhin: [.2, .2] }, { x: 960, z: 1.46 })],
[3, 'Bà cởi dép', (t, u) => gac(t, u, NG10('hoa', 960, t, {}, { xoay: 0, nhin: [.1, 0], lo: .4, mieng: -.3 }, 1.16) + D('dat', 560, t, {}, { xoay: .4, nhin: [.6, .4], lo: .9 }, 1.2, 1000) + D('linh', 1330, t, {}, { xoay: -.4, nhin: [-.6, .4], lo: .9 }, 1.16, 1000), { ...coT, z: 1.1 })],
[3, 'Bà bảo hai', (t, u) => HO('gac', t, u, { lo: .7, mieng: -.2, noi: .5 * tieng_(t), nhin: [.2, .1] }, { x: 960, z: 1.5 })],
// 3
[4, 'Năm Linh lên', (t, u) => queDem6(t, u, '', 1, 1.04, H(t, 4, 'Chỉ nhà bà', .3))],
[4, 'Tối tối Linh', (t, u) => queDem6(t, u, LUNG('linhbe', 1130, t, .82, 940), 1, 1.16)],
[4, 'Có hôm họ', (t, u) => queDem6(t, u, LUNG('linhbe', 1130, t, .82, 940), 0, 1.24)],
[4, 'Bà mua chịu', (t, u) => nhaXua(t, u, '', 1.12)],
[4, 'Mua xong chồng', (t, u) => phoDung(t, 6200, GIO.som, DIBO('tho', 900 + 260 * u, t, { tayP: [70, -30], vat: g('translate(80,-10)', hop(-50, 0, 100, 84, '#5b6b73', 10, 7)) }, { lo: .8, mieng: .2 }, 1.25, 1010), 0, 1.08)],
[4, 'Hai cái Tết', (t, u) => chu9([['Hai cái Tết', 1, KEM, 120], ['ông không về', 1, '#ffb8a6', 150]], 420)],
[4, 'Tivi thì có', (t, u) => nhaXua(t, u, AN9('hoa', 820, t, {}, { xoay: .2, nhin: [.3, -.4], lo: .8, mieng: .2 }, 1.1, 1000) + AN9('linhbe', 1120, t, {}, { xoay: -.2, nhin: [-.3, -.4], lo: .7, mieng: .1 }, .8, 1000), 1.12)],
[4, 'Bà nhìn Đạt', (t, u) => HO('gac', t, u, { lo: .9, mieng: .1, noi: .45 * dang(t, 4, 'Hôm mẹ đứng', 'Mẹ hỏi mẹ'), nhin: [.3, 0] }, { x: 960, z: 1.46 })],
[4, 'Mẹ hỏi mẹ', (t, u) => HO('gac', t, u, { lo: 1, mieng: -.3, noi: .45 * dang(t, 4, 'Mẹ hỏi mẹ', 'Đạt cúi mặt'), nhin: [.2, .1] }, { x: 960, z: 1.58 }) + le(960, 1.58, t)],
[4, 'Đạt cúi mặt', (t, u) => DAT('gac', t, u, { lo: 1.3, mieng: .4, nhin: [0, .8] }, { x: 960, z: 1.48 })],
[4, 'Một năm nay', (t, u) => chu9([['“Ngồi đất à?”', 1, KEM, 140], ['không hỏi anh', H(t, 4, 'để trả lời', .3), '#ffb8a6', 130]], 420)],
// 4
[5, 'Linh hỏi thế', (t, u) => LI('gac', t, u, { lo: 1, mieng: .1, noi: .5 * tieng_(t), nhin: [-.3, 0], nham: 0 }, { x: 980, z: 1.46 })],
[5, 'Từ hôm mẹ', (t, u) => HO('gacdem', t, u, { lo: .6, mieng: 0, nhin: [.3, .2], nham: 0 }, { x: 960, z: 1.46, sl: .3 })],
[5, 'Nửa đêm điện', (t, u) => gac(t, u, g('translate(960,985)', hop(-30, -14, 60, 14, '#11181f', 5, 4)) + sangLen(960, 950, 260, '#cfeaf4', .7 * (1 - H(t, 5, 'Nó úp vội', .3))) + NG10('dat', 780, t, { tayP: [130, -12], gP: 1 }, { xoay: .4, nhin: [.5, .6], lo: 1, mieng: .2 }, 1.15), { dem: 1, z: 1.2, y: 720 })],
[5, 'Vì thế sáng', (t, u) => HO('gac', t, u, { lo: .5, mieng: -.4, noi: .5 * tieng_(t), nhin: [.2, 0] }, { x: 960, z: 1.46 })],
[5, 'Linh bật cười', (t, u) => LI('gac', t, u, { lo: 1, mieng: -.9, noi: .5 * dang(t, 5, 'Sao mẹ không', 'Bà thở dài'), nhin: [-.3, 0] }, { x: 960, z: 1.5 }) + le(960, 1.5, t)],
[5, 'Bà thở dài', (t, u) => gac(t, u, NG10('dat', 700, t, {}, { xoay: .3, nhin: [.5, 0], lo: .6, mieng: -.3 }) + NG10('hoa', 960, t, {}, { nhin: [0, .3], lo: .8, mieng: -.4, noi: .4 * tieng_(t) }, 1.1) + NG10('linh', 1220, t, {}, { xoay: -.3, nhin: [-.5, 0], lo: .6, mieng: -.5 }, 1.08), { ...coT, z: 1.16, y: 680 })],
[5, 'Trưa ấy ba', (t, u) => gac(t, u, NG10('dat', 700, t, {}, { xoay: .3, nhin: [.5, .2], mieng: -.7 }) + NG10('hoa', 960, t, { tayT: [-96, -60 + 6 * Math.sin(t * 2)], gT: 1 }, { xoay: -.3, nhin: [-.5, .3], mieng: -.6 }, 1.1) + NG10('linh', 1220, t, {}, { xoay: -.3, nhin: [-.5, .1], mieng: -.7 }, 1.08) + g('translate(1090,1010) scale(.62)', rau10(0, 0, 1)) + g('translate(830,1006) scale(.62)', `<ellipse rx="150" ry="44" fill="#fff" stroke="${L}" stroke-width="9"/>` + p('M-90,-6Q-20,-46 60,-10L104,-34V22L60,2Q-20,26 -90,-6z', '#c98a5a', L, 6)), { ...coT, z: 1.18, y: 690 })],
[5, 'Phòng không có', (t, u) => hai3(t, u)],
// 5
[6, 'Mồng ba tháng', (t, u) => lich7(t, u, i => i > 2 ? 1 : i === 0 ? noi(u, .35, .6) : 0)],
[6, 'Tối ấy Linh', (t, u) => gac(t, u, NG10('dat', 780, t, {}, { xoay: .5, nhin: [.6, -.1], mieng: -.5 }) + D('linh', 1240, t, { tayP: [84, -130], gP: -1 }, { xoay: .4, nhin: [.6, .1], mieng: -.6 }, 1.2, 1010), { ...coT, dem: 1, tlo: { mo: 1, sang: 1, nd: hop(-70, -106, 60, 36, '#c8553d', 8, 4) + hop(20, -260, 34, 88, '#7fb5c8', 8, 5) + hop(-60, -222, 50, 50, '#6f9a5a', 14, 5) }, z: 1.12 }) + sangLen(1560, 640, 560, '#fff3c0', .5)],
[6, 'Trong tủ có', (t, u) => '<rect width="1920" height="1080" fill="#22303f"/>' + quay(960, 540, 1.02 + .05 * u, hop(420, -60, 1080, 1300, '#dfe9ec', 40, 14) + hop(480, 0, 960, 1300, '#fff8dc', 20, 8) + p('M484,420H1436M484,820H1436', 'none', '#a9bcc4', 14) + g('translate(720,360) scale(1.4)', rau10(0, 0, 1)) + g('translate(1190,340)', hop(-150, -70, 300, 140, '#d5705c', 26, 9) + p('M-110,-20Q0,-60 100,-10M-100,30Q0,0 110,34', 'none', '#f0c0b0', 12)) + g('translate(960,800)', p('M-230,-190H230L200,0H-200z', '#8296a0', L, 11) + `<ellipse cy="-190" rx="230" ry="46" fill="#e8b86a" stroke="${L}" stroke-width="11"/>` + p('M-270,-150h44M226,-150h44', 'none', L, 26))) + sangLen(960, 80, 900, '#fff3c0', .4) + gocToi],
[6, 'Đạt nói từ', (t, u) => DAT('gacdem', t, u, { lo: .3, mieng: -.7, noi: .5 * dang(t, 6, 'từ hôm nay', 'Tháng tư tới'), nhin: [.4, 0] }, { x: 960, z: 1.46, sl: .45 })],
[6, 'Tháng tư tới', (t, u) => gac(t, u, D('linh', 660, t, { tayT: [-70, -116], gT: 1 }, { xoay: -.4, nhin: [-.6, .4], mieng: -.7 }, 1.25, 1010), { ...coT, z: 1.22, x: 760 })],
[6, 'Ba triệu tiền', (t, u) => tiemLam(t, u, D('lam', 1130, t, { tayT: [-80, -110], gT: 1 }, { xoay: -.4, nhin: [-.6, 0], mieng: -.6 }, 1.28, 1000) + D('dat', 760, t, { tayP: [96, -112], gP: -1, vat: g('translate(118,-118) scale(.34)', phongBiT(0, 0, 1)) }, { xoay: .4, nhin: [.6, 0], mieng: -.7 }, 1.32, 1010), { z: 1.2 })],
[6, 'Trên tờ lịch', (t, u) => lich7(t, u, con1)],
[6, 'Mỗi tháng nhẹ', (t, u) => haiSo(t, 1, 'Mỗi tháng nhẹ đi', 'hơn 1 triệu', H(t, 6, 'Nhưng lần này', .3), 'Mua thêm', 'không', '#8fd6a8', '#ffd36a')],
[6, 'Tiền dư Linh', (t, u) => phongBi6(t, u, .5)],
// 6
[7, 'Đầu tháng sáu', (t, u) => phongBi6(t, u, 1)],
[7, 'Từ ngày cưới', (t, u) => hai2('gac', { mieng: -.7, nhin: [.2, .6] }, { mieng: -.8, nhin: [-.2, .6] }, t, u)],
[7, 'Đạt đẩy cả', (t, u) => gac(t, u, NG10('dat', 780, t, { tayP: [130, -10], gP: 1 }, { xoay: .4, nhin: [.6, 0], mieng: -.7, noi: .5 * dang(t, 7, 'Sinh nhật em', 'Linh quay lại') }) + NG10('linh', 1160, t, {}, { xoay: -.4, nhin: [-.5, .4], lo: .9, mieng: -.4 }) + g('translate(975,1000) scale(.5)', phongBiT(0, 0, 1)), { ...coT, z: 1.26, y: 700 })],
[7, 'Linh quay lại', (t, u) => lopToc(t, u, ghe10(1130, 1010, 1.2) + D('linh', 640, t, { tayP: [64, -120], gP: -1, vat: giayTen(82, -132, .34, 6, 'LINH') }, { xoay: .4, nhin: [.6, 0], mieng: -.6 }, 1.35, 1060) + D('trang', 1420, t, {}, { xoay: -.4, nhin: [-.6, 0], mieng: -.8 }, 1.3, 1060), { z: 1.08 })],
[7, 'Cô hỏi nếu', (t, u) => LI('tiemtoc', t, u, { lo: .5, mieng: -.4, noi: .5 * dang(t, 7, 'nếu em đóng', 'Trang đáp bớt'), nhin: [.3, 0] }, { x: 940, z: 1.46 })],
[7, 'Trang đáp bớt', (t, u) => bang9([['Học phí', '18.000.000', 1], ['Đóng một lần, bớt', '− 1.800.000', 1, '#8fd6a8'], ['Còn lại', '16.200.000', H(t, 7, 'còn mười sáu', .3)]], 280)],
[7, 'Linh đếm tiền', (t, u) => banGo('#c7a866', '#b0914f') + [...Array(8)].map((_, i) => lan_(noi(u, .04 + i * .09, .12 + i * .09), toTien(620 + (i % 4) * 230, 380 + Math.floor(i / 4) * 210, -8 + (i * 37) % 15, '#6fa3b8', '500.000', 1.7))).join('') + gocToi],
[7, 'Rồi tự tay', (t, u) => tiemToc(t, u, ghe10(1060, 1010, 1.7, H(t, 7, 'Rồi tự tay', 1.2) > .5 ? 'LINH' : '') + D('linh', 680, t, { tayP: [110, -196], gP: -1 }, { xoay: .5, nhin: [.6, .1], mieng: -.8 }, 1.4, 1080), { ghe: 0, z: 1.12, bien: 'LỚP CẮT TÓC' })],
[7, 'Cả đời cô', (t, u) => LI('tiemtoc', t, u, { lo: .6, mieng: -.2, nhin: [.1, -.2] }, { x: 960, z: 1.46 })],
[7, 'Vì chưa có', (t, u) => haiSo(t, 1, 'Ai cũng mời', 'trả góp', 1, 'Không ai mời', 'trả ngay', '#ffb8a6', '#8fd6a8')],
// 7
[8, 'Cuối tháng chín', (t, u) => quayTra(t, u, { lo: .4, noi: .5 * dang(t, 8, 'nếu tôi trả', 'Mười triệu ba') })],
[8, 'Mười triệu ba', (t, u) => haiSo(t, 1, 'Trả hết hôm nay', '10,3 triệu', H(t, 8, 'Nếu cứ đóng', .3), 'Đóng thêm 8 tháng', '13,7 triệu', '#8fd6a8', '#ffb8a6')],
[8, 'Anh trả luôn', (t, u) => quayTra(t, u, { mieng: -.6 }, { mieng: -.8 }, giay10(960, 842, 0, 1.6))],
[8, 'rồi đưa lại', (t, u) => cavet(t, u)],
[8, 'Ra tới cửa', (t, u) => phoDung(t, 5200, GIO.ngay, D('dat', 960, t, { tayT: [-30, -110], tayP: [30, -110], gT: 1, gP: -1, vat: hop(-44, -150, 88, 56, '#f3e8b8', 4, 5) }, { nhin: [0, .7], lo: .6, mieng: 0 }, 1.45, 1030), u, 1.16)],
[8, 'Chiếc xe ghi', (t, u) => haiSo(t, 1, 'Đi được', '4 tháng', H(t, 8, 'Còn trả tiền', .3), 'Trả tiền', '16 tháng', KEM, '#ffb8a6') + g('translate(960,0)', `<g opacity=".5">${xm9(0, 880, 1.1)}</g>`)],
[8, 'Anh dắt cái', (t, u) => gocCay(t, u, xeCu10(930 - 90 * u, 1010, 1.15) + g('translate(1090,640)', '') + DIBO('dat', 1190 - 90 * u, t * .7, { tayT: [-100, -100], gT: 1 }, { xoay: -.7, nhin: [-.6, 0], mieng: -.5 }, 1.3, 1010), { khoa: 0, z: 1.1 })],
[8, 'Vé gửi xe', (t, u) => veXe(t, u)],
[8, 'Bây giờ ngày', (t, u) => DAT('pho', t, u, { lo: .1, mieng: -.7, nhin: [.2, 0] }, { x: 960, z: 1.44 })],
[8, 'Về tới phòng', (t, u) => lich7(t, u, i => i === 2 ? noi(u, .4, .7) : 1)],
// 8
[9, 'Cuối tháng mười', (t, u) => cuaHangDC(t, u, D('linh', 820, t, { tayP: [80, -40] }, { xoay: .4, nhin: [.6, 0], mieng: -.8 }, 1.3, 1060) + D('dat', 1080, t, { tayT: [-84, -40] }, { xoay: .2, nhin: [.3, -.2], mieng: -.4, lo: .4 }, 1.35, 1070), { z: 1.08 })],
[9, 'Bộ đồ nghề', (t, u) => '<rect width="1920" height="1080" fill="#d5cdb4"/>' + p('M0,820H1920V1080H0z', '#a99a84', L, 8) + boDoNghe(720, 660, 1.35) + g('translate(1500,360) rotate(5)', hop(-300, -115, 600, 230, '#ffe08a', 16, 11) + chu(0, 34, '8.400.000 đ', 84, '#a33c2c', 800, 'middle')) + gocToi],
[9, 'Cậu nhân viên', (t, u) => ND_('dienmay', t, u, { lo: .2, mieng: -1, noi: .6 * dang(t, 9, 'Anh chị trả', 'Hai vợ chồng'), nhin: [-.1, 0], nham: 0 }, { x: 960, z: 1.46 })],
[9, 'Hai vợ chồng', (t, u) => hai2('xuong', { mieng: -1, lo: .1, noi: .5 * H(t, 9, 'rồi cùng phì', .2) * tieng_(t), mi: H(t, 9, 'rồi cùng phì', .3) > .5 ? 1 : .2 }, { mieng: -1, lo: .1, noi: .5 * H(t, 9, 'rồi cùng phì', .2) * tieng_(t + 1), mi: H(t, 9, 'rồi cùng phì', .3) > .5 ? 1 : .2 }, t, u)],
[9, 'Cậu ấy ngơ', (t, u) => ND_('dienmay', t, u, { lo: 1.1, mieng: .2, nhin: [.4 * Math.sin(t * 2), 0], nham: 0 }, { x: 960, z: 1.5 })],
[9, 'Linh hỏi giọng', (t, u) => LI('xuong', t, u, { lo: .2, mieng: -.8, noi: .5 * dang(t, 9, 'Thế trả một', 'Cậu chạy vào'), nhin: [.3, 0] }, { x: 960, z: 1.48 })],
[9, 'Cậu chạy vào', (t, u) => cuaHangDC(t, u, D('nvdm', 1240, t, {}, { xoay: -.4, nhin: [-.6, 0], mieng: -.7, noi: .6 * dang(t, 9, 'Dạ bớt sáu', 'Linh mở phong') }, 1.35, 1060) + D('linh', 480, t, {}, { xoay: .4, nhin: [.6, 0], mieng: -.7 }, 1.28, 1060) + D('dat', 750, t, {}, { xoay: .4, nhin: [.6, 0], mieng: -.6 }, 1.35, 1070), { z: 1.08 })],
[9, 'Linh mở phong', (t, u) => phongBi6(t, u, 1, 'ĐỢI ĐÃ', 1.05)],
[9, 'Đạt ôm cái', (t, u) => phoDung(t, 5600, GIO.ngay, xeCu10(1330, 1010, 1.1) + D('dat', 760, t, { tayT: [-46, -60], tayP: [66, -60], gT: 1, gP: -1, vat: boDoNghe(8, -80, .36, 0) }, { nhin: [.1, .5], mieng: -.9, lo: .1 }, 1.45, 1030), u, 1.12)],
[9, 'Trên nắp thùng', (t, u) => canThung(t, u, 0)],
// 9
[10, 'Tối ấy Linh', (t, u) => demG(t, u, NG10('dat', 890, t, {}, { xoay: .3, nhin: [.5, -.3], mieng: -.5 }, 1.2) + D('linh', 1190, t, {}, { xoay: -.4, nhin: [-.6, .3], mieng: -.6, noi: .4 * dang(t, 10, 'bảo chồng ngồi', 'Cô lấy trong') }, 1.2, 1000), { ...coT, z: 1.1 })],
[10, 'Cô lấy trong', (t, u) => banGo('#c7a866', '#b0914f') + g(`translate(960,560) rotate(24) scale(${2.6 + .15 * u})`, p('M-6,0L-26,-130M6,0L26,-130', 'none', L, 19) + p('M-6,0L-26,-130M6,0L26,-130', 'none', '#e8f1f3', 12) + [-1, 1].map(s => `<circle cx="${s * 24}" cy="30" r="22" fill="none" stroke="${L}" stroke-width="15"/><circle cx="${s * 24}" cy="30" r="22" fill="none" stroke="#5b6b73" stroke-width="8"/>`).join('') + `<circle r="6" fill="#e2b04a"/>`) + gocToi],
[10, 'Cô cắt rất', (t, u) => catToc(t, u)],
[10, 'Nghiêng đầu ngắm', (t, u) => LI('gacdem', t, u, { lo: .2, mieng: -.4, nhin: [-.3, .3] }, { x: 960, z: 1.46, sl: .45, goc: -7 })],
[10, 'Xong Đạt soi', (t, u) => '<rect width="1920" height="1080" fill="#4a5468"/>' + hop(480, 40, 960, 1100, '#8a5c3c', 20, 14) + hop(520, 80, 880, 1100, '#a9c3cc', 10, 7) + canNV('dat', 960, 900, 1.3 + .05 * u, { mieng: -.6, lo: .2, xoay: .5 * Math.sin((t - T_(10, 'Anh xoay trái')) * 2.4) * H(t, 10, 'Anh xoay trái', .3) * (1 - H(t, 10, 'Hai bên bằng', .3)), nhin: [.1, 0], mi: chop(t) }) + gocToi],
[10, 'Anh sờ lên', (t, u) => DAT('gacdem', t, u, { lo: .7, mieng: -.5, noi: .5 * dang(t, 10, 'tự dưng anh', 'Linh đánh vào'), nhin: [.3, -.2] }, { x: 960, z: 1.48, sl: .45 })],
[10, 'Linh đánh vào', (t, u) => ngu10(t, u, { mieng: -1, noi: .3 * tieng_(t) }, { mieng: -1, noi: .3 * tieng_(t + 1) }, { z: 1.12 })],
[10, 'Chữ hỷ đã', (t, u) => chieuCoi(t, u, hy(960, 520, 4.4, C10.do, 1) + p('M300,20l30,40l26,-44l34,50l28,-40M1500,1040l26,-40l30,44l34,-50', 'none', '#b98f4c', 9), 1.1)],
[10, 'Phòng vẫn chẳng', (t, u) => demG(t, u, hai10(t, { mieng: -.7 }, { mieng: -.8 }), { ...coT, cu: 1, z: 1.02 })],
[10, 'Ngoài đường tấm', (t, u) => phoBien(t, u, '', { xb: 960, kb: 1.15, z: 1.04 }).replace(gocToi, '') + nhan('#6f82b0', .85) + sangLen(960, 360, 760, '#ff9a7e', .55) + gocToi],
[10, 'Trong phòng này', (t, u) => demG(t, u, hai10(t, { xoay: .4, nhin: [.6, 0], mieng: -.8 }, { xoay: -.4, nhin: [-.6, 0], mieng: -.9 }), { ...coT, cu: 1, z: 1.24, y: 700 })],
[10, 'Còn nợ không', (t, u) => luoi + chu(960, 270, 'CÒN NỢ', 80, KEM, 800, 'middle') + chuTo('0 ĐỒNG', 960, 660, 270, '#8fd6a8')],
];
const hai3 = (t, u) => baMat(t, u, ['dat', 'hoa', 'linh'], i => ({ mieng: -.8, lo: .1, noi: .4 * Math.max(0, Math.sin(t * .9 + i * 2.1)) * tieng_(t + i), nhin: [[.5, 0, -.5][i], 0], xoay: [.3, 0, -.3][i] }), 'gac');
const TAP = taoTap({ so: 6, ten: 'Trả một lần', tenTap: 'KHÔNG ĐỒNG · TẬP CUỐI', moTen: 'Đạt và Linh', CANH, ket: ['XÓM NỢ · KHÔNG ĐỒNG', 'HẾT'], GHEP2: ['trả góp', 'tủ lạnh', 'máy giặt', 'vợ chồng', 'xe máy', 'đồ nghề', 'cửa hàng', 'dụng cụ', 'cắt tóc', 'thợ cả', 'phong bì', 'cầu thang', 'lỗ vít', 'hàng xóm', 'mẩu giấy', 'mảnh giấy', 'đăng ký', 'phần thưởng', 'con rể', 'mẹ vợ', 'hàng rào', 'cửa sổ', 'phần trăm', 'nhân viên', 'bản gốc', 'hành lang', 'xế chiều', 'tấm biển'] });
const TIENG = [['tram', 1, 'Rồi bà nhìn', -18], ['khep_cua', 4, 'Có hôm họ'], ['tram', 4, 'Hai cái Tết', -18], ['rung', 5, 'Nửa đêm điện'], ['sot_giay', 6, 'Mồng ba tháng'], ['sot_giay', 7, 'Rồi tự tay'], ['sot_giay', 8, 'Về tới phòng'], ['tram', 10, 'Ngoài đường tấm', -19], ['ting', 10, 'Còn nợ không', -20]];
const khung = TAP.khung, HET = TAP.HET;
