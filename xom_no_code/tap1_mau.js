// Kịch bản hình đoạn mẫu tập 1 (0 - 39,5 giây), mốc theo giọng Fenrir
const HET = 39.5, HET_GIONG = 37.9;
const PHU_DE = [[0, 3.55, 'Mười một giờ đêm, Tùng ngồi trên bậc thềm phòng trọ,'], [3.55, 5.9, 'đếm lại tiền lần thứ ba.'], [5.95, 7.9, 'Vẫn là hai triệu đồng.'], [7.95, 9.45, 'Chỉ còn một ngày nữa,'], [9.45, 11.55, 'anh phải trả năm triệu.'],
[11.6, 14.35, 'Điều khiến Tùng không nuốt nổi bát mì trước mặt'], [14.35, 15.5, 'là chuyện khác.'], [15.55, 16.95, 'Trong năm triệu ấy,'], [16.95, 19.6, 'anh chưa từng được cầm đủ năm triệu.'],
[19.8, 21.3, 'Đây là Xóm Nợ,'], [21.3, 24.2, 'nơi mỗi căn nhà giữ một món nợ,'], [24.2, 27.0, 'và mỗi món nợ có một câu chuyện.'], [27.5, 30.8, 'Căn phòng trọ cuối ngõ này là của Tùng.'], [31.2, 34.05, 'Chuyện của anh bắt đầu từ một chiếc xe hỏng,'], [34.05, 37.9, 'và một câu nói thật mà anh không dám nói.']];
function canh(t) {
  if (t < 11.6) { const k = noi(t, 1.2, 5.6), v = .03 * t; return xomNgang(t, [tron(960, 1000, k), tron(570, 712, k), tron(1.02, 2.45, k) + v], { dem: true }); }
  if (t < 15.5) return batMi(t - 11.6, noi(t, 14.2, 14.5));
  if (t < 19.7) return canMat(t, (t - 15.5) / 4.2);
  if (t < 27.4) return xomTrenCao(t, (t - 19.7) / 7.7);
  const a = noi(t, 28.2, 31.2), b = noi(t, 32.2, 33.6), c = noi(t, 34.0, 35.6);
  const m = [tron(tron(tron(960, 1060, a), 1300, b), 1010, c), tron(tron(tron(560, 730, a), 800, b), 705, c), tron(tron(tron(1.02, 1.6, a), 2.35, b), 2.6, c) + .012 * (t - 27.4)];
  return xomNgang(t, m, { dem: false, dt: noi(t, 34.2, 34.8) });
}
function lopTren(t) {
  let s = '<rect y="820" width="1920" height="260" fill="url(#chan)"/>';
  s += the(t, 90, 96, 'TRONG TAY', '2.000.000 đ', CAT, 6.7, 11.5) + the(t, 90, 272, 'PHẢI TRẢ NGÀY MAI', '5.000.000 đ', DO, 8.6, 11.5) + the(t, 90, 96, 'NỢ TRÊN GIẤY', '5.000.000 đ', DO, 15.9, 19.6) + the(t, 90, 272, 'THẬT SỰ CẦM ĐƯỢC', '?', CAT, 17.9, 19.6);
  const k = noi(t, 20.35, 20.8) * (1 - noi(t, 26.9, 27.3));
  if (k > 0) s += g(`translate(960,${330 + 26 * (1 - k)})`, `<text text-anchor="middle" font-size="236" font-weight="800" fill="#ffc35e" filter="url(#sang)" opacity=".75">XÓM NỢ</text><text text-anchor="middle" font-size="236" font-weight="800" fill="#ffe9bd" stroke="#4a2408" stroke-width="12" paint-order="stroke">XÓM NỢ</text>`, `opacity="${k}"`);
  // tin nhắn gõ rồi xóa: câu nói thật không dám nói
  const q = noi(t, 34.7, 35.0) * (1 - noi(t, 39.0, 39.4));
  if (q > 0) { const c = 'Mai ơi, anh đang nợ', n = t < 36.6 ? Math.floor(c.length * kep((t - 35) / 1.3)) : Math.floor(c.length * (1 - kep((t - 37.0) / .9)));
    s += g('translate(1190,250)', `<rect width="600" height="170" rx="26" fill="#07121a" opacity=".92"/><text x="34" y="50" font-size="28" font-weight="700" fill="${CAT}">Tin nhắn cho Mai</text><rect x="28" y="72" width="544" height="72" rx="20" fill="#f4ead6"/><text x="50" y="121" font-size="38" font-weight="700" fill="#1b2a33" xml:space="preserve">${c.slice(0, Math.max(0, n))}${Math.floor(t * 2.4) % 2 ? '|' : ''}</text>`, `opacity="${q}"`); }
  s += the(t, 90, 96, 'TẬP 1', 'NĂM TRIỆU', CAT, 28.4, 33.0);
  const d = PHU_DE.find(x => t >= x[0] && t < x[1]);
  if (d) s += `<text x="960" y="1000" text-anchor="middle" font-size="54" font-weight="800" fill="${KEM}" stroke="#06101a" stroke-width="11" paint-order="stroke" stroke-linejoin="round">${d[2]}</text>`;
  s += g('translate(1662,44)', `<svg width="54" height="84" viewBox="400 100 400 630">${MICRO}</svg><text x="62" y="56" font-size="31" font-weight="800" fill="${CAT}">FM 93 MHz</text>`, 'opacity=".85"');
  const den = noi(t, 0, .5) * (1 - noi(t, HET - .9, HET));
  const cat = [11.6, 15.5, 19.7, 27.4].reduce((m, c) => Math.max(m, 1 - Math.abs(t - c) / .22), 0);
  return s + `<rect width="1920" height="1080" fill="#040b12" opacity="${Math.max(1 - den, kep(cat) * .85)}"/>`;
}
const khung = t => `<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">${DINH}${canh(t)}${lopTren(t)}</svg>`;
