// Dùng chung mọi tập Xóm Nợ: điện thoại, thẻ, cận mặt, phụ đề
const XANH = '#1668b8', XD = '#0f4f92', CAM = '#f07a1a', XAM = '#7b8790', DEN = '#1b2a33';
const nut = (y, s, m, w = 380, h = 84, c = 34) => hop(-w / 2, y, w, h, m, 42) + chu(0, y + h / 2 + 12, s, c, '#fff', 800, 'middle');
const muc = (t, a, x, y, s, c = 30, m = DEN, w = 700) => { const k = noi(t, a, a + .3); return k > 0 ? g(`translate(${20 * (1 - k)},0)`, `<circle cx="${x}" cy="${y - 10}" r="15" fill="#2fa36b"/>` + p(`M${x - 7},${y - 10} l5,6 l9,-11`, 'none', '#fff', 4) + chu(x + 28, y, s, c, m, w), `opacity="${k}"`) : ''; };
const bong = (x, y, w, dong, m, c = DEN, k = 1, co = 26) => k > 0 ? g(`translate(${x},${y + 20 * (1 - k)})`, hop(0, 0, w, 32 + dong.length * (co + 9), m, 22) + dong.map((d, i) => chu(22, 24 + (i + .62) * (co + 9), d, co, c, 700)).join(''), `opacity="${k}"`) : '';
const giaoDien = (gi, ten, m, nd) => hop(-230, -450, 460, 150, m, 34) + hop(-230, -360, 460, 60, m, 0) + gioDt(gi, '#fff') + chu(0, -330, ten, 36, '#fff', 800, 'middle') + nd;
const avatar = (ai, y, r, o) => { const i = 'a' + (_id++); return `<clipPath id="${i}"><circle cy="${y}" r="${r}"/></clipPath><circle cy="${y}" r="${r}" fill="#ffd9cf"/><g clip-path="url(#${i})">${canNV(ai, 0, y + r * .66, r / 290, o)}</g>`; };
const goiMai = (gi, tt, m = '#143240', them = '') => `<rect x="-230" y="-450" width="460" height="900" fill="${m}"/>` + gioDt(gi, '#fff') + avatar('mai', -170, 118, { mieng: -1, lo: 0 }) + chu(0, 16, 'Mai', 64, '#fff', 800, 'middle') + chu(0, 66, tt, 28, '#a9c4cf', 700, 'middle') + them;
const nutGoi = (y, k = 1) => g(`translate(0,${y}) scale(${k})`, `<circle r="62" fill="#2fa36b"/>` + p('M-24,-22 q-8,22 14,42 q22,18 40,8 l-6,-20 l-18,2 q-14,-8 -16,-20 l8,-14 l-14,-10z', '#fff', 'none', 0));
const tien = (y, s, m = DEN, c = 62) => chu(0, y, s, c, m, 800, 'middle');
const canhPhong = (t, gio, o) => phongTro(t, { gio, ...o });
const tungXep = (t, o = {}, dt_ = 1) => g('translate(900,930) scale(1.12)', nguoi('tung', { chan: 'xep', tho: Math.sin(t * 1.8), ...(dt_ ? { tayT: [-20, -72], tayP: [20, -72], gT: 1, gP: -1, vat: hop(-19, -116, 38, 62, '#11181f', 5, 4) + hop(-15, -110, 30, 50, '#cfeaf4', 2) } : { tayT: [-60, -34], tayP: [60, -34] }), ...o, dau: { nhin: [0, .9], mi: Math.max(.38, chop(t)), lo: .8, mieng: .6, ...(o.dau || {}) } }));
const matToi = (t, u, o, mau = '#8fdcf2', sl = .4) => { const s = canh_mo('#122430', '#1c3a4a', '#0e1c26') + canNV('tung', 1000, 860, 1.32 + .1 * u, { mi: Math.max(.25, chop(t)), lo: 1.1, mieng: .8, gio: 5 * Math.sin(t * 1.2), ...o }, 1.5 + 1.6 * Math.sin(t * .6), Math.sin(t * 1.9)); return s + nhan('#cdd9e4') + sangLen(1000, 1180, 900, mau, sl * .62) + '<rect width="1920" height="1080" fill="url(#goc)" opacity=".75"/>'; };
const tungDung = (t, o = {}) => nguoi('tung', { tho: Math.sin(t * 1.8), be: .84, ...o, dau: { mu: MU, mi: Math.max(.3, chop(t)), lo: .8, mieng: .5, ...(o.dau || {}) } });
const shipper = (t) => g('translate(0,0)', nguoi('khach', { tayT: [-70, -30], tayP: [88, -30], dau: { mu: '#7c8f9b', xoay: -.6, mi: Math.max(.2, chop(t)) } }));
const cotTien = (x, y0, w, h, m) => hop(x - w / 2, y0 - h, w, h, m, 8, 6);
const luoi = '<rect width="1920" height="1080" fill="#0e2230"/>' + [...Array(20)].map((_, i) => p(`M${i * 100 + 10},0V1080M0,${i * 60}H1920`, 'none', '#17313f', 2)).join('');
// phụ đề tự chia theo dấu câu, tối đa ~46 chữ cái một dòng
const chiaPhuDe = (MOC, GHEP) => { const R = []; for (const m of MOC) { let c = [], p0 = 0; const day = kt => { if (c.length) R.push([Math.max(c[0][2], m.bd), kt, c.map(w => w[0]).join(' ')]); c = []; };
  const W = m.chu; let i = 0; while (i < W.length) { let j = i; while (j < W.length - 1 && !/[.,?!]$/.test(W[j][0])) j++; const cum = W.slice(i, j + 1), dai = a => a.map(w => w[0]).join(' ').length;
    const manh = []; if (dai(cum) > 48) { const n = Math.ceil(dai(cum) / 44), mt = dai(cum) / n; let a = []; for (const w of cum) { a.push(w); const kt = cum[cum.indexOf(w) + 1], ghep = kt && GHEP.has((w[0] + ' ' + kt[0]).toLowerCase().replace(/[.,?!]/g, '')); if (dai(a) >= mt - 3 && !ghep && manh.length < n - 1) { manh.push(a); a = []; } } if (a.length) manh.push(a); } else manh.push(cum);
    for (const a of manh) { if (c.length && (dai(c) + dai(a) > 46 || /[.?!]$/.test(c[c.length - 1][0]) || c[0][1] !== a[0][1])) day(a[0][2] - .04); c.push(...a); } i = j + 1; } day(m.kt + .15); }
  for (let i = 0; i < R.length - 1; i++) if (R[i + 1][0] < R[i][1]) R[i][1] = R[i + 1][0]; return R; };
