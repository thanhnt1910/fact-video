// Bộ dựng từ tập 2: cảnh, thẻ, ô nợ neo theo CỤM CHỮ trong lời kể (không ghi giây), cùng các bối cảnh mới.
const chuan_ = s => s.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
const T_ = (i, cum, lan = 1) => { const W = MOC[i - 1].chu.map(w => chuan_(w[0])), c = chuan_(cum).split(' '); for (let a = 0; a + c.length <= W.length; a++) if (c.every((x, j) => W[a + j] === x) && --lan === 0) return Math.max(MOC[i - 1].bd, MOC[i - 1].chu[a][2]) - .06; throw new Error('Không thấy "' + cum + '" ở mục ' + i); };
const H = (t, i, cum, d = .35, lan = 1) => { const a = T_(i, cum, lan); return noi(t, a, a + d); };          // 0→1 khi đọc tới cụm chữ
const MAU7 = [XANH, CAM, '#7c4fb0', '#d9a514', '#c9392f', '#de6a98', '#28323a'], TEN7 = ['xanh', 'cam', 'tím', 'vàng', 'đỏ', 'hồng', 'đen'];
const lan_ = (k, s) => k > 0 ? g('', s, `opacity="${k}"`) : '';
const bat = (k, x, y, s) => k > 0 ? g(`translate(${x},${y}) scale(${.7 + .3 * k})`, s, `opacity="${k}"`) : '';

// ---- cận mặt: nền theo nơi chốn ----
const NEN = { dem: ['#122430', '#1c3a4a', '#0e1c26', '#cdd9e4', '#8fdcf2'], phong: ['#8d8a62', '#a85f4f', '#667257', '#ffe3b0', '#ffcf7e'], quan: ['#d9c58c', '#7fa39b', '#5e3a2c', '#fff0d2', '#ffcf7e'], xuong: ['#a7b0a2', '#c9d2c4', '#7d8a80', '#eef2ea', '#ffffff'], pho: ['#8fb0bb', '#b98a72', '#6f8086', '#fff4dc', '#fff2b8'], chieu: ['#a86a58', '#f0a56a', '#5b4a5c', '#ffd9b8', '#ffb070'], que: ['#b7cfae', '#d3b98a', '#8fb27a', '#ffefd0', '#fff2b8'], vang: ['#c9a566', '#8a3f38', '#e6cf96', '#fff0d2', '#ffe2a0'], tiec: ['#d9b7b0', '#f0dcc8', '#a86f6f', '#fff0e6', '#ffe2c0'], congso: ['#a9bcae', '#dfe6da', '#7f978a', '#f4f7ee', '#ffffff'], phongtoi: ['#2b3440', '#4a3b34', '#1d2630', '#b8c4d4', '#ffcf7e'] };
const mat = (ai, noi_, t, u, o = {}, { x = 960, z = 1.34, goc = 0, sl = .22, mau = null, dx = 0 } = {}) => { const n = NEN[noi_]; return canh_mo(n[0], n[1], n[2]) + canNV(ai, x + dx * u, 890, z + .1 * u, { mi: Math.max(o.nham ?? .22, chop(t + (ai === 'tung' ? 0 : 1))), gio: 4 * Math.sin(t * 1.2), ...o }, goc + 1.8 * Math.sin(t * .7), Math.sin(t * 1.9)) + nhan(n[3]) + sangLen(x, 1080, 900, mau || n[4], sl) + '<rect width="1920" height="1080" fill="url(#goc)" opacity=".8"/>'; };
const LO = { lo: 1.2, mieng: .8 }, VUI = { lo: 0, mieng: -.9 }, NHE = { lo: .2, mieng: -.4 };
// điện thoại áp tai cho cận mặt (đặt sau mat, cùng x, z)
const apTai = (ai, x, z, ben = -1) => g(`translate(${x},890) scale(${z * .74 * -ben},${z * .74}) translate(-960,-900)`, p('M786,850 L770,560 q0,-24 24,-26 h34 q24,2 24,26 L858,850Z', '#46586a', L, 9) + p('M690,1100 q20,-260 90,-330 q60,-20 90,40 q10,160 -20,300Z', NV[ai].ao, L, 9) + p('M764,800 q-14,-120 36,-124 q30,0 60,14 q26,6 18,22 q20,8 10,26 q12,12 0,26 q4,20 -16,26 q-40,34 -108,10Z', NV[ai].da, L, 8) + p('M838,712h36M842,738h40M838,764h36', 'none', NV[ai].da2, 5));

