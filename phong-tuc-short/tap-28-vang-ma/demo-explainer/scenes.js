// Demo Tập 28 hướng B "Chiếc xe hơi giấy" (câu 1–7) dựng bằng engine explainer-video.
// Một bộ cảnh, ba "da" phong cách: teded (giấy cắt), vintage (cắt dán cổ), noir (hồ sơ tối).
import { ExplainerStage } from "/core/runtime/stage.js";
import { noise2D, createRng, lerp, clamp, Easing, withAlpha } from "/core/runtime/motion.js";

const SKINS = {
  teded: {
    name: "TED-Ed giấy cắt",
    jit: 3.4, shadow: { dx: 9, dy: 13, color: "rgba(39,40,73,.26)" }, sticker: 0, line: null,
    grain: 0.05, grid: false, vignette: 0,
    font: "'DejaVu Serif', Georgia, serif", mono: false,
    cap: { bg: "rgba(251,243,227,.94)", color: "#272849", accent: "#D76343", weight: 700 },
    K: { bg: "#A5AF9D", ground: "#5C6D45", wall: "#F4AC9C", wall2: "#D76343", awn1: "#D76343", awn2: "#FBE9D0",
      red: "#D9473A", redD: "#A93228", glass: "#B5DAE3", wheel: "#272849", hub: "#DACD7E", wood: "#B9794A", woodD: "#8A5532",
      skin: "#F2C6A0", skinD: "#D9A07A", white: "#F7F0E0", cloth1: "#5FB7A5", cloth2: "#272849", gold: "#F3AF45",
      flame1: "#F3AF45", flame2: "#D76343", bubble: "#FBF3E3", ink: "#272849", accent: "#D76343", sun: "#F3AF45", cloud: "#EFE7D2" },
  },
  vintage: {
    name: "Cắt dán cổ",
    jit: 2, shadow: { dx: 6, dy: 9, color: "rgba(8,7,8,.38)" }, sticker: 9, line: null,
    grain: 0.1, grid: false, vignette: 0.18,
    font: "'DejaVu Sans', 'Chalkboard SE', 'Comic Sans MS', sans-serif", mono: false,
    cap: { bg: "rgba(254,254,254,.95)", color: "#080708", accent: "#F74F0E", weight: 700 },
    K: { bg: "#CE9E54", ground: "#8A6F42", wall: "#FAD8B9", wall2: "#C29089", awn1: "#8C4845", awn2: "#FAD8B9",
      red: "#F74F0E", redD: "#8C4845", glass: "#C8ACDD", wheel: "#080708", hub: "#FEFEFE", wood: "#60493B", woodD: "#49332E",
      skin: "#FAD8B9", skinD: "#C29089", white: "#FEFEFE", cloth1: "#8C4845", cloth2: "#60493B", gold: "#F4C95D",
      flame1: "#F4C95D", flame2: "#F74F0E", bubble: "#FEFEFE", ink: "#080708", accent: "#F74F0E", sun: "#FAD8B9", cloud: "#FEFEFE" },
  },
  noir: {
    name: "Hồ sơ tối",
    jit: 0, shadow: { dx: 0, dy: 10, color: "rgba(0,0,0,.55)" }, sticker: 0, line: { w: 2.5, c: "rgba(20,21,26,.85)" },
    grain: 0.09, grid: true, vignette: 0.55,
    font: "'DejaVu Sans Condensed', 'DejaVu Sans', sans-serif", mono: false,
    cap: { bg: "rgba(8,8,10,.9)", color: "#E6E0D0", accent: "#B3261E", weight: 600 },
    K: { bg: "#0E0F12", ground: "#17181D", wall: "#2A2C33", wall2: "#1E2025", awn1: "#B3261E", awn2: "#CFC9B8",
      red: "#B3261E", redD: "#7E1A15", glass: "#3A3F4A", wheel: "#050506", hub: "#6B6F78", wood: "#5A554C", woodD: "#2E2B27",
      skin: "#B9B2A4", skinD: "#8F887B", white: "#D9D3C3", cloth1: "#3C4048", cloth2: "#22252B", gold: "#C9B27A",
      flame1: "#E8A33A", flame2: "#B3261E", bubble: "#D9D3C3", ink: "#14151A", accent: "#B3261E", sun: "#2A2C33", cloud: "#1B1D22" },
  },
};

