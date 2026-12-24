"""Nguồn lời kể và chỉ dẫn cảm xúc tập 2-6: chạy ở gốc repo, ghi ke-hoach/xom-no-s1-tap-N-kich-ban.md và assets/xom_no/s1tN/dao_dien.json"""
import json,os
CHUNG=json.load(open('assets/xom_no/s1t1/dao_dien.json'))['chung']
INTRO="Đây là Xóm Nợ, nơi mỗi căn nhà giữ một món nợ, và mỗi món nợ có một câu chuyện."
D1B="Continue seamlessly from the previous scene: the same low, grave, quiet-hearted narrator, low pitch, unhurried. This is NOT a greeting, a slogan or an announcement; no brightness, no presenter tone. First paragraph: slow, sombre, as if looking down over the dark alley. Second paragraph: closer and softer, with regret."
T={}
T[2]=("App thứ hai",[
("1. Bảy lần sáng","Two in the morning: exhausted, tense; the total lands heavily. The last sentence puzzled and bitter.",
["Hai giờ sáng, điện thoại của Tùng sáng lên bảy lần. Bảy ứng dụng, bảy màu khác nhau, cùng nhắc một việc. Cộng lại, anh nợ bốn mươi triệu đồng.",
"Mới hai tháng trước, con số ấy chỉ là năm triệu. Điều lạ là suốt hai tháng ấy, lần nào Tùng cũng trả đủ."]),
("1b. Giới thiệu series",D1B,[INTRO,"Căn phòng trọ cuối ngõ này là của Tùng. Đêm ấy, vì sợ người ta gọi cho mẹ, anh đã bấm vào một cái nút màu cam."]),
("2. Bông hoa cảm ơn","Relief after fear, breathing out; warm and lighter. The last sentence with a quiet warning underneath.",
["Tiền về sau tám phút. Vay mười triệu, thực nhận bảy triệu. Lần này Tùng không ngạc nhiên nữa. Anh chỉ thở phào.",
"Bảy triệu mới, cộng hai triệu trong túi, là chín triệu. Ngay trong đêm, anh trả ứng dụng màu xanh đủ năm triệu. Màn hình hiện lên một bông hoa, kèm dòng chữ cảm ơn quý khách.",
"Cái tên Mẹ biến mất khỏi khung tin nhắn. Tùng ngủ một mạch tới sáng. Anh tin là mình vừa thoát."]),
("3. Bốn triệu trong tay","Tender and fond about the mother and about Mai choosing the ring; the last paragraph turns quietly painful.",
["Trong túi còn bốn triệu. Chạy thêm một tuần, Tùng sẽ có sáu triệu, vẫn thiếu bốn triệu cho hạn mới. Nhưng tối hôm ấy, anh chưa tính tới.",
"Chiều hôm sau, mẹ gọi từ quê lên. Bà hỏi chuyện cưới trước, hỏi mãi mới nhắc là thuốc tim sắp hết. Tùng gửi về một triệu rưỡi, bảo mẹ cứ mua loại tốt.",
"Cuối tuần, Mai rủ anh đi xem nhẫn. Cô chọn cặp mỏng nhất, rẻ nhất trong tủ kính. Thấy Mai đặt nhẫn xuống rồi còn ngắm thêm lần nữa, Tùng rút ví, đặt cọc hai triệu.",
"Cả hai lần, anh đều thấy mình là người lo được cho gia đình. Cả hai lần, đó đều là tiền của ứng dụng màu cam."]),
("4. Hạn thứ hai","Anxious, quicker, numbers crisp; the last sentence slows down and sinks.",
["Một tuần trôi qua. Tùng có hai triệu rưỡi. Anh phải trả mười triệu.",
"Không ứng dụng nào cho vay đủ một lần. Thế là anh vay hai chỗ, một cái màu tím, một cái màu vàng, mỗi bên sáu triệu. Cộng lại, vay mười hai triệu, thực nhận tám triệu tư.",
"Trả xong khoản màu cam, trong túi còn chín trăm nghìn. Còn món nợ, từ mười triệu, thành mười hai triệu."]),
("5. Cái bẫy","Calm, lucid, patient explanation to a friend, every number crisp, controlled anger underneath. Last sentence slow and grave.",
["Chỗ này, ta dừng lại một chút, vì đây là cái bẫy mà Tùng không nhìn ra.",
"Muốn có bảy đồng để trả nợ cũ, anh phải ký vay mười đồng. Ba đồng mất ngay từ lúc tiền chưa về. Tuần sau, muốn trả mười đồng ấy, anh phải ký vay hơn mười bốn đồng.",
"Nghĩa là Tùng không tiêu thêm một đồng nào, mà món nợ vẫn tự lớn lên. Càng trả đúng hạn bằng tiền đi vay, nợ càng to."]),
("6. Ca đêm","Exhausted, heavy eyelids, slow; a sudden jolt at the truck horn, then racing heart; the last clause sad.",
["Tùng nghĩ mình chỉ cần chạy nhiều hơn. Anh nhận thêm ca đêm, giao đồ cho các quán nhậu tới hai giờ sáng. Về phòng chợp mắt ba tiếng, rồi lại dắt xe ra.",
"Nhưng xăng tốn hơn, xe hỏng vặt, cơm phải ăn ngoài. Cả tuần cày ngày cày đêm, anh vẫn chỉ để ra được hơn hai triệu.",
"Có đêm, anh dừng đèn đỏ rồi ngủ gục trên tay lái. Tiếng còi xe tải phía sau làm anh giật bắn người. Tim đập thình thịch, việc đầu tiên Tùng làm là mở điện thoại, xem còn mấy tiếng nữa tới hạn."]),
("7. Bảy màu","A steady, relentless count that gets heavier with each week. Second paragraph weary, secretive.",
["Tuần thứ hai, mười bốn triệu. Tuần thứ ba, gần mười tám triệu. Tuần thứ tư, hơn hai mươi hai triệu. Tuần thứ năm, hai mươi chín triệu.",
"Trong điện thoại của anh giờ có đủ bảy ứng dụng. Tùng không nhớ nổi tên, chỉ nhớ bằng màu. Xanh, cam, tím, vàng, đỏ, hồng, và một cái màu đen. Anh viết hạn trả lên một mảnh bìa, dán sau cánh cửa, chỗ Mai không nhìn tới."]),
("8. Mai để ý","Very intimate and quiet; Mai's question gentle and worried; the lie falsely light; the ending aching with regret.",
["Nhưng Mai vẫn nhận ra. Không phải nhờ mảnh bìa, mà nhờ cái điện thoại. Dạo này, anh luôn úp màn hình xuống.",
"Cô hỏi, anh có chuyện gì giấu em không? Tùng cười, bảo khách cứ nhắn giục đơn ấy mà. Mai không hỏi nữa. Cô gắp cho anh miếng thịt cuối cùng trong đĩa, rồi lặng lẽ đi rửa bát.",
"Đó là lần thứ ba Tùng có cơ hội nói thật. Lúc ấy, món nợ là hai mươi chín triệu. Vẫn còn đỡ được."]),
("9. Trễ hai ngày","Dread rising. The caller's words are soft, polite, almost friendly, and therefore frightening; do not shout.",
["Tuần thứ sáu, một ứng dụng bỗng từ chối cho vay tiếp. Không một lời giải thích. Lúc Tùng xoay được chỗ khác thì đã trễ hai ngày.",
"Chỉ hai ngày ấy, tiền phạt là một triệu tư. Và người gọi tới không còn xưng là nhân viên nữa. Giọng đàn ông, nói rất nhỏ nhẹ. Anh Tùng à, em có đủ số của cả nhà anh đây. Anh đừng để em phải gọi."]),
("10. Lần đầu cộng lại","Starts numb and slow, then clear and quiet as he adds up; the answer bitter; the last sentence crushed, compassionate.",
["Và thế là ta trở lại hai giờ sáng hôm ấy. Bảy lần màn hình sáng. Bốn mươi triệu đồng.",
"Lần đầu tiên, Tùng lấy giấy bút ra cộng. Tiền sửa xe, ba triệu ba. Tiền thuốc của mẹ, một triệu rưỡi. Tiền cọc nhẫn, hai triệu. Tất cả những gì anh thật sự tiêu, chưa tới bảy triệu đồng.",
"Vậy hơn ba mươi triệu còn lại ở đâu ra? Đó là phí, rồi phí của phí. Hai tháng trời chạy xe ngày đêm, anh chỉ để nuôi bảy cái nút bấm."]),
("11. Sáu giờ sáng","Startled, then hushed. The mother's words are very soft, frail, frightened, speaking low so neighbours cannot hear. The last question slow, then silence.",
["Sáu giờ sáng, điện thoại lại rung. Tùng giật mình, định tắt. Nhưng trên màn hình là chữ Mẹ.",
"Không phải tin nhắn dọa của ứng dụng nào. Là mẹ gọi thật.",
"Tiếng bà ở đầu dây rất khẽ, như sợ hàng xóm nghe thấy. Tùng ơi, vừa có người gọi cho mẹ. Họ hỏi, con nợ gì họ?"]),
])
T[3]=("Điện thoại reo",[
("1. Bốn mươi hai cuộc gọi","Busy noon energy, then the rude phone voice is cold and low; tension, the count lands heavily.",
["Mười một giờ rưỡi trưa, quán cơm chị Thảo đông nhất trong ngày. Điện thoại quán reo. Chị nhấc máy, và không ai đặt cơm cả. Một giọng đàn ông hỏi, chị có quen thằng Tùng quỵt nợ không?",
"Chị dập máy. Nó reo lại. Tới hai giờ chiều, điện thoại quán đã reo bốn mươi hai lần."]),
("1b. Giới thiệu series",D1B,[INTRO,"Căn phòng trọ cuối ngõ này là của Tùng. Anh nợ bảy ứng dụng, tổng cộng bốn mươi triệu. Từ hôm nay, món nợ ấy không còn là chuyện của riêng anh."]),
("2. Câu trả lời cho mẹ","Hushed, tight. The lie comes out too fast. The mother is trusting and tender. The last two sentences dry and ashamed.",
["Quay lại sáu giờ sáng hôm ấy. Mẹ hỏi, con nợ người ta thật à? Tùng nghe rõ cả tiếng bà thở.",
"Anh trả lời nhanh hơn cả lúc nghĩ. Con có nợ ai đâu. Chắc con bị lấy cắp thông tin, mẹ đừng nghe máy số lạ nữa.",
"Bà tin ngay. Bà còn dặn, khổ thân, thế con phải cẩn thận đấy. Tùng tắt máy, và nhận ra câu nói dối ấy rất tiện. Nó dùng được cho tất cả mọi người."]),
("3. Hết chỗ vay","Growing panic with each refusal, then flat and cold; the numbers crisp.",
["Sáng hôm đó, các khoản tới hạn dồn lại cùng một lúc. Tùng mở từng ứng dụng, bấm vay tiếp. Màu tím từ chối. Màu vàng từ chối. Rồi cả bảy cái đều từ chối.",
"Trò vay chỗ này đắp chỗ kia luôn dừng lại ở đúng một chỗ. Đó là khi không còn ai cho vay nữa.",
"Từ hôm đó, mỗi ngày bảy ứng dụng phạt anh hai triệu rưỡi. Một ngày tiền phạt, bằng hơn tám ngày anh chạy xe."]),
("4. Hai trăm mười bốn số","Quiet menace; then small vivid pictures of ordinary people being disturbed; the last sentence slow and humiliating.",
["Đêm đầu tiên, Tùng từng bấm đồng ý cho ứng dụng đọc danh bạ. Hai trăm mười bốn số điện thoại. Giờ họ bắt đầu dùng tới.",
"Họ gọi người thân trước, rồi chỗ làm, rồi bạn bè, rồi cả những người anh chỉ từng gọi một lần để giao hàng.",
"Chú Lâm đang sửa xe cho khách thì máy reo. Anh bạn học cũ nhận tin nhắn giữa đám giỗ. Có người chửi lại. Có người chặn số. Và có người lẳng lặng chụp màn hình, gửi cho người khác xem."]),
("5. Tấm ảnh chữ đỏ","Cold shock, controlled anger; the accusation words read hard and flat; the end lonely and quiet.",
["Tới ngày thứ ba, họ gửi ảnh. Đó là khuôn mặt Tùng, cắt ra từ đoạn phim anh tự quay lúc đăng ký. Họ ghép nó vào một tờ thông báo truy tìm, nền đen, chữ đỏ. Lừa đảo, chiếm đoạt tài sản.",
"Tấm ảnh vào nhóm chat của xóm trọ. Vào cả nhóm giao hàng. Chiều ấy, Tùng dắt xe qua sân. Hai người hàng xóm đang nói chuyện bỗng im bặt."]),
("6. Quán chị Thảo","Heavy and awkward. Chị Thảo speaks gently, plainly, tired but kind. The last two sentences bitter irony, slow.",
["Rồi tới lượt quán chị Thảo. Bốn mươi hai cuộc gọi trong một buổi trưa. Khách không gọi vào đặt được, mấy chục suất cơm ế trên quầy.",
"Tùng tới, lại nói câu ấy. Em bị lấy cắp thông tin chị ạ. Chị Thảo nhìn anh một lúc lâu. Chị bảo, chị không hỏi em có nợ hay không. Nhưng quán này nuôi ba miệng ăn. Em nghỉ giao ít hôm, bao giờ họ thôi gọi thì quay lại.",
"Tùng từng vay năm triệu để giữ mối cơm này. Giờ chính khoản vay ấy lấy nó đi."]),
("7. Xưởng may","Tense and restrained; Mai's answer is firm, proud, without hesitation; the last sentence quiet admiration and pain.",
["Người tiếp theo là Mai. Họ không gọi cho cô. Họ gọi tới xưởng.",
"Giữa ca, Mai bị gọi lên văn phòng. Trên bàn là tấm ảnh chữ đỏ. Chị tổ trưởng hỏi, người nhà em à? Mai nhìn tấm ảnh rất lâu. Rồi cô nói, đây là chồng sắp cưới của em. Anh ấy không làm chuyện đó.",
"Cô nói câu ấy trước mặt bốn người, không một giây ngập ngừng."]),
("8. Được tin","Very intimate, painful. He almost confesses; a long hesitation; the lie is almost inaudible in feeling but still clear. The last sentence slow and hurt.",
["Tối đó Mai sang, mắt đỏ hoe. Cô kể chuyện ở xưởng, rồi chỉ hỏi một câu. Anh nói thật cho em biết đi.",
"Tùng nhìn đôi tay Mai, đầu ngón tay còn vết kim. Anh đã định nói. Nhưng anh nghĩ tới bốn người trong văn phòng, tới câu Mai vừa nói trước mặt họ.",
"Anh bảo Mai, anh bị người ta lấy cắp thông tin. Mai thở ra, ôm lấy anh. Em biết mà.",
"Có câu nói dối đau vì bị phát hiện. Câu này đau vì được tin."]),
("9. Bảy mươi lăm triệu","Weary, days blurring; numbers heavy; darkness and fear; the last sentence sudden and tense.",
["Hai tuần trôi qua như thế. Không vay thêm một đồng nào, chỉ tiền phạt thôi, bốn mươi triệu đã thành bảy mươi lăm triệu.",
"Tùng thay số điện thoại. Họ gọi cho mẹ anh nhiều hơn. Anh sang khu khác chạy xe, mỗi ngày kiếm chưa tới hai trăm nghìn. Đêm nào anh cũng ngồi trong bóng tối, vì sợ bật đèn lên thì có người tới gõ cửa.",
"Rồi một tối, có người gõ cửa thật."]),
("10. Cái túi vải","Tender, trusting, a little frightened when Mai speaks; the amount lands with awe; the last sentence warm, which makes it terrible.",
["Là Mai. Cô ôm một cái túi vải, ôm rất chặt.",
"Cô bảo, người ta biết cả tên em, cả chỗ em làm. Em sợ họ lấy được cả tiền trong tài khoản, nên em rút hết ra rồi. Cô đặt cái túi lên chiếu. Tám mươi triệu. Hai năm góp của hai đứa.",
"Mai làm ca ngày, không tự đi được. Cô nhờ Tùng sáng thứ hai đem đi đặt cọc nhà hàng, còn lại thì gửi vào sổ tên anh. Cô nói, để chỗ anh, em yên tâm hơn."]),
("11. Hai con số","Slow, suffocating silence between sentences; the message is smooth and polite; the last sentence very slow and final.",
["Mai về rồi, Tùng vẫn ngồi nguyên chỗ cũ. Cái túi vải trước mặt. Cái điện thoại bên cạnh.",
"Tám mươi triệu. Bảy mươi lăm triệu. Trong đầu anh, hai con số tự xếp cạnh nhau.",
"Màn hình sáng lên. Khoản vay của anh được duyệt tất toán trong đêm nay. Chuyển đủ bảy mươi lăm triệu, mọi cuộc gọi sẽ dừng lại.",
"Tùng đưa tay, kéo khóa chiếc túi."]),
])
T[4]=("Tiền cưới",[
("1. Những tờ tiền vuốt phẳng","Hushed, trembling; tenderness at Mai's habit; the last sentence chilling.",
["Bảy mươi lăm triệu đồng, Tùng đếm mất hai mươi phút. Anh đếm hai lần, vì tay cứ run. Tờ nào cũng được vuốt phẳng, xếp cùng một chiều. Mai có thói quen ấy.",
"Sáng hôm sau, trong túi vải chỉ còn năm triệu. Và Tùng thấy nhẹ nhõm. Đó mới là điều đáng sợ nhất."]),
("1b. Giới thiệu series",D1B,[INTRO,"Căn phòng trọ cuối ngõ này là của Tùng. Đêm nay, anh giữ tám mươi triệu tiền cưới, và một tin nhắn hứa rằng mọi chuyện sẽ dừng lại."]),
("2. Mượn","Self-persuading, reasonable and quick at first; then the arithmetic exposes him; the last two sentences short and ashamed.",
["Tùng không gọi đó là lấy. Anh gọi đó là mượn. Trả hết nợ thì không còn bị phạt nữa, anh sẽ chạy xe bù lại dần. Mai sẽ không bao giờ phải biết.",
"Anh gỡ mảnh bìa sau cánh cửa xuống, lật mặt sau ra tính. Mỗi tháng anh để ra được tám triệu. Tám mươi triệu là mười tháng. Còn đám cưới thì chỉ còn bảy tuần nữa.",
"Con số không khớp. Tùng gấp mảnh bìa lại."]),
("3. Máy nộp tiền","Mechanical, quiet, numb; numbers climbing; a hollow politeness at the end.",
["Sáu giờ sáng, anh đứng trước máy nộp tiền của ngân hàng. Từng xấp tiền trôi vào khe. Con số trên màn hình nhảy dần. Mười triệu. Hai mươi triệu. Bảy mươi lăm triệu. Cái máy nuốt rất êm.",
"Rồi anh ngồi lên yên xe, chuyển cho từng ứng dụng một. Xanh, xong. Cam, xong. Tím, vàng, đỏ, hồng. Cuối cùng là cái màu đen. Bảy bông hoa hiện lên, kèm bảy lời cảm ơn."]),
("4. Im lặng","Wonderful relief, light, breathing again, almost happy; the last sentence innocent, too confident.",
["Rồi điện thoại im. Một tiếng. Hai tiếng. Cả một buổi sáng.",
"Lâu lắm rồi, Tùng mới nghe thấy tiếng chim ngoài cửa sổ. Anh xóa từng ứng dụng một. Anh gọi cho mẹ, hỏi chuyện mấy con gà. Buổi trưa, anh ăn hết hai đĩa cơm.",
"Chiều đến, anh ghé tiệm, trả nốt ba triệu cho cặp nhẫn mỏng. Anh nghĩ, bài học này đắt thật, nhưng mình đã trả xong."]),
("5. Ngày thứ ba","Quiet, then cold and mechanical list of fees; mounting disbelief; the total lands like a blow.",
["Sự im lặng kéo dài đúng hai ngày.",
"Sáng ngày thứ ba, một số lạ nhắn tới. Hồ sơ của anh chưa được tất toán. Tiền vào lúc bảy giờ mười, mà hạn chốt là sáu giờ. Thiếu phí tất toán. Thiếu tiền phạt. Thiếu phí xử lý hồ sơ.",
"Rồi tới ứng dụng thứ hai. Thứ ba. Đến trưa, cả bảy cái đều quay lại. Cộng hết, họ bảo anh còn nợ ba mươi lăm triệu."]),
("6. Không có ai cả","Desperate, then stunned emptiness; the last paragraph low, cold realisation.",
["Tùng gửi ảnh chụp cả bảy lần chuyển tiền. Câu trả lời là một cái mặt cười. Anh đòi gặp người phụ trách. Không có ai phụ trách. Không có địa chỉ, không có hợp đồng, không có cả tên công ty.",
"Gần ba tháng nay, anh trả tiền cho những người mà anh chưa từng biết là ai.",
"Còn họ thì vừa biết thêm một điều về Tùng. Khi bị dồn tới cùng, anh có thể kiếm ra bảy mươi lăm triệu trong một đêm."]),
("7. Trả hết chưa phải là xong","Calm, lucid, patient explanation to a friend; controlled anger underneath; last sentence dry and bitter.",
["Chỗ này rất nhiều người vấp. Vay ở nơi đàng hoàng, trả hết là hết, và mình có giấy xác nhận. Còn với kiểu cho vay này, số nợ là do họ tự gõ ra. Hôm nay họ gõ ba mươi lăm triệu, ngày mai họ gõ số khác cũng được.",
"Người trả được tiền, trong mắt họ, không phải là người đã trả xong. Đó là người còn vắt được."]),
("8. Hai chữ","Intimate, hesitant, tiny pauses as he types and deletes; the reply very soft; then warm innocence of Mai.",
["Tối hôm ấy, Mai nhắn. Anh đặt cọc nhà hàng chưa?",
"Tùng gõ, anh chưa. Rồi xóa. Gõ, mai anh đi. Rồi lại xóa. Cuối cùng, anh gửi đi hai chữ. Rồi em.",
"Mai gửi lại một trái tim. Đêm đó, cô bắt đầu viết thiệp cưới."]),
("9. Nét chữ tròn","Very tender; then unbearable guilt, quiet.",
["Mai viết thiệp bằng tay, mỗi tối hai mươi tấm, cho đỡ tiền in tên. Tấm đầu tiên viết xong, cô chụp lại gửi cho Tùng. Người nhận là mẹ anh.",
"Tùng phóng to tấm ảnh, nhìn những nét chữ tròn tròn. Rồi anh úp điện thoại xuống chiếu."]),
("10. Không còn ai để hỏi","Pressure closing in, numbers crisp; the friends' excuses embarrassed or blunt; the last sentence weary irony.",
["Nhà hàng cần ba mươi triệu tiền cọc, hạn cuối là thứ bảy. Các ứng dụng đòi ba mươi lăm triệu. Trong túi Tùng còn hai triệu.",
"Anh hỏi mượn bạn bè. Nhưng ai cũng đã nhận được tấm ảnh chữ đỏ. Người thì không nghe máy. Người thì bảo, dạo này tao cũng kẹt. Có người nói thẳng, mày trả nợ xong đi đã.",
"Anh đem xe đi hỏi bán. Người ta trả bốn triệu. Chiếc xe ấy, tiền sửa đã hết ba triệu ba."]),
("11. Sảnh cưới","Bright and hopeful at first; the receptionist very gentle and apologetic; then the world stops. The last sentence slow.",
["Sáng chủ nhật, Mai mặc chiếc váy đẹp nhất, một mình ghé nhà hàng. Cô muốn xem trước sảnh cưới, rồi về khoe với anh.",
"Cô lễ tân lật sổ. Lật tới, rồi lật lui. Rồi cô ngẩng lên, nói rất nhẹ. Chị ơi, bên em chưa nhận được đồng cọc nào. Ngày của chị, hôm qua có người khác đặt mất rồi.",
"Mai đứng giữa sảnh, tay vẫn cầm xấp thiệp. Cô lấy điện thoại ra, gọi cho Tùng."]),
])
T[5]=("Nói thật",[
("1. Em chỉ hỏi một lần","Dead quiet. Mai's words calm, dry, exhausted. The end is helpless silence.",
["Mai không khóc. Cô đặt xấp thiệp cưới lên chiếu, ngồi xuống đối diện Tùng, rồi nói, em chỉ hỏi một lần thôi. Tiền đâu anh?",
"Gần ba tháng nay, Tùng đã nói dối mẹ, nói dối chị Thảo, nói dối Mai. Lần này, anh mở miệng mà không tìm ra câu nào."]),
("1b. Giới thiệu series",D1B,[INTRO,"Căn phòng trọ cuối ngõ này là của Tùng. Anh đã đem bảy mươi lăm triệu tiền cưới trả cho bảy ứng dụng, mà họ vẫn đòi thêm. Và sáng nay, Mai vừa biết tiền cọc chưa từng được đóng."]),
("2. Cái điện thoại","Slow, breath held; the numbers go backwards quietly; Mai's question is soft and devastating; the nod is a whisper of feeling but clear.",
["Tùng không trả lời. Anh đưa điện thoại cho Mai.",
"Cô đọc từ dưới lên. Ba mươi lăm triệu. Bảy mươi lăm triệu. Bốn mươi. Hai mươi chín. Cô kéo mãi, tới tận tin nhắn đầu tiên. Năm triệu đồng, tiền sửa xe.",
"Mai ngồi lặng rất lâu. Rồi cô hỏi, hôm đó anh gọi cho em, lúc em đang may. Em hỏi anh ăn cơm chưa. Là hôm ấy, phải không?",
"Tùng gật đầu."]),
("3. Điều Mai giận","Mai's hurt: restrained, voice nearly breaking on the workshop memory, never shouting. The last sentences very quiet, long echo.",
["Mai nói, hôm ấy trong sổ có hơn bảy mươi triệu. Anh chỉ cần nói một câu, em rút năm triệu đưa anh ngay.",
"Em không giận vì mất tiền. Tiền thì làm lại được. Em giận vì em đã đứng trước mặt bốn người ở xưởng mà nói, anh ấy không làm chuyện đó. Rồi tối về, anh để em ôm anh.",
"Mai gom xấp thiệp lại, cất vào túi. Mình hoãn cưới đi anh. Cô không đóng sầm cửa. Cô khép lại rất nhẹ. Tiếng khép cửa ấy, Tùng nghe thấy suốt đêm."]),
("4. Người mặc sơ mi trắng","Feverish determination, then smooth, civil, dangerous calm of the lender; temptation at the end.",
["Sáng ra, trong đầu anh chỉ có một ý nghĩ. Phải có tám mươi triệu trả lại cho Mai, càng nhanh càng tốt.",
"Một người quen chỉ cho anh một chỗ. Người đàn ông ngồi trong quán cà phê mặc sơ mi trắng, giọng nhỏ nhẹ, không một hình xăm. Anh ta đẩy sang một tờ giấy. Vay một trăm triệu. Mỗi ngày trả năm trăm nghìn tiền lãi. Giữ lại căn cước, và ghi địa chỉ nhà mẹ.",
"Cây bút đã nằm trong tay Tùng. Chỉ cần ký, chiều nay anh có thể đặt tiền trước mặt Mai."]),
("5. Tính trước khi ký","Hesitation, then a slow clear awakening; numbers crisp and calm; the refusal simple and firm; the last sentence a great weight lifting.",
["Rồi anh nhìn lại con số năm trăm nghìn. Và lần đầu tiên sau gần ba tháng, Tùng ngồi tính trước khi ký.",
"Mỗi ngày anh kiếm được ba trăm nghìn. Mỗi ngày phải trả năm trăm nghìn tiền lãi. Chạy tới kiệt sức, vẫn thiếu hai trăm nghìn, mà chưa trả được đồng gốc nào.",
"Tính ra cả năm, mức lãi ấy hơn một trăm tám mươi phần trăm. Trong khi luật dân sự chỉ cho thỏa thuận tối đa hai mươi phần trăm.",
"Tùng đặt bút xuống. Anh nói, tôi không vay nữa. Câu ấy ngắn thôi, mà anh thấy như vừa bỏ được thứ gì đeo trên lưng rất lâu."]),
("6. Gọi cho mẹ","The emotional centre: his confession trembling, halting; a long pause; the mother's single question infinitely gentle.",
["Ngoài vỉa hè, anh bấm số của mẹ. Lần này, anh không nghĩ sẵn câu nào.",
"Mẹ ơi, con nợ người ta. Con nói dối mẹ.",
"Đầu dây bên kia im một lúc. Rồi Tùng kể hết. Chiếc xe hỏng, cái nút màu xanh, bảy ứng dụng, tiền của Mai. Anh kể lộn xộn, có đoạn không nói được thành lời. Anh chờ bà khóc, hoặc bà mắng.",
"Mẹ chỉ hỏi, thế hôm nay con ăn gì chưa?"]),
("7. Chuyến xe đêm","Warm dawn quiet; the mother is plain, wise, loving, a country woman; firm on the last lines.",
["Bốn giờ sáng hôm sau, mẹ Tùng xuống bến xe, tay xách một con gà và một túi thuốc. Hai mẹ con ngồi ăn phở ở cổng bến.",
"Bà bảo, mẹ biết từ hôm họ gọi rồi. Mẹ nuôi con hai mươi bảy năm, con nói dối, mẹ nghe ra chứ. Mẹ chờ con tự nói thôi.",
"Rồi bà đặt đũa xuống. Nợ thì phải trả. Nhưng phải xem mình nợ ai. Nợ con Mai thì trả cho đủ, từng đồng. Còn những người kia, mình đi hỏi công an, xem có đúng là mình còn nợ không."]),
("8. Hai cột số","Quiet concentration, numbers slow and very clear; disbelief; then the mother's calm resolve.",
["Trưa ấy, hai mẹ con trải giấy bút ra chiếu. Tùng đọc, bà ghi. Một cột là tiền đã nhận, một cột là tiền đã trả.",
"Tiền thật sự về tay Tùng, khoảng một trăm linh bốn triệu. Tiền anh đã trả, khoảng một trăm tám mươi lăm triệu. Anh đã trả nhiều hơn số nhận được tới tám mươi mốt triệu đồng. Vậy mà trên màn hình, họ vẫn ghi anh còn nợ ba mươi lăm triệu.",
"Bà tháo kính ra lau, rồi đeo lại. Bà nói, đi. Mẹ đi với con."]),
("9. Trước cổng","Tense; the threat is soft and polite; then tenderness looking at the mother; the last lines steady, brave, restrained.",
["Ba giờ chiều, hai mẹ con đứng trước trụ sở công an phường. Điện thoại trong túi Tùng rung lên. Vẫn cái giọng nhỏ nhẹ ấy. Anh mà báo công an, em gửi ảnh anh cho cả làng.",
"Tùng nhìn sang mẹ. Bà thấp hơn anh một cái đầu, tóc đã bạc, một tay ôm xấp giấy, một tay nắm lấy cổ tay anh.",
"Lần này, anh không tắt máy. Anh bấm ghi âm. Rồi bước vào."]),
])
T[6]=("Làm lại",[
("1. Hồi chuông thứ mười bảy","Calm, almost surprising calm; quiet strength; the last sentence thoughtful.",
["Điện thoại của Tùng reo lần thứ mười bảy trong buổi sáng. Anh liếc nhìn, ghi lại số gọi tới, rồi đi rửa bát tiếp.",
"Một tháng trước, chỉ cần một hồi chuông là anh vã mồ hôi. Bây giờ họ vẫn gọi. Thứ thay đổi là người nghe."]),
("1b. Giới thiệu series",D1B,[INTRO,"Căn phòng trọ cuối ngõ này là của Tùng. Anh đã nói thật với Mai, nói thật với mẹ. Và chiều hôm ấy, hai mẹ con bước vào trụ sở công an, với một xấp giấy."]),
("2. Xấp giấy","Matter-of-fact, attentive, each item clear; gentle respect; the last sentence relieved.",
["Người trực ban nhìn xấp giấy, rồi kéo ghế cho mẹ Tùng ngồi. Anh bảo, tuần này bác là nhà thứ ba.",
"Họ hỏi từng thứ một. Ảnh chụp các khoản vay. Sao kê những lần chuyển tiền. Số tài khoản nhận tiền. Tin nhắn đe dọa. Tấm ảnh ghép chữ đỏ. Và đoạn ghi âm lúc ba giờ chiều.",
"Những thứ Tùng từng muốn xóa đi cho khuất mắt, giờ lại là những thứ có ích nhất. May mà anh mới chỉ xóa ứng dụng, chưa xóa tin nhắn."]),
("3. Không có phép màu","Honest, sober, lucid; legal facts slow and very clear; the three instructions firm and practical.",
["Không ai hứa sẽ lấy lại tiền cho anh. Người cán bộ nói thẳng, những đường dây này giấu mình rất kỹ, điều tra cần nhiều thời gian.",
"Nhưng có mấy điều anh nên biết. Phần lãi vượt mức luật cho phép thì không có hiệu lực. Còn người cho vay lãi từ một trăm phần trăm một năm trở lên, thu lợi bất chính từ ba mươi triệu đồng, có thể bị xử lý hình sự.",
"Và có ba việc phải làm ngay. Không vay thêm chỗ nào nữa. Không chuyển tiền chỉ vì bị dọa. Giữ nguyên mọi bằng chứng."]),
("4. Tin nhắn gửi cả danh bạ","Humble, brave; the message is read plainly and sincerely; warmth at chú Lâm's reply; the last lines quiet triumph.",
["Tối đó, Tùng soạn một tin nhắn. Anh viết rồi xóa, mất gần hai tiếng.",
"Tôi là Tùng. Tôi có vay tiền qua ứng dụng, và đang bị đòi nợ kiểu đe dọa. Tôi đã báo công an. Ai bị gọi làm phiền, tôi xin lỗi. Xin đừng chuyển tiền cho ai thay tôi.",
"Anh gửi cho cả hai trăm mười bốn số. Có người không trả lời. Có người nhắn, cố lên em. Chú Lâm chỉ gửi một câu. Xe kêu thì mang ra đây, chú không lấy tiền công.",
"Thứ đáng sợ nhất họ cầm trong tay, là bí mật của Tùng. Đêm ấy, anh tự mình nói ra. Thế là họ không còn gì để dọa."]),
("5. Thưa dần","Steady and patient at first. Then the phone call: the debt collector is soft, polite, almost tender, and chilling; Tùng answers calm, tired and unafraid, never raising his voice, his last question simple and sincere. A real pause after the question; quiet, lucid relief when the man hangs up first; the last sentence dry and light.",
["Họ vẫn gọi. Tuần đầu, mỗi ngày mấy chục cuộc. Tùng không cãi, cũng không van xin. Anh chỉ lưu số lại. Tuần thứ hai, còn hơn mười cuộc. Tuần thứ ba, còn vài cuộc.",
"Một tối, máy lại reo. Tùng bấm ghi âm, rồi mới nghe.",
"Vẫn cái giọng nhỏ nhẹ ấy. Anh Tùng à, em có đủ số của cả nhà anh đây.",
"Tùng đáp, mẹ tôi biết rồi. Mai biết rồi. Cả xóm cũng biết rồi. Anh còn định gọi cho ai?",
"Đầu dây bên kia im rất lâu. Lần đầu tiên, giọng nói ấy không biết thêm được điều gì về anh.",
"Rồi anh ta tắt máy trước.",
"Dọa một người không còn gì để giấu, hóa ra rất mất công."]),
("6. Mười hai suất cơm","Nervous and humble; chị Thảo gruff but kind; warmth and small smile.",
["Tùng quay lại quán chị Thảo, đứng ngoài cửa đợi vãn khách mới dám vào. Anh nói, hôm trước em nói dối chị. Em có nợ thật.",
"Chị Thảo đang lau bàn, không ngẩng lên. Chị bảo, chị biết. Rồi chị đẩy sang mười hai suất cơm. Đi đi, nguội bây giờ.",
"Từ hôm đó, ban ngày anh giao cơm, tối anh bốc hàng thuê ở kho. Mệt, nhưng đồng nào kiếm được cũng là của mình."]),
("7. Tùng trả Mai","Humble, patient, tender; long quiet hope; the last sentence firm and simple.",
["Tùng mua một cuốn sổ mới. Dòng đầu tiên, anh ghi tên Mai. Tám mươi triệu. Trong đó có cả phần anh từng góp, nhưng anh không trừ.",
"Tháng đầu, anh trả được bốn triệu. Anh chuyển khoản, phần nội dung ghi, Tùng trả Mai, lần một. Mai không nhắn lại. Tháng thứ hai cũng vậy. Nhưng cô không chặn số anh.",
"Cứ đều như thế, phải hai mươi tháng mới xong. Lần này, không có cái nút nào bấm cho nhanh được."]),
("8. Anh ăn cơm chưa","The emotional peak: very quiet, two people across a road; his honest answer tired and real; the ending restrained, tender, no triumph.",
["Tháng thứ ba, Tùng dừng xe trước xưởng may đúng lúc tan ca. Mai bước ra giữa đám đông, và nhìn thấy anh.",
"Hai người đứng cách nhau mấy bước chân. Mai hỏi, anh ăn cơm chưa?",
"Vẫn là câu hỏi của ngày hôm ấy. Tùng có thể nói, anh ăn rồi. Nhưng anh đáp, anh chưa. Anh mệt lắm.",
"Mai không cười. Cô chưa tha thứ. Nhưng cô lấy trong túi ra một ổ bánh mì, bẻ làm đôi."]),
("9. Giá của một câu nói thật","Intimate, sincere advice to a friend, unhurried; never preachy; the last sentence slow.",
["Nếu được quay lại đêm đầu tiên, Tùng sẽ làm ba việc. Hỏi cho rõ mình thực nhận bao nhiêu, phải trả bao nhiêu. Dừng lại khi người ta đòi đọc danh bạ. Và gọi cho người thương mình, nói thật một câu.",
"Đêm đầu tiên, câu nói thật ấy đáng giá năm triệu đồng. Để càng lâu, nó càng đắt."]),
("10. Một ô cửa khác","Calm evening, then unease creeping in; the recorded phone line flat and robotic; the last two sentences slow, sombre, poetic.",
["Tối hôm ấy, Tùng về ngang quán chị Thảo. Đèn còn sáng mà không có khách. Chị ngồi một mình, điện thoại áp bên tai, trước mặt là cuốn sổ chi chít tên người.",
"Đầu dây bên kia, một giọng máy đều đều. Thuê bao quý khách vừa gọi, hiện không liên lạc được.",
"Chị gọi lại, lần thứ hai mươi. Người giữ tiền hụi của cả xóm đã không nghe máy từ sáng hôm qua.",
"Trong Xóm Nợ, một ô cửa vừa tắt đèn. Và một ô cửa khác vừa sáng lên."]),
])