// ---- điện thoại ----
const NENDT = { xanh: ['#0d2230', '#17405a', '#2b7fb0', 3], cam: ['#2a1a10', '#5a2f12', '#f07a1a', 7], do: ['#2a1518', '#5a2a2a', '#a9523f', 5], luc: ['#0d2230', '#1d4a44', '#2fa36b', 11], tim: ['#1d1630', '#3a2a5a', '#7c4fb0', 9], toi: ['#070d13', '#101c26', '#1f3340', 4], hong: ['#2a1a24', '#5a3a4a', '#d9798a', 13] };
const man = (t, nen, nd, o = {}) => nenDt(t, ...NENDT[nen]) + dt(nd, o);
const xuVang = (r = 30) => `<circle r="${r}" fill="#ffd36a" stroke="${L}" stroke-width="5"/>` + chu(0, r * .42, 'đ', r * 1.25, '#7a4a12', 800, 'middle');
const icon = (x, y, m, k = 1, r = 58) => g(`translate(${x},${y}) scale(${k})`, hop(-r, -r, 2 * r, 2 * r, m, 28, 5) + p(`M${-r + 12},${-r + 14} q${r},-12 ${2 * r - 24},0`, 'none', '#fff', 6, 'opacity=".35"') + xuVang(r * .52));
const bayMau = (gio, { hien = () => 1, so = null, nhay = () => 0, tieu = '' } = {}) => `<rect x="-230" y="-450" width="460" height="900" fill="#17303d"/>` + gioDt(gio, '#fff') + chu(0, -330, tieu, 34, KEM, 800, 'middle') + MAU7.map((m, i) => { const x = -140 + (i % 3) * 140, y = -210 + Math.floor(i / 3) * 172, k = hien(i); return k > 0 ? g(`rotate(${4 * nhay(i)} ${x} ${y})`, icon(x, y, m, k * (1 + .08 * Math.abs(nhay(i)))) + (so && so(i) ? `<circle cx="${x + 54}" cy="${y - 54}" r="25" fill="${DO}" stroke="${L}" stroke-width="4"/>` + chu(x + 54, y - 43, so(i), 30, '#fff', 800, 'middle') : '')) : ''; }).join('');
const tinBao = (y, m, a, b, k, w = 420) => k > 0 ? g(`translate(0,${y - 40 * (1 - k)})`, hop(-w / 2, 0, w, 96, '#f4ead6', 22, 4) + hop(-w / 2 + 14, 16, 64, 64, m, 16, 4) + g(`translate(${-w / 2 + 46},48)`, xuVang(18)) + chu(-w / 2 + 94, 42, a, 26, DEN, 800) + chu(-w / 2 + 94, 76, b, 26, DO, 800), `opacity="${k}"`) : '';
const bay_ = (t, a, buoc = .32) => MAU7.map((m, i) => noi(t, a + i * buoc, a + i * buoc + .25));
// tin nhắn: [bên 'a' (mình, phải) | 'b', y, [dòng], hiện 0..1, màu nền, màu chữ, cỡ]
const nhanTin = (gio, ten, m, L_) => giaoDien(gio, ten, m, L_.map(([s, y, d, k, n, c, co = 30]) => { const w = Math.min(420, Math.max(...d.map(x => x.length)) * co * .56 + 56); return bong(s === 'a' ? 212 - w : -212, y, w, d, n || (s === 'a' ? '#cfe6f7' : '#fff'), c || DEN, k, co); }).join(''));
const soLa = (gio, s, tt, m = '#1c1418', them = '') => `<rect x="-230" y="-450" width="460" height="900" fill="${m}"/>` + gioDt(gio, '#fff') + `<circle cy="-170" r="112" fill="#3a3f46" stroke="#59616b" stroke-width="6"/><circle cy="-200" r="38" fill="#8b949c"/>` + p('M-70,-100 q70,-90 140,0z', '#8b949c', 'none', 0) + chu(0, 16, s, 48, '#fff', 800, 'middle') + chu(0, 66, tt, 28, '#b9a9a9', 700, 'middle') + them;
const goiAi = (ai, gio, ten, tt, them = '', o = { mieng: -.7 }) => `<rect x="-230" y="-450" width="460" height="900" fill="#143240"/>` + gioDt(gio, '#fff') + avatar(ai, -170, 118, o) + chu(0, 16, ten, 64, '#fff', 800, 'middle') + chu(0, 66, tt, 28, '#a9c4cf', 700, 'middle') + them;
const songAm = (t, y, m = DO, n = 21) => [...Array(n)].map((_, i) => { const h = 10 + 74 * Math.abs(Math.sin(t * 7 + i * 1.3) * Math.sin(t * 3.1 + i * .7)) * Math.sin(Math.PI * (i + 1) / (n + 1)); return hop(-190 + i * 380 / (n - 1) - 6, y - h / 2, 12, h, m, 6); }).join('');
const hoaCamOn = (k, m) => bat(k, 0, -90, [0, 1, 2, 3, 4, 5].map(i => g(`rotate(${i * 60})`, p('M0,0 C-46,-40 -34,-112 0,-122 C34,-112 46,-40 0,0Z', '#f2a0b4', L, 5))).join('') + `<circle r="32" fill="#ffd36a" stroke="${L}" stroke-width="5"/>`) + lan_(k, chu(0, 110, 'Đã nhận đủ tiền', 36, m, 800, 'middle') + chu(0, 162, 'Cảm ơn quý khách!', 34, DEN, 700, 'middle'));

