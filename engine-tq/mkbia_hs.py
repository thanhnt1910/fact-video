import sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
sys.path.insert(0,'/home/claude/ink')
from hs_data import EPS
F='/home/claude/fact-video/assets/bia/fonts/Oswald.ttf'
L={2:('HỒNG MÔN YẾN','MÚA KIẾM THẬT?'),3:('PHÁ NỒI CHÌM THUYỀN','CÓ THẬT KHÔNG?'),4:('CHÔN SỐNG HÀNG BINH','CÓ THẬT KHÔNG?'),5:('ĐỐT CUNG A PHÒNG','CÓ THẬT KHÔNG?'),6:('HÀN TÍN CHUI HÁNG','CÓ THẬT KHÔNG?'),7:('TIÊU HÀ ĐUỔI HÀN TÍN','CÓ THẬT KHÔNG?'),8:('ĐẨY CON XUỐNG XE','CÓ THẬT KHÔNG?'),9:('MỘT CHÉN CANH','CÓ THẬT KHÔNG?'),10:('TIẾNG TIÊU CAI HẠ','CÓ THẬT KHÔNG?'),11:('THẬP DIỆN MAI PHỤC','CÓ THẬT KHÔNG?')}
NOTE={
2:('Chắc chắn: Sử ký, Hạng Vũ bản kỷ chép Hạng Trang múa kiếm, Hạng Bá múa che, Phàn Khoái xông vào, Lưu Bang viện cớ đi vệ sinh để thoát.','Chưa rõ: lời thoại chi tiết trong tiệc là do Tư Mã Thiên ghi lại, không có biên bản nào khác để đối chiếu.','Sử ký, Hạng Vũ bản kỷ'),
3:('Chắc chắn: Sử ký chép Hạng Vũ cho đánh chìm thuyền, đập vỡ nồi, đốt lều, chỉ mang ba ngày lương, rồi đánh chín trận.','Chưa rõ: chuyện ông "liều" hay "tính toán" là cách hiểu của người đời sau; Sử ký chỉ chép hành động.','Sử ký, Hạng Vũ bản kỷ'),
4:('Chắc chắn: Sử ký chép hơn hai mươi vạn lính Tần bị chôn ở phía nam thành Tân An; chỉ Chương Hàm, Trưởng sử Hân, đô úy Ế được giữ lại.','Chưa rõ: con số hai mươi vạn là con số trong Sử ký, chưa có hài cốt hay khảo cổ nào xác nhận.','Sử ký, Hạng Vũ bản kỷ'),
5:('Chắc chắn: Sử ký chép Hạng Vũ đốt cung thất nhà Tần, lửa ba tháng chưa tắt; Sử ký cũng chép cung A Phòng chưa xây xong.','Chưa rõ: cung nào bị đốt (nhiều khả năng ở Hàm Dương) là suy luận. Việc "đốt A Phòng ba tháng" bắt nguồn từ bài phú của Đỗ Mục đời Đường.','Sử ký, Hạng Vũ bản kỷ; Sử ký, Tần Thủy Hoàng bản kỷ; Đỗ Mục, A Phòng cung phú; báo cáo khai quật nền cung A Phòng'),
6:('Chắc chắn: Sử ký chép Hàn Tín chui qua háng một thanh niên ở Hoài Âm.','Chưa rõ: Hàn Tín nhịn vì chí lớn là cách hiểu của người sau; Sử ký không ghi ông nghĩ gì lúc đó.','Sử ký, Hoài Âm Hầu liệt truyện'),
7:('Chắc chắn: Sử ký chép Hàn Tín bỏ trốn, Tiêu Hà không kịp tâu mà tự đuổi theo, rồi dẫn ông về.','Chưa rõ: "dưới ánh trăng" là phần người sau thêm; Sử ký không nói đó là đêm trăng.','Sử ký, Hoài Âm Hầu liệt truyện; Sử ký, Tiêu tướng quốc thế gia'),
8:('Chắc chắn: Sử ký chép Lưu Bang mấy lần đẩy con xuống xe, Hạ Hầu Anh mỗi lần nhặt lên và chở đi.','Chưa rõ: chuyện Lưu Bang nhiều lần muốn chém Hạ Hầu Anh được ghi trong cùng truyện, chi tiết lời nói không có nguồn khác.','Sử ký, Phàn Lịch Đằng Quán liệt truyện; Sử ký, Hạng Vũ bản kỷ'),
9:('Chắc chắn: Sử ký chép Hạng Vũ đặt Thái công lên thớt cao, dọa nấu; Lưu Bang đáp xin chia một chén canh.','Chưa rõ: Lưu Bang nói vì lạnh lùng hay vì mưu mẹo là cách hiểu của người sau.','Sử ký, Hạng Vũ bản kỷ'),
10:('Chắc chắn: Sử ký chỉ chép Hạng Vũ nghe quân Hán hát nhạc Sở bốn phía rồi uống rượu, hát trong trướng.','Chưa rõ: việc gán kế hát nhạc Sở cho Trương Lương là cách kể lại của người sau; Sử ký không có cây tiêu.','Sử ký, Hạng Vũ bản kỷ'),
11:('Chắc chắn: Sử ký chép Hạng Vũ bị quân Hán và chư hầu vây mấy lớp ở Cai Hạ, sau đó chỉ còn tám trăm kỵ binh phá vây.','Chưa rõ: Thập diện mai phục là tên một bản nhạc tỳ bà, không phải cụm từ trong Sử ký; niên đại sáng tác bản nhạc chưa xác định.','Sử ký, Hạng Vũ bản kỷ; tư liệu về khúc tỳ bà Thập diện mai phục'),
}
for e in EPS:
    k=e['k'];d=f'/home/claude/fact-video/han-so-short/tap-{k:02d}-{e["slug"]}';os.makedirs(d,exist_ok=True)
    subprocess.run(['cp',f'/home/claude/ink/out/hs{k}.mp4',d+'/video.mp4'],check=True)
    subprocess.run(['cp',f'/tmp/q{k}.jpg','/tmp/c.jpg'],check=True)
    l1,l2=L[k]
    im=Image.open('/tmp/c.jpg').convert('RGB').resize((1080,1920));im=ImageEnhance.Brightness(im).enhance(.85)
    ov=Image.new('RGBA',(1080,1920),(0,0,0,0));dd=ImageDraw.Draw(ov);dd.rectangle((0,100,1080,640),fill=(0,0,0,238));dd.rectangle((0,1650,1080,1920),fill=(0,0,0,235))
    im=Image.alpha_composite(im.convert('RGBA'),ov);dr=ImageDraw.Draw(im)
    sz=150
    while ImageFont.truetype(F,sz).getlength(l1)>1000:sz-=6
    dr.text((540,200),l1,font=ImageFont.truetype(F,sz),fill=(255,255,255),anchor='mt',stroke_width=4,stroke_fill=(0,0,0))
    dr.text((540,400),l2,font=ImageFont.truetype(F,120),fill=(255,200,40),anchor='mt',stroke_width=4,stroke_fill=(0,0,0))
    dr.text((540,1780),'HÁN SỞ · TRUYỆN HAY SỬ?',font=ImageFont.truetype(F,56),fill=(255,255,255),anchor='mm',stroke_width=3,stroke_fill=(0,0,0))
    im.convert('RGB').save(d+'/bia.jpg',quality=92)
    q=e['paras'][-1][-2]
    open(d+'/tieu-de.md','w').write(e['title']+'\n\n'+e['tags']+'\n')
    a,b,src=NOTE[k]
    open(d+'/binh-luan-ghim.md','w').write(q+'\n\n'+a+'\n\n'+b+'\n\nNguồn: '+src+'\n\n'+e['tags']+'\n')
    open(d+'/loi-ke.md','w').write('\n\n'.join(' '.join(p) for p in e['paras'])+'\n')
print('ok')
