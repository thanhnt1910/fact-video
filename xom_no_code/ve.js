// Bộ vẽ Xóm Nợ bằng code (SVG): nhân vật có khớp, cảnh nhiều lớp, máy quay thật. Hàm khung(t) trả về SVG 1920x1080.
const L = '#0a161f', DA = '#cf9468', DA2 = '#8d5a43', AO = '#31506f', AO2 = '#1e344b', QUAN = '#232b36', TOC = '#12161c';
let SONG = 0, T_NOW = 0;                                                                                 // SONG = 1 (bật trong song.js): người, máy quay luôn cử động nhẹ, chuyển cảnh hòa hình
const CAT = '#dcbd8c', KEM = '#f4ead6', DO = '#e8604c';
const kep = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const em = x => { x = kep(x); return x * x * (3 - 2 * x); };
const noi = (t, a, b) => em((t - a) / (b - a));
const tron = (a, b, k) => a + (b - a) * k;
const ngau = n => { const s = Math.sin(n * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s); };
const chop = t => { const c = (t + .7) % 3.3; return c < .16 ? Math.sin(c / .16 * Math.PI) : 0; };      // chớp mắt
const g = (tf, s, them = '') => `<g transform="${tf}" ${them}>${s}</g>`;
const p = (d, f = 'none', s = L, w = 4, them = '') => `<path d="${d}" fill="${f}" stroke="${s}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${them}/>`;
const chi = (d, w, m) => p(d, 'none', L, w + 8) + p(d, 'none', m, w);                                    // tay, chân: nét viền + ruột

function dau({ nhin = [0, .5], mi = .35, lo = 1, mieng = .8, gio = 0, sang = -1, mohoi = 0 }) {           // gốc: đáy cổ; cao ~420
  const mo = 1 - kep(mi), mat = x => {
    const h = 34 * mo, [a, b] = nhin;
    return mo < .14 ? p(`M${x - 34},-152 Q${x},-138 ${x + 34},-152`, 'none', L, 8)
      : `<clipPath id="m${x + 99}"><path d="M${x - 35},-153 Q${x},${-153 - h} ${x + 35},-153 Q${x},${-153 + h * .75} ${x - 35},-153Z"/></clipPath>
      <g clip-path="url(#m${x + 99})"><rect x="${x - 40}" y="-200" width="80" height="80" fill="#e9dfce"/><circle cx="${x + a * 12}" cy="${-156 + b * 9}" r="17" fill="#2a1a14"/><circle cx="${x + a * 12 - 5}" cy="${-161 + b * 9}" r="4.5" fill="#fff" opacity=".85"/></g>`
      + p(`M${x - 38},-151 Q${x},${-155 - h} ${x + 38},-151`, 'none', L, 8);
  };
  const may = (x, d) => p(`M${x - 40 * d},${-200 + 7 * lo} Q${x - 4 * d},${-216 - 2 * lo} ${x + 38 * d},${-196 - 17 * lo}`, 'none', TOC, 14);
  const mat_ = 'M-134,-250 C-140,-160 -133,-98 -104,-50 C-80,-12 -42,24 0,26 C42,24 80,-12 104,-50 C133,-98 140,-160 134,-250 C130,-345 -130,-345 -134,-250Z';
  const q = gio;
  return p('M-50,-60 L-58,64 Q0,100 58,64 L50,-60Z', DA2, L, 7)
    + [-1, 1].map(s => p(`M${s * 130},-196 C${s * 172},-214 ${s * 170},-130 ${s * 124},-122`, DA, L, 6) + p(`M${s * 140},-184 Q${s * 156},-166 ${s * 138},-146`, 'none', DA2, 5)).join('')
    + p(mat_, DA, L, 7) + `<clipPath id="fm"><path d="${mat_}"/></clipPath><g clip-path="url(#fm)">`
    + p(sang < 0 ? 'M30,-360 C70,-250 26,-190 44,-120 C52,-70 20,-20 0,40 L190,40 V-360Z' : 'M-30,-360 C-70,-250 -26,-190 -44,-120 C-52,-70 -20,-20 0,40 L-190,40 V-360Z', DA2, 'none', 0, 'opacity=".62"')
    + p('M-150,-300 Q0,-215 150,-300 V-240 Q0,-190 -150,-240Z', DA2, 'none', 0, 'opacity=".55"') + '</g>'
    + mat(-62) + mat(62) + may(-62, 1) + may(62, -1)
    + p('M-90,-122 Q-62,-108 -38,-122 M38,-122 Q62,-108 90,-122', 'none', DA2, 5)
    + p('M6,-150 C14,-122 24,-102 15,-88 Q0,-78 -14,-88', 'none', '#6d402f', 6)
    + p(`M-36,-40 Q0,${-42 - 16 * mieng} 36,-40`, 'none', '#5a2f26', 8) + p('M-15,-20 Q0,-16 15,-20', 'none', DA2, 5)
    + p('M-104,-84 Q-96,-62 -82,-46 M104,-84 Q96,-62 82,-46', 'none', DA2, 5)
    + p(`M-150,-176 C-190,-300 -${128 - q},-412 -20,-418 L${-4 + q},-440 L22,-419 L${58 + q},-432 L70,-408 C150,-388 186,-290 150,-176 L137,-196 C138,-236 130,-262 ${116 + q},-286 L${98 + q * 1.5},-226 L72,-292 L${44 + q * 1.6},-212 L12,-298 L${-24 + q * 1.8},-206 L-54,-294 L${-88 + q * 1.5},-222 L-108,-284 C-130,-262 -138,-236 -137,-196Z`, TOC, L, 7)
    + p(`M-96,-352 Q-60,-392 -8,-392 M40,-392 Q96,-376 120,-318`, 'none', '#34414f', 9)
    + (mohoi ? p(`M112,${-232 + mohoi * 70} q-12,22 0,30 q12,-8 0,-30Z`, '#a9d6e8', L, 3, `opacity="${1 - mohoi * .5}"`) : '');
}

