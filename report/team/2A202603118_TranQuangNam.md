# Báo cáo cá nhân Day 22 OMS — Trần Quang Nam (2A202603118)

## Phần việc phụ trách

Tôi là trưởng nhóm và giữ vai người E (reviewer) cho cả 20 ảnh OMS và 8 ảnh pose. Phần việc gồm:

- Chốt cách đọc seat map `zoe_rear_v1` với cả nhóm sau calibration.
- Chạy checker trên prelabel, bản before và bản after.
- Đối chiếu lượt 1 với lượt gán độc lập của Khải.
- Sửa nhãn trong task chính rồi export `exports/after`.
- Điền phiếu QC 4 và review log, viết phần quyết định trong báo cáo nhóm.
- Chạy `strip-metadata`, `verify-submission` và gắn tag nộp.

## Đóng góp và kiểm chéo

- **Quy tắc review đặt trước khi mở lượt 2.** Trước khi đọc XML của Khải, tôi thống nhất với nhóm ba điểm:
  - Bất đồng về lớp, tuổi hay thiếu box thì luôn quay lại xem ảnh, không lấy theo đa số.
  - Belt chỉ đổi khi thấy rõ dây.
  - IoU giữa hai lượt chỉ để phát hiện chỗ lệch, không dùng để chấm ai đúng.
- **Kiểm chéo phần của Hiếu (`w11`–`w20`).** Hiếu sửa đúng gần hết lỗi prelabel. Tôi tìm thêm ba lỗi: thiếu trẻ `w17`, thiếu child_seat `w15`, và `w15` S5 vẫn mang nhãn adult của prelabel. Cả ba đều nằm trong danh sách gán lần hai nên công cụ so sánh bắt được ngay.
- **Kiểm chéo phần của Dũng và Thành.**
  - `w09`: box chỉ ôm lưng áo. Tôi mở rộng ra tay và chân đến đáy ảnh.
  - `w12`: mép phải rộng hơn tay áo khoảng 20 px.
  - `w02`: belt đổi từ `unknown` sang `not_fastened`, vì dây treo rõ ở cột C.
- **Ca tôi tự quyết: `w15` S3 belt.** Hai lượt bất đồng (`not_fastened` / `unknown`). Tăng sáng thấy dây trái treo dọc cột, không vắt qua váy nên tôi giữ `not_fastened`. Dòng này ghi `ignored` trong log, vì gold không chấm belt nhưng Coach vẫn cần đối chiếu.
- **Quyết định bàn giao.** Đề xuất Release cho bản after, nhưng tôi ghi rõ hai chỗ có thể kéo kết luận về Hold: `w05` quá tối và vùng S3 của `w09`. Lượt 1 đứng riêng có khoảng 6/39 đơn vị sai, nên nếu không có review thì đó là Rework.

## Bằng chứng

- [`qc/qc_form.csv`](../../qc/qc_form.csv), [`qc/review_log.csv`](../../qc/review_log.csv) (các dòng reviewer = Trần Quang Nam).
- Checker: before 0 ERROR / 7 REVIEW, after 0 ERROR / 9 REVIEW. 8 dòng `R_PENDING` là cố ý, dòng còn lại là `R_SCOPE` `w03`.
- Annotation đã sửa:
  - `bfbfd55b1e3ce714-b1` (`w09`)
  - `aa8c7f45444d6f79-b1` (`w12`)
  - `74ee075b719f8332-b2`, `-b3` (`w15`)
  - `1de5b86e08166adf-b2` (`w17`)
  - `a227a59d85cedf62-b2` (`w13`, `can_review`)
  - skeleton S3 của `w08`
- Báo cáo nhóm: mục "QC và quyết định bàn giao".
