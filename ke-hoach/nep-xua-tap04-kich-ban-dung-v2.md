# Tập 4 (ông Táo): kịch bản dựng v2, gửi duyệt trước khi dựng (16/12/2026)

## Chê của chủ kênh (16/12): bản vừa dựng sai ở đâu
1. Cảnh không kể lời kể: câu nào cũng là "người đứng trong phòng, chỉ tay hoặc vẫy tay". Câu "ba ông đầu rau", "vượt Vũ Môn", "báo Ngọc Hoàng" chỉ có nhãn chữ hoặc đồ vật đặt cạnh người, không có chuyện xảy ra.
2. Người đi qua đi lại, vẫy tay để đổi cảnh: là chuyển cảnh, không phải diễn.
3. Âm thanh "ting" vang lên mỗi lần đổi thẻ điểm nhấn (56 lần). Âm này nằm trong công cụ dựng (`audio_nx.py`), không phải sáng tạo.
4. Không có mạch xuyên suốt: mỗi câu một cảnh rời.

## Luật dựng mới (đề xuất)
- Mỗi cảnh phải cho thấy MỘT SỰ VIỆC cụ thể mà câu kể nói tới, hoặc một hình ảnh ẩn dụ gắn với ý của câu. Không có cảnh "đứng nói".
- Không dùng vẫy tay hoặc đi vào để chuyển cảnh. Chuyển cảnh bằng chính vật hoặc chuyển động của câu chuyện (khói bay lên thành cảnh trời, lật lịch thành cảnh ngày 23).
- Nhân vật xuyên suốt: bé Tí (người hỏi), mẹ, và ông Táo (nhỏ, ở trong bếp) là người dẫn chuyện thật sự: ông hiện ra từ khói bếp, tự diễn lại chuyện của mình.
- Âm thanh chỉ là tiếng của cảnh: lửa lách tách, nước, thác, gió, vó ngựa, tiếng giấy cháy, bước chân. Bỏ hẳn "ting" và "whoosh" chuyển thẻ.
- Cảnh nào chỉ có câu trừu tượng thì dùng ẩn dụ hình, không dùng người.

