# Biên tập và gửi duyệt

> Chuyển nguyên văn từ CLAUDE.md. Nguồn: `archive/CLAUDE-truoc-tai-cau-truc-18-11.md`. Chuyển ngày 18/11/2026.

## Kịch bản phải kiểm đầy đủ TRƯỚC khi gửi chủ kênh duyệt (chủ kênh yêu cầu 07/11/2026, áp dụng mọi kịch bản)
- Không bao giờ đưa kịch bản còn chi tiết "cần kiểm" cho chủ kênh. Mọi năm, tên, số, địa danh phải tra xong (mỗi dữ kiện ít nhất hai nguồn, hoặc nói đúng mức một nguồn) rồi mới gửi duyệt. Chi tiết không kiểm được thì BỎ khỏi lời kể, không để treo và không hỏi chủ kênh kiểm hộ.
- Gửi kèm bảng nguồn đã đọc, điểm lệch giữa nguồn, và chi tiết đã bỏ. Chủ kênh duyệt nội dung, không duyệt thay việc kiểm dữ kiện.
- **Mỗi lần sửa kịch bản (dù một chữ) phải gửi lại toàn văn bản mới cho chủ kênh duyệt, kèm bảng "đoạn nào đổi, trước và sau, vì sao" (chủ kênh yêu cầu 07/11/2026).** Chưa được duyệt lại thì không đọc giọng, không dựng.

## Kịch bản gửi duyệt: cấm đẩy việc kiểm nguồn cho chủ kênh, có công cụ chặn (chủ kênh nhắc 11/11/2026, sau khi bản 7 kịch bản còn hai chi tiết chưa tra mà hỏi lại chủ kênh)
- Gặp chi tiết cứng không tra được hai nguồn hoặc bản gốc không mở được: BỎ khỏi lời kể ngay, ghi vào "Chi tiết đã bỏ". Không giữ lại rồi hỏi "anh muốn tôi tra không". Hỏi như vậy là vi phạm mục "Kịch bản phải kiểm đầy đủ TRƯỚC khi gửi chủ kênh duyệt".
- Một nguồn thứ cấp (báo, trang tổng hợp) chỉ đủ cho điều nó tự khẳng định; không dùng nó để gắn tên sách gốc hay tên người (Toàn thư, Vũ trung tùy bút, Dư địa chí...) vào lời kể nếu chưa mở được bản gốc hoặc bản dịch có số quyển.
- Trước khi gửi duyệt luôn chạy: `python phim_ban_do/kiem_gui_duyet.py <file gửi duyệt>`; phải ĐẠT (mã 0). Công cụ báo ❌ khi bản gửi còn cụm đẩy việc kiểm cho chủ kênh, thiếu mục nguồn, lệch nguồn, chi tiết đã bỏ, hook hoặc toàn văn, hoặc dưới 2 nguồn mỗi kịch bản.
- Mỗi dữ kiện cứng đếm theo nguồn ĐỘC LẬP: hai bài báo chép lại nhau là một nguồn.

## Câu hỏi tự rà về chất lượng (tầng 3, gợi ý cho người đọc, không phải lỗi; chủ kênh duyệt 18/11/2026)
Công cụ không trả lời được các câu này; Claude và chủ kênh đọc và quyết. Kịch bản không mắc lỗi nào chưa chắc đã hay.
- Hook đã đủ hấp dẫn chưa?
- Có chi tiết lịch sử đáng nhớ không?
- Nhịp kể có giữ chân người xem không?
- Kết thúc có tạo được dư âm không?
- Có thể rút gọn mà không mất thông tin không?

## Hồ sơ gửi duyệt: chỉ hỏi điều thật sự cần (chủ kênh quyết 16/12/2026)
- Mục "Cần bạn quyết" chỉ gồm câu chạm vào quy tắc chủ kênh đã đặt (nêu tên nước khác, gán tên người, phán vận hạn) hoặc việc không thể làm lại. Mỗi hồ sơ nên có không quá 2 câu.
- Mọi lựa chọn còn lại (giữ hay bỏ chi tiết chỉ có một nguồn, cách mở bài, câu kết) Claude tự chọn theo hướng an toàn và ghi trong mục "Tôi đã tự chọn", mỗi chọn một dòng kèm lý do ngắn, để chủ kênh đọc lướt và sửa nếu muốn. Mặc định an toàn: bỏ chi tiết một nguồn, bỏ chi tiết gần tôn giáo hoặc chính sách, giữ giọng trung lập.
- Trước: hồ sơ tập 28 hỏi 5 câu, 4 câu là lựa chọn biên tập. Sau: 1 câu hỏi, 4 lựa chọn ghi ở "Tôi đã tự chọn".

## Lời kể phải dựng được thành hình (chủ kênh nhắc 16/12/2026, từ tập 25)
- Ở cổng C, mỗi câu lời kể kèm một dòng "hình": cảnh gì, ai hoặc vật gì làm gì. Câu nào không viết nổi dòng hình bằng một câu thì viết lại câu đó trước khi gửi duyệt.
- Ưu tiên câu có chủ thể và hành động (thắp, đào, chép, đóng dấu, đi, đưa). Ý trừu tượng (tranh luận học giả, đạo lý, tấm lòng) chỉ một hai câu, đi kèm một việc cụ thể.
- Lời kể và cột hình gửi chủ kênh cùng một lúc; chủ kênh duyệt cả hai, rồi mới thu giọng và dựng.
- Trước: tập 25 bản đầu viết nhiều câu về ý ("chưa thống nhất", "nền tảng vững", "tấm lòng"), phải bịa hình nên gượng. Sau: mỗi câu một việc nhìn thấy được.
