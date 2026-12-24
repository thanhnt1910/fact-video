// Ảnh bìa từng tập: node xom_no_code/dung.js xom_no_code/bia.js still <số tập> <thư mục>
const HET = 1;
const BIA = {
  1: { nen: ['#142a36', '#f3bd68', '#1d3b49'], o: { nhin: [.3, .7], mi: .1, lo: 1.35, mieng: .7, noi: .3, mohoi: .5 }, den: '#ffcf7e', dong: [['VAY 5 TRIỆU', KEM, 150], ['CHỈ NHẬN', KEM, 150], ['3,5 TRIỆU', DO, 196]] },
  2: { nen: ['#101c30', '#6d58a8', '#152238'], o: { nhin: [.2, .8], mi: .3, lo: 1.4, mieng: 1, noi: 0, mohoi: .7 }, den: '#9fb4ff', dong: [['TIÊU CHƯA TỚI', KEM, 128], ['7 TRIỆU, THÀNH', KEM, 128], ['NỢ 40 TRIỆU', DO, 172]] },
  3: { nen: ['#3a1a1e', '#e0a04a', '#2a1518'], ai: 'thao', o: { nhin: [-.6, .2], mi: .1, lo: 1.5, mieng: 1 }, den: '#ffb27a', dong: [['42 CUỘC GỌI', DO, 158], ['TRONG MỘT', KEM, 140], ['BUỔI TRƯA', KEM, 140]] },
  4: { nen: ['#4a2430', '#e7a27c', '#38202c'], ai: 'mai', o: { nhin: [-.5, .5], mi: .1, lo: 1.4, mieng: .9 }, den: '#ffd0a0', dong: [['75 TRIỆU', DO, 200], ['TIỀN CƯỚI', KEM, 150], ['MẤT TRONG 1 ĐÊM', KEM, 110]] },
  5: { nen: ['#1c2a33', '#d58a4c', '#1a252e'], ai: 'mai', o: { nhin: [0, .1], mi: 0, lo: 1.1, mieng: .8 }, den: '#ffcf7e', dong: [['EM CHỈ HỎI', KEM, 145], ['MỘT LẦN THÔI', KEM, 145], ['TIỀN ĐÂU ANH?', DO, 136]] },
  6: { nen: ['#1b3a38', '#f3bd68', '#1d4540'], o: { nhin: [-.2, 0], mi: .1, lo: -.1, mieng: -.7 }, den: '#ffe0a0', dong: [['HỌ VẪN GỌI', KEM, 150], ['NHƯNG TÙNG', KEM, 150], ['HẾT SỢ RỒI', '#5fd09a', 175]] },
  25: { nhan: 'VỠ HỤI · TẬP 5', nen: ['#4a3a30', '#e0a45a', '#2a2420'], dong: [['MẶT SAU TỜ LỊCH', KEM, 94], ['', KEM, 24], ['BÀ ẤY GHI LẠI', '#ffd36a', 114], ['', KEM, 24], ['TIỀN HỤI', KEM, 120], ['ĐI ĐÂU', DO, 200]], y: 250,
    ve: () => canNV('thao', 1560, 800, 1.2, { lo: 1.5, mieng: .5, mi: .06, nhin: [-.4, .3] }) + xapLich(1170, 480, .9, 18, 14).replace('id="ac"', '') + toVan(1420, 940, .62, [[1, 'Nhờ cái Thảo rủ người.'], [1, 'Nó nói thì ai cũng tin.', '#a33c2c']], { r: -4, w: 1080 }) },
  24: { nhan: 'VỠ HỤI · TẬP 4', nen: ['#2c3346', '#d98a52', '#20283a'], dong: [['HAI TRĂM MẢNH GIẤY', KEM, 84], ['KÝ TÊN CHỊ', '#ffd36a', 150], ['', KEM, 26], ['KHÔNG MẢNH NÀO', KEM, 92], ['CỦA CHỦ HỤI', DO, 134]], y: 262,
    ve: () => canNV('lua', 1215, 810, .78, { lo: 1.2, mieng: .4, nhin: [.5, 0], xoay: .4 }) + nhan('#b9b2c4', .3) + canNV('thao', 1560, 790, 1.18, { lo: 1.5, mieng: .5, mi: .08, nhin: [-.3, .1] }) + [0, 1, 2, 3].map(i => g(`translate(${1060 + i * 240},${985 + 14 * (i % 2)}) rotate(${-6 + 4 * i})`, manhGiay(0, 0, .5, 0).replace('tháng 1<', `tháng ${[3, 7, 10, 12][i]}<`))).join('') },
  23: { nhan: 'VỠ HỤI · TẬP 3', nen: ['#3b3a4c', '#e08a5a', '#262a3a'], dong: [['“TIỀN VỀ CHƯA', KEM, 116], ['CHỊ?”', KEM, 116], ['“BA HÔM', DO, 190], ['NỮA EM Ạ.”', '#ffd36a', 140]], y: 250,
    ve: () => canNV('lien', 1150, 830, .82, { lo: 1.2, mieng: .3, nhin: [.6, 0], xoay: .4 }) + nhan('#b9b2c4', .35) + canNV('thao', 1560, 800, 1.2, { lo: 1.4, mieng: .5, mi: .08, nhin: [-.4, .1] }) + [0, 1, 2].map(i => g(`translate(${1150 + i * 290},${985 + 12 * (i % 2)}) rotate(${-5 + 5 * i})`, manhGiay(0, 0, .52, 0).replace('tháng 1<', 'tháng 12<'))).join('') },
  22: { nhan: 'VỠ HỤI · TẬP 2', nen: ['#2f4a4a', '#e7a850', '#233338'], dong: [['“LỠ BÀ ẤY', KEM, 116], ['KHÔNG TRẢ?”', KEM, 116], ['“THÌ CHÁU', '#ffd36a', 150], ['TRẢ!”', DO, 220]], y: 250,
    ve: () => canNV('vuong', 1130, 800, .74, { lo: .6, mieng: .1, nhin: [.5, 0], xoay: .3 }) + canNV('thao', 1530, 770, 1.15, { lo: 0, mieng: -1, noi: .7, nhin: [-.3, 0] }) + [0, 1, 2].map(i => g(`translate(${1190 + i * 290},${985 + 12 * (i % 2)}) rotate(${-5 + 5 * i})`, manhGiay(0, 0, .52, 0))).join('') },
  21: { nhan: 'VỠ HỤI · TẬP 1', nen: ['#5a3a34', '#e7a850', '#3a2a30'], dong: [['CẦM ĐỦ 30 TRIỆU', '#ffd36a', 112], ['CHỊ RỦ THÊM', KEM, 140], ['17 NGƯỜI', DO, 200]], y: 270,
    ve: () => canNV('hau', 1745, 800, .92, { nhin: [-.6, .1], mi: .1, lo: -.1, mieng: -.9, xoay: -.3 }, -2) + nhan('#a79ab8', .6) + canNV('thao', 1370, 850, 1.25, { nhin: [-.2, 0], mi: .02, lo: .1, mieng: -.9 }, 2) + sangLen(1430, 1050, 800, '#ffcf7e', .25) + [0, 1].map(i => xapTien(1240 + 250 * i, 1000 - 14 * i, M500, '500.000', 9, 1, 1)).join('') },
  26: { nhan: 'VỠ HỤI · TẬP CUỐI', nen: ['#2e3a3a', '#f0c070', '#1f2a2c'], dong: [['TÌM THẤY BÀ', KEM, 122], ['CHỦ HỤI', '#ffd36a', 164], ['', KEM, 20], ['TIỀN CÒN', KEM, 122], ['36 TRIỆU', DO, 180]], y: 250,
    ve: () => canNV('hau', 1180, 900, 1.2, { nhin: [.5, .2], mi: .1, lo: 1.3, mieng: .5 }, 3) + canNV('thao', 1620, 1010, 1.5, { xoay: -.2, nhin: [-.6, .1], mi: .1, lo: 1.1, mieng: .2 }, 3) + sangLen(1500, 1100, 900, '#ffcf7e', .3) },
};
const moTa = (a, x, y) => a.map(([s, m, c]) => { y += c * 1.2; return `<text x="${x}" y="${y}" font-size="${c}" font-weight="800" fill="${m}" stroke="#06101a" stroke-width="24" paint-order="stroke" stroke-linejoin="round">${s}</text>`; }).join('');
function khung(t) {
  const n = Math.round(t), b = BIA[n];
  let s = canh_mo(...b.nen) + (b.ve ? b.ve() : canNV(b.ai || 'tung', 1460, 960, 1.66, b.o, 3) + sangLen(1460, 1150, 900, b.den, .32)) + '<rect width="1920" height="1080" fill="url(#goc)"/><rect width="1500" height="1080" fill="url(#trai)"/>';
  s += hop(84, 150, 560, 92, DO, 14) + chu(364, 216, b.nhan || 'XÓM NỢ · TẬP ' + n, 56, '#fff', 800, 'middle') + moTa(b.dong, 80, b.y || 250);
  s += g('translate(1560,44)', `<g style="filter:drop-shadow(0 0 7px #06101a)"><svg width="72" height="112" viewBox="400 100 400 630">${MICRO}</svg><text x="82" y="75" font-size="40" font-weight="800" fill="${CAT}">FM 93 MHz</text></g>`);
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">${DINH}<linearGradient id="trai"><stop offset="0" stop-color="#040d15" stop-opacity=".88"/><stop offset=".6" stop-color="#040d15" stop-opacity=".55"/><stop offset="1" stop-color="#040d15" stop-opacity="0"/></linearGradient>${s}</svg>`;
}
