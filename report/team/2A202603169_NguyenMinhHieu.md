# Báo cáo cá nhân Day 22 OMS — Nguyễn Minh Hiếu (2A202603169)

## Phần việc phụ trách

Sửa prelabel `work_noisy.xml` trên 10 ảnh `w11`–`w20` (job 3 và 4 của task OMS). Phần này chỉ có box, không có pose; pose `w13` và `w20` do Dũng làm.

## Đóng góp và kiểm chéo

Tôi chạy checker trên prelabel trước khi sửa: 3 ERROR và 1 REVIEW. Tuy vậy, phần lớn lỗi prelabel nằm ở chỗ checker không thấy được, nên tôi đi lần lượt từng ảnh:

| Ảnh | Prelabel | Tôi sửa |
|---|---|---|
| `w11` | person seat S1, thiếu người ghế phải | S1 → S3, thêm person S5 |
| `w12` | person S3 thiếu belt; "person" S5 | belt `unknown` (người cúi, tối); S5 thực ra là thùng carton → item |
| `w13` | chỉ có child_seat + item | thêm trẻ trong ghế trẻ S3 |
| `w14` | hai box person gần trùng ở S3 | xóa một box |
| `w16` | person S3 `belt=fastened` | ghế trống, chỉ có bóng tối → xóa |
| `w18` | hai child_seat | thêm sơ sinh trong ghế S3 |
| `w19` | "person" S3, person S5 thiếu belt | S3 là balo → item; S5 `not_fastened` |
| `w20` | hai child_seat | thêm trẻ trong ghế S5 |

Tôi giữ box prelabel khi mép khớp ảnh, ví dụ child_seat `w16`. Box nào lệch so với phần nhìn thấy thì tôi vẽ lại.

Tôi bỏ sót hai chỗ, đều do Nam và lượt độc lập của Khải phát hiện:

- `w15` S5: tôi giữ nhãn adult của prelabel. Thực tế đó là trẻ ngồi trong ghế trẻ, và ghế trẻ đó cũng chưa có box.
- `w17`: tôi chỉ chỉnh hai child_seat và không nhận ra trẻ ở ghế trái.

Ngoài ra tôi quên bật `can_review` cho trẻ `w13`, nên checker before báo `R_CHILD_REVIEW_FLAG`. Bài học: không tin số box của prelabel. Mỗi ghế trẻ phải kiểm có người ngồi hay không.

## Bằng chứng

- Bản before so với after: `exports/before/oms.xml` và `exports/after/oms.xml`.
- `reports/noisy/issues.csv`: `E_SEAT_LAYOUT` `w11`, `E_SCHEMA` `w12`/`w19`, `R_DUP_SEAT` `w14`.
- Annotation:
  - `865da63d190cf090-b1`, `-b2` (`w11`)
  - `aa8c7f45444d6f79-b2` (`w12`)
  - `a227a59d85cedf62-b2` (`w13`)
  - `16596c5ce08d9d01-b1` (`w14`)
  - `a9386ad6dd959ee4-b2` (`w18`)
  - `d040befb22eec86a-b1`, `-b2` (`w19`)
  - `693a2f20979fcd5f-b3` (`w20`)
- Review log: các dòng reviewer = Nguyễn Minh Hiếu.
