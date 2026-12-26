// Nhân vật Xóm Nợ: mặt + thân + tay chân có khớp (IK). Gốc toạ độ của nguoi(): hông; đứng thì bàn chân ở y = 218.
let _id = 0;
const NV = {
  tung: { da: DA, da2: DA2, toc: TOC, bong: '#34414f', moi: '#5a2f26', ao: AO, ao2: AO2, quan: QUAN, be: .83, tayDai: 1 },
  mai: { da: '#e0ac80', da2: '#b0755a', toc: '#1d1518', bong: '#4a3138', moi: '#b04a44', ao: '#b5626c', ao2: '#7f404d', quan: '#2f3a4a', nu: 1, be: .72, tayDai: 1 },
  thao: { da: '#d59f74', da2: '#9d664c', toc: '#231a18', bong: '#4d3a34', moi: '#a5453c', ao: '#7c5f93', ao2: '#523c66', quan: '#332d3a', nu: 1, be: .8, tayDai: 0, nep: 1 },
  lam: { da: '#bd8055', da2: '#7f4f39', toc: '#7e8688', bong: '#a9b0b0', moi: '#5a2f26', ao: '#5f6f63', ao2: '#3e4a43', quan: '#2b3238', be: .86, tayDai: 0, nep: 1 },
  me: { da: '#c99872', da2: '#926650', toc: '#a7a9a6', bong: '#cfd0cb', moi: '#8f4a40', ao: '#7b4f42', ao2: '#54342c', quan: '#22252b', nu: 1, be: .74, tayDai: 1, nep: 2 },
  hx: { kieu: 'me', da: '#cf9c74', da2: '#96684f', toc: '#4a4744', bong: '#74706a', moi: '#8f4a40', ao: '#4f7a6a', ao2: '#355548', quan: '#2b2d36', nu: 1, be: .76, tayDai: 1, nep: 1 },
  bo: { kieu: 'lam', da: '#c08a62', da2: '#84543c', toc: '#4b4e50', bong: '#7a7f80', moi: '#5a2f26', ao: '#93805a', ao2: '#665839', quan: '#2b3238', be: .84, tayDai: 0, nep: 1 },
  cn: { kieu: 'mai', da: '#dba67c', da2: '#a87156', toc: '#2a1f1c', bong: '#4d3a34', moi: '#a5504a', ao: '#5c86a0', ao2: '#3f6278', quan: '#2f3a4a', nu: 1, be: .73, tayDai: 1 },
  khach: { da: '#d3a078', da2: '#99684f', toc: '#1b1c22', bong: '#3b4048', moi: '#7a3a30', ao: '#8c8a5c', ao2: '#5f5e3d', quan: '#39424a', be: .82, tayDai: 0 },
  somi: { kieu: 'khach', da: '#d8a880', da2: '#9d6c52', toc: '#17181c', bong: '#3b4048', moi: '#7a3a30', ao: '#e6e8e6', ao2: '#b4bcc0', quan: '#23282e', be: .84, tayDai: 1 },
  canbo: { kieu: 'khach', da: '#c99468', da2: '#8d5f47', toc: '#22252a', bong: '#4b525a', moi: '#6a3328', ao: '#6f8a62', ao2: '#4f6647', quan: '#3a4a3a', be: .86, tayDai: 1, nep: 1 },
  ban: { kieu: 'khach', da: '#c78e62', da2: '#8a5b43', toc: '#2a211c', bong: '#54463c', moi: '#6a3328', ao: '#9a5a48', ao2: '#6e3d30', quan: '#30363e', be: .8, tayDai: 0 },
  totruong: { kieu: 'thao', da: '#d9a57c', da2: '#a16f56', toc: '#3a2a22', bong: '#5f4a3e', moi: '#a5453c', ao: '#4f7488', ao2: '#365263', quan: '#2f3a4a', nu: 1, be: .8, tayDai: 1, nep: 1 },
  letan: { kieu: 'me', da: '#e4b68e', da2: '#b58262', toc: '#241a18', bong: '#4d3a34', moi: '#c0504a', ao: '#7c3f4c', ao2: '#5a2b37', quan: '#2b2430', nu: 1, be: .72, tayDai: 1 },
};
function dauNV(ai, { nhin = [0, .1], mi = .2, lo = 0, mieng = 0, noi: mm = 0, gio = 0, xoay = 0, mu = '', mohoi = 0, doi = 0 } = {}) {
  const c = NV[ai], id = 'e' + (_id++), mo = 1 - kep(mi), X = xoay * 26, nu = c.nu || c.tre;
  const mat = nu ? 'M-128,-250 C-134,-165 -126,-104 -96,-54 C-68,-12 -34,16 0,18 C34,16 68,-12 96,-54 C126,-104 134,-165 128,-250 C124,-345 -124,-345 -128,-250Z'
    : 'M-134,-250 C-140,-160 -133,-98 -104,-50 C-80,-12 -42,24 0,26 C42,24 80,-12 104,-50 C133,-98 140,-160 134,-250 C130,-345 -130,-345 -134,-250Z';
  const mot = (x, i) => {
    const h = (c.tre ? 46 : nu ? 40 : 34) * mo, [a, b] = nhin;
    if (mo < .14) return p(`M${x - 34},-152 Q${x},${doi ? -172 : -138} ${x + 34},-152`, 'none', L, 8);
    return `<clipPath id="${id}${i}"><path d="M${x - 35},-153 Q${x},${-153 - h} ${x + 35},-153 Q${x},${-153 + h * .75} ${x - 35},-153Z"/></clipPath><g clip-path="url(#${id}${i})"><rect x="${x - 40}" y="-205" width="80" height="90" fill="#efe6d6"/><circle cx="${x + a * 13}" cy="${-156 + b * 9}" r="${nu ? 18 : 17}" fill="${c.moMat && i ? '#8b9ca2' : '#2a1a14'}"/><circle cx="${x + a * 13 - 5}" cy="${-162 + b * 9}" r="5" fill="#fff" opacity=".88"/></g>`
      + p(`M${x - 38},-151 Q${x},${-155 - h} ${x + 38},-151`, 'none', L, nu ? 9 : 8) + (nu && !c.tre && c.nep !== 2 ? p(i ? `M${x + 36},-153 l13,-9` : `M${x - 36},-153 l-13,-9`, 'none', L, 7) : '');
  };
  const may = (x, d) => p(`M${x - 38 * d},${-200 + 7 * lo} Q${x - 4 * d},${-215 - 2 * lo} ${x + 36 * d},${-197 - 17 * lo}`, 'none', c.nep && !nu ? '#5b5f60' : c.toc == '#a7a9a6' ? '#7d7f7c' : c.toc, nu ? 9 : 14);
  let sau = '', truoc = '';
  if ((c.kieu || ai) === 'mai') { const v = gio * 1.4;
    sau = p(`M70,-330 C200,-350 236,-230 ${206 + v},-120 C${196 + v},-50 ${230 + v},0 ${190 + v * 1.6},70 C${170 + v},20 ${140 + v},-30 ${150},-110 C150,-190 130,-250 70,-270Z`, c.toc, L, 7) + p('M-150,-170 C-180,-420 180,-420 150,-170 L120,-90 L-120,-90Z', c.toc, L, 7);
    truoc = p(`M-140,-150 C-190,-330 -110,-420 0,-420 C120,-420 184,-330 140,-150 C134,-210 128,-250 96,-292 C60,-262 -10,-240 -84,-268 C-112,-240 -128,-200 -132,-150Z`, c.toc, L, 7) + p('M-98,-346 Q-50,-388 10,-388', 'none', c.bong, 9) + p('M-140,-150 q-12,54 8,86 q12,-40 4,-86Z M140,-150 q12,54 -8,86 q-12,-40 -4,-86Z', c.toc, L, 5) + (mu ? '' : p('M84,-372 q34,-16 48,18 q-30,20 -48,-18Z', '#d9798a', L, 5)); }
  if (c.kieu === 'dai') { sau = p('M-156,-170 C-190,-430 190,-430 156,-170 C160,-80 168,0 150,70 L-150,70 C-168,0 -160,-80 -156,-170Z', c.toc, L, 7);
    truoc = p('M-142,-120 C-194,-330 -110,-414 0,-414 C110,-414 194,-330 142,-120 C136,-210 110,-280 0,-338 C-110,-280 -136,-210 -142,-120Z', c.toc, L, 7) + p('M-106,-330 Q-60,-380 -6,-390 M14,-388 Q70,-376 108,-326', 'none', c.bong, 8); }
  if (c.kieu === 'bob') { sau = p('M-160,-170 C-196,-440 196,-440 160,-170 C176,-90 172,-40 128,-14 L-128,-14 C-172,-40 -176,-90 -160,-170Z', c.toc, L, 7);
    truoc = p('M-140,-90 C-196,-330 -110,-416 0,-416 C110,-416 196,-330 140,-90 C140,-170 134,-210 122,-232 Q0,-262 -122,-232 C-134,-210 -140,-170 -140,-90Z', c.toc, L, 7) + p('M-96,-344 Q-40,-388 50,-380', 'none', c.bong, 9); }
  if ((c.kieu || ai) === 'thao') { sau = `<circle cx="20" cy="-430" r="62" fill="${c.toc}" stroke="${L}" stroke-width="7"/>` + p('M-20,-450 Q20,-480 58,-448', 'none', c.bong, 8);
    truoc = p('M-142,-160 C-184,-330 -110,-410 0,-410 C110,-410 184,-330 142,-160 C136,-220 118,-270 60,-318 C-10,-300 -90,-290 -124,-216Z', c.toc, L, 7) + p('M-96,-340 Q-40,-382 40,-380', 'none', c.bong, 8) + p('M-138,-170 q-10,40 4,66', 'none', c.toc, 9); }
  if ((c.kieu || ai) === 'me') { sau = `<circle cx="0" cy="-425" r="50" fill="${c.toc}" stroke="${L}" stroke-width="7"/>`;
    truoc = p('M-142,-160 C-184,-330 -110,-406 0,-406 C110,-406 184,-330 142,-160 C132,-230 90,-300 0,-322 C-90,-300 -132,-230 -142,-160Z', c.toc, L, 7) + p('M-104,-320 Q-60,-370 -10,-384 M20,-384 Q90,-366 112,-306', 'none', c.bong, 8); }
  if ((c.kieu || ai) === 'lam') truoc = p('M-142,-176 C-170,-300 -130,-392 0,-396 C130,-392 170,-300 142,-176 L132,-210 C132,-250 110,-300 70,-312 C20,-296 -30,-298 -76,-312 C-112,-298 -130,-250 -132,-210Z', c.toc, L, 7) + p('M-90,-350 Q-40,-378 20,-376', 'none', c.bong, 8);
  if ((c.kieu || ai) === 'khach') truoc = p('M-144,-180 C-176,-330 -110,-410 10,-412 C130,-408 170,-310 142,-180 L130,-226 C120,-270 90,-300 60,-306 C0,-280 -60,-284 -104,-300 C-124,-280 -132,-240 -132,-210Z', c.toc, L, 7);
  if (ai === 'tung' || c.kieu === 'tung') { const q = gio; truoc = p(`M-150,-176 C-190,-300 -${128 - q},-412 -20,-418 L${-4 + q},-440 L22,-419 L${58 + q},-432 L70,-408 C150,-388 186,-290 150,-176 L137,-196 C138,-236 130,-262 ${116 + q},-286 L${98 + q * 1.5},-226 L72,-292 L${44 + q * 1.6},-212 L12,-298 L${-24 + q * 1.8},-206 L-54,-294 L${-88 + q * 1.5},-222 L-108,-284 C-130,-262 -138,-236 -137,-196Z`, c.toc, L, 7) + p('M-96,-352 Q-60,-392 -8,-392 M40,-392 Q96,-376 120,-318', 'none', c.bong, 9); }
  if (mu) truoc += p('M-128,-190 Q-120,-70 -34,28 M128,-190 Q120,-70 34,28', 'none', '#20272d', 9) + p('M-164,-226 C-176,-400 -100,-476 0,-476 C100,-476 176,-400 164,-226 Q0,-292 -164,-226Z', mu, L, 8) + p(xoay >= 0 ? 'M-150,-240 Q0,-300 158,-240 Q214,-226 226,-196 Q120,-240 -150,-240Z' : 'M150,-240 Q0,-300 -158,-240 Q-214,-226 -226,-196 Q-120,-240 150,-240Z', mu, L, 7) + p('M-110,-360 Q-70,-430 0,-440', 'none', '#fff', 10, 'opacity=".35"');
  if (c.vang) truoc += [-1, 1].map(d => `<circle cx="${d * 143 - X * .5}" cy="-108" r="15" fill="#ffd257" stroke="${L}" stroke-width="5"/>`).join('');
  if (c.choi) truoc += [-1, 1].map(d => p(`M${d * 143 - X * .5},-126l${d * 6},38`, 'none', L, 15, 'stroke-linecap="round"') + p(`M${d * 143 - X * .5},-126l${d * 6},38`, 'none', '#e8c860', 8, 'stroke-linecap="round"')).join('');
  if (c.kinh) truoc += g(`translate(${X},0)`, [-1, 1].map(d => p(`M${d * 58 - 45},-184 h90 q8,0 8,10 v34 q0,28 -30,28 h-46 q-30,0 -30,-28 v-34 q0,-10 8,-10z`, '#cfe6f7', L, 8, 'fill-opacity=".14"')).join('') + p('M-7,-160 Q0,-168 7,-160 M-110,-166 L-136,-172 M110,-166 L136,-172', 'none', L, 8));
  const mg = mieng, moi = mm > .08 ? p(`M-32,${-46 + 9 * mg} Q0,${-48 - 8 * mg} 32,${-46 + 9 * mg} Q24,${-28 + 24 * mm} 0,${-28 + 28 * mm} Q-24,${-28 + 24 * mm} -32,${-46 + 9 * mg}Z`, '#5a1f1c', c.moi, 6) + p(`M-20,${-43 + 5 * mg} Q0,${-43 - 6 * mg} 20,${-43 + 5 * mg}`, 'none', '#efe6d6', 6)
    : p(`M-38,${-40 - 4 * Math.min(mg, 0)  - (mg < 0 ? 12 : 0)} Q0,${-42 - (mg < 0 ? 22 : 16) * mg} 38,${-40 - (mg < 0 ? 12 : 0) - 4 * Math.min(mg, 0)}`, 'none', c.moi, nu ? 10 : 8);
  return sau + p('M-50,-60 L-58,64 Q0,100 58,64 L50,-60Z', c.da2, L, 7)
    + [-1, 1].map(s => g(`translate(${-X * .5},0)`, p(`M${s * 126},-196 C${s * 168},-214 ${s * 166},-130 ${s * 120},-122`, c.da, L, 6))).join('')
    + p(mat, c.da, L, 7) + `<clipPath id="${id}f"><path d="${mat}"/></clipPath><g clip-path="url(#${id}f)">` + p('M30,-360 C70,-250 26,-190 44,-120 C52,-70 20,-20 0,40 L190,40 V-360Z', c.da2, 'none', 0, 'opacity=".5"') + p('M-150,-300 Q0,-215 150,-300 V-240 Q0,-190 -150,-240Z', c.da2, 'none', 0, 'opacity=".5"')
    + (nu && c.nep !== 2 ? `<ellipse cx="${-80 + X}" cy="-98" rx="30" ry="17" fill="#e07a62" opacity=".35"/><ellipse cx="${80 + X}" cy="-98" rx="30" ry="17" fill="#d06a56" opacity=".35"/>` : '') + '</g>'
    + g(`translate(${X},0)`, mot(-62, 0) + mot(62, 1) + may(-62, 1) + may(62, -1) + (!nu || c.nep ? p('M-90,-122 Q-62,-108 -38,-122 M38,-122 Q62,-108 90,-122', 'none', c.da2, 5) : '')
      + g(`translate(${X * .5},0)`, nu ? p('M4,-112 C14,-98 10,-88 0,-86 Q-8,-86 -12,-90', 'none', c.da2, 6) : p('M6,-150 C14,-122 24,-102 15,-88 Q0,-78 -14,-88', 'none', '#6d402f', 6))
      + ((c.kieu || ai) === 'lam' ? p('M-46,-58 Q-20,-80 0,-68 Q20,-80 46,-58 Q20,-56 0,-58 Q-20,-56 -46,-58Z', c.ria || '#6d7274', L, 4) : '') + moi
      + (c.nep ? p('M-92,-90 Q-70,-70 -62,-40 M92,-90 Q70,-70 62,-40', 'none', c.da2, 5) : '') + (c.nep == 2 ? p('M-60,-256 Q0,-270 60,-256 M-46,-238 Q0,-250 46,-238 M-112,-160 l-12,-8 M-112,-146 l-14,2 M112,-160 l12,-8 M112,-146 l14,2', 'none', c.da2, 5) : ''))
    + truoc + (mohoi ? p(`M112,${-232 + mohoi * 90} q-12,22 0,30 q12,-8 0,-30Z`, '#bfe6f2', L, 3) + p(`M-104,${-200 + ((mohoi + .5) % 1) * 90} q-10,18 0,26 q10,-8 0,-26Z`, '#bfe6f2', L, 3) : '');
}
function thanNV(ai, tho = 0) {
  if (ai === 'tung') return than({ tho });
  const c = NV[ai], than_ = p('M-96,-206 C-62,-236 62,-236 96,-206 C116,-140 104,-60 102,14 L-102,14 C-104,-60 -116,-140 -96,-206Z', c.ao, L, 5), bong = p('M52,-226 C84,-190 104,-120 100,12 L44,12 L36,-226Z', c.ao2, 'none', 0, 'opacity=".6"');
  let s = than_ + bong;
  if ((c.kieu || ai) === 'mai') s += p('M-40,-230 L0,-180 L40,-230 L30,-238 H-30Z', c.da, L, 4) + p('M-40,-232 L-62,-204 L-20,-168 L0,-182Z M40,-232 L62,-204 L20,-168 L0,-182Z', '#d58a90', L, 4) + p('M0,-180V12', 'none', L, 3) + [-140, -96, -52].map(y => `<circle cx="9" cy="${y}" r="4" fill="${KEM}"/>`).join('');
  if ((c.kieu || ai) === 'thao' && c.aoMua) s += p('M-60,-224 Q0,-180 60,-224 L44,-236 Q0,-206 -44,-236Z', c.ao2, L, 5) + p('M0,-196V12', 'none', L, 4) + [-160, -100, -40].map(y => `<circle cx="0" cy="${y}" r="6" fill="#fff" stroke="${L}" stroke-width="3"/>`).join('');
  else if ((c.kieu || ai) === 'thao') s += p('M-36,-232 Q0,-186 36,-232Z', c.da, L, 4) + [...Array(16)].map((_, i) => `<circle cx="${-84 + ngau(i) * 168}" cy="${-190 + ngau(i + 9) * 190}" r="6" fill="#d9b6d8" opacity=".7"/>`).join('') + p('M-58,-160 H58 L74,14 H-74Z', '#e3dcc6', L, 5) + p('M-58,-160 L-46,-226 M58,-160 L46,-226', 'none', '#e3dcc6', 9) + p('M-40,-84h80v50q-40,20 -80,0Z', 'none', '#a59d84', 4);
  if ((c.kieu || ai) === 'lam') s += p('M-38,-232 Q0,-184 38,-232Z', c.da, L, 4) + (c.sach ? p('M0,-206V12', 'none', c.ao2, 4) : '') + (c.sach ? '' : p('M-60,-110 q24,-12 30,14 q-18,16 -34,2Z M34,-60 q20,-6 24,10 q-16,14 -26,2Z', '#2f3833', 'none', 0, 'opacity=".7"'));
  if ((c.kieu || ai) === 'me') s += p('M-34,-232 L0,-190 L34,-232Z', c.da, L, 4) + p('M0,-190V12', 'none', L, 3) + [-150, -106, -62, -18].map(y => `<circle cx="0" cy="${y}" r="5" fill="${CAT}" stroke="${L}" stroke-width="2"/>`).join('');
  if ((c.kieu || ai) === 'khach') s += p('M-36,-232 Q0,-190 36,-232Z', c.da, L, 4);
  return s;
}
function ik([ax, ay], [bx, by], l1, l2, h) {                                                               // khớp giữa; h = ±1 hướng gập
  let dx = bx - ax, dy = by - ay, d = Math.hypot(dx, dy) || 1; const m = Math.min(d, l1 + l2 - 1); if (d > m) { bx = ax + dx * m / d; by = ay + dy * m / d; dx = bx - ax; dy = by - ay; d = m; }
  d = Math.max(d, Math.abs(l1 - l2) + 1); const a = Math.acos(kep((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)), g0 = Math.atan2(dy, dx);
  return [[ax + l1 * Math.cos(g0 + h * a), ay + l1 * Math.sin(g0 + h * a)], [bx, by]];
}
const f1 = x => x.toFixed(1), ban_ = (c, [x, y]) => `<circle cx="${f1(x)}" cy="${f1(y)}" r="19" fill="${c.da}" stroke="${L}" stroke-width="4"/>` + p(`M${f1(x - 8)},${f1(y - 7)} l10,-6`, 'none', c.da2, 5);
// bàn tay ở gần vai/mặt: khuỷu luôn hạ xuống và chìa ra ngoài sườn (không gập ngược lên trên hay ép vào ngực); chuyển mượt theo độ cao tay
const mem_ = (x, a, b) => { const k = kep((x - a) / (b - a)); return k * k * (3 - 2 * k); };
const khuyuTuNhien = (s, goc, dich, h) => {
  const [[kx, ky], b] = ik(goc, dich, 84, 82, h), [e] = ik(goc, dich, 84, 82, -h), v = mem_(dich[1], -300, -240) * mem_(-dich[1], 78, 140) * mem_(e[1] - ky, 0, 70), k = [tron(kx, e[0], v), tron(ky, e[1], v)];   // khuỷu nhô cao hơn vai mà tay không giơ quá đầu: gập xuống
  const w = mem_(-dich[1], 108, 162) * mem_(-Math.hypot(dich[0] - goc[0], dich[1] - goc[1]), -128, -88), n = kep((-dich[1] - 190) / 60);
  return [[tron(k[0], goc[0] + s * tron(48, 60, n), w), tron(k[1], goc[1] + tron(58, 38, n), w)], b]; };
// tay/chân: đích [x,y]; 'gt','gp' hướng gập; vat = svg vẽ trước ngực, dưới bàn tay
let DIEN = [];   // những người đã vẽ trong cảnh đang dựng (goc.js dùng để dựng lại góc khác)
function nguoi(ai, { tayT = [-92, -28], tayP = [92, -28], gT = 1, gP = -1, chanT = [-36, 218], chanP = [36, 218], cT = 1, cP = -1, chan = '', tho = 0, nghieng = 0, be = 1, vat = '', dau: d = {}, cuoi = 0, gay = 1, sauTay = 0, dai = 112, kP, kT } = {}) {
  DIEN.push([ai, d]);
  if (SONG) { const h = [...ai].reduce((a, x) => a + x.charCodeAt(0), 0) * 1.7, noi_ = d.noi || 0, S = Math.sin, c0 = NV[ai]; d = { ...d };
    nghieng += 1.1 * S(T_NOW * .8 + h); cuoi += 2.4 * S(T_NOW * .63 + h * 2) + (noi_ > .05 ? 2.6 * S(T_NOW * 4.3) : 0); d.nhin = [(d.nhin || [0, .1])[0] + .18 * S(T_NOW * .5 + h), (d.nhin || [0, .1])[1] + .1 * S(T_NOW * .37 + h)];
    if (!vat && noi_ > .05 && tayP[1] > -62) { const a = .42 + .4 * S(T_NOW * 2.1 + h), q = c0.be / .83; kP = [104 * q, -112]; tayP = [104 * q + 74 * Math.cos(a), -112 - 80 * S(a)]; }   // người đang nói thì có cử chỉ tay
    else if (!vat) { tayT = [tayT[0] + 2.5 * S(T_NOW * 1.1 + h), tayT[1] + 2 * S(T_NOW * .9 + h)]; tayP = [tayP[0] + 2.5 * S(T_NOW * .95 + h), tayP[1] + 2 * S(T_NOW * 1.2 + h)]; } }
  const c = NV[ai], w = c.be * be, ty = -tho * 3, v = [72 * w / .83, -188 + ty], day = 44 * gay;
  const tay = (s, dich, h, m) => { const goc = [s * v[0], v[1]], [k, b] = (s > 0 ? kP : kT) ? [[(s > 0 ? kP : kT)[0], (s > 0 ? kP : kT)[1] + ty], dich] : khuyuTuNhien(s, goc, dich, h), A = `M${f1(goc[0])},${f1(goc[1])} L${f1(k[0])},${f1(k[1])}`;
    return c.tayDai ? [chi(`${A} L${f1(b[0])},${f1(b[1])}`, 38 * gay, m), ban_(c, b)] : [chi(`${A} L${f1(b[0])},${f1(b[1])}`, 27, c.da) + chi(`M${f1(goc[0])},${f1(goc[1])} L${f1(tron(goc[0], k[0], .72))},${f1(tron(goc[1], k[1], .72))}`, 42, m), ban_(c, b)]; };
  const ch = (s, dich, h) => { const goc = [s * 32 * be, -4], [k, b] = ik(goc, dich, dai, dai, h); return chi(`M${f1(goc[0])},${f1(goc[1])} L${f1(k[0])},${f1(k[1])} L${f1(b[0])},${f1(b[1])}`, 48 * gay, c.quan) + p(`M${f1(b[0] - 24)},${f1(b[1] + 12)} q4,-26 26,-24 q30,4 36,24 z`, '#2a333b', L, 5); };
  let cn = '';
  if (chan === 'xep') cn = chi('M34,-8 L124,14 L-26,34', 50, c.quan) + chi('M-34,-8 L-124,14 L26,40', 50, c.quan) + p('M10,30 q34,-8 44,10 q-20,16 -46,8Z', c.da, L, 4);
  else if (chan === 'coi') cn = chi('M-32,-6 L-70,-110 L-58,34', 48, c.quan) + chi('M32,-6 L74,-104 L62,34', 48, c.quan) + p('M-90,40 q6,-22 30,-20 q24,4 28,20z M34,40 q6,-22 30,-20 q24,4 28,20z', '#2a333b', L, 5);
  else if (chan !== 'an') cn = ch(-1, chanT, cT) + ch(1, chanP, cP);
  const [t1, b1] = tay(-1, tayT, gT, c.ao), [t2, b2] = tay(1, tayP, gP, c.ao2);
  const tr = g(`rotate(${nghieng})`, (sauTay ? t2 + b2 : '') + g(`scale(${w * (gay < 1 ? .94 : 1)},1)`, thanNV(ai, tho)) + g(`translate(${f1(d.xoay ? d.xoay * 8 : 0)},${f1(-222 + ty)}) rotate(${cuoi}) scale(.335)`, dauNV(ai, d)) + (chan === 'coi' ? '' : '') + t1 + (sauTay ? '' : t2) + vat + b1 + (sauTay ? '' : b2));
  return chan === 'xep' ? tr.replace(vat + b1, cn + vat + b1) : chan === 'coi' ? tr.replace(t1 + (sauTay ? '' : t2), cn + t1 + (sauTay ? '' : t2)) : cn + tr;
}
const noiChuyen = (t, a, b) => t > a && t < b ? .25 + .5 * Math.abs(Math.sin(t * 9.1) * Math.sin(t * 5.3 + 1)) : 0;
// cận mặt có thân
const canNV = (ai, x, y, z, o, goc = 0, tho = 0) => g(`translate(${x + (SONG && z > .6 ? 9 * Math.sin(T_NOW * .7) : 0)},${y + 5 * tho}) scale(${z}) rotate(${SONG && z > .6 ? 1.1 * Math.sin(T_NOW * .55 + 1) : 0})`, g(`scale(${2.55 * NV[ai].be / .83 * .92},2.55) translate(0,226)`, thanNV(ai)) + g(`translate(0,14) rotate(${goc + (SONG ? 1.8 * Math.sin(T_NOW * .9) + ((o || {}).noi > .05 ? 1.8 * Math.sin(T_NOW * 4.1) : 0) : 0)})`, dauNV(ai, o)));