function than({ tho = 0 }) {                                                                              // áo khoác, gốc: hông
  const y = -tho * 3;
  return g(`translate(0,${y})`, p('M-96,-206 C-62,-236 62,-236 96,-206 C116,-140 108,-60 104,14 L-104,14 C-108,-60 -116,-140 -96,-206Z', AO, L, 5)
    + p('M-34,-230 L34,-230 L46,12 L-46,12Z', '#8e9188', L, 4) + p('M-20,-226 Q0,-204 20,-226', 'none', '#5e625c', 4)
    + p('M6,-180 Q14,-120 -6,-70 M-18,-140 Q-8,-90 -20,-40', 'none', '#6d716a', 4)
    + p('M52,-226 C84,-190 104,-120 100,12 L44,12 L36,-226Z', AO2, 'none', 0, 'opacity=".75"')
    + p('M-36,-232 L-64,-214 L-44,-160 L-28,-214Z M36,-232 L64,-214 L44,-160 L28,-214Z', AO, L, 4) + p('M-44,-160 L-48,10 M44,-160 L48,10', 'none', CAT, 2.5, 'stroke-dasharray="4 5"')
    + p('M58,-140 h34 v36 h-34z', 'none', L, 3));
}
const to = (x, y, r, m = '#6fa39a') => g(`translate(${x},${y}) rotate(${r})`, p('M-30,-17h60v34h-60z', m, L, 3) + `<ellipse rx="10" ry="11" fill="#4e7d77"/><path d="M-23,-10h9M14,10h9" stroke="#3b625e" stroke-width="3"/>`);

