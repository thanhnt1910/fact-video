# Hẹn video Xóm Nợ lên page Facebook

Chung repo với Nếp Xưa nhưng tách riêng nhánh, mã bí mật, sổ hẹn và workflow. Repo này công khai:
không ghi token hay App Secret vào bất kỳ file nào ở đây.

Nếp Xưa gửi qua đường Reels (video dọc, tối đa 90 giây). Video Xóm Nợ khung ngang, dài 6-7 phút nên gửi
qua đường video thường của page.

## Cài một lần

1. Lấy Page token của page mới, dùng lại app Meta đang chạy. Khi Facebook hỏi chọn page, tích thêm page mới
   và giữ nguyên các page cũ.
2. Vào Settings > Secrets and variables > Actions của repo, thêm 2 secret:
   - `FB_PAGE_ID_XOM_NO`
   - `FB_PAGE_TOKEN_XOM_NO`

   Không sửa `FB_PAGE_ID` và `FB_PAGE_TOKEN`, hai mã đó là của Nếp Xưa.
3. Đẩy `dang.json` với lệnh `{"kiem_token": true}`, rồi xem `ket-qua-dang.json`: `page` phải đúng tên,
   `dung_page` là `true`, `thieu_quyen` để trống.

## Hẹn video

Ghi `ke-hoach/dang-fb-xom-no/dang.json` rồi đẩy lên nhánh `claude/sleepy-hamilton-44obo2`. Commit này không được có
`[skip ci]`, nếu có thì GitHub không chạy.

```json
{
 "xem_truoc": true,
 "hen": [
  {"tap": "s1t1", "gio": "2026-12-28T19:00:00+07:00", "duyet": true}
 ]
}
```

- `tap`: tên thư mục trong `assets/xom_no`. `s1` là Xóm Nợ, `s2` là Vỡ hụi, `s3` là Việc nhẹ.
- `duyet: true` chỉ ghi khi chủ kênh đã duyệt đúng tập và giờ đó.
- `xem_truoc: true` chỉ kiểm. Muốn hẹn thật phải ghi `false`.

Lời viết kèm video theo kiểu ngắn như tập 1: dòng đầu của mục "Tiêu đề" trong `dang/bai-dang.md`, dưới là
`#XomNo #FM93MHz`. Mục "Bài đăng", bình luận ghim và bình luận nguồn không được tự đăng.

Sau khi video lên 30 đến 60 phút, page tự bình luận câu hỏi cuối cùng của mục "Bài đăng", mỗi video một lần, mỗi tập
một giờ khác nhau. Lịch chạy nằm ở nhánh `main`, file `.github/workflows/binh-luan-fb-xom-no.yml`. Video đăng tay không
được tự bình luận.

Lịch định kỳ của GitHub hay trễ vài tiếng, nên các lượt tự nối nhau mỗi 3 giờ bằng bộ hẹn giờ của GitHub. Cần có mục này
trong Settings > Environments của repo: tên `cho-3-gio`, bật Wait timer 180 phút. Thiếu mục này thì bình luận vẫn lên
nhưng có thể trễ. Hết tập chờ bình luận thì chuỗi tự dừng, có tập mới thì lịch định kỳ nối lại.

Xem các bài đang hẹn: `{"kiem_lich": true}`. Huỷ bài đã hẹn thì làm trong Meta Business Suite.

## Thay video của tập đang hẹn

Sửa video sau khi đã hẹn thì Facebook vẫn giữ file cũ. Đẩy file mới lên trước, rồi ghi:

```json
{"xem_truoc": true, "thay": [{"tap": "s1t3", "duyet": true}]}
```

Script kiểm bài cũ trên page (chưa lên sóng, đúng giờ, đúng lời viết), gửi file mới, xoá bài cũ rồi hẹn lại đúng giờ cũ.
Phải còn ít nhất 20 phút trước giờ đăng. `xem_truoc: true` chỉ kiểm.

## Script tự chặn

- Tập chưa duyệt, thiếu video, bìa hoặc bài viết, đã có trong sổ, hoặc nội dung đã có trên page.
- Quá 2 bài một ngày, hai bài cách nhau dưới 3 giờ, giờ đăng dưới 20 phút hoặc xa hơn 29 ngày.
- Token không thuộc page đã khai, hoặc mã page trùng với Nếp Xưa.
- Một tập lỗi thì không gửi tập nào.

Tập ghi `khong-ro` trong `da-hen.json` là lúc gửi bị mất mạng. Xem lịch trên page: có bài rồi thì đổi thành
`da-hen`, chưa có thì xoá mục đó rồi hẹn lại.

Chạy kiểm tra trên máy: `python xom_no_code/test_dang_fb.py` và `python xom_no_code/test_binh_luan_fb.py`
