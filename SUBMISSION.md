# Nộp bài Day 22 OMS

## Tên repo nộp

Mỗi nhóm dùng một fork public của [repo đề](https://github.com/VinUni-AI20k/K5-L23-Day22-OMS). Tên repo theo mẫu `K5-<Level>-DAY22-<TenNhom>-OMS`, ví dụ `K5-L3-DAY22-Nhom01-OMS`. Lấy Level đúng theo lớp trên LMS và viết tên nhóm không dấu, không khoảng trắng.

## Tệp cần có trong fork

```text
TEAM.md
exports/before/oms.xml
exports/before/pose.xml
exports/after/oms.xml
exports/after/pose.xml
qc/pack_manifest.jsonl
qc/qc_form.csv
qc/review_log.csv
report/team/group_report.md
report/team/<MSSV>_<HoTen>.md
```

Trong `TEAM.md`, ghi tên nhóm, ca, Level, mã bộ và phân công. Mỗi thành viên viết báo cáo theo mẫu tên trên, ghi việc đã làm và phần đã kiểm chéo. Báo cáo nhóm lưu cách chạy lại và lý do chọn Release/Hold/Rework dựa trên bằng chứng.

Sao chép [mẫu phiếu QC](data/templates/qc_form.csv), trả lời đủ 8 mục bằng `yes`, `no` hoặc `N/A` kèm bằng chứng và người kiểm. Dùng [mẫu review log](data/templates/review_log.csv) để ghi từng bất đồng hoặc vấn đề và cách xử lý. Giữ nguyên `qc/pack_manifest.jsonl` do lệnh cài gói tạo.

## Kiểm tra và nộp

1. Chạy [lệnh tự kiểm](STUDENT_LAB.md#lệnh-tự-kiểm). Xác nhận cả hai bản OMS có 20 ảnh và hai bản Pose có 8 ảnh đúng phạm vi. Dùng bằng chứng trong báo cáo để giải thích những mục REVIEW còn lại.
2. Nếu phần `<meta>` trong XML chứa email, thông tin tài khoản hoặc URL nội bộ, bỏ khối `<meta>…</meta>` khỏi bản nộp public. Giữ thẻ `<annotations>` và mọi thẻ `<image>`. Chạy lại checker sau khi sửa.
3. Kiểm `git status --short`, rồi stage các tệp được liệt kê ở trên. Chạy `git diff --cached --name-only` trước khi commit và push. Giữ ảnh lớp, gói ZIP, prelabel và thông tin đăng nhập trên máy lab.
4. Mở fork GitHub trong cửa sổ riêng tư để kiểm người chấm thấy đủ tệp. Mỗi thành viên nộp cùng URL fork public tại mục Day 22 trên LMS bằng tài khoản cá nhân. Theo hạn GMT+7 mà lớp công bố trên LMS.