// ---- bảng số ----
const o_ = (x, y, nh, so, m, k, { w = 540, h = 230, c = 74 } = {}) => bat(k, x, y, hop(-w / 2, -h / 2, w, h, m, 22, 8) + (nh ? chu(0, -h / 2 - 28, nh, 40, KEM, 800, 'middle') : '') + chu(0, c * .36, so, c, '#fff', 800, 'middle'));
const dau_ = (x, y, s, k, c = 110, m = CAT) => lan_(k, chu(x, y + c * .35, s, c, m, 800, 'middle'));
const cot = (x, y0, w, h, m, k, tren, duoi, ct = 54) => k > 0 ? hop(x - w / 2, y0 - h * k, w, h * k, m, 8, 6) + lan_(noi(k, .6, 1), chu(x, y0 - h - 24, tren, ct, m === '#28323a' ? KEM : m, 800, 'middle')) + chu(x, y0 + 52, duoi, 34, KEM, 700, 'middle') : '';
const LUC = '#1f7a56', DOD = '#a03a2e';

// ---- giấy, mảnh bìa ----
const giay = (t, u, dong, { nen = '#b98c4d', mau = '#f6f0dd', ten = '', bia = 0, w = 1240, but = 0, ke = 1 } = {}) => { const z = 1.02 + .06 * u, n = dong.length; let cuoi = -1; dong.forEach((d, i) => { if (d[0] > 0) cuoi = i; });
  const Y = i => -230 + (ten ? 60 : 0) + i * Math.min(104, 600 / n);
  return `<rect width="1920" height="1080" fill="${nen}"/>` + [...Array(26)].map((_, i) => p(`M${i * 80},0V1080`, 'none', '#a67c40', 5, 'opacity=".7"')).join('') + g(`translate(960,500) scale(${z}) rotate(-1.6)`, (bia ? p(`M${-w / 2},-400 L${w / 2 - 20},-418 L${w / 2},380 L${-w / 2 + 30},396Z`, '#c49a63', L, 9) + p(`M${-w / 2 + 20},-120 L${w / 2 - 20},-136`, 'none', '#a57d49', 5) : hop(-w / 2, -420, w, 820, mau, 10, 7)) + (ke && !bia ? [...Array(8)].map((_, i) => p(`M${-w / 2 + 40},${-250 + i * 84}H${w / 2 - 40}`, 'none', '#a9c3cf', 3)).join('') : '') + (ten ? chu(0, -300, ten, 62, '#7f404d', 800, 'middle') : '')
    + dong.map((d, i) => lan_(d[0], chu(-w / 2 + 90, Y(i), d[1], d[4] || 52, d[3] || '#23405a', 700) + (d[2] ? chu(w / 2 - 90, Y(i), d[2], (d[4] || 52) + 4, d[3] || '#23405a', 800, 'end') : ''))).join('')
    + (but && cuoi >= 0 ? g(`translate(${w / 2 - 60 + 5 * Math.sin(t * 9)},${Y(cuoi) + 6 + 5 * Math.sin(t * 13)}) rotate(20)`, p('M0,0 L16,-60 L250,-460 L286,-438 L44,-40Z', '#3f7a72', L, 7) + p('M0,0 L16,-60 L44,-40Z', '#f1d9b0', L, 5) + p('M52,-110 q80,-56 132,16 q200,120 420,500 l-240,120 q-200,-300 -300,-460 q-36,-96 -12,-176Z', DA, L, 9)) : '')) + nhan('#ffe9c8') + gocToi; };