## Cảnh theo câu
| Câu | Cảnh (sự việc cụ thể) | Chuyển cảnh |
|---|---|---|
| 0 Cuối năm, nhà nào cũng tiễn ông Táo về trời | Cuốn lịch lật tờ nhanh đến "23 tháng Chạp". Cạnh bếp, ông Táo nhỏ ngồi trong tro ấm, nhìn ra cửa. Mẹ bê chậu nước, bé Tí thò đầu xem | lật lịch |
| 1 Thả cá, đốt ngựa, dâng mũ áo hia | Màn chia ba: bé thả cá xuống ao; bố đốt ngựa giấy, tro bay lên; mẹ xếp mũ áo và đôi hia lên khay. Ba việc chạy cùng lúc | camera kéo về một điểm |
| 2 Sao mỗi nơi một kiểu | Ba con đường từ ba nhà cùng chạy về một cổng trời; ông Táo đứng ở giữa gãi đầu nhìn ba lối | camera nâng lên |
| 3 Ông Táo là ai | Bóng ông Táo hiện trong khói bếp, bé Tí chống cằm nhìn, dấu hỏi tan thành khói | khói che cảnh |
| 4 Thần coi bếp nhưng gần gũi | Một bên: Ngọc Hoàng ngồi cao xa. Bên kia: ông Táo bước ra khỏi bếp, ngồi xuống cạnh bé, thổi lửa giúp bé | cắt ngang |
| 5 Hai ông một bà | Hai ông nhóm lửa, bà nấu cơm, bà chia bát cơm cho người đứng ngoài cửa; ánh sáng từ trời rọi xuống ba người | ánh sáng |
| 6 Ba ông đầu rau | Ba người ngồi quanh nồi, dần hóa thành ba hòn đất, nồi đặt lên trên, lửa lên | hóa dần |
| 7 Hai chuyện khác nhưng đều người nhà | Hai bếp cạnh nhau: bếp có ba người, bếp có ba hòn đất; cùng một nồi cơm sôi, bé Tí chạy qua lại xin cơm cả hai nơi | nồi cơm |
| 8 Cúng ông, tiễn ông | Mẹ dâng bát cơm; rồi mẹ đứng ở cửa bếp nhìn ông Táo khoác tay nải đi | cửa bếp |
| 9 Vậy ông đi đâu | Khói bếp bay lên mái, ông Táo theo khói; camera đi theo lên trời | theo khói |
| 10 Lên trời báo Ngọc Hoàng | Điện trời: ông Táo quỳ dâng sổ, trong sổ hiện từng chuyện nhà (bát cơm, đứa bé cười, nồi khê); Ngọc Hoàng gật. Lật lịch tới giao thừa, ông về bếp | lật lịch |
| 11 Lau bếp, dọn nhà | Ba việc nhanh nối nhau: mẹ cọ bếp, bố gỡ mạng nhện, bé lau bàn thờ; bếp sáng dần | sáng dần |
| 12 Ông đi, cả nhà có lý do sửa soạn Tết | Nhà sạch rồi, cả nhà treo câu đối, gói bánh chưng, vẫn liếc về bếp trống | bếp trống |
| 13 Ngày hai mươi ba | Hai tờ lịch: 23 khoanh đỏ, đến giao thừa; ông Táo ngồi trên tờ 23 nhìn sang tờ giao thừa | tờ lịch bay |
| 14 Người đi xa cần cách đi | Ông Táo xách tay nải đứng mép mây, nhìn con đường dài | đường dài |
| 15 Đường xa, con vật có phép | Một đàn con vật xếp hàng, ông Táo đi dọc chọn, mỗi con sáng lên khi ông chạm | chạm sáng |
| 16 Miền Bắc cá chép | Sông nước miền Bắc, đàn cá chép bơi ngược, ông Táo ngồi lên một con | cá bơi |
| 17 Vượt Vũ Môn hóa rồng | Thác cao, đàn cá nhảy, hầu hết rơi lại, một con vượt qua đỉnh và thân phát sáng, hóa rồng bay lên | rồng bay |
| 18 Ao hồ đâu cũng có cá chép | Camera chạy ngang qua ba ao nhà dân, ao nào cũng có cá chép quen thuộc, rồi con cá thường lóe vàng | pan ngang |
| 19 Trung ngựa giấy, Nam mũ áo hia | Hai nhà nối nhau: nhà Trung đốt ngựa giấy, ngựa thành ngựa thật phi đi; nhà Nam dâng mũ áo hia, ông Táo mặc vào, bước đi | pan ngang |
| 20 Mỗi nơi chọn thứ gần đời mình | Ba nhà, mỗi nhà với tay lấy thứ có sẵn quanh mình: nhà cạnh ao lấy cá, nhà gần chợ lấy ngựa giấy, nhà trong phố lấy bộ mũ áo | ba tay cùng lấy |
| 21 Tóm lại | Ba đường cá, ngựa, hia hội về một cổng trời | hội tụ |
| 22 Ông là người nhà trong bếp | Ông Táo ngồi xuống mâm cơm cùng cả nhà, bé Tí gắp cho ông | mâm cơm |
| 23 Đi báo cáo rồi về ăn Tết | Ông Táo cưỡi cá hạ cánh xuống bếp, lửa nhóm lại, mâm Tết bày ra | lửa nhóm |
| 24 Cá, ngựa, hia chỉ là cách đi | Ông thử từng thứ như thử xe: ngồi cá, phi ngựa, bước hia, nhìn nhau cười | thử xe |
| 25 Tiễn người thân đi xa | Mẹ và bé đứng ở cửa bếp, ông Táo cưỡi cá bay đi, bé chạy theo vẫy | bay đi |
| 26 Nhà bạn tiễn bằng gì | Ba cánh cửa: cá, ngựa giấy, mũ áo hia; bé Tí hỏi người xem | cửa mở |
| 27 Bình luận nhé | Bé Tí vẫy, ông Táo thò đầu ra từ khói bếp | hết |

## Cần chủ kênh quyết
1. Duyệt mạch này (bé Tí hỏi, ông Táo tự diễn) hay đổi mạch khác.
2. Chốt luật âm thanh: chỉ tiếng của cảnh, bỏ ting và whoosh chuyển thẻ.
3. Màn chia ba ở câu 1 và hai cảnh pan ngang (câu 18, 19) cần thêm vào công cụ dựng; thời gian dựng lâu hơn bản trước.