function tungNgoi(t, { dem = true, dt = 0 } = {}) {                                                       // ngồi bậc thềm, đếm tiền / cầm điện thoại
  const tho = Math.sin(t * 1.9), c = (t % .92) / .92, k = dem ? em(c * 1.7) : 0, nh = dem ? k : 0;
  const cui = 5 + 2.5 * Math.sin(t * .7) + (dt ? 3 : 0), ty = -tho * 3;
  const chan = s => chi(`M${s * 44},-8 L${s * 92},40 L${s * 84},186`, 58, QUAN) + p(`M${s * 84 - 34},206 Q${s * 84},178 ${s * 84 + 34},206 L${s * 84 + 37},222 H${s * 84 - 37}Z`, DA, L, 4) + p(`M${s * 84 - 38},220 h76 v11 h-76z M${s * 84 - 30},206 Q${s * 84},188 ${s * 84 + 30},206`, '#2a333b', L, 5);
  const tay = (s, x, y) => chi(`M${s * 72},${-188 + ty} Q${s * 104},-120 ${s * 98},-70 L${x},${y}`, 38, s < 0 ? AO : AO2);
  const ban = (x, y, s) => p(`M${x - 17},${y + 13} C${x - 24},${y - 14} ${x + 20},${y - 20} ${x + 19},${y + 2} C${x + 20},${y + 18} ${x - 6},${y + 24} ${x - 17},${y + 13}Z`, DA, L, 4) + p(`M${x + s * 4},${y - 10} l${s * 11},-8`, 'none', L, 13) + p(`M${x + s * 4},${y - 10} l${s * 11},-8`, 'none', DA, 7);
  const hx = tron(-34, -16, Math.sin(nh * Math.PI)), hy = -52 - 9 * Math.sin(nh * Math.PI);
  return chan(-1) + chan(1) + g('scale(.83,1)', than({ tho })) + g(`translate(0,${-222 + ty}) rotate(${cui * .5}) scale(.335,${.335 * .985})`, dau({ mi: Math.max(.42, chop(t)), nhin: [dem ? tron(-.6, .6, k) : 0, .9], lo: 1, mieng: .7, gio: 5 * Math.sin(t * 1.3) }))
    + tay(-1, -40, -52) + tay(1, 40, -50)
    + (dem ? to(-14, -62, -8, '#5f9189') + to(-10, -65, -5) + to(tron(-8, 26, k), -68 - 26 * Math.sin(k * Math.PI), tron(-4, 14, k)) + to(24, -62, 12, '#679a91')
      : p('M-19,-92h38a5 5 0 0 1 5,5v64a5 5 0 0 1 -5,5h-38a5 5 0 0 1 -5,-5v-64a5 5 0 0 1 5,-5z', '#11181f', L, 4) + `<rect x="-19" y="-86" width="38" height="58" rx="2" fill="#bfe3f0" opacity="${.35 + .65 * dt}"/>`)
    + ban(hx, hy, 1) + ban(36, -50, -1);
}

function xe(t, q = 0, chong = 1) {                                                                                          // xe số cũ chở thùng hàng, nhìn ngang; gốc: mặt đất
  const banh = x => `<circle cx="${x}" cy="-52" r="50" fill="#12191f" stroke="${L}" stroke-width="5"/><circle cx="${x}" cy="-52" r="35" fill="#33424b" stroke="#8b9aa0" stroke-width="4"/>` + [...Array(9)].map((_, i) => `<path d="M${x},-52 l${33 * Math.cos(i * .698 + q)},${33 * Math.sin(i * .698 + q)}" stroke="#7b8a90" stroke-width="2"/>`).join('') + `<circle cx="${x}" cy="-52" r="9" fill="#9aa8ac" stroke="${L}" stroke-width="3"/>`;
  return banh(-118) + banh(122)
    + chi('M122,-52 L76,-196', 12, '#8b9aa0') + p('M-150,-84 Q-118,-122 -70,-100 L-40,-70 L-118,-52Z', '#47616e', L, 5)
    + p('M-34,-56 h66 l12,30 h-84z', '#6b7a80', L, 5) + p('M-20,-44h40M-22,-34h46', 'none', L, 3) + chi('M-10,-30 L-160,-34', 9, '#a4b0b3')
    + p('M-74,-138 C-20,-128 -6,-92 34,-88 C62,-90 66,-150 74,-190 L104,-186 C104,-120 92,-62 52,-46 C10,-44 -46,-60 -84,-104Z', '#8fa3a0', L, 5) + p('M60,-120 Q56,-74 22,-66', 'none', '#5d716f', 6)
    + p('M-98,-150 C-60,-166 -20,-160 4,-140 C6,-126 -8,-122 -24,-124 L-92,-128Z', '#1b2329', L, 5)
    + p('M84,-150 Q132,-132 168,-78 Q130,-112 88,-112Z', '#8fa3a0', L, 5)
    + p('M62,-214 L108,-208 L112,-172 L74,-176Z', '#8fa3a0', L, 5) + `<ellipse cx="112" cy="-190" rx="11" ry="17" fill="#e8dcae" stroke="${L}" stroke-width="4"/>` + chi('M78,-210 L44,-226', 8, '#2a333b') + chi('M84,-212 L78,-256', 4, '#8b9aa0') + p('M62,-272h30v18h-30z', '#7e98a3', L, 4)
    + chi('M-60,-140 L-172,-154', 9, '#8b9aa0') + chi('M-150,-152 L-112,-84', 8, '#8b9aa0') + p('M-172,-252h96v92h-96z', '#a65c3c', L, 6) + p('M-178,-262h108v18h-108z', '#bb6c48', L, 5) + p('M-124,-240v74', 'none', '#7d4229', 4) + p('M-172,-160h100', 'none', '#8b9aa0', 7)
    + p('M-166,-108 h20 v20 h-20z', '#c2402f', L, 4) + (chong ? chi('M-6,-30 L-24,-2', 7, '#8b9aa0') : '');
}
const cay = (x, y, s, t, n = 1) => g(`translate(${x},${y}) scale(${s})`, [-68, -40, -16, 10, 36, 64].map((a, i) => g(`rotate(${a + 2.5 * Math.sin(t * 1.1 + i + n)})`, p('M0,0 C-20,-40 -14,-86 0,-118 C14,-86 20,-40 0,0Z', i % 2 ? '#2f5a4a' : '#3c6f58', L, 4) + p('M0,-8V-92', 'none', '#22443a', 3))).join('') + p('M-38,-6 h76 l-11,62 h-54z', '#a85f42', L, 5) + p('M-43,-14 h86 v15 h-86z', '#bd7150', L, 5));

