# TokiFlowTimer (トキフロータイマー): quy tắc kênh

Các phiên Claude sau phải đọc file này trước khi làm video, mô tả hay ảnh cho kênh.

## 1. Mô tả YouTube: một cấu trúc thống nhất cho toàn kênh (chủ kênh chốt 01/12/2026)

Mọi video đều viết mô tả bằng tiếng Nhật, đúng 7 phần theo thứ tự sau, mỗi phần cách nhau một dòng trống:

1. **Giới thiệu bối cảnh video**: 1–2 câu tả không gian của video (nơi chốn, thời tiết, mùa, ánh sáng).
2. **Công dụng Timer**: dùng cho việc gì (勉強・仕事・読書・作業…), dài bao lâu.
3. **Cách hoạt động và âm thanh**: 3・2・1 rồi bắt đầu; âm báo chỉ ở lúc bắt đầu và kết thúc (チャイム); giữa chừng không có hiệu ứng âm thanh.
4. **Chapters**: bắt đầu bằng `0:00`; ít nhất 3 mốc, mỗi mốc cách nhau từ 10 giây trở lên (はじまり / 集中タイム スタート / 残り5分 hoặc các mốc nghỉ / 終了).
5. **Thông tin BGM**: tên phong cách nhạc, ghi rõ là nhạc gốc do kênh tạo (hoặc tên tác giả và giấy phép nếu dùng nhạc ngoài).
6. **Kêu gọi đăng ký**: một câu mời đăng ký kênh, nhắc các timer khác.
7. **Tên thương hiệu và slogan**: dòng `トキフロータイマー` rồi dòng `時間を、もっとシンプルに。`; hashtag đặt sau cùng.

Mẫu (thay phần trong ngoặc nhọn):

```
{bối cảnh: 1–2 câu}

{công dụng: dùng cho việc gì, bao nhiêu phút}

⏱ タイマーの流れ
3・2・1のカウントダウンのあと、{N}分のタイマーがスタートします。
時間になると、学校のチャイム「キーンコーンカーンコーン」でお知らせします。
途中に効果音はないので、集中を切らさずに使えます。

📌 チャプター
0:00 はじまり
0:06 集中タイム スタート
{mốc giữa}
{mốc kết thúc} 終了

🎵 BGM
{mô tả nhạc}。トキフロータイマーのオリジナルBGMです。

🔔 ほかの時間のタイマーも順次公開しています。
チャンネル登録して、毎日の勉強や作業にご活用ください。

トキフロータイマー
時間を、もっとシンプルに。

#タイマー #{N}分タイマー #勉強タイマー #集中 #作業用BGM
```

File mô tả mỗi video: `tokiflow/youtube_<mã>.md` (tiêu đề, mô tả, tag, thiết lập khi đăng).

## 2. Hình và âm thanh đã chốt

- Âm báo **chỉ ở lúc bắt đầu** (ピッ×3 khi 3・2・1, ポーン khi vào giờ) **và lúc kết thúc** (chuông キーンコーンカーンコーン). Không chuông ở mốc giữa, không tích tắc. Nhãn chữ 残り… vẫn hiện, không phát tiếng.
- Nhạc nền: lofi nhẹ (piano điện, pad, bass, không trống, không tiếng nhiễu/rè), khoảng −19 đến −20 LUFS; mỗi video đổi `music_seed` để giai điệu khác nhau.
- Đồng hồ: chữ số màu trắng dịu, quầng sáng nhẹ (không quá sáng). Logo góc trên trái chỉ có biểu tượng và chữ トキフロータイマー (không có dòng TokiFlowTimer).
- Hiệu ứng (mưa, tuyết, hoa rơi) **chỉ ở ngoài cửa sổ**, sau lớp kính, có mặt nạ để đồ vật trong phòng che đúng.
- Tranh nền anime, không chữ; soi ảnh ở cỡ lớn trước khi dùng (vật lơ lửng, đồ vật sai chỗ, chữ vô nghĩa).
- **Vẽ xong phải gửi chủ kênh duyệt ảnh trước, chỉ dựng video sau khi chủ kênh chọn ảnh** (chủ kênh yêu cầu 01/12/2026).
- **Gửi ảnh duyệt từng ảnh một, không gửi ảnh ghép**, kèm tên file để chủ kênh chọn (chủ kênh yêu cầu 02/12/2026).
- Mô hình vẽ: ưu tiên FLUX.2 dev hoặc FLUX.2 klein 9B trên Cloudflare; klein 4B chỉ để thử nhanh.

## 3. Đăng YouTube

- Mục "nội dung bị thay đổi hoặc tổng hợp" (AI): chọn **Không**, vì tranh anime là nội dung rõ ràng phi thực tế.
- Danh sách phát: 集中タイマー｜勉強・作業用; 長時間タイマー（1時間〜）; sau này: 短時間タイマー（1分〜15分）, ポモドーロタイマー, 休憩・リラックスタイマー. Chỉ tạo khi có từ 2–3 video.

## 4. Dựng video

- Cấu hình mỗi video: `tokiflow/t<mã>.json` (thời lượng, chữ, cảnh, hạt giống nhạc).
- Chạy: sửa `tokiflow/dung.txt` (dòng 1 cấu hình, 2 tag release, 3 tên file, 4 file mô tả, 5 thumbnail) rồi đẩy lên nhánh `tokiflow-cf`; workflow `tokiflow-dung.yml` dựng 8 đoạn song song và tạo Release.
- Vẽ nền: sửa `tokiflow/prompts.json` và đẩy lên; workflow `tokiflow-cf.yml` vẽ 6 bản bằng Cloudflare (FLUX.2 klein). Prompt ít đồ vật, tả điều cần có, khoảng trống ở giữa cho đồng hồ.
