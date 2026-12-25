// node xom_no_code/dung.js <cảnh.js> still 3,8,13 <thư mục ra>   |   node xom_no_code/dung.js <cảnh.js> video <thư mục khung> [fps=24]   (TU=, DEN= giây: chỉ xuất một đoạn)   |   ... tieng <ra.json>: mốc tiếng động suy ra từ cảnh
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [, , canh, che, a, b] = process.argv, G = path.resolve(__dirname, '..'), F = 'file://' + G + '/assets/fonts/be-vietnam-pro-';
const ur = [['latin', 'U+0-FF'], ['latin-ext', 'U+100-101,U+104-10F,U+112-127,U+12A-167,U+16A-19F,U+1B1-2FF'], ['vietnamese', 'U+102-103,U+110-111,U+128-129,U+168-169,U+1A0-1A1,U+1AF-1B0,U+300-323,U+1EA0-1EF9,U+20AB']];
const font = [700, 800].flatMap(w => ur.map(([s, u]) => `@font-face{font-family:B;font-weight:${w};src:url(${F}${s}-${w}-normal.woff2);unicode-range:${u}}`)).join('');
const micro = fs.readFileSync(G + '/assets/bia/FM93/micro.svg', 'utf8').replace(/<\/?svg[^>]*>/g, '').replace(/<!--.*?-->/g, '');
(async () => {
  const tam = path.join(G, 'output', '_xom_no_code'); fs.mkdirSync(tam, { recursive: true });
  const h = path.join(tam, process.pid + '.html');
  fs.writeFileSync(h, `<meta charset=utf-8><style>${font}body{margin:0;background:#000;overflow:hidden}svg text{font-family:B}</style><div id=k></div><span style="font:700 9px B;position:absolute;top:-99px">Ầơđạ</span><span style="font:800 9px B;position:absolute;top:-99px">Ầơđạ</span><script>const MICRO=${JSON.stringify(micro)};const MOC=${fs.existsSync(canh.replace('.js', '_moc.json')) ? fs.readFileSync(canh.replace('.js', '_moc.json'), 'utf8') : 'null'};${['ve', 'nhan_vat', 'canh', 'canh2', 'chung', 'canh3', 'hui', 'viec', 'viec2', 'viec3', 'viec4', 'viec5', 'viec6', 'viec7', 'viec8', 'viec9', 'viec10', 'viec11', 'viec12', 'viec13', 'tap1_mau'].filter(f => !canh.endsWith(f + '.js') && (!f.startsWith('viec') || /s(?:[3-9]|\d\d)t\d|bia/.test(canh)) && (f !== 'viec11' || /s(?:[89]|\d\d)t\d|bia|thu/.test(canh)) && (f !== 'viec12' || /s(?:9|\d\d)t\d|bia|thu/.test(canh)) && (f !== 'viec13' || /s\d\dt\d|bia|thu/.test(canh)) && (f !== 'hui' || /s(?:[2-9]|\d\d)t\d|bia/.test(canh))).map(f => fs.readFileSync(__dirname + '/' + f + '.js', 'utf8')).join('\n')}\n${fs.readFileSync(canh, 'utf8')}\nfunction dat(t){document.getElementById('k').innerHTML=(_id=0,khung(t))}</script>`);
  const br = await chromium.launch();
  const mo = async () => { const p = await br.newPage({ viewport: { width: 1920, height: 1080 } }); p.on('pageerror', e => { console.error(e.message); process.exit(1); }); await p.goto('file://' + h); await p.evaluate(() => document.fonts.ready); return p; };
  if (che === 'still') { const p = await mo(); fs.mkdirSync(b, { recursive: true }); for (const s of a.split(',')) { await p.evaluate(t => dat(t), +s); await p.screenshot({ path: `${b}/k_${(+s).toFixed(1).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 92 }); } }
  else if (che === 'tieng') { const p = await mo(); fs.writeFileSync(a, JSON.stringify(await p.evaluate(() => tiengTap()))); }
  else { const fps = +(b || 24); fs.mkdirSync(a, { recursive: true }); const p0 = await mo(), N = Math.round(await p0.evaluate(() => HET) * fps); let i = Math.floor(+(process.env.TU || 0) * fps); const Z = Math.min(N, Math.ceil(+(process.env.DEN || 1e9) * fps));
    await Promise.all([p0, await mo(), await mo(), await mo()].map(async p => { while (i < Z) { const n = i++; await p.evaluate(t => dat(t), n / fps); await p.screenshot({ path: `${a}/${String(n).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 93 }); } })); console.log(N, 'khung'); }
  await br.close(); fs.unlinkSync(h);
})();
