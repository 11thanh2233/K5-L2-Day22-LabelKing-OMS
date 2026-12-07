# Nộp bài Day 22 OMS

## Loại bài

Bài nhóm 4–5 thành viên. Mỗi thành viên nộp lại cùng URL fork của nhóm bằng tài khoản LMS cá nhân.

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
src/                            # mã bonus nếu làm
```

Điền [TEAM.md](TEAM.md) và [báo cáo nhóm](report/team/group_report.md). Mỗi thành viên sao chép [mẫu cá nhân](report/team/MSSV_HoTen.md), đổi tên theo MSSV và họ tên không dấu, không có khoảng trắng. Có thể viết liền tên hoặc dùng dấu gạch dưới giữa các phần tên, ví dụ `2A20260000_NguyenVanAn.md` hoặc `2A20260000_Nguyen_Van_An.md`. Giữ cùng MSSV giữa `TEAM.md` và tên tệp.

Sao chép [mẫu phiếu QC](data/templates/qc_form.csv), trả lời đủ 8 mục bằng `yes`, `no` hoặc `N/A` kèm bằng chứng và người kiểm. Dùng [mẫu review log](data/templates/review_log.csv) để ghi từng bất đồng hoặc vấn đề và cách xử lý. Giữ nguyên `qc/pack_manifest.jsonl` do lệnh cài gói tạo.

## Kiểm tra và nộp

1. Dùng terminal đã [kích hoạt `.venv`](README.md#cài-và-kiểm-tra) để chạy [lệnh tự kiểm](STUDENT_LAB.md#lệnh-tự-kiểm). Xác nhận cả hai bản OMS có 20 ảnh và hai bản Pose có 8 ảnh đúng phạm vi. Xử lý mục `R_CHILD_REVIEW_FLAG` và dùng bằng chứng trong báo cáo để giải thích các mục REVIEW còn lại.
2. Nếu phần `<meta>` trong XML chứa email, thông tin tài khoản hoặc URL nội bộ, bỏ khối `<meta>…</meta>` khỏi bản nộp public. Giữ thẻ `<annotations>` và mọi thẻ `<image>`. Chạy lại checker sau khi sửa.
3. Chạy `python -m oms_lab verify-submission` từ gốc fork. Lệnh kiểm phạm vi và kích thước ảnh trong bốn XML theo manifest, tám câu QC, báo cáo khớp MSSV trong `TEAM.md` và schema của bản cuối. Nếu kích thước lệch manifest, xuất lại nhãn từ task dùng JPEG gốc. Mỗi skeleton bản cuối cần nhãn `person` và box `person` cùng ảnh, cùng ghế. Đối chiếu độ đầy đủ của pose và bằng chứng bằng mắt.
4. Kiểm `git status --short`, stage các tệp cần nộp rồi chạy `git diff --cached --name-only` trước khi commit và push. Giữ ảnh lớp, gói ZIP, prelabel và thông tin đăng nhập trên máy lab.
5. Tại commit nộp cuối, chạy `git tag day22-submission` và `git push origin day22-submission`. Mở fork trong cửa sổ riêng tư để xác nhận người chấm thấy tag và đủ tệp. Mỗi thành viên nộp cùng URL fork public tại mục Day 22 trên LMS. Nếu LMS yêu cầu SHA, lấy bằng `git rev-parse day22-submission`.

## Hạn nộp

Theo mốc trường hợp cụ thể trên LMS. Mốc theo skeleton là **23:59 GMT+7 ngày lab** cho ca sáng và **11:59 GMT+7 ngày hôm sau** cho ca chiều.