def them(n,so,vi,doan):
    for h,d,p in T[n][1]:
        if h.split()[0]==so: p.insert(vi,doan); return
    raise SystemExit((n,so))
def muc(n,truoc,m):
    L=T[n][1]; i=[x[0].split()[0] for x in L].index(truoc); L.insert(i,m)
# tập 2
them(2,"4.",2,"Mẫu đơn nào cũng hỏi những câu giống nhau. Ảnh căn cước, khuôn mặt, danh bạ. Lần đầu tiên, Tùng còn khựng lại. Giờ thì anh bấm đồng ý mà không cần đọc.")
them(2,"7.",2,"Ngày nào phải trả chỗ nào, anh thuộc hơn cả ngày sinh của mình. Buổi sáng mở mắt ra, việc đầu tiên không phải là xem hôm nay có đơn không, mà là xem hôm nay tới lượt màu gì.")
them(2,"9.",2,"Tùng đứng giữa đường nghe hết câu ấy. Người ta bấm còi, anh cũng không hay. Tối hôm đó, anh lại mở cả bảy ứng dụng, xem cái nào còn cho mình vay.")
them(2,"10.",3,"Nếu ngày xe hỏng, anh hỏi Mai một câu, món nợ sẽ là ba triệu ba. Không phí, không phạt, không ai gọi lúc nửa đêm.")
# tập 3
them(3,"4.",3,"Mỗi người chỉ bị làm phiền vài phút. Nhưng cộng hai trăm mười bốn người lại, cả cuộc sống của Tùng đã bị đem ra giữa chợ.")
them(3,"5.",2,"Anh nhắn vào nhóm, bảo ảnh ghép đấy, em bị lấy cắp thông tin. Không ai trả lời. Bên dưới tin nhắn chỉ hiện một dòng, hai mươi sáu người đã xem.")
them(3,"8.",2,"Chỉ cần thêm một nhịp nữa thôi, có lẽ anh đã nói. Nhưng đúng lúc ấy, điện thoại rung trên chiếu. Tùng vội úp nó xuống, và câu nói thật trôi mất.")
them(3,"11.",2,"Nếu trả hết ngay đêm nay, sáng mai chị Thảo sẽ gọi anh quay lại. Mẹ sẽ ngủ yên. Không ai ở xưởng còn nhìn Mai như thế nữa. Mọi lý do đều nghe rất đúng.")
them(3,"9.",2,"Mẹ anh ở quê không dám nghe điện thoại nữa. Có hôm bà để máy trong chum gạo, đậy nắp lại, cho khỏi nghe tiếng chuông.")
# tập 4
them(4,"1.",1,"Ngoài đồng tiền một trăm, hai trăm nghìn, có cả mấy xấp hai mươi nghìn buộc dây chun. Đó là tiền tăng ca của Mai, mỗi đêm một ít, suốt hai năm.")
them(4,"3.",1,"Phía sau có một bà cụ chờ rút lương hưu. Bà cười, bảo cháu còn trẻ mà để dành giỏi quá. Tùng dạ một tiếng, không dám quay đầu lại.")
them(4,"4.",3,"Tối đến, anh bật đèn phòng, lần đầu tiên sau nửa tháng. Mai sang chơi, thấy anh cười, cô cũng cười theo. Cô bảo, đấy, em nói mà, rồi họ cũng phải thôi. Tùng gật đầu.")
them(4,"6.",1,"Anh gọi lại từng số. Số thì tắt máy, số thì không tồn tại. Có một lần đầu dây nhấc máy, và anh nghe thấy tiếng nhiều người cùng đang gọi điện, y như trong một văn phòng đông người. Rồi họ cúp.")
them(4,"9.",2,"Hôm sau, cô khoe đã viết tới tên chị Thảo, chú Lâm, cả chị tổ trưởng ở xưởng. Cô hỏi, còn sót ai không anh? Tùng bảo, em viết thế là đủ rồi. Anh đếm thử. Hai trăm tấm, cho một đám cưới chưa có chỗ làm.")
them(4,"10.",3,"Tối thứ sáu, Tùng đứng trước cửa phòng trọ của Mai. Đèn bên trong còn sáng, cô đang vừa viết thiệp vừa hát khe khẽ. Anh giơ tay định gõ cửa. Đứng mười phút, rồi anh hạ tay xuống, đi về.")
# tập 5
them(5,"2.",2,"Có những tin cô đọc hai lần. Có tin cô dừng lại, nhìn ngày tháng, rồi nhớ ra hôm đó hai đứa đang làm gì. Hôm đi xem nhẫn. Hôm cô gắp cho anh miếng thịt cuối cùng.")
them(5,"3.",2,"Tùng nói, anh sợ em lo. Mai lắc đầu. Anh không sợ em lo. Anh sợ em biết anh cần giúp. Hai cái đó khác nhau.")
them(5,"4.",0,"Đêm ấy, Tùng không ngủ được phút nào. Trời chưa sáng đã dắt xe ra khỏi ngõ, mà không biết mình sẽ đi đâu.")
them(5,"5.",4,"Người đàn ông vẫn cười. Anh ta bảo, lúc nào cần thì cứ gọi, cửa bên anh luôn mở. Tùng đứng dậy, trả tiền ly cà phê của mình, và xé mảnh giấy ghi số điện thoại ấy.")
them(5,"7.",3,"Tùng hỏi, mẹ có xấu hổ vì con không? Bà nghĩ một lát. Có chứ. Nhưng xấu hổ thì vài hôm là hết. Con mà có làm sao, mẹ biết sống thế nào.")
them(5,"8.",2,"Tùng nhìn hai cột số nằm cạnh nhau. Tám mươi mốt triệu. Gần đúng bằng số tiền trong cái túi vải của Mai.")
them(5,"9.",2,"Tùng đã đi qua cánh cổng này cả trăm lần để giao hàng. Chưa lần nào anh thấy nó xa như vậy.")
# tập 6
them(6,"2.",0,"Tùng tưởng người ta sẽ mắng mình dại. Nhưng không ai mắng cả.")
them(6,"3.",3,"Bước ra khỏi cổng, trời đã tối. Món nợ chưa biến mất, tiền cũng chưa quay về. Nhưng lần đầu tiên sau nhiều tháng, Tùng biết ngày mai mình phải làm gì.")
them(6,"4.",3,"Có một người bạn học cũ gọi lại ngay trong đêm. Bạn ấy nói nhỏ, tao cũng đang vay ba cái, chưa dám kể với vợ. Hai người nói chuyện tới gần một giờ sáng.")
them(6,"5.",1,"Tấm ảnh chữ đỏ cũng được gửi lại vài lần nữa. Nhưng giờ, người nhận được chỉ chụp lại, chuyển cho Tùng, kèm một câu. Thêm bằng chứng này em.")
them(6,"6.",3,"Mẹ ở lại với anh nửa tháng. Ngày bà về, bà nhét vào túi áo anh một mảnh giấy, ghi số điện thoại của chính bà, nét chữ to và run. Bà bảo, để con khỏi quên gọi.")
them(6,"7.",2,"Mỗi lần chuyển xong, anh gạch một dòng trong sổ, ghi số còn lại. Bảy mươi sáu. Bảy mươi hai. Con số đi xuống rất chậm. Nhưng nó đi xuống thật.")
them(6,"8.",4,"Cặp nhẫn mỏng vẫn nằm trong hộp, ở phòng Tùng. Không ai nhắc tới nó. Hai người ngồi trên vỉa hè, ăn hết ổ bánh mì.")
GHI={2:"""Quy tắc tính: vay F thì thực nhận 0,7F, hạn 7 ngày, mỗi tuần Tùng để ra khoảng 2 triệu; khoản mới = (nợ tới hạn − tiền có) ÷ 0,7.
10 → 12 (sau khi gửi mẹ 1,5 và cọc nhẫn 2) → 14,3 → 17,6 → 22,3 → 29,0 → 38,6 + phạt 1,4 = 40 triệu. Tiêu thật: 3,3 + 1,5 + 2 = 6,8 triệu.""",
3:"Phạt 2,5 triệu/ngày × 14 ngày = 35 triệu; 40 + 35 = 75 triệu. 2,5 triệu ÷ 300 nghìn ≈ 8,3 ngày chạy xe.",
4:"8 triệu/tháng (300 nghìn × 27 ngày) → 80 triệu mất 10 tháng. Còn 7 tuần tới cưới: 4 tháng trừ khoảng 10 tuần đã qua. 80 − 75 = 5; trả nhẫn 3, còn 2.",
5:"""Đã nhận: 3,5 + 7 + 8,4 + 10 + 12,3 + 15,6 + 20,3 + 27 ≈ 104 triệu. Đã trả: 5 + 10 + 12 + 14,3 + 17,6 + 22,3 + 29 + 75 ≈ 185 triệu. Chênh 81 triệu.
Lãi 500 nghìn/ngày trên 100 triệu: 0,5 × 365 ÷ 100 = 182,5%/năm. Sổ cưới lúc đầu truyện hơn 70 triệu vì mỗi tháng góp khoảng 3,5 triệu.""",
6:"80 ÷ 4 = 20 tháng."}
KC="""| Chi tiết | Mức chắc | Nguồn |
|---|---|---|
| Vay 5 nhận 3,5 triệu; phạt 300.000 đ/ngày; hạn 7–21 ngày; người vay phải vay nhiều ứng dụng | Có ca tương tự trên báo, đọc qua kết quả tìm kiếm | https://vneconomy.vn/cong-nhan-de-sap-bay-khi-vay-tin-dung-den-qua-mang.htm , https://nhandan.vn/ocop/lua-dao-vay-tien-qua-ung-dung-dien-thoai-di-dong-post722487.html |
| Ghép ảnh, gửi người thân và đồng nghiệp | Có trên báo, đọc qua kết quả tìm kiếm | https://daidoanket.vn/nhung-he-luy-khon-luong-khi-vay-tien-truc-tuyen.html |
| Lãi thỏa thuận tối đa 20%/năm, phần vượt không có hiệu lực | Điều 468 Bộ luật Dân sự 2015 | https://thuvienphapluat.vn/hoi-dap-phap-luat/co-duoc-thoa-thuan-muc-lai-suat-cao-hon-quy-dinh-khong-283525.html |
| Lãi gấp 5 lần trần trở lên (100%/năm) và thu lợi bất chính từ 30 triệu có thể bị xử lý hình sự | Điều 201 Bộ luật Hình sự, Nghị quyết 01/2021/NQ-HĐTP | https://tapchitoaan.vn/huong-dan-ap-dung-dieu-201-cua-blhs-va-viec-xet-xu-vu-an-cho-vay-lai-nang |
| Lời thoại, số tiền từng tuần, 42 cuộc gọi, các cảnh gia đình | **Dựng cho truyện** | |
"""
for n,(ten,M) in T.items():
    if n==2: continue   # tập 2 đã viết lại 24/12/2026: sửa thẳng ke-hoach/xom-no-s1-tap-2-kich-ban.md và assets/xom_no/s1t2/dao_dien.json
    s=f'# FM 93MHz – XÓM NỢ – Series 1: Tùng – Tập {n}: "{ten}"\n\nNhân vật hư cấu, lấy cảm hứng từ các vụ vay app có thật. Ghi chú này đặt ở mô tả và bình luận ghim, không đọc trong video. Hình dựng bằng code: `xom_no_code/tap{n}.js`.\n\n## Lời kể\n\n'
    for h,_,p in M: s+=f'### {h}\n'+'\n>\n'.join('> '+x for x in p)+'\n\n'
    s+=f'## Cách tính các con số trong tập\n{GHI[n]}\n\n## Trạng thái kiểm chứng\n{KC}'
    open(f'ke-hoach/xom-no-s1-tap-{n}-kich-ban.md','w').write(s)
    os.makedirs(f'assets/xom_no/s1t{n}',exist_ok=True)
    json.dump({'chung':CHUNG,**{h.split()[0]:d for h,d,_ in M}},open(f'assets/xom_no/s1t{n}/dao_dien.json','w'),ensure_ascii=False,indent=1)
    print(n,ten,len(M),'mục',sum(len(x.split()) for _,_,p in M for x in p),'chữ')
