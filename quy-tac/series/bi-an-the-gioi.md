# Series "Hồ sơ bí ẩn thế giới" (chủ kênh chốt 1/12/2026)

Mỗi tập là một vụ bí ẩn hoặc vụ án của lịch sử thế giới (không làm Việt Nam). Mọi tập đi theo nguyên tắc cốt lõi: đúng sử là điều kiện bắt buộc, còn tò mò và giọng trinh thám là cách kể.

## 1. Thế nào là "bí ẩn" đủ điều kiện
Chỉ làm khi có ít nhất một trong hai điều, và đã tra nguồn xong trước khi gửi duyệt cổng A:
- Hai nguồn trở lên chép khác nhau về cùng một việc.
- Sử liệu thật sự có khoảng trống ở chỗ then chốt.
Không làm tin đồn, truyền thuyết không có nguồn, hay giả thuyết một người nêu mà giới nghiên cứu không bàn.

## 2. Mỗi tập đủ ba phần: lý do, phân tích, kết luận
1. **Lý do (vì sao đây là bí ẩn):** điều gì xảy ra, nguồn nào chép, chỗ nào lệch hoặc trống. Người xem phải hiểu vì sao câu hỏi khó trả lời.
2. **Phân tích:** mỗi nguồn kể ai viết, viết khi nào, cách sự kiện bao xa, có lợi ích gì. Mỗi giả thuyết nêu ai đưa ra, dựa vào đâu, yếu ở đâu. Loại trừ bằng các tiêu chí nói ra rõ ràng (động cơ, cơ hội, bằng chứng trực tiếp, thời điểm).
3. **Kết luận có bậc:** tách ba loại. Điều chắc chắn (nguồn trực tiếp, nhiều nguồn khớp). Điều nhiều khả năng nhất (nêu giả thuyết đứng vững nhất và vì sao). Điều chưa thể biết (nói thẳng). Phần "nhiều khả năng" ghi rõ là phân tích của kênh. Mỗi tập phải chốt một đáp án mạnh nhất (chủ kênh yêu cầu 1/12/2026), nói rõ vì sao nó mạnh hơn các thuyết khác. Đáp án đó ghi đúng bậc của nó; không nâng "nhiều khả năng" thành "chắc chắn" khi bằng chứng không cho phép.

## 3. Giữ tò mò thật
- Mở bằng một điều thật khiến người ta hỏi "vì sao", thường là chi tiết lạ có nguồn hoặc chỗ hai nguồn nói trái nhau. Không mở bằng lời hứa suông.
- Một câu hỏi xuyên suốt cả tập. Mỗi khoảng chừng 20 đến 30 giây có một manh mối mới hoặc một chỗ đảo chiều (nguồn mới, giả thuyết bị loại, chi tiết không khớp).
- Hứa gì phải trả đúng cuối tập. Không giấu dữ kiện quan trọng chỉ để kéo dài, không câu chữ kiểu "bạn sẽ không tin", "sự thật gây sốc".
- Nói trước hình dạng cuộc điều tra ("có ba giả thuyết, ta xét từng cái") là được; spoil đáp án thì không.

## 4. Giọng kể kiểu phim trinh thám
- Điềm tĩnh, chậm, chắc, như người mở hồ sơ. Câu ngắn ở chỗ căng, câu dài ở chỗ phân tích. Có khoảng lặng bằng ngắt câu, không bằng nhạc gào.
- Dùng ngôn ngữ điều tra vừa phải: hồ sơ, nhân chứng, manh mối, lời khai. Không lạm dụng đến mức sáo.
- Phân biệt rõ trong lời kể: nguồn nói gì, sử gia suy ra gì, kênh phân tích gì. Mỗi lần chuyển phải có chữ báo hiệu.
- Giữ các giới hạn cứng: không bịa lời thoại hay nội tâm, không tả máu me, không đùa nỗi đau.
- Hình ảnh và nhạc: u tối, nhiều chiều sâu nhưng không rùng rợn; chọn theo `quy-tac/dang-bai-va-bia.md`. Bìa DỌC 1080×1920 (cùng khung video, như bìa tập 1): `python assets/bia/tao_bia_bi_doc.py bi3|bi4`. Kiểm bố cục trước cổng D: `quy-tac/kiem-tra-ky-thuat.md` mục "Kiểm bố cục video bảng điều tra".