// ---- trong phòng ----
const ngoi = (ai, x, t, o = {}, z = 1.15) => g(`translate(${x},900) scale(${z})`, nguoi(ai, { chan: 'xep', tho: Math.sin(t * 1.8 + x), tayT: [-60, -36], tayP: [60, -36], ...o, dau: { mi: Math.max(o.nham ?? .25, chop(t + x)), ...(o.dau || {}) } }));
const camDt = { tayT: [-20, -72], tayP: [20, -72], gT: 1, gP: -1, vat: hop(-19, -116, 38, 62, '#11181f', 5, 4) + hop(-15, -110, 30, 50, '#cfeaf4', 2) };
const phong = (t, u, nd, { z = 1.12, x = 960, y = 640, den = 1, phut = 1200, gio = GIO.dem, anh = null, truoc = '', dx = 0 } = {}) => quay(x + dx * u, y, z + .08 * u, canhPhong(t, gio, { den, phut, nguoi_: nd, anhDt: anh, truoc })) + gocToi;
const mamCom = (t, x = 950) => g(`translate(${x},960)`, `<ellipse rx="190" ry="52" fill="#b9c4c4" stroke="${L}" stroke-width="7"/>` + dia(-70, -12, .3) + dia(70, -6, .3, 0) + p('M-30,-6 q4,40 40,40 q36,0 40,-40z', '#eef0e6', L, 5)) + khoi(x - 70, 930, t, 4, .5);
const goTai = (ai, ben = 1) => ({ ['tay' + (ben > 0 ? 'P' : 'T')]: [ben * 46, -258], ['g' + (ben > 0 ? 'P' : 'T')]: ben > 0 ? -1 : 1, vat: g(`translate(${ben * 46},-268) rotate(${ben * 8})`, hop(-10, -26, 20, 50, '#11181f', 5, 4)) });
// Tùng ngồi trên yên, xe dừng
const dungXe = (t, o = {}) => tungChay(t, 0, o);
const toiPho = (t, x, G_, nd, { z = 1.2, u = 0, y = 600, dx = 0, mua = 0, bong_ = 1, cao = 890 } = {}) => quay(960 + dx * u, y, z + .08 * u, pho(t, x, G_, { nguoiXe: nd, bong: bong_, mua, y: cao }));