function cua(x, sang) {                                                                                    // cửa sắt phòng trọ
  return g(`translate(${x},0)`, p('M-84,508h168v322h-168z', '#253c47', L, 6) + p('M-72,520h144v304h-144z', sang ? '#3b5560' : '#2d4a57', L, 4)
    + [-48, -24, 0, 24, 48].map(i => p(`M${i},532v128`, 'none', '#16262f', 7)).join('') + p('M-60,676h120v134h-120z', '#28424e', '#16262f', 5) + `<circle cx="54" cy="672" r="7" fill="${CAT}" stroke="${L}" stroke-width="3"/>`);
}
const so = (x, sang) => g(`translate(${x},0)`, p('M-62,540h124v120h-124z', sang ? '#f0b65e' : '#1b323e', L, 7) + [-36, -12, 12, 36].map(i => p(`M${i},542v116`, 'none', '#3a2f22', 5)).join('') + p('M-70,660h140v13h-140z', '#66603f', L, 5));
function mai(x0, x1, y, mau = '#3a5866') {                                                                 // mái tôn lượn sóng
  let s = p(`M${x0},${y} L${x1},${y} L${x1 + 30},${y + 92} L${x0 - 30},${y + 92}Z`, mau, L, 7);
  for (let x = x0 + 8; x < x1; x += 26) s += p(`M${x},${y + 4} L${x + (x - 960) * .03},${y + 88}`, 'none', '#27424f', 6);
  for (let i = 0; i < 9; i++) { const x = x0 + 120 + ngau(i + 3) * (x1 - x0 - 300); s += p(`M${x},${y + 14} l${40 + 50 * ngau(i)},4 l-6,58 l-${40 + 30 * ngau(i)},-6Z`, '#7a4a3b', 'none', 0, 'opacity=".45"'); }
  return s + p(`M${x0 - 30},${y + 92}H${x1 + 30}`, 'none', L, 11);
}
function troi(t, lech = 0) {
  let s = '<rect x="-400" y="-300" width="2800" height="1700" fill="url(#troi)"/>';
  for (let i = 0; i < 60; i++) s += `<circle cx="${ngau(i) * 2400 - 240}" cy="${ngau(i + 90) * 420 - 120}" r="${1 + 1.6 * ngau(i + 7)}" fill="#dfeaf0" opacity="${.25 + .45 * (.5 + .5 * Math.sin(t * (1 + ngau(i)) + i))}"/>`;
  for (let i = 0; i < 26; i++) { const x = i * 100 - 300 + lech, h = 60 + 150 * ngau(i + 31); s += `<rect x="${x}" y="${330 - h}" width="${64 + 30 * ngau(i)}" height="${h + 320}" fill="#1c3a49"/>`; for (let j = 0; j < 5; j++) if (ngau(i * 9 + j) > .55) s += `<rect x="${x + 10 + 18 * (j % 3)}" y="${345 - h + 24 * j}" width="8" height="10" fill="#e6b868" opacity=".55"/>`; }
  return s;
}

