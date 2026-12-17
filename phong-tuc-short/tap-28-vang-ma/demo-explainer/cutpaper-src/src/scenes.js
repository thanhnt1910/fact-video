// Tập 28 hướng B câu 1–7 — giấy cắt (cut-paper)
const CUES = [[0.46, 2.0, "Trước cửa một tiệm đồ mã,"], [2.1, 3.68, "có chiếc xe hơi bằng giấy,"], [3.74, 4.52, "đỏ bóng,"], [4.52, 5.24, "đủ đèn,"], [5.26, 6.34, "đủ bánh,"], [6.42, 7.56, "có người cầm que diêm bước"], [7.56, 8.54, "lại gần,"], [8.78, 9.84, "ai đã nghĩ ra việc đốt"], [9.84, 11.32, "cả một chiếc xe thế này,"], [11.6, 12.88, "nghe nhiều nhất là chuyện người"], [12.88, 14.38, "làm giấy bán mãi không được,"], [14.74, 16.38, "ông bèn giả chết nằm vào"], [16.38, 17.86, "quan tài để người nhà ngồi"], [17.86, 19.1, "bên đốt giấy,"], [19.16, 20.92, "rồi ông sống lại bảo giấy"], [20.92, 22.34, "đốt ở trần sẽ thành tiền"], [22.34, 23.96, "ở cõi Âm,"], [24.04, 24.88, "hay thật,"], [24.88, 25.88, "nhưng đó chỉ là chuyện kể"], [25.88, 26.7, "cho vui,"], [26.78, 27.58, "không phải sử,"]];
const NAVY = '#26315f', NAVY2 = '#1b2348', CREAM = '#efe3c4', REDC = '#d4382c', REDD = '#a32a22', GOLD = '#e0a93a';
function captionNow() {
  const c = CUES.find(([a, b]) => TT >= a && TT < b); if (!c) return;
  const f = () => { const sz = 46, w = Math.min(960, handW(c[2], sz, 700) + 70);
    cut(rect(540 - w / 2, 1470, w, 96, 8), PAL.paper, { key: 'cap' + c[0], tear: 1.2, shadow: true, grain: 0.5, shade: false });
    handText(c[2], 540 - (w - 70) / 2, 1535, sz, PAL.ink, { weight: 700, key: 'capt' + c[0] }); };
  if (DEFER) DEFER.push(f); else f();
}
function ground(y, col) { cut(rect(-30, y, W + 60, H - y + 60, 0), col, { key: 'gr' + y, tear: 0, shadow: false, pat: pat.stripes('rgba(255,255,255,0.06)', 3, 26, 0.3) }); }
function lantern(x, y, s, key) {
  const g = ctx.createRadialGradient(x, y, 5, x, y, 150 * s); g.addColorStop(0, 'rgba(255,170,80,0.55)'); g.addColorStop(1, 'rgba(255,170,80,0)');
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, 150 * s, 0, TAU); ctx.fill();
  ink([[x, y - 70 * s], [x, y - 44 * s]], { w: 4, color: PAL.ink, key: key + 'c' });
  cut(ellipsePts(x, y, 38 * s, 48 * s, 0, 24), '#e2412a', { key, crayon: REDD, crAl: 0.4 });
  cut(rect(x - 16 * s, y - 52 * s, 32 * s, 12 * s, 3), GOLD, { key: key + 't', shadow: false });
  cut(rect(x - 16 * s, y + 42 * s, 32 * s, 12 * s, 3), GOLD, { key: key + 'b', shadow: false });
}
function shopBack(dim = 1) {
  cut(rect(-30, -30, W + 60, H + 60, 0), NAVY, { key: 'sky', tear: 0, shadow: false, shade: false, pat: pat.dots('rgba(255,230,180,0.10)', 3, 90) });
  const R = RNG('st'); for (let i = 0; i < 26; i++) sparkle(R.r(40, 1040), R.r(60, 700), R.r(3, 7) * (0.6 + 0.4 * ((B + i) % 2)));
  cut(ellipsePts(880, 330, 62, 62, 0, 30), '#f6ecc8', { key: 'moon' });
  // shop building
  cut(rect(60, 560, 960, 640, 0), '#d9c19a', { key: 'wall', tear: 0.6, pat: pat.lines('rgba(120,70,30,0.15)', 40) });
  cut([[20, 580], [540, 400], [1060, 580], [1000, 620], [80, 620]], '#8a3f2c', { key: 'roof', pat: pat.stripes('rgba(40,15,10,0.35)', 6, 28, 0.3), crayon: '#5a241a' });
  cut(rect(110, 640, 860, 140, 6), '#4a2c1b', { key: 'signb', line: GOLD, lw: 6 });
  handText('TIỆM ĐỒ MÃ', 540 - handW('TIỆM ĐỒ MÃ', 92, 800) / 2, 745, 92, '#f0cf86', { weight: 800, key: 'sg' });
  cut(rect(100, 800, 36, 400, 4), '#6b4228', { key: 'p1' }); cut(rect(944, 800, 36, 400, 4), '#6b4228', { key: 'p2' });
  cut(rect(136, 820, 808, 380, 0), '#2a1a12', { key: 'door', shadow: false });
  // shelves with paper houses and horses
  cut(rect(160, 960, 760, 16, 2), '#6b4228', { key: 'sh1', shadow: false }); cut(rect(160, 1130, 760, 16, 2), '#6b4228', { key: 'sh2', shadow: false });
  [[200, '#e8c25a'], [320, '#d4382c'], [440, '#7fb08a'], [800, '#e8c25a'], [680, '#d4382c']].forEach(([x, c], i) => {
    cut(rect(x, 870, 90, 90, 3), c, { key: 'h' + i, shadow: false, pat: pat.stripes('rgba(0,0,0,0.15)', 4, 14) });
    cut([[x - 10, 870], [x + 45, 830], [x + 100, 870]], REDD, { key: 'hr' + i, shadow: false });
  });
  [[230, '#f3a3bf'], [350, '#9ec5e8'], [470, '#e8c25a'], [610, '#d4382c'], [760, '#f3a3bf']].forEach(([x, c], i) => cut(rect(x, 1040, 70, 90, 3), c, { key: 'cl' + i, shadow: false }));
  lantern(180, 940, 1.0, 'lanL'); lantern(900, 940, 1.0, 'lanR');
  ground(1200, '#3a2e3a');
  cut(rect(-30, 1200, W + 60, 36, 0), '#5a4a50', { key: 'curb', shadow: false });
}
function car(x, y, s, o = {}) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ctx.save(); ctx.shadowColor = 'rgba(0,0,0,0.3)';
  cut(ellipsePts(0, 8, 330, 26, 0, 30), 'rgba(0,0,0,0.28)', { key: 'cshad', shadow: false, grain: false, shade: false });
  ctx.restore();
  cut([[-330, -40], [330, -40], [345, -120], [250, -150], [140, -165], [90, -260], [-150, -265], [-215, -165], [-330, -150], [-345, -100]], '#d4382c', { key: 'cbody', crayon: REDD, crAl: 0.5, line: PAL.ink, lw: 4 });
  cut([[-120, -170], [100, -170], [60, -245], [-135, -248]], '#bfe0ee', { key: 'cwin', shadow: false, line: PAL.ink, lw: 3 });
  ink([[-25, -170], [-25, -248]], { w: 8, color: REDD, key: 'cpil' });
  ink([[-330, -90], [330, -90]], { w: 5, color: REDD, key: 'cline' });
  [-210, 210].forEach((wx, i) => {
    cut(ellipsePts(wx, -20, 78, 78, 0, 28), '#2a2323', { key: 'wh' + i, line: PAL.ink });
    cut(ellipsePts(wx, -20, 36, 36, 0, 20), '#efe3c4', { key: 'hub' + i, shadow: false });
    for (let k = 0; k < 6; k++) { const a = k / 6 * TAU + (o.spin ?? 0); ink([[wx, -20], [wx + Math.cos(a) * 34, -20 + Math.sin(a) * 34]], { w: 3, color: '#8a7a6a', key: 'sp' + i + k }); }
  });
  const hl = o.light ?? 1;
  const g = ctx.createRadialGradient(350, -105, 4, 350, -105, 170); g.addColorStop(0, `rgba(255,226,140,${0.8 * hl})`); g.addColorStop(1, 'rgba(255,226,140,0)');
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(350, -105, 170, 0, TAU); ctx.fill();
  cut(ellipsePts(335, -105, 22, 22, 0, 18), '#fff0b0', { key: 'hlamp', shadow: false });
  cut(rect(-348, -110, 14, 36, 3), '#ff5a3a', { key: 'tail', shadow: false });
  ctx.restore();
}
function flame(x, y, s) {
  const f = 1 + Math.sin(TT * 31) * 0.12 + Math.sin(TT * 17) * 0.08;
  const g = ctx.createRadialGradient(x, y, 2, x, y, 120 * s); g.addColorStop(0, 'rgba(255,170,60,0.55)'); g.addColorStop(1, 'rgba(255,170,60,0)');
  ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, 120 * s, 0, TAU); ctx.fill();
  cut([[x - 18 * s, y], [x - 8 * s, y - 40 * s * f], [x, y - 70 * s * f], [x + 10 * s, y - 38 * s * f], [x + 18 * s, y]], '#ff9a2e', { key: 'fl', shadow: false, tear: 0.4 });
  cut([[x - 8 * s, y], [x, y - 36 * s * f], [x + 8 * s, y]], '#fff0a0', { key: 'fl2', shadow: false, tear: 0.2 });
}
function figure(x, y, s, o = {}) {   // villager: robe, khăn đóng, optional beard. (x,y) = feet
  const key = o.key ?? 'fg';
  ctx.save(); ctx.translate(x, y); ctx.rotate(o.rot ?? 0); ctx.scale(s, s);
  cut([[-90, 0], [90, 0], [62, -300], [-62, -300]], o.robe ?? '#5a3a24', { key: key + 'r', crayon: '#2a1a10', crAl: 0.3, line: PAL.ink, lw: 3 });
  cut(rect(-92, -150, 184, 26, 2), o.sash ?? '#c9a24a', { key: key + 's', shadow: false });
  cut(capsulePts(-62, -280, -92, -150, 40), o.robe ?? '#5a3a24', { key: key + 'a1', shadow: false });
  cut(capsulePts(62, -280, 92, -150, 40), o.robe ?? '#5a3a24', { key: key + 'a2', shadow: false });
  cut(ellipsePts(0, -350, 62, 70, 0, 28), PAL.skin1, { key: key + 'h', line: PAL.ink, lw: 3 });
  if (o.beard) cut([[-52, -330], [52, -330], [30, -230], [0, -205], [-30, -230]], '#f4f0e6', { key: key + 'b', shadow: false });
  cut(rect(-64, -430, 128, 56, 20), o.hat ?? '#1c1512', { key: key + 'k', shadow: false });
  if (!o.back) face(0, -345, 1.0, o.mood ?? 'smile');
  ctx.restore();
}
function sceneShop() {
  shopBack();
  const p = EZ.io(seg(TT, 0.0, 1.5)), x = lerp(-420, 540, p);
  ctx.save(); const z = 1 + 0.06 * seg(TT, 0, 6.4); ctx.translate(540, 1300); ctx.scale(z, z); ctx.translate(-540, -1300);
  car(x, 1390, 1.12, { spin: -x / 60 });
  ctx.restore();
  captionNow();
}
function sceneMatch() {
  shopBack();
  car(540, 1390, 1.12, { light: 0.8 });
  const u = EZ.o3(seg(TT, 6.4, 8.4)), hx = lerp(-200, 360, u), hy = lerp(1180, 1260, u);
  // dark vignette
  ctx.save(); const g = ctx.createRadialGradient(540, 960, 300, 540, 960, 1100); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(10,8,20,0.45)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
  hand(hx, hy, 1.0, 0.15, PAL.skin2, '#6a4a2c', { key: 'mh' });
  ink([[hx + 60, hy - 6], [hx + 190, hy - 22]], { w: 9, color: '#d9a85a', key: 'stick' });
  cut(ellipsePts(hx + 196, hy - 24, 12, 12, 0, 12), '#b8221a', { key: 'head', shadow: false });
  flame(hx + 210, hy - 36, 1.0);
  captionNow();
}
function sceneQ() {
  cut(rect(-30, -30, W + 60, H + 60, 0), '#3a2230', { key: 'qbg', tear: 0, shadow: false, shade: false });
  // car front close up
  cut([[-60, 1500], [800, 1500], [900, 1000], [780, 720], [-60, 700]], '#d4382c', { key: 'qb', crayon: REDD, crAl: 0.5, line: PAL.ink, lw: 5 });
  cut([[-60, 700], [780, 720], [640, 420], [-60, 420]], '#bfe0ee', { key: 'qw', shadow: false, line: PAL.ink, lw: 4 });
  cut(ellipsePts(780, 1050, 90, 90, 0, 24), '#fff0b0', { key: 'qh', line: PAL.ink, lw: 4 });
  const gl = ctx.createRadialGradient(780, 1050, 10, 780, 1050, 330); gl.addColorStop(0, 'rgba(255,226,140,0.6)'); gl.addColorStop(1, 'rgba(255,226,140,0)'); ctx.fillStyle = gl; ctx.beginPath(); ctx.arc(780, 1050, 330, 0, TAU); ctx.fill();
  hand(1100 - 220 * EZ.o3(seg(TT, 8.65, 9.2)), 980, 1.0, Math.PI - 0.15, PAL.skin2, '#6a4a2c', { key: 'qhd' });
  ink([[860, 975], [1010, 960]], { w: 9, color: '#d9a85a', key: 'qs' });
  flame(850, 965, 0.9);
  const k = popS(8.9), bob = Math.sin(TT * 3) * 10;
  ctx.save(); ctx.translate(540, 470 + bob); ctx.scale(k, k);
  cut(ellipsePts(0, 0, 230, 230, 0, 40), 'rgba(255,210,122,0.20)', { key: 'qg', shadow: false, grain: false, shade: false });
  const sz = 420; ctx.font = `800 ${sz}px ${HAND}`; ctx.fillStyle = '#ffd24a'; ctx.strokeStyle = PAL.ink; ctx.lineWidth = 14; ctx.lineJoin = 'round'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.strokeText('?', 0, 0); ctx.fillText('?', 0, 0);
  ctx.restore();
  captionNow();
}
function bubbleBG() {
  cut(rect(-30, -30, W + 60, H + 60, 0), NAVY2, { key: 'bbo', tear: 0, shadow: false, shade: false });
  const p = EZ.o3(seg(TT, 11.45, 11.95)), q = 1 - EZ.i2(seg(TT, 28, 28.3));
  cut(ellipsePts(540, 900, 540 * Math.max(p, 0.2), 740 * Math.max(p, 0.2), 0, 48), '#ecdcb0', { key: 'bub', tear: 3, amt: 2.5, line: '#5a3a24', lw: 6, crayon: '#cdb27a', crAl: 0.3 });
}
function sceneMaker() {
  bubbleBG();
  cut(rect(110, 1290, 860, 20, 0), '#a8884f', { key: 'bfl', shadow: false, tear: 0.3 });
  // door with empty street
  cut(rect(690, 620, 250, 520, 4), '#d9c7a0', { key: 'bdoor', line: PAL.ink, lw: 4 });
  cut([[700, 1140], [930, 1140], [880, 760], [750, 760]], '#c9b890', { key: 'bst', shadow: false });
  // table + stacks
  cut(rect(130, 1050, 640, 40, 4), '#8a5a35', { key: 'tbl', crayon: '#4a2c1b' });
  [[170, 1290], [690, 1290]].forEach(([x, y], i) => cut(rect(x, 1090, 36, 200, 2), '#6b4228', { key: 'tl' + i, shadow: false }));
  const cols = ['#f3e9cf', '#d4382c', '#e0a93a', '#f3e9cf', '#a32a22'];
  cols.forEach((c, i) => { const k = EZ.o3(seg(TT, 11.9 + i * 0.15, 12.5 + i * 0.15)); for (let n = 0; n < 7; n++) { const hh = 22 * k; cut(rect(165 + i * 118 + (n % 2) * 4, 1050 - (n + 1) * 22 * k, 100, hh, 2), n % 2 ? c : '#f3e9cf', { key: 'pp' + i + n, shadow: false, tear: 0.5 }); } });
  const sag = Math.sin(TT * 2) * 3;
  figure(440, 1090, 1.15, { robe: '#2c3f66', beard: true, mood: TT > 13.4 ? 'sad' : 'smile', key: 'old', rot: sag * 0.003 });
  ctx.save(); const sx = 360, sy = 600; ctx.restore();
  captionNow();
}
function paperSheets(x0, y0, t0, t1, n) {
  const R = RNG('sh');
  for (let i = 0; i < n; i++) { const u = seg(TT, t0 + i * 0.22, t0 + i * 0.22 + 1.6); if (u <= 0 || u >= 1) continue;
    const px = x0 + R.n(60) + Math.sin(u * 5 + i) * 45, py = y0 - u * 520, a = u * 4 + i;
    ctx.save(); ctx.translate(px, py); ctx.rotate(a); ctx.scale(1 - u * 0.5, 1 - u * 0.5); cut(rect(-26, -18, 52, 36, 2), i % 2 ? '#f3e9cf' : '#e8c25a', { key: 'sf' + i, shadow: false, tear: 0.4 }); ctx.restore(); }
}
function coffin(up) {
  cut([[260, 1100], [820, 1100], [850, 1380], [230, 1380]], '#7a4a2a', { key: 'cb', crayon: '#3a2417', crAl: 0.4, line: PAL.ink, lw: 4 });
  const th = up * 1.5, px = 640, py = 1110;
  ctx.save(); ctx.translate(px, py); ctx.rotate(th);
  cut(capsulePts(-300, 0, 0, 0, 110), '#e6edf3', { key: 'sb', line: PAL.ink, lw: 3 });
  ctx.restore();
  const hx = px - 372 * Math.cos(th), hy = py - 372 * Math.sin(th);
  cut(ellipsePts(hx, hy, 72, 78, 0, 26), PAL.skin1, { key: 'sh', line: PAL.ink, lw: 3 });
  cut(rect(hx - 70, hy - 98, 140, 46, 16), '#1c1512', { key: 'sk', shadow: false });
  const peek = TT > 17.6 && TT < 17.95;
  face(hx, hy + 6, 1.0, up > 0.05 ? 'happy' : (peek ? 'wow' : 'focus'));
  cut([[240, 1210], [840, 1210], [870, 1400], [210, 1400]], '#8a5a35', { key: 'cf', crayon: '#3a2417', crAl: 0.4, line: PAL.ink, lw: 4 });
}
function brazier(x, y) {
  cut([[x - 90, y - 70], [x + 90, y - 70], [x + 60, y], [x - 60, y]], '#2a211c', { key: 'bz', line: PAL.ink, lw: 3 });
  cut(ellipsePts(x, y - 70, 90, 20, 0, 22), '#4a3a30', { key: 'bzt', shadow: false });
  flame(x, y - 80, 1.5);
}
function sceneCoffin() {
  bubbleBG();
  cut(rect(110, 1380, 860, 20, 0), '#a8884f', { key: 'bfl2', shadow: false, tear: 0.3 });
  figure(150, 1420, 0.8, { robe: '#efe8d6', sash: '#efe8d6', key: 'm1', mood: 'sad', rot: 0.04 });
  figure(930, 1420, 0.8, { robe: '#efe8d6', sash: '#efe8d6', key: 'm2', mood: 'sad', rot: -0.04, hat: '#efe8d6' });
  coffin(0);
  brazier(540, 1530); paperSheets(540, 1440, 15.0, 19.1, 16);
  captionNow();
}
function sceneWake() {
  bubbleBG();
  cut(rect(110, 1380, 860, 20, 0), '#a8884f', { key: 'bfl3', shadow: false, tear: 0.3 });
  const up = EZ.o3(seg(TT, 19.3, 20.2)), jump = EZ.o2(seg(TT, 19.8, 20.3));
  figure(150 - jump * 30, 1420, 0.8, { robe: '#efe8d6', sash: '#efe8d6', key: 'm1', mood: 'wow', rot: 0.04 - jump * 0.2 });
  figure(930 + jump * 30, 1420, 0.8, { robe: '#efe8d6', sash: '#efe8d6', key: 'm2', mood: 'wow', rot: -0.04 + jump * 0.2, hat: '#efe8d6' });
  coffin(Math.max(up, 0.011));
  brazier(540, 1530);
  for (let i = 0; i < 14; i++) { const u = seg(TT, 20.0 + i * 0.17, 20.0 + i * 0.17 + 2.2); if (u <= 0 || u >= 1) continue;
    const px = 540 + Math.sin(u * 6 + i) * 120 - u * 40, py = 1440 - u * 900, sx = Math.cos(u * 14 + i);
    ctx.save(); ctx.translate(px, py); ctx.scale(Math.max(0.15, Math.abs(sx)) * (1 - u * 0.3), 1 - u * 0.3);
    cut(ellipsePts(0, 0, 34, 34, 0, 18), GOLD, { key: 'cn' + i, crayon: '#a8761c', crAl: 0.5, line: '#7a5410', lw: 3, shadow: false }); cut(rect(-8, -8, 16, 16, 1), '#a8761c', { key: 'cnh' + i, shadow: false }); ctx.restore(); }
  captionNow();
}
function sceneStamp() {
  shopBack();
  car(540, 1390, 1.12, { light: 0.7 });
  const k = popS(24.3);
  if (k > 0) { ctx.save(); ctx.translate(470, 250); ctx.rotate(-0.16); ctx.scale(k * (1 + (1 - Math.min(k, 1)) * 2), k * (1 + (1 - Math.min(k, 1)) * 2));
    cut(rect(-360, -110, 720, 220, 6), 'rgba(212,56,44,0.16)', { key: 'stb', shadow: false, line: REDC, lw: 14, tear: 1.5 });
    const w = handW('CHUYỆN KỂ', 112, 800); handText('CHUYỆN KỂ', -w / 2, 38, 112, REDC, { weight: 800, key: 'stt' }); ctx.restore(); }
  if (TT > 25.6) tag('không phải sử', 540, 470, 66, { rot: 0.03, s: popS(25.6), fill: PAL.paper });
  const fade = seg(TT, 27.5, 28.3); if (fade > 0) { ctx.fillStyle = `rgba(20,16,30,${fade})`; ctx.fillRect(0, 0, W, H); }
  captionNow();
}
