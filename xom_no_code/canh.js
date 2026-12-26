// Bối cảnh, đồ vật, điện thoại
const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)), pha = (a, b, k) => { const A = hex(a), B = hex(b); return '#' + A.map((v, i) => Math.round(tron(v, B[i], k)).toString(16).padStart(2, '0')).join(''); };
const GIO = { som: ['#5f86a0', '#f6c793', '#e9cdb4', .25], ngay: ['#6fb1cf', '#d8ecec', '#ffffff', 0], nang: ['#79bfd8', '#fff0c4', '#fff1d0', 0], chieu: ['#5b5f8c', '#f0925a', '#e8ab88', .5], dem: ['#0a1a26', '#23495a', '#6582a3', 1], mua: ['#465862', '#8699a0', '#7f98a5', .3] };
const giua = (a, b, k) => GIO[a].map((v, i) => i < 3 ? pha(v, GIO[b][i], k) : tron(v, GIO[b][i], k));
const nhan = (m, a = 1) => `<rect x="-600" y="-600" width="3200" height="2400" fill="${m}" opacity="${a}" style="mix-blend-mode:multiply"/>`;
const sangLen = (cx, cy, r, m, a) => { const i = 's' + (_id++); return `<radialGradient id="${i}" gradientUnits="userSpaceOnUse" cx="${cx}" cy="${cy}" r="${r}"><stop offset="0" stop-color="${m}" stop-opacity="${a}"/><stop offset="1" stop-color="${m}" stop-opacity="0"/></radialGradient><rect x="${cx - r}" y="${cy - r}" width="${2 * r}" height="${2 * r}" fill="url(#${i})" style="mix-blend-mode:screen"/>`; };
const gocToi = '<rect width="1920" height="1080" fill="url(#goc)"/>';
const chu = (x, y, s, c, m = KEM, w = 700, a = 'start', them = '') => `<text x="${x}" y="${y}" font-size="${c}" font-weight="${w}" fill="${m}" text-anchor="${a}" ${them}>${s}</text>`;
const hop = (x, y, w, h, m, r = 14, v = 0, s = L, them = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${m}" ${v ? `stroke="${s}" stroke-width="${v}"` : ''} ${them}/>`;
const quay = (cx, cy, z, s, r = 0) => g(`translate(960,540) scale(${z}) rotate(${r}) translate(${-cx - (SONG ? 12 * Math.sin(T_NOW * .33 + cx) : 0)},${-cy - (SONG ? 5 * Math.sin(T_NOW * .41) : 0)})`, s);
const grad = (a, b) => { const i = 'g' + (_id++); return [`<linearGradient id="${i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient>`, `url(#${i})`]; };

const BIEN = ['TẠP HÓA', 'PHỞ', '', 'NHÀ THUỐC', 'CẮT TÓC', '', 'CÀ PHÊ', 'BÁN VẢI', '', 'BÁNH MÌ'];
function nha(i, den) {
  const w = 380, m = ['#b9a06a', '#8fa398', '#b98a72', '#9a9a86', '#a8906e', '#7f97a2'][((i % 6) + 6) % 6], b = BIEN[((i % 10) + 10) % 10], cao = 560 + 120 * ngau(i + 5), y = 780 - cao, k = ngau(i + 77);
  const cs = (x, y0) => hop(x, y0, 104, 120, den > .5 && ngau(i * 3 + x) > .4 ? '#f3bf68' : '#3b5562', 3, 6) + p(`M${x + 52},${y0}v120M${x},${y0 + 60}h104`, 'none', L, 4) + hop(x - 8, y0 + 120, 120, 12, '#d8cfb0', 2, 4);
  return p(`M0,${y}h${w}V780H0Z`, m, L, 6) + p(`M${w * .7},${y}h${w * .3}V780h-${w * .3}Z`, L, 'none', 0, 'opacity=".16"') + p(`M-8,${y}h${w + 16}v22h-${w + 16}z`, '#d6cba8', L, 5)
    + cs(56, y + 62) + cs(222, y + 62) + (k > .5 ? p(`M40,${y + 214}h300v12h-300z`, '#c9bf9c', L, 4) + [...Array(11)].map((_, j) => p(`M${48 + j * 28},${y + 150}v64`, 'none', '#33434a', 5)).join('') + p(`M40,${y + 150}h300`, 'none', '#33434a', 7) : '')
    + (b ? hop(24, 506, w - 48, 62, ['#7b3f34', '#2f5a5a', '#75602f'][Math.abs(i) % 3], 4, 5) + chu(w / 2, 552, b, 42, KEM, 800, 'middle') : '')
    + (Math.abs(i) % 3 == 2 ? hop(36, 590, w - 72, 190, '#6d7d80', 0, 6) + [...Array(8)].map((_, j) => p(`M36,${608 + j * 22}h${w - 72}`, 'none', '#4d5c60', 4)).join('')
      : hop(36, 590, w - 72, 190, den > .4 ? '#e8b566' : '#4a4436', 0, 6) + [0, 1, 2].map(r => p(`M56,${640 + r * 44}h${w - 112}`, 'none', '#7a5b34', 7) + [...Array(9)].map((_, j) => hop(62 + j * 28, 614 + r * 44, 20, 24, ['#b5533c', '#d9b25a', '#5d8d84', '#c9c2ae'][(j + r + Math.abs(i)) % 4], 3, 3)).join('')).join('') + p(`M20,572 h${w - 40} l26,48 h-${w + 12}z`, ['#a9523f', '#3f7a72', '#c08a3e'][Math.abs(i) % 3], L, 5) + [0, 2, 4, 6].map(j => p(`M${34 + j * 46},574 l${-10 + j * 4},44 h46 l${-4 + j},-44z`, KEM, 'none', 0, 'opacity=".5"')).join(''));
}
function pho(t, cuon, G, { nguoiXe = '', mua = 0, y = 900, bong = 1 } = {}) {                                        // phố nhìn ngang, cuộn theo quãng đường
  const [a, b, m, den] = G, [d, u] = grad(a, b); let s = d + `<rect x="-400" y="-400" width="2800" height="1800" fill="${u}"/>`;
  const lap = (w, k, f) => { let r = '', o = cuon * k, i0 = Math.floor((o - 500) / w); for (let i = i0; i * w - o < 2400; i++) r += g(`translate(${f1(i * w - o)},0)`, f(i)); return r; };
  s += lap(130, .12, i => { const h = 160 + 260 * ngau(i + 31); return `<rect y="${600 - h}" width="112" height="${h + 200}" fill="${pha(b, a, .55)}"/>`; });
  s += lap(384, .62, i => nha(i, den));
  s += p('M-500,780H2500V826H-500z', '#a9a595', L, 6) + p('M-500,826H2500V1400H-500z', '#59646a', L, 6) + lap(300, 1, () => p('M40,958h130v12h-130z', '#cfc9ae', 'none', 0, 'opacity=".8"'));
  s += lap(1150, .8, i => p('M0,800V250', 'none', L, 20) + p('M0,800V250', 'none', '#5d6b70', 12) + p('M0,262 q60,-34 120,-4', 'none', '#5d6b70', 10) + hop(104, 250, 54, 18, den > .4 ? '#ffe2a0' : '#c9cfc9', 6, 4) + p('M-14,330h28M-14,350h28', 'none', '#5d6b70', 7));
  s += [0, 1, 2].map(i => p(`M-500,${300 + i * 18} Q700,${372 + i * 20} 2500,${290 + i * 14}`, 'none', '#1b262c', 4)).join('');
  s += lap(980, .8, i => i % 2 ? '' : g('translate(420,0)', p('M-14,806 q8,-160 0,-240 h28 q-8,90 2,240z', '#5b4734', L, 6) + `<g>${[[0, 480, 96], [-80, 530, 70], [84, 526, 76], [10, 560, 80]].map(([x, y1, r]) => `<circle cx="${x + 3 * Math.sin(t + x)}" cy="${y1}" r="${r}" fill="#4c7a58" stroke="${L}" stroke-width="6"/>`).join('')}<circle cx="-20" cy="470" r="50" fill="#5f8f68"/><circle cx="0" cy="530" r="70" fill="#4c7a58"/></g>`));
  s += `<ellipse cx="960" cy="${y + 6}" rx="230" ry="16" fill="#0a161f" opacity="${.45 * bong}"/>` + g(`translate(960,${y})`, nguoiXe);
  if (mua) s += p(`M-500,${y - 34} ${[...Array(31)].map((_, i) => `Q${-450 + i * 100},${y - 34 + 7 * Math.sin(t * 3 + i * 2)} ${-400 + i * 100},${y - 34}`).join(' ')} V1400H-500Z`, '#6f7f7c', '#c3d0ce', 5, 'opacity=".82"') + [...Array(12)].map((_, i) => { const x = (i * 190 - cuon * 1) % 2200; return p(`M${x < 0 ? x + 2200 : x},${y + 20 + 40 * ngau(i)}h${60 + 60 * ngau(i)}`, 'none', '#a9b9b7', 4, 'opacity=".7"'); }).join('');
  s += nhan(m);
  if (den > .4) s += lap(1150, .8, () => '').concat([...Array(5)].map((_, j) => { const x = ((j * 1150 - cuon * .8) % 5750 + 5750) % 5750 - 1200 + 130; return x > -500 && x < 2400 ? sangLen(x, 262, 420, '#ffcf7e', .65 * den) : ''; }).join(''));
  return s;
}
const giotMua = (t, n = 130) => p([...Array(n)].map((_, i) => { const x = ngau(i) * 2200 - 100, y = (ngau(i + 300) * 1300 + t * (1500 + 500 * ngau(i + 7))) % 1300 - 120; return `M${f1(x - y * .12)},${f1(y)} l-7,${44 + 24 * ngau(i)}`; }).join(' '), 'none', '#d4e4ea', 3, 'opacity=".5"');
const khoi = (x, y, t, n = 6, k = 1) => [...Array(n)].map((_, i) => { const a = (t * .45 + i / n) % 1; return `<circle cx="${f1(x - 60 * a * k + 16 * Math.sin(i * 2 + t))}" cy="${f1(y - 170 * a)}" r="${f1((12 + 46 * a) * k)}" fill="#d5d8d2" opacity="${f1((1 - a) * a * 2.4)}"/>`; }).join('');

// Tùng trên xe / dắt xe / đạp nổ. gốc: mặt đất giữa xe
const MU = '#d9c9a0';
const tungChay = (t, v = 1, o = {}) => { const n = 3 * Math.sin(t * 17) * v; return g(`scale(${o.z || 1.25})`, g(`translate(0,${f1(n * .4)})`, (o.hop ?? 1 ? '' : '') + xe(t, t * 14 * v, 0) + g('translate(-34,-156) scale(.62)', nguoi('tung', { tayT: [118, -102], tayP: [140, -108], gT: -1, gP: -1, chanT: [74, 172], chanP: [84, 170], cT: -1, cP: -1, nghieng: 7 + (o.cui || 0), be: .78, gay: o.gay || 1, sauTay: 1, dau: { xoay: .9, mu: MU, nhin: [.7, .1], mi: Math.max(.25, chop(t)), lo: .3, mieng: .15, gio: 4 * Math.sin(t * 9), ...(o.dau || {}) } })))); };
const tungDat = (t, o = {}) => { const f = t * 5.2, b = s => [s * 30 + 58 * Math.cos(f + (s > 0 ? Math.PI : 0)), 218 - 34 * Math.max(0, Math.sin(f + (s > 0 ? Math.PI : 0)))]; return g(`scale(${o.z || 1.25})`, g(`translate(-20,${f1(-136 + 3 * Math.sin(f * 2))}) scale(.62)`, nguoi('tung', { tayT: [70, -92], tayP: [152, -128], gT: -1, gP: -1, chanT: o.dung ? undefined : b(-1), chanP: o.dung ? undefined : b(1), cT: -1, cP: -1, nghieng: 9, be: .8, gay: o.gay || 1, dau: { xoay: .8, mu: MU, nhin: [.5, .6], mi: Math.max(.35, chop(t)), lo: .9, mieng: .7, ...(o.dau || {}) } })) + xe(t, o.dung ? 0 : t * 3.2, o.dung ? 1 : 0)); };

// đồng hồ treo tường (giờ dạng phút)
const dongHo = (x, y, r, phut) => g(`translate(${x},${y}) scale(${r / 100})`, `<circle r="100" fill="#e9e2cc" stroke="${L}" stroke-width="14"/><circle r="88" fill="none" stroke="#a65c3c" stroke-width="8"/>` + [...Array(12)].map((_, i) => g(`rotate(${i * 30})`, p('M0,-76v12', 'none', L, 6))).join('') + g(`rotate(${phut / 2})`, p('M0,8V-42', 'none', L, 11)) + g(`rotate(${phut * 6})`, p('M0,10V-64', 'none', L, 7)) + `<circle r="7" fill="${DO}"/>`);
// phòng trọ trong nhà
function phongTro(t, { gio = GIO.dem, den = 1, phut = 0, nguoi_ = '', truoc = '', anhDt = null } = {}) {
  const [d, u] = grad(gio[0], gio[1]);
  let s = d + p('M-400,-300H2320V800H-400z', '#8d8a62', 'none', 0) + p('M-400,560H2320V800H-400z', '#667257', L, 5) + [...Array(12)].map((_, i) => p(`M${ngau(i) * 2200 - 100},${120 + ngau(i + 4) * 380} q50,-20 90,10 q-10,50 -70,44 q-40,-20 -20,-54Z`, i % 2 ? '#7c7a55' : '#a09c78', 'none', 0, 'opacity=".6"')).join('')
    + p('M1330,120h380v350h-380z', u, L, 12) + [0, 1, 2, 3, 4, 5].map(i => p(`M${1386 + i * 54},120v350`, 'none', '#2b3336', 9)).join('') + p('M1310,470h420v20h-420z', '#c9bf9c', L, 6) + p('M1290,96 q30,190 -20,420 h90 q26,-220 4,-420z', '#a85f4f', L, 6) + p('M1320,100 q16,190 -14,410', 'none', '#7f4238', 5)
    + dongHo(1000, 220, 78, phut) + p('M180,170h330', 'none', L, 8) + [[220, '#55808f'], [320, '#8e9188'], [420, '#b65f55']].map(([x, m], i) => g(`translate(${x},172) rotate(${1.4 * Math.sin(t + i)})`, p('M0,0v16M-52,16h104l22,46l-26,14v130h-96v-130l-26,-14Z', m, L, 5))).join('')
    + hop(620, 420, 190, 380, '#6e5136', 4, 7) + p('M715,424v372M700,600v30M730,600v30', 'none', L, 5) + hop(640, 372, 80, 48, '#a65c3c', 4, 5) + `<ellipse cx="764" cy="404" rx="40" ry="17" fill="${MU}" stroke="${L}" stroke-width="5"/><path d="M728,402 q0,-54 36,-54 q36,0 36,54z" fill="${MU}" stroke="${L}" stroke-width="5"/>`
    + p('M-400,800H2320V1500H-400z', '#8a8272', L, 7) + [...Array(12)].map((_, i) => p(`M${960 + (i - 5.5) * 230},800 L${960 + (i - 5.5) * 420},1300`, 'none', '#6e6759', 4)).join('') + p('M-400,880H2320M-400,1000H2320', 'none', '#6e6759', 4)
    + p('M330,850H1590L1740,1120H180Z', '#b98c4d', L, 7) + p('M362,866H1558L1676,1094H244Z', 'none', '#8e4a3a', 10) + [...Array(18)].map((_, i) => p(`M${400 + i * 66},866 L${290 + i * 80},1094`, 'none', '#9d743b', 3)).join('') + nguoi_;
  s += nhan(den ? '#f3dcae' : pha('#54708f', gio[2], gio === GIO.dem ? 0 : .55)); if (den) s += sangLen(960, 160, 1100, '#ffcf7e', .28) + nhan(pha('#ffffff', '#51617a', .25));
  if (anhDt) s += sangLen(anhDt[0], anhDt[1], anhDt[2] || 420, '#8fdcf2', anhDt[3] ?? .36);
  return s + truoc;
}
// nằm trên chiếu nhìn từ trên xuống, cầm điện thoại
function nam(t, sang = 1, o = {}) {
  let s = p('M-600,-600H2600V1800H-600z', '#b98c4d', 'none', 0) + [...Array(44)].map((_, i) => p(`M${-500 + i * 70},-600V1800`, 'none', '#a67c40', 5)).join('') + [...Array(30)].map((_, i) => p(`M-600,${-500 + i * 80}H2600`, 'none', '#c79c5d', 3)).join('') + p('M260,-600V1800M1660,-600V1800', 'none', '#8e4a3a', 26)
    + p('M600,40 q360,-60 720,0 q50,190 0,380 q-360,50 -720,0 q-50,-190 0,-380Z', '#d5cdb8', L, 9) + p('M650,90 q310,-44 620,0', 'none', '#b4ab94', 7)
    + g(`translate(960,${780 + 4 * Math.sin(t * 1.7)}) scale(1.75)`, nguoi('tung', { chan: 'an', tayT: [-24, -70], tayP: [24, -70], gT: 1, gP: -1, tho: Math.sin(t * 1.7), vat: hop(-34, -128, 68, 116, '#11181f', 9, 5) + `<circle cx="-20" cy="-114" r="6" fill="#33424b"/>`, dau: { mi: Math.max(.3, chop(t)), nhin: [.25 * Math.sin(t * .9), .8], lo: .7, mieng: .5, ...o } }))
    + p('M520,800 q440,-70 880,0 V1800H520Z', '#55708a', L, 9) + p('M620,840 q-10,300 30,700 M960,800 q14,300 -10,900 M1240,890 q30,300 0,800', 'none', '#3e566d', 8);
  return s + nhan('#587796') + sangLen(960, 520, 620, '#8fdcf2', .34 * sang);
}

// ---------- ĐIỆN THOẠI LỚN: màn hình 460 x 900, gốc ở tâm ----------
function dt(nd, { x = 960, y = 560, z = 1.06, ng = null, nut = 0, nen = '#f3f6f7', xoay = 0, toi = 0, tay = 1, rung = 0 } = {}) {
  const id = 'd' + (_id++), da = NV.tung.da, da2 = NV.tung.da2;
  return g(`translate(${f1(x + rung)},${f1(y)}) rotate(${xoay}) scale(${z})`,
    (tay ? p('M-150,300 C-330,200 -330,520 -240,900 H330 C340,640 330,420 250,240Z', da, L, 9) + p('M250,240 C330,420 340,640 330,900 H210 C250,640 240,420 200,260Z', da2, 'none', 0, 'opacity=".7"') : '')
    + hop(-252, -474, 504, 948, '#10171d', 54, 9) + hop(-230, -450, 460, 900, nen, 34) + `<clipPath id="${id}"><rect x="-230" y="-450" width="460" height="900" rx="34"/></clipPath><g clip-path="url(#${id})">${nd}<rect x="-230" y="-450" width="460" height="900" fill="#05090d" opacity="${toi}"/></g>` + hop(-60, -442, 120, 22, '#10171d', 11)
    + (tay ? [0, 1, 2, 3].map(i => p(`M-262,${60 + i * 92} q40,-34 54,4 q8,42 -30,52 q-34,4 -44,-14Z`, da, L, 8)).join('') : '')
    + (ng ? g(`translate(${f1(ng[0])},${f1(ng[1])}) scale(${1 - .05 * nut})`, p('M-26,-14 C-30,-54 34,-62 46,-20 C70,60 170,190 330,330 L210,500 C110,330 10,150 -26,-14Z', da, L, 9) + p('M46,-20 C70,60 170,190 330,330 L290,380 C160,240 60,110 26,-30Z', da2, 'none', 0, 'opacity=".55"') + p('M-12,-24 C-10,-44 24,-48 30,-20 C32,0 0,8 -12,-24Z', '#e9bf98', da2, 4)) + (nut > 0 ? `<circle cx="${ng[0]}" cy="${ng[1] - 20}" r="${40 + 90 * nut}" fill="none" stroke="#fff" stroke-width="8" opacity="${1 - nut}"/>` : '') : ''));
}
const gioDt = (s, m = '#1b2a33') => chu(-196, -414, s, 21, m, 800) + p('M168,-428h30v14h-30z', 'none', m, 3) + p('M171,-425h18v8h-18z', m, 'none', 0);
const nenDt = (t, a, b, m, ph) => `<rect width="1920" height="1080" fill="${a}"/><g filter="url(#mo)">` + [...Array(9)].map((_, i) => `<circle cx="${ngau(i + ph) * 1920}" cy="${ngau(i + ph + 20) * 1080}" r="${110 + 190 * ngau(i + 5)}" fill="${i % 2 ? b : m}" opacity=".5"/>`).join('') + '</g>' + sangLen(960, 540, 900, m, .3);

// ---------- đồ vật ----------
const hopCom = (x, y, k = 1, m = '#efe9d8') => g(`translate(${x},${y}) scale(${k})`, p('M-70,-26 L-58,34H58L70,-26Z', m, L, 5) + p('M-76,-44h152v20h-152z', '#f8f4e8', L, 5) + p('M-30,-34h60', 'none', '#c9c0a6', 4));
const tui = (x, y, k = 1, m = '#c65f45') => g(`translate(${x},${y}) scale(${k})`, p('M-22,0 q0,-44 22,-44 q22,0 22,44', 'none', L, 7) + p('M-50,0h100l8,96h-116z', m, L, 6) + p('M20,4h26l6,88h-26z', L, 'none', 0, 'opacity=".18"'));
const toTien = (x, y, r, m, s, k = 1) => g(`translate(${x},${y}) rotate(${r}) scale(${k})`, hop(-120, -56, 240, 112, m, 5, 5) + hop(-106, -43, 212, 86, 'none', 3, 3, 'rgba(20,40,40,.45)') + `<ellipse rx="32" ry="36" fill="rgba(20,40,40,.28)"/>` + chu(-96, -14, s, 25, '#12282a', 800) + chu(98, 34, s, 25, '#12282a', 800, 'end'));
const dia = (x, y, k, them = 1) => g(`translate(${x},${y}) scale(${k})`, `<ellipse cy="20" rx="230" ry="66" fill="#0b151a" opacity=".4"/><ellipse rx="230" ry="80" fill="#eef0e6" stroke="${L}" stroke-width="8"/><ellipse cy="-4" rx="176" ry="55" fill="#d3d8cc" stroke="${L}" stroke-width="4"/>` + p(`M-140,-4 C-130,${-60 - 70 * them} 60,${-70 - 80 * them} 90,-4 Q-20,34 -140,-4Z`, '#fbf8ec', L, 6) + [...Array(22)].map((_, i) => p(`M${-100 + ngau(i) * 150},${-10 - ngau(i + 5) * 70 * them} l9,-5`, 'none', '#d9d3bd', 5)).join('') + p('M50,-14 q40,-54 100,-22 q20,34 -30,44 q-60,4 -70,-22Z', '#9c5230', L, 6) + p('M66,-18 q34,-28 70,-12', 'none', '#c98256', 6) + p('M10,18 q30,-22 60,-4 q30,-16 56,4 q-50,26 -116,0Z', '#5c9058', L, 5) + `<ellipse cx="-70" cy="22" rx="44" ry="16" fill="#f4c04f" stroke="${L}" stroke-width="5"/>`);