function xomNgang(t, may, { dem = true, dt = 0, ngay = null, giua: gi = null, den = 1 } = {}) {                                                   // dãy trọ nhìn thẳng; may = [x, y, phóng]
  const [cx, cy, z] = may, lop = (k, s) => g(`translate(960,540) scale(${1 + (z - 1) * k}) translate(${-960 - (cx - 960) * k},${-540 - (cy - 540) * k})`, s);
  const fl = .93 + .05 * Math.sin(t * 9) + .03 * Math.sin(t * 23) - (((t * 1.0) % 7.3) < .12 ? .25 : 0);
  let tuong = p('M-300,330H2300V832H-300z', '#8a7a48', L, 7) + p('M-300,742H2300V832H-300z', '#5d6349', 'none', 0);
  for (let i = 0; i < 26; i++) { const x = ngau(i + 50) * 2500 - 260, y = 440 + ngau(i + 77) * 330; tuong += p(`M${x},${y} q${20 + 40 * ngau(i)},-16 ${50 + 30 * ngau(i + 4)},8 q10,${26 + 30 * ngau(i)} -26,34 q-40,6 -${40 * ngau(i + 2) + 24},-42Z`, i % 3 ? '#776a41' : '#9c9a86', 'none', 0, 'opacity=".75"'); }
  for (let i = 0; i < 9; i++) { const x = ngau(i + 150) * 2300 - 200; tuong += p(`M${x},430 l14,34 l-10,22 l20,40`, 'none', '#574e30', 4); }
  const san = p('M-300,832H2300V1300H-300z', '#33464c', L, 5) + [...Array(16)].map((_, i) => p(`M${960 + (i - 7.5) * 190},832 L${960 + (i - 7.5) * 330},1300`, 'none', '#263a41', 4)).join('') + [880, 950, 1050].map(y => p(`M-300,${y}H2300`, 'none', '#263a41', 4)).join('')
    + p('M300,985 q120,-26 260,-4 q60,22 -60,36 q-190,14 -200,-32Z', '#4c6f7d', 'none', 0, 'opacity=".7"') + p('M1450,1000 q140,-22 240,2 q20,20 -90,28 q-160,2 -150,-30Z', '#4c6f7d', 'none', 0, 'opacity=".6"');
  const phong = '<g>' + p('M904,508h186v300h-186z', 'url(#phong)', L, 7) + p('M904,736h186v72h-186z', '#c98f4c', 'none', 0) + p('M1012,560 h78 M1026,560 q-10,50 2,86 h26 q8,-44 -2,-86 M1060,560 q-6,40 4,70 h22 v-70', '#b9763d', '#7a4a26', 4) + p('M1030,716h60v40h-60z', '#8fae9c', '#7a4a26', 4)
    + p('M904,508 L838,492 V842 L904,808Z', '#5d4a34', L, 6) + p('M892,528 L850,520 V640 L892,640Z M892,664 L850,666 V802 L892,784Z', '#493a29', L, 4) + '</g>';
  const bac = p('M846,800h308v24h-308z', '#8b9088', L, 6) + p('M846,824h308v62h-308z', '#5a6360', L, 6) + p('M900,836 l24,18 l-8,20 M1090,830 l-14,26', 'none', '#3c4543', 4);
  const day = [0, 1, 2, 3].map(i => p(`M-300,${330 + i * 22} Q${520 + i * 60},${470 + i * 26 + 3 * Math.sin(t * .8 + i)} 1240,${330 + i * 8} T2300,${360 + i * 12}`, 'none', '#0b151c', 5 - i * .6)).join('');
  const phoi = p('M1400,500 Q1590,536 1790,498', 'none', '#0b151c', 4) + [[1460, '#b65f55'], [1536, '#c9c2ae'], [1616, '#55808f'], [1700, '#8e6f86']].map(([x, m], i) => g(`translate(${x},${514 + (i % 2) * 3}) rotate(${2.4 * Math.sin(t * 1.2 + i)})`, p('M-26,0h52l12,24l-14,8v48h-48v-48l-14,-8Z', m, L, 4))).join('');
  return lop(.25, ngay ? (() => { const [d, u] = grad(ngay[0], ngay[1]); return d + `<rect x="-400" y="-300" width="2800" height="1700" fill="${u}"/>`; })() : troi(t)) + lop(1, tuong + so(240, 0) + cua(60) + cua(440) + so(640, 0) + phong + cua(1360) + so(1560, 1) + cua(1780) + mai(-300, 2300, 246) + p('M700,600h34v46h-34z', '#9aa7a5', L, 4) + p('M717,600V424', 'none', L, 5) + phoi + san
    + `<path d="M904,808 H1090 L1330,1300 H620Z" fill="url(#vet)" opacity="${ngay ? 0 : .75 * fl * den}"/>` + bac + (gi !== null ? gi : `<ellipse cx="1000" cy="914" rx="120" ry="15" fill="#081218" opacity=".55"/>`
    + g('translate(1000,802) scale(.56)', tungNgoi(t, { dem, dt })) + `<ellipse cx="1330" cy="924" rx="150" ry="13" fill="#081218" opacity=".6"/>` + g('translate(1330,926) scale(.86)', xe(t))) + cay(770, 858, .62, t) + cay(560, 860, .5, t, 3)
    + (ngay ? nhan(ngay[2]) : `<rect x="-400" y="-300" width="2800" height="1700" fill="url(#dem)"/>`) + `<rect x="700" y="380" width="620" height="620" fill="url(#hat)" opacity="${ngay ? 0 : .5 * fl * den}"/>`)
    + lop(1.12, day) + lop(1.5, cay(150, 1120, 1.7, t, 5) + cay(1840, 1130, 1.9, t, 8));
}

