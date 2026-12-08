# Báo cáo cá nhân Day 22 OMS — Võ Duy Thành (2A202603211)

## Phần việc phụ trách

- **Dựng môi trường.**
  - Tạo `.venv`, chạy `pytest`, `preflight` và `install-pack` với gói `class-a-student`. Checksum khớp và lệnh sinh `work/images.jsonl` cùng `qc/pack_manifest.jsonl`.
  - Dựng CVAT cho nhóm:
    - `class-a-LabelKing-OMS`: 20 ảnh, segment 5, overlap 0, 4 job.
    - `class-a-LabelKing-Pose`: 8 ảnh, segment 4, 2 job.
    - `…-OMS-R2` và `…-Pose-R2` cho lượt gán độc lập của Khải.
  - Labels dán từ `config/cvat_oms_labels.json` và `config/cvat_pose_labels.json`.
- **Gán OMS** ảnh trống `w01`–`w05`.
- **Gán pose** `w01`, `w03`, `w04`, `w05`.
- **Export** bản before ở cấp task bằng CVAT for images 1.1, không kèm ảnh.

## Đóng góp và kiểm chéo

- **Kiểm task trước khi chia việc.** Thứ tự ảnh trong cả hai task đúng theo tên (lexicographical). Job OMS chia thành frame 0–4, 5–9, 10–14, 15–19. Upload `work_noisy.xml` xong thì export thử: đủ 19 box của 10 ảnh `w11`–`w20`.
- **Ảnh tối.** Tôi viết script nhỏ (để trên máy, không nộp) để xuất bản tăng sáng có lưới 50 px. Nhờ đó cả nhóm đọc được tọa độ mép box và nhận ra `w05` có sơ sinh trong ghế quay ngược. Ảnh gốc của `w05` gần như đen.
- **Ca tôi xử lý: `w04` và `w05`.**
  - `w04`: trẻ trong ghế trẻ, gán child và bật `can_review`. Chân trẻ thò ra tới mép trái nên `xtl=0`.
  - `w05`: chỉ thấy chân và tất của trẻ. Tôi gán person child kèm child_seat S3, nhưng không vẽ skeleton vì không có mốc đầu. Nam đồng ý giữ cách này.
- **Lỗi của tôi được sửa.** `w02` tôi để belt `unknown`. Nam chỉ ra dây ghế phải treo dọc cột C, nên phải là `not_fastened`.
- **Pose `w03` S3.** Người cúi gập nên chỉ có 4 điểm visible. Tôi để `UNCERTAIN_SCOPE` và ghi lý do thay vì đoán vị trí vai.

## Bằng chứng

- Annotation:
  - `4dd4babc76e23466-b1` (`w01`)
  - `3b9f1166138f40e0-b1` (`w02`)
  - `9a8d59567e9aa209-b1`, `-b2` (`w03`)
  - `7fceb871ac636a18-b1`, `-b2` (`w04`)
  - `ccd364e53932983f-b1`, `-b2` (`w05`)
- Skeleton: `4dd4babc76e23466-p1`, `9a8d59567e9aa209-p1`, `9a8d59567e9aa209-p2`, `7fceb871ac636a18-p1`.
- [`exports/before/oms.xml`](../../exports/before/oms.xml), [`exports/before/pose.xml`](../../exports/before/pose.xml).
- Dòng `d22_wa02.jpg`, `d22_wa05.jpg`, `d22_wa03.jpg` (`R_SCOPE`) trong [`qc/review_log.csv`](../../qc/review_log.csv).