## 5. Gửi duyệt
Theo bốn cổng trong CLAUDE.md. Hồ sơ cổng B có thêm bảng "giả thuyết": ai nêu, bằng chứng, chỗ yếu, mức độ (chắc chắn, nhiều khả năng, chưa biết). Giọng đọc: VieNeu-TTS Hải Đăng (nam, Bắc; chủ kênh chốt 1/12/2026 vì Gemini flash đọc không đều, có đoạn ngả giọng Nam; Gemini Pro không dùng được trên khóa miễn phí, hạn mức 0). Đọc từng đoạn bằng `vieneu_doan.py` (cấu hình `ke-hoach/thu-giong-hai/vieneu_doan.txt`), kết quả ở `assets/thu_giong_hai/hai_dang/`. Tên người và địa danh nước ngoài: giữ nguyên chữ gốc trong lời đọc, không phiên âm kiểu gạch nối (chủ kênh chọn 1/12/2026 sau khi nghe thử 3 cách: gạch nối, âm Việt không gạch nối, tên gốc; tên gốc nghe hợp lý nhất). Vẫn kiểm bằng tai từng tên trước khi đăng; tên nào đọc sai thì bớt dùng, gọi theo vai. Đã thử và bỏ: Gemini Rasalgethi, Algenib, Alnilam, Orus, Charon. Kiểu hình: bảng điều tra (thẻ giấy, chỉ đỏ, dấu LOẠI), bản thử ở `phim_ban_do/trinhtham/ht_demo.py`; không dùng kiểu cảnh minh họa như HD2. Định dạng dọc hay dài: chưa chốt.

## 6. Ba thủ pháp cố định (chủ kênh chốt 1/12/2026, áp dụng từ tập 3; chọn cách dùng theo từng chuyện, không bắt buộc đúng chữ)
- **Hỏi cung người kể:** với nguồn chính (nhân chứng hoặc người chép), nói rõ ai viết, viết lúc nào, cách sự việc bao lâu, có lợi ích gì. Phân biệt điều ông thấy với điều ông kết luận.
- **"Kênh sẽ đổi ý nếu":** sau kết luận, nêu bằng chứng cụ thể nào xuất hiện thì kênh đổi ý. Giữ đúng bậc kết luận.
- **Phép thử chưa làm:** nêu một phép thử khoa học hoặc khảo cổ có thể giải quyết hoặc thu hẹp câu hỏi mà đến nay chưa làm. Chỉ nêu khi có thật, không bịa phép thử.
- Mỗi tập nên có thêm một cách đọc riêng của chuyện đó (tập 2: vòng tròn của bằng chứng; tập 3: hiện trường như một bức thư), không lặp khuôn của tập trước.

## 7. Kể trong một ngôi làng và hình khối hộp (chủ kênh chốt 5/12/2026, bắt đầu từ tập 7)
- **Khung kể:** tập có thể được kể ngay trong một ngôi làng (sân chùa, thầy đồ, dân làng hỏi), thay vì kể tuần tự theo năm. Làng là làng đại diện, không nêu tên, dựa trên một căn cứ có thật trong sử liệu của chính chuyện đó. Dân làng chỉ làm cầu nối câu hỏi; không nói thay nhân vật lịch sử, không bịa dữ kiện. Không dán nhãn hư cấu cho khung này.
- **Người nghe vẫn hiểu:** mỗi chuyển đoạn là một câu hỏi tự nhiên của dân làng; năm chỉ nêu ở chỗ bắt buộc.
- **Hình khối hộp:** cho phép nhân vật khối hộp (kiểu Roblox) dựng bằng three.js, cho cả dân làng và nhân vật lịch sử. Không vẽ người thật theo lối tả thực. Camera cố định, cảnh rộng, ống kính dài (fov khoảng 34 đến 40), cắt cảnh trực tiếp, không zoom hay đẩy vào cận mặt. Nhãn chương góc trên trái, phụ đề lời kể ở dưới, thẻ tư liệu và dấu đóng chồng lên khi nhắc nguồn.
- Cảnh chuyện xưa là cảnh khối hộp ngắn (10 đến 20 giây) xen vào. Ảnh tư liệu công cộng vẫn dùng cho thẻ nguồn.
- Quy tắc cũ "không vẽ người, chỉ ảnh tư liệu" không áp dụng cho dạng khối hộp từ tập 7.
