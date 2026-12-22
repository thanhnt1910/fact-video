# Kịch bản dựng tập 27 (bản chống lặp cảnh)
- 46 cảnh cho 24 câu, 10 bối cảnh: phòng ngủ, ban đêm (ác mộng), phố nhiều nhà, hiên nhà, sơ đồ phòng nhìn từ trên xuống, bếp, hồi tưởng, chiều tà.
- Mỗi ý có hình riêng: bóng ác mộng, ba ngôi nhà tick/x/?, gió chạy trên sơ đồ, ông ngã dưới sàn, kéo chăn, giường dời vào góc.
- Cận cảnh hai bàn chân chỉ còn dùng 2 lần (mở đầu và gió lùa).
- Chuyển cảnh nhoè phóng vào; ngoài cửa có mây, chim, người đi ngang; đồng hồ quả lắc.
- Bin là bé trai (tóc ngắn, áo xanh); bà, ông giữ nguyên.

## Bản dựng 22/12 (nhân vật có khớp)
- Nhân vật Bin, Bà, Ông dựng bằng bộ khớp (`engine-hf/.../rig.py`): đầu, thân, hai tay (vai, khuỷu), hai chân (hông, gối) xoay được. Có chu kỳ bước đi, cầm đồ vật, chỉ tay, lắc ngón tay, ngã.
- 12 cảnh mới (`scenes_rig.py`): bà xách giỏ vào và xoay Bin; Bin bật dậy dụi mắt giơ tay hỏi; bà lắc ngón tay; bà chỉ lý do; Bin xoa đùi nhức; người đi ngang đường; ông bưng nồi canh đi; ông vấp, nồi bay, canh đổ, ông ngã; bà chỉ cách nằm; bà kéo rèm rồi đi đẩy cửa; Bin giơ tay hỏi; bà quạt cho bé.
- Chữ nhấn nảy lên ở gần 40 cảnh (`popw.py`), có tiếng pop. Mở đầu bằng cảnh nhìn từ trên xuống.
