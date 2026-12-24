"""Sinh bài đăng Facebook tập 2–6: python xom_no_code/bai_dang.py"""
N = {
 'vne': '- VnEconomy, về công nhân vay qua mạng: https://vneconomy.vn/cong-nhan-de-sap-bay-khi-vay-tin-dung-den-qua-mang.htm',
 'nd': '- Báo Nhân Dân, về lừa đảo vay tiền qua ứng dụng: https://nhandan.vn/ocop/lua-dao-vay-tien-qua-ung-dung-dien-thoai-di-dong-post722487.html',
 'tt': '- Báo Thanh tra, "Vay dễ, trả khó": https://thanhtra.com.vn/an-ninh-trat-tu-D718A18CA/vay-de-tra-kho-F0965B77.html',
 'ddk': '- Đại Đoàn Kết, về hệ lụy khi vay tiền trực tuyến: https://daidoanket.vn/nhung-he-luy-khon-luong-khi-vay-tien-truc-tuyen.html',
 'vnx': '- VnExpress, "Khủng bố con nợ": https://vnexpress.net/khung-bo-con-no-4714002.html',
 'ls': '- Luật sư Việt Nam, về cách xử lý khi bị khủng bố đòi nợ: https://lsvn.vn/khuyen-cao-nguoi-dan-mot-so-bien-phap-xu-ly-khi-bi-goi-dien-nhan-tin-khung-bo-doi-no-du-khong-vay-tien1663196433-a123893.html',
 '468': '- Tạp chí Tòa án, về lãi suất tối đa và cho vay lãi nặng (Điều 468 Bộ luật Dân sự, Điều 201 Bộ luật Hình sự): https://tapchitoaan.vn/index.php/vuong-mac-trong-viec-ap-dung-phap-luat-de-xu-ly-hanh-vi-cho-vay-lai-nang-trong-giao-dich-dan-su',
}
HC = 'Tùng là nhân vật hư cấu, dựng từ những chuyện vay ứng dụng đã được báo chí phản ánh.'
T = {
2: ('App thứ hai', 'Tiêu chưa tới 7 triệu, sao thành nợ 40 triệu? | Xóm Nợ – Tập 2',
 ['"Em có đủ số của cả nhà anh đây" | Xóm Nợ – Tập 2', 'Bảy ứng dụng, bảy màu, một cái bẫy | Xóm Nợ – Tập 2'],
'''"Anh Tùng à, em có đủ số của cả nhà anh đây."

Người đòi nợ nói rất nhỏ nhẹ. Đây là lần thứ ba anh ta gọi. Lần nào cũng biết thêm một điều về gia đình Tùng.

📱 Vì sao anh vay cái thứ hai?

Khoản đầu tới hạn, Tùng không đủ tiền. Anh sợ người ta gọi cho mẹ. Thế là anh vay chỗ mới để trả chỗ cũ.

Vay 10 triệu, tiền về chỉ có 7 triệu. Anh trả xong khoản cũ và tin là mình vừa thoát.

🕳️ Cái bẫy nằm ở đâu?

Muốn có 7 đồng trả nợ, anh phải ký vay 10 đồng. Ba đồng mất ngay từ lúc tiền chưa về.

Tuần sau, muốn trả 10 đồng ấy, anh phải ký vay hơn 14 đồng. Anh không tiêu thêm mà nợ vẫn lớn.

🚪 Mai có biết không?

Tùng viết hạn trả lên một mảnh bìa, dán sau cánh cửa. Một tối, Mai nhìn thấy. Anh bảo đó là lịch giao cơm.

Cô chỉ hỏi lại một câu: "Thế quán màu đen là quán nào?"

📈 Món nợ lớn lên thế nào?

- Đêm đầu: 5 triệu
- Tuần thứ ba: gần 18 triệu
- Tuần thứ năm: 29 triệu
- Hai tháng sau: 40 triệu

Tiền anh thật sự tiêu là sửa xe, thuốc của mẹ và cọc nhẫn cưới. Cộng lại chưa tới 7 triệu.

Nếu phải vay chỗ mới để trả chỗ cũ, hãy dừng lại và nói với một người thân. Nói sớm ngày nào, nợ nhỏ ngày ấy.

Theo bạn, Tùng nên dừng lại từ lúc nào?''',
 '''Các cuộc gọi và lời thoại là phần dựng cho truyện. Trong tập này, mỗi lần vay Tùng bị trừ trước 30%. Vay 10 triệu thì chỉ nhận 7 triệu. Vì vậy, dùng tiền vay mới để trả nợ cũ thì khoản sau luôn lớn hơn khoản trước khoảng 1,4 lần, trừ đi phần anh tự kiếm được.

Chuyện này có thật ngoài đời. Báo Thanh tra kể về một phụ nữ ở Vĩnh Phúc: trong một tháng, chị vay 78 lần qua nhiều ứng dụng, tổng cộng hơn 200 triệu nhưng chỉ nhận khoảng 140 triệu. Cuối cùng chị vẫn còn nợ hơn 100 triệu và phải trình báo công an.

Các con số từng tuần của Tùng được tính với giả định mỗi tuần anh để ra khoảng 2 triệu.

Tập 3: Điện thoại reo.''', ['tt', 'vne']),
3: ('Điện thoại reo', '42 cuộc gọi đòi nợ trong một buổi trưa, gọi tới người không hề vay | Xóm Nợ – Tập 3',
 ['Một người vay, 214 người bị làm phiền | Xóm Nợ – Tập 3', 'Mẹ giấu điện thoại trong chum gạo | Xóm Nợ – Tập 3'],
'''Chị Thảo bán cơm, không vay ai đồng nào. Vậy mà một buổi trưa, điện thoại quán reo 42 lần để đòi nợ.

📞 Vì sao họ gọi cho chị?

Đêm đầu tiên vay tiền, Tùng bấm đồng ý cho ứng dụng đọc danh bạ. Trong máy có 214 số điện thoại.

Khi anh không trả kịp, họ gọi cho mẹ, chỗ làm, bạn bè. Họ gọi cả những người anh chỉ từng giao hàng một lần.

🖼️ Rồi chuyện gì xảy ra?

Họ lấy khuôn mặt anh, ghép vào một tờ truy tìm chữ đỏ. Tấm ảnh được gửi vào nhóm xóm trọ và nhóm giao hàng.

Mai bị gọi lên văn phòng xưởng may. Trước mặt bốn người, cô nói anh ấy không làm chuyện đó.

🤐 Tùng trả lời ra sao?

Với ai anh cũng nói một câu: em bị lấy cắp thông tin. Mọi người tin anh. Còn món nợ, chỉ vì tiền phạt, đã từ 40 lên 75 triệu.

Nếu bạn nhận được cuộc gọi như thế về một người quen, đừng chuyển tiền thay. Hãy lưu số, chụp lại tin nhắn, rồi hỏi thăm người ấy một câu.

Đã bao giờ bạn bị gọi đòi nợ thay cho người khác chưa?''',
 '''Quyền đọc danh bạ là lý do người không vay cũng bị gọi. Báo chí đã phản ánh nhiều trường hợp người thân, đồng nghiệp bị gọi điện, nhắn tin, bị gửi ảnh ghép, dù họ không liên quan tới khoản vay.

Theo khuyến cáo của công an, người bị gọi nên bình tĩnh, nói rõ mình không có trách nhiệm với khoản nợ, ghi âm cuộc gọi và lưu tin nhắn. Nếu bị làm phiền kéo dài thì trình báo công an nơi gần nhất.

Con số 42 cuộc gọi và 214 số điện thoại là chi tiết dựng cho truyện.

Trong tập này, tiền phạt là 2,5 triệu mỗi ngày. Sau 14 ngày thành 35 triệu, nên 40 triệu tăng lên 75 triệu dù Tùng không vay thêm.

Tập 4: Tiền cưới.''', ['ddk', 'vnx', 'ls']),
4: ('Tiền cưới', 'Lấy 75 triệu tiền cưới trả nợ, 2 ngày sau họ đòi thêm 35 triệu | Xóm Nợ – Tập 4',
 ['Trả hết rồi, sao vẫn còn nợ? | Xóm Nợ – Tập 4', 'Hai trăm tấm thiệp cho một đám cưới chưa có chỗ làm | Xóm Nợ – Tập 4'],
'''Mai đưa Tùng 80 triệu để cất giữ. Đó là tiền cưới hai người góp suốt hai năm. Sáng hôm sau, trong túi chỉ còn 5 triệu.

💰 Tiền đi đâu?

Tùng đem 75 triệu trả cho cả bảy ứng dụng. Anh không gọi đó là lấy. Anh gọi đó là mượn, rồi chạy xe bù lại dần.

Điện thoại im. Lâu lắm rồi anh mới nghe thấy tiếng chim ngoài cửa sổ.

🔁 Sao chưa hết nợ?

Sự im lặng kéo dài đúng hai ngày. Rồi cả bảy ứng dụng quay lại, đòi thêm 35 triệu tiền phí.

Không có hợp đồng, không có địa chỉ, không có tên công ty. Số nợ là do họ tự gõ ra. Trả được tiền chỉ làm họ biết là anh còn trả được nữa.

💌 Còn Mai thì sao?

Mai hỏi anh đặt cọc nhà hàng chưa. Tùng nhắn: rồi em. Đêm đó, cô bắt đầu viết thiệp cưới bằng tay.

Vay ở nơi đàng hoàng thì có hợp đồng, trả xong có giấy xác nhận. Nơi nào không có hai thứ ấy, đừng tin lời hứa trả nốt lần này là xong.

Nếu là Mai, bạn sẽ hỏi Tùng câu gì đầu tiên?''',
 '''Theo báo Đại Đoàn Kết, nhiều ứng dụng cho vay khoản đầu rất nhỏ, rồi cộng thêm phí ẩn, tiền phạt trả chậm và lãi chồng lãi.

Theo khuyến cáo của công an, nên chọn nơi cho vay ghi đầy đủ tên công ty, mã số doanh nghiệp, địa chỉ và mức lãi. Khi trả xong, bạn có thể yêu cầu giấy xác nhận hết nợ. Khi đã trả tiền, hãy giữ lại ảnh chụp và sao kê của từng lần chuyển.

Số tiền và việc bị đòi thêm 35 triệu là chi tiết dựng cho truyện.

Tập 5: Nói thật.''', ['ls', 'tt', 'ddk']),
5: ('Nói thật', '“Tiền đâu anh?” – Câu hỏi làm hoãn một đám cưới | Xóm Nợ – Tập 5',
 ['Nhận 104 triệu, trả 185 triệu, vẫn bị đòi thêm | Xóm Nợ – Tập 5', 'Mẹ biết từ lâu, mẹ chờ con tự nói | Xóm Nợ – Tập 5'],
'''Mai không khóc. Cô đặt xấp thiệp cưới xuống chiếu rồi nói: em chỉ hỏi một lần thôi, tiền đâu anh?

💔 Mai giận điều gì?

Không phải vì mất tiền. Ngày xe hỏng, chỉ cần Tùng nói một câu, cô đã rút 5 triệu đưa anh ngay.

Cô giận vì đã đứng trước bốn người để bênh anh. Rồi tối về, anh vẫn không nói thật. Hai người hoãn cưới.

✍️ Suýt nữa anh sập thêm một bẫy

Tùng muốn có ngay 80 triệu trả Mai. Có người cho vay 100 triệu, lãi 500 nghìn một ngày.

Lần đầu tiên, anh ngồi tính trước khi ký. Mỗi ngày anh kiếm được 300 nghìn. Chạy tới kiệt sức vẫn không đủ trả lãi. Anh đặt bút xuống.

📞 Cuộc gọi khó nhất

Anh gọi cho mẹ, kể hết. Bà chỉ hỏi: hôm nay con ăn gì chưa?

Hai mẹ con ngồi cộng lại từng khoản:

- Đã nhận: khoảng 104 triệu
- Đã trả: khoảng 185 triệu
- Vẫn bị đòi: 35 triệu

Rồi bà nắm tay anh, đi tới công an phường.

Nếu nhà bạn có người đang giấu nợ, bạn muốn họ nói với bạn thế nào?''',
 '''Khoản vay 100 triệu với lãi 500 nghìn một ngày tương đương 182,5% một năm. Theo Điều 468 Bộ luật Dân sự 2015, hai bên chỉ được thỏa thuận lãi tối đa 20% một năm, trừ khi luật khác có quy định riêng. Phần lãi vượt mức ấy không có hiệu lực.

Việc hai mẹ con làm trong tập này rất đáng học: ghi ra giấy hai cột, tiền đã nhận và tiền đã trả. Nhìn vào đó, người vay mới biết mình đang đứng ở đâu, và khi đi trình báo cũng dễ trình bày hơn.

Số tiền trong tập được dựng cho truyện.

Tập 6: Làm lại, tập cuối câu chuyện của Tùng.''', ['468', 'vne']),
6: ('Làm lại', 'Họ vẫn gọi đòi nợ, nhưng Tùng hết sợ rồi | Xóm Nợ – Tập 6 (tập cuối)',
 ['Ba việc phải làm ngay khi bị đòi nợ kiểu đe dọa | Xóm Nợ – Tập 6', 'Hai mươi tháng trả nợ và nửa ổ bánh mì | Xóm Nợ – Tập 6'],
'''Điện thoại reo lần thứ 17 trong buổi sáng. Tùng ghi lại số gọi tới, rồi đi rửa bát tiếp.

🚪 Chuyện gì xảy ra ở công an phường?

Không ai mắng anh. Người trực ban kéo ghế cho mẹ anh ngồi, rồi hỏi từng thứ một: ảnh khoản vay, sao kê, tin nhắn, đoạn ghi âm.

Cũng không ai hứa sẽ lấy lại tiền. Nhưng lần đầu sau nhiều tháng, anh biết ngày mai mình phải làm gì.

✅ Ba việc cần làm ngay

- Không vay thêm chỗ nào nữa
- Không chuyển tiền chỉ vì bị dọa
- Giữ nguyên mọi bằng chứng

💬 Vì sao họ không còn dọa được anh?

Thứ họ cầm trong tay là bí mật của Tùng. Anh tự nhắn cho cả 214 người trong danh bạ, nói rằng mình có vay và đã báo công an.

Có người nhắn cố lên. Có người thú thật mình cũng đang vay.

Rồi người đòi nợ gọi lại, vẫn nhỏ nhẹ như trước. Tùng chỉ hỏi một câu: "Anh còn định gọi cho ai?"

🥖 Còn Mai?

Tùng ghi nợ Mai 80 triệu, mỗi tháng trả 4 triệu. Phải 20 tháng mới xong. Mai chưa tha thứ. Nhưng một chiều tan ca, cô bẻ cho anh nửa ổ bánh mì.

Câu chuyện của Tùng dừng ở đây. Trong Xóm Nợ, một ô cửa khác vừa sáng đèn.

Theo bạn, Mai có nên cho Tùng thêm một cơ hội không?''',
 '''Nếu bạn hoặc người thân đang bị đòi nợ kiểu đe dọa: hãy giữ lại tin nhắn, số gọi tới, ghi âm, sao kê, rồi trình báo công an nơi gần nhất. Đừng vay thêm để trả.

Về luật: theo Điều 468 Bộ luật Dân sự 2015, phần lãi vượt mức luật cho phép không có hiệu lực. Theo Điều 201 Bộ luật Hình sự, người cho vay với lãi từ 100% một năm trở lên và thu lợi bất chính từ 30 triệu đồng có thể bị xử lý hình sự. Mỗi vụ việc còn tùy hồ sơ cụ thể, nên hỏi cơ quan công an hoặc luật sư.

Câu chuyện tiếp theo của Xóm Nợ: Vỡ hụi.''', ['ls', 'ddk', '468']),
}
for n, (ten, td, dp, bai, ghim, ng) in T.items():
    s = f'# Tập {n} "{ten}": nội dung đăng Facebook\n\nVideo: `xom-no-tap-{n}.mp4` · Ảnh bìa: `bia-tap-{n}.jpg`\n\n## Tiêu đề\n{td}\n\nDự phòng:\n' + '\n'.join('- ' + d for d in dp)
    s += f'\n\n## Bài đăng\n{bai}\n\n#XomNo #FM93MHz #VayApp #TinDungDen\n\n## Bình luận ghim\n{HC}\n\n{ghim}\n\n## Bình luận nguồn (đăng riêng, dưới bình luận ghim)\nNguồn tham khảo:\n' + '\n'.join(N[k] for k in ng) + '\n'
    open(f'assets/xom_no/s1t{n}/dang/bai-dang.md', 'w').write(s)
