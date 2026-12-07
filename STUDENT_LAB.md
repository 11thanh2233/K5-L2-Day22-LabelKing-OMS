# Day 22 — Bài lab OMS

Nhóm 4–5 người. Thời gian làm: 3–4 giờ. Không chấm bằng số dòng cảnh báo của script. Script chỉ chỉ chỗ cần mở ảnh.

## Bước 0 — Fork và clone

Một thành viên [fork repo đề](https://github.com/VinUni-AI20k/K5-L23-Day22-OMS) cho cả nhóm. Đặt fork public và đặt tên theo [quy ước](SUBMISSION.md#tên-repo-nộp). Chọn **Code → HTTPS** trên trang fork, sao chép URL rồi chạy `git clone URL_FORK` với URL vừa sao chép. Mở thư mục clone và làm [bước cài đặt](README.md#cài-và-kiểm-tra).

## Việc cần nộp

Chỉ nộp 20 ảnh bài làm `d22_w01`–`d22_w20`. Không nộp demo, không nộp calibration, không nộp ảnh, không nộp gold.

1. `exports/before/oms.xml` và `exports/before/pose.xml` — export sau lần gán đầu, trước khi reviewer sửa.
2. `exports/after/oms.xml` và `exports/after/pose.xml` — export sau khi đã sửa theo review.
3. `qc/qc_form.csv` — 8 câu QC 4, người kiểm, bằng chứng. Mẫu: `data/templates/qc_form.csv`.
4. `qc/review_log.csv` — từng issue: mở, xác nhận, bỏ qua (có lý do), hoặc đã sửa.
5. `report/team/group_report.md` — 3 đến 5 trang gồm seat map, ca khó, before/after, quyết định Release/Hold/Rework và lệnh chạy lại.
6. `TEAM.md`, báo cáo từng thành viên và `qc/pack_manifest.jsonl`. Xem [cây bài nộp](SUBMISSION.md#tệp-cần-có-trong-fork).

OMS và pose là hai file XML, CVAT for images 1.1. `oms.xml` chứa box của cả 20 ảnh. `pose.xml` chỉ chứa 8 ảnh có `pose_required=true`. `work_noisy.xml` là nhãn khởi tạo để sửa, không phải bản nộp.

## Lấy ảnh của lớp

Ca sáng dùng `class-a-student.zip`, ca chiều dùng `class-b-student.zip`. Giải nén ngoài fork. Từ thư mục clone, thay đường dẫn sau bằng thư mục giải nén chứa `data/` rồi chạy lệnh:

```text
python -m oms_lab install-pack --pack "../class-a-student"
```

Lệnh kiểm SHA-256 của 20 ảnh, giữ manifest demo/calibration và tạo `work/images.jsonl` cho checker. Có thể chạy lại với cùng gói. Giữ nguyên `qc/pack_manifest.jsonl` để Coach chọn đúng bộ khi chấm.

Các trường `pose_required` và `prelabel` trong manifest cho biết mỗi ảnh cần làm gì.

Seat map: `config/seat_maps/zoe_rear.json`.

| File | Việc |
|---|---|
| `d22_c01`–`d22_c04` | Calibration, cả nhóm, không nộp |
| `d22_w01`, `d22_w03`, `d22_w04`, `d22_w05`, `d22_w08`, `d22_w09` | Ảnh trống (`prelabel=none`). Vẽ OMS và pose. |
| `d22_w02`, `d22_w06`, `d22_w07`, `d22_w10` | Ảnh trống. Chỉ OMS, không pose. |
| `d22_w11`, `d22_w12`, `d22_w14`–`d22_w19` | Sửa box trong `work_noisy.xml`. Không pose. |
| `d22_w13`, `d22_w20` | Sửa box trong `work_noisy.xml`, rồi gán pose. |

`w08`, `w11`, `w13`, `w15`, `w17` có người thứ hai gán lại từ ảnh, không mở XML của người thứ nhất cho đến khi cả hai đã export. Reviewer đối chiếu hai bản, chốt vào `exports/after`, ghi bất đồng vào `review_log.csv`.
Gán pose độc lập lần hai trên `w08`, `w13` và `w20`.

Prelabel cố ý có lỗi. Sửa theo ảnh và guideline, không nộp lại nguyên file đó. Không suy ghế từ vị trí x nếu seat map không cho.

Ảnh demo `d22_d01`–`d22_d06` dùng trên lớp, không nằm trong bài nộp.

## Gợi ý chia việc (nhóm 5)

- Người A: ảnh trống `w01`–`w05`, pose trên `w01`, `w03`, `w04`, `w05`.
- Người B: ảnh trống `w06`–`w10`, pose trên `w08`, `w09`.
- Người C sửa `w11`–`w20` và làm pose trên `w13`, `w20`.
- Người D gán độc lập lần hai trên các ảnh OMS và pose đã chỉ định, rồi bàn giao cho người E.
- Người E: reviewer. Seat map, phiếu QC 4, chạy script, quyết định bàn giao.

## Tạo task CVAT

1. Dùng CVAT do lớp cấp. Tạo hai task ảnh riêng cho nhóm, chẳng hạn `Nhom01-OMS` và `Nhom01-Pose`. Chọn trực tiếp các tệp JPEG cần dùng khi tạo task. Task OMS lấy 20 ảnh bài làm. Task Pose lấy 8 ảnh tại mục [Pose](#pose).
2. Ở task OMS, mở **Labels → Raw**, dán nội dung [cvat_oms_labels.json](config/cvat_oms_labels.json) rồi chọn **Done**. Làm tương tự với [cvat_pose_labels.json](config/cvat_pose_labels.json) cho task Pose. Thực hiện trước khi tạo task.
3. Tại task OMS, dùng **Actions → Upload annotations** với định dạng **CVAT for images 1.1** và tệp `data/prelabels/work_noisy.xml`. Mở một ảnh trong nhóm `w11`–`w20` để xác nhận box và thuộc tính hiện đúng trước khi gán tiếp. Task Pose bắt đầu với ảnh trống.
4. Gán bằng **Shape**. Sau lần gán đầu và sau khi review, lưu rồi chọn **Actions → Export task dataset → CVAT for images 1.1**. Tắt **Save images** nếu hiện tùy chọn. Lấy `annotations.xml` từ ZIP và lưu đúng tên `oms.xml` hoặc `pose.xml` trong `exports/before/` hoặc `exports/after/`. [Hướng dẫn export của CVAT](https://docs.cvat.ai/docs/dataset_management/export-datasets/)

Trong task chính, mỗi người chỉ chỉnh ảnh được phân công. Gán độc lập trong task riêng và giữ hai bản để reviewer đối chiếu. Thử quyền mở và sửa task với tài khoản thành viên ngay khi bắt đầu.

## Checkpoint

| Mốc | Bằng chứng |
|---|---|
| 0–45 phút | Cài gói, tạo hai task, kiểm prelabel và thống nhất cách gán trên 4 ảnh calibration |
| 45–150 phút | Gán song song, lưu đủ `exports/before/` và giữ bản gán độc lập cho reviewer |
| 150–210 phút | Chốt bất đồng, điền phiếu QC, xuất `exports/after/` và chạy checker |
| 210–240 phút | Hoàn thành báo cáo và đối chiếu fork với [checklist nộp bài](SUBMISSION.md#kiểm-tra-và-nộp) |

## Lệnh tự kiểm

```text
python -m oms_lab normalize --input data/prelabels/work_noisy.xml --manifest work/images.jsonl --out work/noisy
python -m oms_lab check --input work/noisy --out reports/noisy --config config/lab.yaml
```

Sau khi có export của nhóm:

```text
python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare
```

`check` trả exit 5 nếu còn ERROR và có cờ `--fail-on-confirmed-errors`. REVIEW không tự là lỗi. Hai người lớn cùng ghế là REVIEW; người lớn bế trẻ cũng là REVIEW và có thể bỏ qua nếu ảnh đúng như vậy.

Hai script ngắn trên slide (COCO) nằm ở `scripts/kiem_oms.py`. Export chuẩn của lab là XML. Nếu COCO làm rơi thuộc tính, bỏ file đó và dùng XML.

## Calibration (không nộp)

Mở 4 ảnh `d22_c0*`. Với mỗi ảnh, ghi nháp: có những lớp nào, seat nào hợp lệ, belt để gì, có phải ghế trống hay không. Đối chiếu guideline. Lời giải không có trong repo này.

## Pose

Pose chỉ trên 8 ảnh `w01`, `w03`, `w04`, `w05`, `w08`, `w09`, `w13`, `w20`. Mỗi person đủ điều kiện scope trong guideline có một skeleton 17 điểm, thuộc tính `seat` trùng box của người đó. Áp dụng cùng tiêu chí cho người lớn và trẻ.

Điểm outside không đặt tọa độ giả ở (0, 0) rồi để visible. CVAT vẫn cần một cặp số khi export; cờ `outside=1` mới là trạng thái. Checker bỏ qua tọa độ của điểm outside.

## Rubric (100 + 20)

| Mục | Điểm |
|---|---:|
| Seat map, manifest, quyền dữ liệu | 10 |
| Box và thuộc tính OMS | 30 |
| Pose 17 trên 8 ảnh | 25 |
| QC 4, review, before/after, quyết định | 25 |
| Báo cáo và lệnh chạy lại | 10 |
| Bonus một công cụ (seat checker, pose checker, hoặc review helper) | +10 |
| Bonus thí nghiệm trên chính ảnh này, không lấy model làm gold | +10 |

Bonus không có lời giải trong repo. Interface gợi ý: đọc `work/*.jsonl`, ghi `issues.csv` cùng cột với checker nền, có test cho ca người lớn bế trẻ (không được xóa) và ca ghế `not_present`.

## Câu hỏi khi kẹt

- Script báo `E_SEAT_LAYOUT`: mã ghế không tồn tại trên camera này.
- Script không báo thiếu người. Phải nhìn ảnh. Ghế trẻ trống vẫn cần `child_seat`.
- Không suy ra trẻ bị bỏ quên trong xe từ một ảnh.