// ---- nơi chốn mới ----
const nhan_ = (x, y, k = 1, m = '#e9bf55') => g(`translate(${x},${y}) scale(${k})`, `<ellipse rx="44" ry="48" fill="none" stroke="${L}" stroke-width="17"/><ellipse rx="44" ry="48" fill="none" stroke="${m}" stroke-width="9"/>` + p('M-34,-26 q14,-20 32,-20', 'none', '#fff6d8', 5));
function tiemVang(t, truoc = '', sau = '') {
  let s = p('M-300,-200H2220V760H-300z', '#8a3f38', 'none', 0) + p('M-300,-200H2220V40H-300z', '#6d2f2b', L, 6) + hop(560, 60, 800, 130, '#4d1f1d', 10, 7) + chu(960, 150, 'NHẪN CƯỚI', 76, '#ffd98a', 800, 'middle')
    + [120, 1420].map(x => hop(x, 230, 380, 300, '#5a2522', 8, 8) + [0, 1].map(r => p(`M${x + 14},${350 + r * 140}h352`, 'none', '#c99a4a', 8) + [0, 1, 2, 3].map(i => g(`translate(${x + 62 + i * 86},${316 + r * 140})`, p('M-28,30 q0,-62 28,-62 q28,0 28,62z', '#e6cf96', L, 4) + p('M-18,8 q18,24 36,0', 'none', '#d9a53a', 6))).join('')).join('')).join('')
    + p('M-300,760H2220V1400H-300z', '#7d6248', L, 7) + sau + p('M260,640H1660V700H260z', '#cfe3e4', L, 8, 'fill-opacity=".92"') + p('M280,700H1640V1010H280z', '#5e3a2c', L, 8) + p('M320,720H1600V830H320z', '#cfe3e4', L, 6, 'fill-opacity=".55"') + [...Array(10)].map((_, i) => g(`translate(${390 + i * 126},790)`, hop(-40, -6, 80, 32, '#8a2f3a', 8, 4) + nhan_(-13, -14, .34) + nhan_(15, -14, .3))).join('');
  return s + truoc + nhan('#fff0d2') + sangLen(960, 60, 900, '#ffcf7e', .3) + [0, 1, 2, 3, 4].map(i => { const a = Math.max(0, Math.sin(t * 2 + i * 2.1)); return p(`M${440 + i * 260},${758 - 14 * a} v${28 * a} M${440 + i * 260 - 14 * a},758 h${28 * a}`, 'none', '#fff', 4, `opacity="${a}"`); }).join('');
}
// nền vải/bàn nhìn từ trên
const banGo = (m = '#7a4a34', v = '#643b29') => `<rect width="1920" height="1080" fill="${m}"/>` + [...Array(8)].map((_, i) => p(`M0,${i * 150}H1920`, 'none', v, 6)).join('');
const chieuTren = () => '<rect width="1920" height="1080" fill="#b98c4d"/>' + [...Array(28)].map((_, i) => p(`M${i * 70},0V1080`, 'none', '#a67c40', 5)).join('') + [...Array(14)].map((_, i) => p(`M0,${i * 80}H1920`, 'none', '#c79c5d', 3)).join('');

