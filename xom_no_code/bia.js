// Ảnh bìa từng tập: node xom_no_code/dung.js xom_no_code/bia.js still <số tập> <thư mục>
const HET = 1;
const BIA = {
  1: { nen: ['#142a36', '#f3bd68', '#1d3b49'], o: { nhin: [.3, .7], mi: .1, lo: 1.35, mieng: .7, noi: .3, mohoi: .5 }, den: '#ffcf7e', dong: [['VAY 5 TRIỆU', KEM, 150], ['CHỈ NHẬN', KEM, 150], ['3,5 TRIỆU', DO, 196]] },
};
const moTa = (a, x, y) => a.map(([s, m, c]) => { y += c * 1.2; return `<text x="${x}" y="${y}" font-size="${c}" font-weight="800" fill="${m}" stroke="#06101a" stroke-width="24" paint-order="stroke" stroke-linejoin="round">${s}</text>`; }).join('');
function khung(t) {
  const n = Math.round(t), b = BIA[n];
  let s = canh_mo(...b.nen) + (b.ve ? b.ve() : canNV(b.ai || 'tung', 1460, 960, 1.66, b.o, 3) + sangLen(1460, 1150, 900, b.den, .32)) + '<rect width="1920" height="1080" fill="url(#goc)"/><rect width="1500" height="1080" fill="url(#trai)"/>';
  s += hop(84, 150, 560, 92, DO, 14) + chu(364, 216, 'XÓM NỢ · TẬP ' + n, 56, '#fff', 800, 'middle') + moTa(b.dong, 80, b.y || 250);
  s += g('translate(1560,44)', `<g style="filter:drop-shadow(0 0 7px #06101a)"><svg width="72" height="112" viewBox="400 100 400 630">${MICRO}</svg><text x="82" y="75" font-size="40" font-weight="800" fill="${CAT}">FM 93 MHz</text></g>`);
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">${DINH}<linearGradient id="trai"><stop offset="0" stop-color="#040d15" stop-opacity=".88"/><stop offset=".6" stop-color="#040d15" stop-opacity=".55"/><stop offset="1" stop-color="#040d15" stop-opacity="0"/></linearGradient>${s}</svg>`;
}