const BOUNDS = [0, 6.4, 8.65, 11.45, 14.55, 19.1, 24.0, 28.3];
const DUR = 28.3;
const ease = Easing.easeOutCubic;
const prog = (t, a, b) => clamp((t - a) / (b - a), 0, 1);
const ping = (t) => Math.sin(t * 6.2832);

export async function run(skinId) {
  const skin = SKINS[skinId];
  const K = skin.K;
  const asr = await (await fetch("./asr.json")).json();
  // Gom từ thành cụm phụ đề (tối đa 6 từ, ngắt ở dấu câu), chỉ lấy câu 1–7.
  const LEAD = 0.5, LIMIT = 27.6;
  const cues = [];
  let buf = [];
  const flush = () => {
    if (!buf.length) return;
    cues.push({ start: buf[0][0] + LEAD - 0.04, end: buf[buf.length - 1][1] + LEAD + 0.12, text: buf.map((w) => w[2]).join(" ") });
    buf = [];
  };
  // Nhận dạng giọng nghe nhầm vài từ: lấy chữ đúng của lời kể (theo mốc giây).
  const FIX = { 14.46: "bèn", 20.82: "trần", 22.06: "cõi" };
  for (const w of asr) {
    if (FIX[w[0]]) w[2] = FIX[w[0]];
    if (w[0] + LEAD > LIMIT) break;
    buf.push(w);
    if (buf.length >= 6 || /[.?!,]$/.test(w[2])) flush();
  }
  flush();
  for (let i = 0; i < cues.length - 1; i++) cues[i].end = Math.min(cues[i].end, cues[i + 1].start);

  const st = new ExplainerStage({ id: "tap28-" + skinId, title: "Chiếc xe hơi giấy · " + skin.name, duration: DUR, fps: 30, bg: K.bg });
  const c = st.ctx;
  const W = st.W, H = st.H;

  // ---------- hạt giấy ----------
  const grainTile = document.createElement("canvas");
  grainTile.width = grainTile.height = 512;
  {
    const g = grainTile.getContext("2d"), rng = createRng("grain" + skinId);
    const im = g.createImageData(512, 512);
    for (let i = 0; i < im.data.length; i += 4) {
      const v = rng() < 0.5 ? 20 : 240;
      im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = rng() * 70;
    }
    g.putImageData(im, 0, 0);
  }

  // ---------- mảnh giấy ----------
  function path(p) { c.beginPath(); p.forEach(([x, y], i) => (i ? c.lineTo(x, y) : c.moveTo(x, y))); c.closePath(); }
  function jitter(p, amt, seed) {
    if (!amt) return p;
    return p.map(([x, y], i) => [x + noise2D(x * 0.021 + i * 0.7, y * 0.017, seed) * amt, y + noise2D(x * 0.019, y * 0.023 + i * 0.5, seed + 9) * amt]);
  }
  function piece(p, fill, o = {}) {
    const q = jitter(p, o.j ?? skin.jit, o.seed ?? 3);
    if (!o.flat && skin.shadow) {
      c.save(); c.translate(skin.shadow.dx, skin.shadow.dy); path(q); c.fillStyle = skin.shadow.color; c.fill(); c.restore();
    }
    if (skin.sticker && !o.flat) { path(q); c.lineJoin = "round"; c.lineWidth = skin.sticker; c.strokeStyle = K.white; c.stroke(); }
    path(q); c.fillStyle = fill; c.fill();
    if (skin.line && !o.noLine) { c.lineJoin = "round"; c.lineWidth = skin.line.w; c.strokeStyle = skin.line.c; c.stroke(); }
  }
  const rr = (x, y, w, h, r = 12, n = 5) => {
    const p = [];
    const arc = (cx, cy, a0) => { for (let i = 0; i <= n; i++) { const a = a0 + (i / n) * Math.PI / 2; p.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]); } };
    arc(x + w - r, y + r, -Math.PI / 2); arc(x + w - r, y + h - r, 0); arc(x + r, y + h - r, Math.PI / 2); arc(x + r, y + r, Math.PI);
    return p;
  };
  const ell = (cx, cy, rx, ry = rx, n = 30) => Array.from({ length: n }, (_, i) => [cx + Math.cos((i / n) * 6.2832) * rx, cy + Math.sin((i / n) * 6.2832) * ry]);
  const rect = (x, y, w, h, fill, o) => piece(rr(x, y, w, h, o?.r ?? 8), fill, o);
  const disc = (cx, cy, r, fill, o) => piece(ell(cx, cy, r), fill, o);
  const poly = (pts, fill, o) => piece(pts, fill, o);

  // ---------- vật thể ----------
  function car(x, y, s, t, glow = true) {
    c.save(); c.translate(x, y); c.scale(s, s);
    if (glow) {
      const g = c.createRadialGradient(262, -90, 4, 262, -90, 150);
      const fl = 0.55 + noise2D(t * 7, 2, 4) * 0.12;
      g.addColorStop(0, withAlpha(K.gold, fl)); g.addColorStop(1, withAlpha(K.gold, 0));
      c.fillStyle = g; c.beginPath(); c.arc(262, -90, 150, 0, 6.2832); c.fill();
    }
    poly([[-270, -62], [270, -62], [270, -48], [-270, -48]], K.redD, { flat: true, noLine: true });
    rect(-262, -138, 524, 92, K.red, { r: 26, seed: 11 });
    poly([[-130, -136], [-86, -224], [96, -224], [176, -136]], K.red, { seed: 12 });
    poly([[-100, -142], [-66, -208], [-6, -208], [-6, -142]], K.glass, { flat: true, seed: 13 });
    poly([[16, -142], [16, -208], [86, -208], [138, -142]], K.glass, { flat: true, seed: 14 });
    rect(-4, -150, 8, 84, K.redD, { flat: true, r: 3 });
    rect(-262, -104, 18, 34, K.redD, { flat: true, r: 5 });
    disc(252, -92, 19, K.gold, { flat: true, j: 0 });
    for (const wx of [-152, 156]) { disc(wx, -26, 50, K.wheel, { seed: wx }); disc(wx, -26, 22, K.hub, { flat: true, j: 0 }); }
    c.restore();
  }
  function person(x, y, s, o = {}) {
    c.save(); c.translate(x, y); c.scale(s * (o.flip ? -1 : 1), s);
    if (o.lean) c.rotate(o.lean);
    poly([[-46, 0], [-34, -98], [34, -98], [46, 0]], o.body || K.cloth1, { seed: 21 });
    rect(-62, -92, 26, 70, o.body || K.cloth1, { flat: true, r: 12 });
    rect(36, -92, 26, 70, o.body || K.cloth1, { flat: true, r: 12 });
    disc(0, -132, 34, K.skin, { seed: 22 });
    poly([[-37, -140], [-30, -176], [30, -176], [37, -140], [0, -152]], o.hair || K.ink, { flat: true, seed: 23 });
    if (o.beard) poly([[-26, -120], [0, -84], [26, -120], [0, -108]], K.white, { flat: true, seed: 24 });
    c.restore();
  }
  function flame(x, y, s, t, seed = 1) {
    const f = 1 + noise2D(t * 9, seed, 5) * 0.18;
    c.save(); c.translate(x, y); c.scale(s, s * f);
    poly([[0, -92], [30, -34], [20, 0], [-20, 0], [-30, -34]], K.flame2, { flat: true, j: 0 });
    poly([[0, -60], [16, -24], [10, 0], [-10, 0], [-16, -24]], K.flame1, { flat: true, j: 0 });
    c.restore();
  }
  function bubble(cx, cy, r, a = 1) {
    c.save(); c.globalAlpha *= a;
    const blobs = [[0, 0, r], [-r * 0.62, r * 0.16, r * 0.55], [r * 0.6, r * 0.2, r * 0.56], [-r * 0.28, -r * 0.5, r * 0.5], [r * 0.3, -r * 0.46, r * 0.52]];
    for (const [dx, dy, rad] of blobs) disc(cx + dx, cy + dy, rad, K.bubble, { j: 0, noLine: true });
    for (const [dx, dy, rad] of blobs) disc(cx + dx, cy + dy, rad - 3, K.bubble, { flat: true, j: 0, noLine: true });
    disc(cx - r * 0.2, cy + r * 1.05, r * 0.12, K.bubble, { j: 0, noLine: true });
    disc(cx - r * 0.08, cy + r * 1.24, r * 0.07, K.bubble, { j: 0, noLine: true });
    c.restore();
  }
  function pill(text, x, y, fill, color, size = 44) {
    c.save(); c.font = `800 ${size}px ${skin.font}`;
    const w = c.measureText(text).width + 64;
    c.restore();
    rect(x - w / 2, y - size * 0.95, w, size * 1.7, fill, { r: size * 0.8, seed: 31 });
    st.drawText(text, x, y, { size, weight: 800, color, align: "center", baseline: "middle", family: skin.font, maxWidth: w - 24, role: "label" });
  }

  // ---------- nền ----------
  function backdrop(t) {
    c.fillStyle = K.bg; c.fillRect(-600, -600, W + 1200, H + 1200);
    if (skin.grid) {
      c.strokeStyle = "rgba(230,224,208,.06)"; c.lineWidth = 2;
      for (let x = -540; x <= W + 540; x += 90) { c.beginPath(); c.moveTo(x, -600); c.lineTo(x, H + 600); c.stroke(); }
      for (let y = -540; y <= H + 540; y += 90) { c.beginPath(); c.moveTo(-600, y); c.lineTo(W + 600, y); c.stroke(); }
    } else {
      disc(870, 215, 118, K.sun, { j: 2, seed: 5 });
      poly([[80, 330], [160, 290], [300, 288], [350, 330]], K.cloud, { seed: 6 });
      poly([[640, 200], [720, 170], [820, 172], [850, 205]], K.cloud, { seed: 7 });
    }
    rect(-600, 1190, W + 1200, H, K.ground, { r: 0, flat: true });
    // dải đường
    rect(-600, 1190, W + 1200, 18, withAlpha(K.ink, 0.25), { r: 0, flat: true });
  }

  function shop(t, dx = 0) {
    c.save(); c.translate(dx, 0);
    rect(90, 420, 900, 770, K.wall, { r: 6, seed: 41 });
    rect(150, 690, 400, 410, K.wall2, { r: 10, seed: 42 });
    // đồ mã nhỏ trong cửa kính
    const colors = [K.red, K.gold, K.awn1, K.awn2];
    for (let i = 0; i < 4; i++) {
      const bx = 190 + i * 88;
      rect(bx, 960 - (i % 2) * 40, 62, 90 + (i % 2) * 40, colors[i], { flat: true, r: 6, seed: 50 + i });
      poly([[bx - 6, 960 - (i % 2) * 40], [bx + 31, 920 - (i % 2) * 40], [bx + 68, 960 - (i % 2) * 40]], K.woodD, { flat: true, seed: 60 + i });
    }
    rect(640, 690, 280, 500, K.woodD, { r: 8, seed: 43 });
    disc(880, 950, 12, K.gold, { flat: true, j: 0 });
    // mái hiên sọc
    for (let i = 0; i < 9; i++) {
      const sx = 70 + i * 102;
      poly([[sx, 380], [sx + 102, 380], [sx + 102, 470], [sx + 51, 510], [sx, 470]], i % 2 ? K.awn2 : K.awn1, { seed: 70 + i });
    }
    rect(310, 236, 460, 118, K.wood, { r: 14, seed: 44 });
    st.drawText("TIỆM ĐỒ MÃ", 540, 295, { size: 62, weight: 800, color: K.white, align: "center", baseline: "middle", family: skin.font, maxWidth: 400, role: "label" });
    c.restore();
  }

  // ---------- cảnh ----------
  function camAt(t) {
    if (t < BOUNDS[1]) { const q = prog(t, 0, 6.4); return { x: lerp(0, 40, q), y: lerp(0, -30, q), zoom: 1 + q * 0.07 }; }
    if (t < BOUNDS[2]) { const q = prog(t, 6.4, 8.65); return { x: lerp(40, 160, q), y: lerp(-30, 10, q), zoom: 1.07 + q * 0.12 }; }
    if (t < BOUNDS[3]) { const q = prog(t, 8.65, 11.45); return { x: 160, y: 10, zoom: 1.19 - q * 0.05 }; }
    const k = prog(t, BOUNDS[3], BOUNDS[7]);
    return { x: 0, y: 0, zoom: 1 + Math.sin(k * 3.14) * 0.02 };
  }

  function sceneA(t) { // 0 – 6.4: xe hơi giấy trước cửa tiệm
    const p = prog(t, 0, 1.4), q = prog(t, 0, 6.4);
    shop(t);
    const cx = lerp(1380, 590, ease(p));
    car(cx, 1180, 1.42, t);
  }

  function sceneB(t) { // 6.4 – 8.65: tay cầm que diêm lại gần
    const q = prog(t, 6.4, 8.65), p = ease(prog(t, 6.4, 8.4));
    shop(t);
    car(590, 1180, 1.42, t);
    const hx = lerp(1380, 880, p), hy = lerp(980, 1010, p);
    c.save(); c.translate(hx, hy);
    poly([[40, -52], [620, -70], [620, 70], [40, 56]], K.cloth2, { seed: 81 });
    disc(24, 0, 56, K.skin, { seed: 82 });
    poly([[-30, -34], [-70, -50], [-92, -26], [-52, -4]], K.skin, { seed: 83 });
    rect(-130, -14, 130, 11, K.wood, { flat: true, r: 5 });
    disc(-132, -8, 12, K.red, { flat: true, j: 0 });
    flame(-146, -14, 0.5, t, 3);
    c.restore();
  }

  function sceneC(t) { // 8.65 – 11.45: que diêm dừng, dấu hỏi
    const q = prog(t, 8.65, 11.45);
    shop(t);
    car(590, 1180, 1.42, t);
    const hx = 760 + Math.sin(t * 5) * 3;
    c.save(); c.translate(hx, 1018);
    poly([[40, -52], [620, -70], [620, 70], [40, 56]], K.cloth2, { seed: 81 });
    disc(24, 0, 56, K.skin, { seed: 82 });
    poly([[-30, -34], [-70, -50], [-92, -26], [-52, -4]], K.skin, { seed: 83 });
    rect(-130, -14, 130, 11, K.wood, { flat: true, r: 5 });
    disc(-132, -8, 12, K.red, { flat: true, j: 0 });
    flame(-146, -14, 0.5, t, 3);
    c.restore();
    const b = ease(prog(t, 8.9, 9.5));
    const bounce = Math.sin(clamp((t - 8.9) / 0.9, 0, 1) * Math.PI) * -26;
    c.save(); c.translate(540, 560 + bounce); c.scale(0.4 + b * 0.6, 0.4 + b * 0.6);
    disc(0, 0, 190, K.bubble, { seed: 91 });
    c.restore();
    st.drawText("?", 540, 560 + bounce, { size: 300 * (0.4 + b * 0.6), weight: 900, color: K.accent, align: "center", baseline: "middle", family: skin.font, role: "label" });
  }

  // ----- các cảnh trong bong bóng "chuyện kể" -----
  function bubbleFrame(t, a0, out = 1) {
    const grow = ease(prog(t, a0, a0 + 0.55));
    c.save(); c.translate(540, 700); c.scale(0.6 + grow * 0.4, 0.6 + grow * 0.4); c.translate(-540, -700);
    c.globalAlpha *= grow * out;
    bubble(540, 700, 430);
    c.restore();
    return grow * out;
  }
  function smallCar(t) { car(540, 1330, 0.78, t, false); }

  function inner(t, a0, draw, out = 1) {
    const g = ease(prog(t, a0, a0 + 0.55)) * out;
    c.save(); c.globalAlpha *= g; c.translate(0, (1 - g) * 30);
    draw();
    c.restore();
  }

  function stall(t) { // câu 4: ông thợ giấy bên chồng giấy ế
    const bob = Math.sin(t * 2.2) * 3;
    person(540, 790 + bob, 1.45, { body: K.cloth2, hair: K.ink, beard: true });
    rect(240, 760, 600, 70, K.wood, { r: 10, seed: 101 });
    rect(280, 826, 26, 150, K.woodD, { flat: true, r: 6 });
    rect(776, 826, 26, 150, K.woodD, { flat: true, r: 6 });
    const stacks = [[300, 5, K.awn2], [400, 7, K.red], [500, 9, K.gold], [600, 6, K.awn2], [700, 8, K.awn1]];
    stacks.forEach(([x, n, col], i) => {
      const grow = ease(prog(t, 11.8 + i * 0.14, 12.3 + i * 0.14));
      for (let k = 0; k < Math.round(n * grow); k++) rect(x, 750 - k * 16, 84, 14, k % 2 ? col : K.awn2, { flat: true, r: 4, seed: 110 + k });
    });
    pill("CHUYỆN KỂ", 540, 500, K.accent, "#FFFFFF", 40);
  }

  function coffin(t, up = 0) { // câu 5–6
    poly([[300, 860], [780, 860], [756, 1000], [324, 1000]], K.wood, { seed: 121 });
    poly([[300, 860], [780, 860], [788, 840], [292, 840]], K.woodD, { flat: true, seed: 122 });
    // người nằm (up=0) rồi ngồi dậy (up=1): nội suy hai hình
    const L = [[414, 790], [744, 790], [744, 856], [414, 856]], S = [[404, 690], [484, 690], [484, 856], [404, 856]];
    const lerpPts = (a, b, k) => a.map((p, i) => [lerp(p[0], b[i][0], k), lerp(p[1], b[i][1], k)]);
    poly(lerpPts(L, S, up), K.cloth1, { seed: 123 });
    const hx = lerp(392, 444, up), hy = lerp(826, 640, up);
    disc(hx, hy, 42, K.skin, { seed: 124 });
    poly([[hx - 40, hy - 8], [hx - 30, hy - 42], [hx + 32, hy - 42], [hx + 42, hy - 8]], K.ink, { flat: true, seed: 125 });
    if (up > 0.6) { // hai tay giơ lên
      const a = clamp((up - 0.6) / 0.4, 0, 1);
      c.save(); c.globalAlpha *= a;
      rect(370, 700, 26, 100, K.cloth1, { flat: true, r: 10 }); rect(492, 700, 26, 100, K.cloth1, { flat: true, r: 10 });
      c.restore();
    }
    // nắp hòm lệch (chỉ che phần chân)
    poly([[560, 860], [800, 866], [800, 826], [570, 818]], K.woodD, { seed: 126 });
    const shock = up * -0.18;
    person(870, 1010, 1.05, { body: K.awn1, flip: true, lean: shock });
    person(210, 1010, 1.05, { body: K.cloth2, lean: -shock });
    poly([[560, 1010], [680, 1010], [660, 1056], [580, 1056]], K.wheel, { seed: 127 });
    flame(620, 1006, 0.8, t, 7);
  }

  function sheets(t, t0, coins) { // giấy bay lên
    const rng = createRng("sheets");
    for (let i = 0; i < 14; i++) {
      const t1 = t0 + i * 0.17;
      const u = prog(t, t1, t1 + 1.6);
      if (u <= 0 || u >= 1) continue;
      const x0 = 590 + rng() * 60, x = x0 + Math.sin(u * 5 + i) * 70 + (rng() - 0.5) * 220 * u;
      const y = 990 - u * 560 - (rng() * 40);
      const a = Math.min(1, u * 5) * Math.min(1, (1 - u) * 4);
      c.save(); c.globalAlpha *= a; c.translate(x, y); c.rotate(u * 3 + i);
      if (coins && u > 0.4) {
        disc(0, 0, 30, K.gold, { flat: true, j: 0 }); disc(0, 0, 17, withAlpha("#FFFFFF", 0.35), { flat: true, j: 0, noLine: true });
      } else rect(-24, -17, 48, 34, K.awn2, { flat: true, r: 4 });
      c.restore();
    }
  }

  function render(t) {
    // chọn cảnh
    let idx = BOUNDS.findIndex((b, i) => t >= b && t < BOUNDS[i + 1]);
    if (idx < 0) idx = 6;
    backdrop(t);
    if (idx <= 2) {
      [sceneA, sceneB, sceneC][idx](t);
    } else {
      // từ câu 4: bong bóng chuyện kể trên xe nhỏ
      const out = idx === 6 ? 1 - ease(prog(t, 27.45, 28.15)) : 1;
      smallCar(t);
      bubbleFrame(t, 11.45, out);
      if (idx === 3) inner(t, 11.7, () => { c.save(); c.translate(540, 800); c.scale(1.3, 1.3); c.translate(-540, -830); stall(t); c.restore(); });
      if (idx === 4) inner(t, 14.6, () => { c.save(); c.translate(0, -210); coffin(t, 0); sheets(t, 16.6, false); c.restore(); });
      if (idx === 5) {
        const up = ease(prog(t, 19.3, 20.2));
        inner(t, 19.1, () => { c.save(); c.translate(0, -210); coffin(t, up); sheets(t, 19.5, true); c.restore(); }, 1);
      }
      if (idx === 6) {
        const o = out;
        c.save(); c.globalAlpha *= o;
        c.translate(0, -210); coffin(t, 1);
        c.restore();
        // con dấu "CHUYỆN KỂ"
        const s = prog(t, 24.3, 24.75), pop = s < 1 ? 2.6 - 1.6 * ease(s) : 1 + Math.sin((t - 24.75) * 3) * 0.01;
        c.save(); c.globalAlpha *= clamp(s * 4, 0, 1) * out; c.translate(540, 560); c.rotate(-0.2); c.scale(pop, pop);
        rect(-310, -92, 620, 184, withAlpha(K.accent, 0.12), { r: 20, flat: true, noLine: true });
        c.lineWidth = 12; c.strokeStyle = K.accent; c.strokeRect(-310, -92, 620, 184);
        c.restore();
        st.drawText("CHUYỆN KỂ", 540, 560, { size: 92, weight: 900, color: K.accent, align: "center", baseline: "middle", family: skin.font, alpha: clamp(s * 4, 0, 1) * out, maxWidth: 560, role: "label" });
        if (t > 25.9) pill("KHÔNG PHẢI SỬ", 540, 1130, K.ink, K.white, 46);
      }
    }
  }

  function overlay(t) {
    if (skin.vignette) {
      const g = c.createRadialGradient(W / 2, H * 0.48, H * 0.25, W / 2, H * 0.48, H * 0.75);
      g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(1, `rgba(0,0,0,${skin.vignette})`);
      c.fillStyle = g; c.fillRect(0, 0, W, H);
    }
    if (skin.grain) {
      c.save(); c.globalAlpha = skin.grain;
      const ox = Math.floor(noise2D(t * 12, 1, 8) * 250 + 250), oy = Math.floor(noise2D(2, t * 12, 9) * 250 + 250);
      for (let x = -ox; x < W; x += 512) for (let y = -oy; y < H; y += 512) c.drawImage(grainTile, x, y);
      c.restore();
    }
    if (skinId === "noir") {
      st.drawText("HỒ SƠ 28 · VÀNG MÃ", 72, 120, { size: 28, weight: 700, color: "#CFC9B8", family: skin.font, role: "label", alpha: 0.9 });
      rect(72, 138, 150, 8, K.accent, { flat: true, r: 2, noLine: true });
    }
  }

  function caption(t) {
    const cue = cues.find((q) => t >= q.start && t < q.end);
    if (!cue) return;
    const a = Math.min(ease((t - cue.start) / 0.14), clamp((cue.end - t) / 0.1, 0, 1));
    const size = 48, y = 1480;
    c.save(); c.font = `${skin.cap.weight} ${size}px ${skin.font}`;
    const w = Math.min(st.safe.w - 20, c.measureText(cue.text).width + 70);
    c.restore();
    c.save(); c.globalAlpha = a;
    path(rr(W / 2 - w / 2, y - size * 1.0, w, size * 1.9, 26));
    c.fillStyle = skin.cap.bg; c.fill();
    c.lineWidth = 3; c.strokeStyle = withAlpha(skin.cap.accent, 0.7); c.stroke();
    c.restore();
    st.drawText(cue.text, W / 2, y + size * 0.0, { size, weight: skin.cap.weight, color: skin.cap.color, align: "center", baseline: "middle", family: skin.font, alpha: a, maxWidth: w - 40, role: "caption" });
  }

  st.start((t) => {
    st.useCamera({ ...camAt(t), t }, () => render(t));
    overlay(t);
    caption(t);
  });
  return st;
}