// ---- lắp cả tập ----
const xomDem = (t, a, b, so, ten) => { const k = noi(t, a + .6, a + 1.1) * (1 - noi(t, b - .6, b - .15)); return xomTrenCao(t - a + 20, kep((t - a) / (b - a))) + (k > 0 ? g(`translate(960,${330 + 26 * (1 - k)})`, `<text text-anchor="middle" font-size="236" font-weight="800" fill="#ffc35e" filter="url(#sang)" opacity=".75">XÓM NỢ</text><text text-anchor="middle" font-size="236" font-weight="800" fill="#ffe9bd" stroke="#4a2408" stroke-width="12" paint-order="stroke">XÓM NỢ</text>`, `opacity="${k}"`) : ''); };
const xomVao = (t, u, o = {}) => { const k = em(u); return xomNgang(t, [tron(960, 1010, k), tron(560, 705, k), tron(1.02, 2.3, k)], { dem: false, dt: .8, ...o }); };
function taoTap({ so, ten, CANH, THE = [], NO = [], ket, GHEP2 = [] }) {
  const noiHet = MOC[MOC.length - 1].kt, tK = noiHet + 1.6, het = tK + 6.4;
  const C = CANH.map(([i, c, f, an]) => [T_(i, c), f, an]).sort((a, b) => a[0] - b[0]); C[0][0] = 0;
  const TH = THE.map(([i, c, d, h, a, b, m]) => { const x = T_(i, c); return [x, x + d, h, a, b, m]; });
  TH.push([T_(2, 'Căn phòng'), T_(2, 'Căn phòng') + 4.6, 0, 'TẬP ' + so, ten.toUpperCase(), CAT]);
  const N = NO.map(([i, c, s]) => [T_(i, c), s]).sort((a, b) => a[0] - b[0]);
  const PD = chiaPhuDe(MOC, new Set([...GHEP_, ...GHEP2])), DM = MOC.slice(1).map((m, i) => (MOC[i].kt + m.bd) / 2);
  const ketThuc = t => '<rect width="1920" height="1080" fill="#040b12"/>' + g('', sangLen(960, 520, 700, '#f07a1a', .2) + chu(960, 420, ket[0], 60, CAT, 800, 'middle') + chu(960, 600, ket[1], ket[1].length > 14 ? 120 : 150, '#ffe9bd', 800, 'middle'), `opacity="${noi(t, tK + .3, tK + 1) * (1 - noi(t, het - 1, het - .1))}"`);
  const khung = t => {
    let i = C.length - 1; while (i && C[i][0] > t) i--; const b = C[i + 1] ? C[i + 1][0] : tK, u = kep((t - C[i][0]) / (b - C[i][0])), cuoi = t >= tK;
    const n = N.filter(x => x[0] <= t).pop(), coNo = n && n[1] && !C[i][2] && !cuoi;
    let s = cuoi ? ketThuc(t) : C[i][1](t, u) + '<rect y="820" width="1920" height="260" fill="url(#chan)"/>';
    if (!cuoi) s += TH.map(([a, z, h, x, y, m]) => the(t, 90, (coNo ? 150 : 90) + h * 172, x, y, m, a, z)).join('');
    if (coNo) { const w = 60 + n[1].length * 22.5; s += g('translate(90,60)', hop(0, 0, w, 66, '#07121a', 12, 0, L, 'fill-opacity=".9"') + hop(0, 0, 9, 66, DO, 2) + `<text x="30" y="46" font-size="36" font-weight="800" fill="${DO}">${n[1]}</text>`, `opacity="${noi(t, n[0], n[0] + .3)}"`); }
    const d = PD.find(x => t >= x[0] && t < x[1]);
    if (d) s += `<text x="960" y="1000" text-anchor="middle" font-size="54" font-weight="800" fill="${KEM}" stroke="#06101a" stroke-width="11" paint-order="stroke" stroke-linejoin="round">${d[2]}</text>`;
    s += g('translate(1662,44)', `<g style="filter:drop-shadow(0 0 5px #06101a)"><svg width="54" height="84" viewBox="400 100 400 630">${MICRO}</svg><text x="62" y="56" font-size="31" font-weight="800" fill="${CAT}">FM 93 MHz</text></g>`, 'opacity=".9"');
    const den = Math.max(1 - noi(t, 0, .5), noi(t, het - .5, het), .9 * kep(1 - Math.abs(t - tK) / .3), ...DM.map(c => .85 * kep(1 - Math.abs(t - c) / .22)));
    return `<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">${DINH}${s}<rect width="1920" height="1080" fill="#040b12" opacity="${den}"/></svg>`; };
  return { khung, HET: het, NOI_HET: noiHet, PHU_DE: PD, C };
}
const GHEP_ = ['ứng dụng', 'điện thoại', 'màn hình', 'triệu đồng', 'nghìn đồng', 'phòng trọ', 'cây số', 'nhà hàng', 'hàng xóm', 'chị thảo', 'chú lâm', 'bấm đồng', 'đồng ý', 'danh bạ', 'lấy cắp', 'thông tin', 'mươi triệu', 'trăm triệu', 'trăm nghìn', 'một triệu', 'hai triệu', 'ba triệu', 'bốn triệu', 'năm triệu', 'bảy triệu', 'tám triệu', 'mười triệu', 'hai mươi', 'ba mươi', 'bốn mươi', 'bảy mươi', 'tám mươi', 'một trăm', 'hai trăm', 'ba trăm', 'năm trăm', 'phần trăm', 'mười bốn', 'mười tám', 'mười hai', 'tiền cưới', 'nói dối', 'nói thật', 'xe hỏng', 'tiền phạt', 'tiền cọc', 'ngủ gục', 'tay lái', 'chữ đỏ', 'tấm ảnh', 'cánh cửa', 'mảnh bìa', 'túi vải', 'ngân hàng', 'công an', 'hiệu lực', 'hình sự', 'bằng chứng', 'im bặt', 'từ chối', 'thiệp cưới', 'sơ mi', 'cà phê', 'đầu tiên', 'cuối cùng', 'cùng nhắc', 'thật sự', 'đám cưới', 'đặt cọc', 'chuyển tiền', 'số tiền', 'của mẹ', 'cái nút', 'một lần', 'một cái', 'một câu', 'một việc'];
// tiếng động suy ra từ nội dung cảnh (đọc mã hàm vẽ) + danh sách riêng TIENG của tập: [tên, mục, cụm chữ, ...tham số]
function tiengTap() {
  const nen = [], dong = [], C = TAP.C, them = (a, b, h, g) => { const c = nen.filter(x => x[2] === h).pop(); if (c && a - c[1] < .1) c[1] = b; else nen.push([a, b, h, g]); };
  C.forEach(([a, f], i) => { const b = C[i + 1] ? C[i + 1][0] : TAP.NOI_HET + 1.6, s = String(f), co = r => r.test(s); if (b - a < .6) return;
    if (co(/tungChay/)) them(a, b, 'xe' + (54 + i * 7 % 22), -42);
    if (co(/toiPho|, 'pho',|nhaBank|truSo|benXe|quanCafe/)) them(a, b, 'pho', co(/tungChay/) ? -41 : -43);
    else if (co(/xuong\(|'xuong'/)) them(a, b, 'may_khau', -45);
    else if (co(/que\(|'que'/)) them(a, b, 'chim', -43);
    else if (co(/quan\(|'quan'/)) them(a, b, 'pho', -43);
    else if (co(/xomDem|GIO\.dem|phong\(|nam\(|'dem'|'phongtoi'|chieuTren|giay\(/)) them(a, b, 'de', -47);
    if (co(/man\(t/)) dong.push(['bup', a + .05]);
    if (co(/xomDem/)) dong.push(['tram', a + .5, -20]);
    for (const m of s.matchAll(/nut: kep\(\(t - (T_\(\d+, '[^']+'\)|a)\)/g)) if (m[1] !== 'a') dong.push(['cham', eval(m[1]) + .15]);
    for (const m of s.matchAll(/o_\([^;]*?H\(t, (\d+), '([^']+)'\)/g)) dong.push(['bup', T_(+m[1], m[2]) + .05, 420, -28]); });
  if (typeof TIENG !== 'undefined') for (const [k, i, c, ...r] of TIENG) dong.push([k, T_(i, c), ...r]);
  dong.push(['tram', TAP.NOI_HET + 1.7, -14, 40]);
  return { dai: Math.round(TAP.HET * 24) / 24, nen, dong };
}
