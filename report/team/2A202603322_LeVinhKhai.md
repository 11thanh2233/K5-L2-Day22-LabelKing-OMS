# Báo cáo cá nhân Day 22 OMS — Lê Vĩnh Khải (2A202603322)

## Phần việc phụ trách

- Người D: gán độc lập lần hai trên task riêng `class-a-LabelKing-OMS-R2` (OMS `w08`, `w11`, `w13`, `w15`, `w17`) và `class-a-LabelKing-Pose-R2` (pose `w08`, `w13`, `w20`). Gán từ ảnh trống, không import prelabel, không mở XML của lượt 1 cho tới khi cả hai lượt đã export.
- Viết công cụ bonus [`src/double_pass.py`](../../src/double_pass.py) cùng test [`src/test_double_pass.py`](../../src/test_double_pass.py) để reviewer so hai lượt.

## Đóng góp và kiểm chéo

- **Lượt độc lập.** Tôi gán đủ lớp và thuộc tính trên 5 ảnh. Hai chỗ lượt của tôi khác lượt 1 và sau đó được chọn:
  - `w15` S5 là trẻ trong ghế trẻ: child, `can_review`, thêm child_seat.
  - `w17` có trẻ ở ghế trái.
  - Box của tôi ôm sát phần nhìn thấy. IoU với lượt 1 nằm trong khoảng 0.93–0.99.
- **Chỗ tôi bị bác.** Belt `w15` S3 tôi để `unknown` vì vùng ngực tối. Nam xem lại thấy dây treo dọc cột C nên giữ `not_fastened`. Tôi đồng ý, ghi `ignored` trong log.
- **Công cụ so sánh** dùng lại `oms_lab.match` và `oms_lab.xmlio` của repo, không thêm thư viện mới.
  - Box: báo box thiếu ở một lượt, lớp hoặc thuộc tính khác nhau, và IoU dưới ngưỡng rubric (0.70 hoặc 0.85 theo cạnh ngắn).
  - Pose: ghép theo `seat`, đếm điểm khác trạng thái và điểm lệch quá dung sai. Công cụ thử lật trái/phải ảnh để bắt lỗi đánh ID theo giải phẫu.
  - Trên bộ ca sáng, công cụ báo 6 khác biệt OMS và 2 pose. Ca đảo ID trẻ `w08` của lượt 1 (14 điểm lệch, lật còn 6) là thứ nhìn mắt rất dễ bỏ qua.
  - Đầu ra cùng cột với `review_log.csv`, `status=open`. Công cụ không tự sửa nhãn.
- **Test** (`python -m pytest src -q`, 4 ca):
  - Hai lượt giống nhau thì không báo gì.
  - Thiếu child_seat và lệch `age`/`can_review`.
  - Box lỏng dưới ngưỡng 0.85, dựng theo đúng ca `w09`.
  - Đảo ID trái/phải.
- **Giới hạn.** Công cụ không phát hiện người mà cả hai lượt cùng bỏ sót. Ghép pose theo ghế sẽ sai nếu một ghế có hai người, ví dụ người lớn bế trẻ.

## Bằng chứng

- Kết quả chạy: `reports/double/oms.csv` (6 dòng) và `reports/double/pose.csv` (2 dòng), so `exports/before` với bản export R2. Sau review, `oms_after.csv` chỉ còn dòng belt `w15`.
- Dòng `d22_wa15.jpg`, `d22_wa17.jpg`, `d22_wa08.jpg` trong [`qc/review_log.csv`](../../qc/review_log.csv).
- Báo cáo nhóm: mục "Hai lượt gán độc lập" và "Bonus".