function batMi(t, dtSang) {
  const mi = [...Array(34)].map((_, i) => { const a = ngau(i) * 6.28, r = Math.sqrt(ngau(i + 40)) * 205, x = Math.cos(a) * r, y = Math.sin(a) * r * .34; return p(`M${x - 52},${y} q${20 + 20 * ngau(i)},-${20 + 16 * ngau(i + 3)} 44,-2 t46,${4 - 12 * ngau(i + 8)}`, 'none', '#7a5325', 17) + p(`M${x - 52},${y} q${20 + 20 * ngau(i)},-${20 + 16 * ngau(i + 3)} 44,-2 t46,${4 - 12 * ngau(i + 8)}`, 'none', i % 3 ? '#dcae5e' : '#c7974a', 11); }).join('');
  const k = 1.02 + .012 * t;
  return g(`translate(960,560) scale(${k}) translate(-960,-540)`, '<rect x="-200" y="-200" width="2320" height="1500" fill="#1b2f38"/>' + p('M-200,250 L2120,190 V1300 H-200Z', '#59625e', L, 8) + p('M-200,940 L2120,900 V1300H-200Z', '#3b4644', L, 8)
    + [...Array(40)].map((_, i) => `<ellipse cx="${ngau(i + 9) * 2100 - 90}" cy="${280 + ngau(i + 60) * 600}" rx="${5 + 14 * ngau(i)}" ry="${2 + 4 * ngau(i)}" fill="#434c49"/>`).join('') + p('M1500,240 l-60,120 l40,80 l-70,130', 'none', '#39423f', 6)
    + '<path d="M-200,250 L900,215 L1500,900 L-200,940Z" fill="#f2b65f" opacity=".23"/><ellipse cx="920" cy="790" rx="420" ry="80" fill="#0b151a" opacity=".6"/>'
    + p('M480,520 C490,720 600,820 760,820 C920,820 1030,720 1040,520Z', '#dfe3da', L, 9) + p('M800,818 C940,810 1030,720 1040,520 H930 C930,660 880,770 800,818Z', '#8e9c9d', 'none', 0, 'opacity=".8"') + p('M640,816h240l-18,34h-204z', '#b7c0ba', L, 8) + p('M500,610 Q760,700 1020,610', 'none', '#3f7f8c', 9)
    + `<ellipse cx="760" cy="520" rx="280" ry="98" fill="#eef0e6" stroke="${L}" stroke-width="9"/><ellipse cx="760" cy="524" rx="252" ry="82" fill="#6d4a22" stroke="${L}" stroke-width="5"/><clipPath id="mi"><ellipse cx="760" cy="524" rx="250" ry="80"/></clipPath><g clip-path="url(#mi)">${g('translate(760,526)', mi + [[-120, 14], [70, -30], [130, 26], [-20, 40]].map(([x, y], i) => p(`M${x},${y} l22,-10 l12,8 l-22,12Z`, i % 2 ? '#4f8b57' : '#6aa565', L, 3)).join(''))}</g>`
    + chi('M356,560 L1130,392', 15, '#8b4f2c') + chi('M366,598 L1140,420', 15, '#9d5d36')
    + g('translate(1390,680) rotate(14)', p('M-118,-226h236a26 26 0 0 1 26,26v400a26 26 0 0 1 -26,26h-236a26 26 0 0 1 -26,-26v-400a26 26 0 0 1 26,-26z', '#0c1319', L, 9) + `<rect x="-128" y="-206" width="256" height="412" rx="12" fill="#17303d"/><g opacity="${dtSang}"><rect x="-128" y="-206" width="256" height="412" rx="12" fill="#23576b"/><text x="0" y="-96" font-size="66" font-weight="800" text-anchor="middle" fill="${KEM}">23:04</text><rect x="-108" y="-46" width="216" height="104" rx="14" fill="#f4ead6"/><text x="-90" y="-12" font-size="21" font-weight="800" fill="${DO}">NHẮC NỢ</text><text x="-90" y="16" font-size="20" font-weight="700" fill="#1b2a33">Còn 1 ngày để trả</text><text x="-90" y="43" font-size="22" font-weight="800" fill="#1b2a33">5.000.000 đ</text></g>`)
    + `<ellipse cx="1390" cy="680" rx="420" ry="330" fill="url(#dtsang)" opacity="${dtSang * .5}"/>`) + '<rect width="1920" height="1080" fill="url(#goc)"/>';
}

function canMat(t, u) {                                                                                    // cận mặt
  const bk = [...Array(9)].map((_, i) => `<circle cx="${1250 + ngau(i) * 700}" cy="${120 + ngau(i + 20) * 640}" r="${26 + 40 * ngau(i + 5)}" fill="${i % 3 ? '#e9b765' : '#7fb3c4'}" opacity="${.10 + .06 * Math.sin(t + i)}"/>`).join('');
  const th = Math.sin(t * 1.9), z = 1.36 + .10 * u;
  return `<rect width="1920" height="1080" fill="#142a36"/><g filter="url(#mo)"><rect x="-60" y="-60" width="520" height="1200" fill="#f3bd68"/><rect x="430" y="-60" width="90" height="1200" fill="#4b3b29"/><rect x="1180" y="180" width="150" height="700" fill="#1d3b49"/><rect x="1500" y="90" width="210" height="900" fill="#1a3441"/></g>${bk}`
    + g(`translate(1010,${900 + 5 * th}) scale(${z})`, g('scale(2.55) translate(0,226)', than({ tho: 0 })) + g(`translate(0,14) rotate(${2.2 * Math.sin(t * .6) + 1.5})`, dau({ mi: Math.max(tron(.30, .12, noi(u, .35, .6)), chop(t)), nhin: [tron(-.2, -.1, u), tron(.95, .15, noi(u, .35, .6))], lo: 1.15, mieng: tron(.7, 1.1, u), gio: 7 * Math.sin(t * 1.2), mohoi: kep((u - .2) / .8) })))
    + '<path d="M0,0H760L560,1080H0Z" fill="#f3bd68" opacity=".10"/><rect width="1920" height="1080" fill="url(#goc)"/>';
}

function xomTrenCao(t, u, cuT) {                                                                           // toàn cảnh xóm, đèn sáng dần, nhãn món nợ
  let s = g(`translate(0,${40 - 30 * u}) `, troi(t, -20 * u)), nhan = '';
  const no = { '1-3': 'Vay app · 40 triệu', '2-8': 'Vỡ hụi · 200 triệu', '3-2': 'Tiền ảo · 120 triệu', '3-7': 'Lừa qua mạng · 90 triệu', '2-5': 'Vay nóng · 60 triệu' };
  let dem = 0;
  for (let r = 0; r < 6; r++) {
    const y = 560 + r * 104 + r * r * 5, w = 170 + r * 34, k = .35 + r * .16, dx = -120 * u * k - r * 57, m = ['#1f3b49', '#24434f', '#2b4c57', '#30535c', '#365a61', '#3b6065'][r];
    for (let i = -1; i < 14; i++) {
      const x = i * w * 1.02 + dx + ngau(r * 20 + i) * 26, h = 84 + r * 14, hs = 26 * ngau(r * 7 + i), id = `${r}-${i}`;
      if (x > 2100 || x < -500) continue;
      const luc = 21.6 + ngau(r * 31 + i * 7) * 4, sang = ngau(r * 13 + i * 5) > .42 || no[id] ? noi(t, luc, luc + .35) : 0;
      s += p(`M${x},${y - hs}h${w}v${h + 160}h-${w}z`, ['#5e5a41', '#6d6646', '#54604f', '#6a5a48'][(i + r + 8) % 4], L, 4)
        + p(`M${x - 14},${y - hs + 6} L${x + w * .3},${y - hs - 46 - r * 7} H${x + w * .82} L${x + w + 14},${y - hs + 6}Z`, i % 4 == 1 ? '#6e4638' : m, L, 5)
        + [1, 2, 3, 4, 5].map(j => p(`M${x + w * (.3 + .087 * j)},${y - hs - 42 - r * 7} L${x + w * (j / 6)},${y - hs + 2}`, 'none', L, 2, 'opacity=".5"')).join('');
      const wx = x + w * .30, wy = y - hs + 24, ww = w * .24, wh = 36 + r * 5;
      s += p(`M${wx},${wy}h${ww}v${wh}h-${ww}z`, '#16303c', L, 4) + (sang ? `<rect x="${wx}" y="${wy}" width="${ww}" height="${wh}" fill="#ffc869" opacity="${sang}"/><ellipse cx="${wx + ww / 2}" cy="${wy + wh / 2}" rx="${ww * 2}" ry="${wh * 1.7}" fill="url(#quang)" opacity="${sang * .8}"/>` : '') + p(`M${wx + ww / 2},${wy}v${wh}`, 'none', L, 4);
      s += p(`M${x + w * .66},${wy - 4}h${w * .17}v${h}h-${w * .17}z`, '#223a44', L, 4);
      if (no[id]) { const a = noi(t, luc + .3, luc + .7), n = no[id], rw = n.length * 15 + 44; dem++; nhan += g(`translate(${kep(wx + ww / 2, 240, 1680)},${wy - 74 + 14 * (1 - a)})`, `<rect x="${-rw / 2}" y="-28" width="${rw}" height="54" rx="12" fill="#08121a" opacity=".92"/><path d="M-10,25 h20 l-10,15Z" fill="#08121a" opacity=".92"/><text y="9" font-size="28" font-weight="700" text-anchor="middle" fill="${CAT}">${n}</text>`, `opacity="${a}"`); }
    }
  }
  return s + '<rect width="1920" height="1080" fill="url(#goc)"/>' + nhan;
}

const DINH = `<defs><linearGradient id="troi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1a26"/><stop offset=".45" stop-color="#1c4152"/><stop offset="1" stop-color="#2c5a6b"/></linearGradient>
<linearGradient id="phong" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffdf9b"/><stop offset="1" stop-color="#e9a24b"/></linearGradient>
<linearGradient id="vet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffc668" stop-opacity=".85"/><stop offset=".55" stop-color="#ffb851" stop-opacity=".25"/><stop offset="1" stop-color="#ffb851" stop-opacity="0"/></linearGradient>
<radialGradient id="dem" gradientUnits="userSpaceOnUse" cx="1000" cy="720" r="900"><stop offset="0" stop-color="#061420" stop-opacity="0"/><stop offset=".22" stop-color="#061420" stop-opacity=".16"/><stop offset=".6" stop-color="#061828" stop-opacity=".60"/><stop offset="1" stop-color="#04101b" stop-opacity=".80"/></radialGradient>
<radialGradient id="hat"><stop offset="0" stop-color="#ffcf7e" stop-opacity=".5"/><stop offset="1" stop-color="#ffcf7e" stop-opacity="0"/></radialGradient>
<radialGradient id="quang"><stop offset="0" stop-color="#ffc869" stop-opacity=".55"/><stop offset="1" stop-color="#ffc869" stop-opacity="0"/></radialGradient>
<radialGradient id="dtsang"><stop offset="0" stop-color="#8fdcf2" stop-opacity=".6"/><stop offset="1" stop-color="#8fdcf2" stop-opacity="0"/></radialGradient>
<radialGradient id="goc" cx=".5" cy=".46" r=".75"><stop offset=".45" stop-color="#040d15" stop-opacity="0"/><stop offset="1" stop-color="#040d15" stop-opacity=".78"/></radialGradient>
<linearGradient id="chan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#040d15" stop-opacity="0"/><stop offset="1" stop-color="#040d15" stop-opacity=".82"/></linearGradient>
<filter id="mo" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="26"/></filter><filter id="sang" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="22"/></filter></defs>`;

function the(t, x, y, nhan, so, mau, a, b) {                                                               // thẻ số tiền góc trái
  const k = noi(t, a, a + .35) * (1 - noi(t, b - .35, b)); if (k <= 0) return '';
  const w = Math.max(so.length * 44, nhan.length * 21) + 84;
  return g(`translate(${x - 40 * (1 - k)},${y})`, `<rect width="${w}" height="156" rx="14" fill="#07121a" opacity=".88"/><rect width="9" height="156" fill="${mau}"/><text x="36" y="52" font-size="31" font-weight="700" fill="${KEM}">${nhan}</text><text x="34" y="125" font-size="68" font-weight="800" fill="${mau}">${so}</text>`, `opacity="${k}"`);
}
