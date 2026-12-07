# Day 22 — Bài lab OMS

Nhóm 4–5 người. Thời gian làm: 3–4 giờ. Không chấm bằng số dòng cảnh báo của script. Script chỉ chỉ chỗ cần mở ảnh.

## Việc cần nộp

Chỉ nộp 20 ảnh bài làm `d22_w01`–`d22_w20`. Không nộp demo, không nộp calibration, không nộp ảnh, không nộp gold.

1. `exports/before/oms.xml` và `exports/before/pose.xml` — export sau lần gán đầu, trước khi reviewer sửa.
2. `exports/after/oms.xml` và `exports/after/pose.xml` — export sau khi đã sửa theo review.
3. `qc/qc_form.csv` — 8 câu QC 4, người kiểm, bằng chứng. Mẫu: `data/templates/qc_form.csv`.
4. `qc/review_log.csv` — từng issue: mở, xác nhận, bỏ qua (có lý do), hoặc đã sửa.
5. `report.md` — 3 đến 5 trang: seat map, ca khó, before/after, quyết định Release/Hold/Rework, ai làm gì.
6. Lệnh chạy lại.

OMS và pose là hai file XML, CVAT for images 1.1. `oms.xml` chứa box của cả 20 ảnh. `pose.xml` chỉ chứa 8 ảnh có `pose_required=true`. `work_noisy.xml` là nhãn khởi tạo để sửa, không phải bản nộp.

## Lấy ảnh của lớp

Repo chỉ có 6 ảnh demo và 4 ảnh calibration. Giảng viên gửi một zip cho đúng lớp. Hai lớp không dùng chung zip, dù tên file giống nhau. Giải nén ra thư mục `PACK` (bên trong có `data/images`, `data/prelabels`, `data/manifests`). Chạy một lần, từ thư mục repo:

```bash
mkdir -p data/images data/prelabels
cp "$PACK/data/images/"*.jpg data/images/
cp "$PACK/data/prelabels/work_noisy.xml" data/prelabels/
cat "$PACK/data/manifests/images.jsonl" >> data/manifests/images.jsonl
```

Không đè file `data/manifests/images.jsonl`: lệnh `cat >>` chỉ nối thêm. Chạy lại lần hai sẽ nhân đôi dòng. Không copy đè cả thư mục `data/`, nếu không ảnh demo và calibration mất khỏi manifest.

Sau khi nối, mỗi ảnh bài làm có hai cột để đối chiếu bảng dưới: `pose_required` và `prelabel`. Manifest không có tuổi, ghế, hay dây.

Seat map: `config/seat_maps/zoe_rear.json`.

| File | Việc |
|---|---|
| `d22_c01`–`d22_c04` | Calibration, cả nhóm, không nộp |
| `d22_w01`, `d22_w03`, `d22_w04`, `d22_w05`, `d22_w08`, `d22_w09` | Ảnh trống (`prelabel=none`). Vẽ OMS và pose. |
| `d22_w02`, `d22_w06`, `d22_w07`, `d22_w10` | Ảnh trống. Chỉ OMS, không pose. |
| `d22_w11`, `d22_w12`, `d22_w14`, `d22_w15`, `d22_w16`, `d22_w18`, `d22_w19` | Sửa box trong `work_noisy.xml`. Không pose. |
| `d22_w13`, `d22_w17`, `d22_w20` | Sửa box trong `work_noisy.xml`, rồi gán pose. |

`w08`, `w11`, `w13`, `w15`, `w17` có người thứ hai gán lại từ ảnh, không mở XML của người thứ nhất cho đến khi cả hai đã export. Reviewer đối chiếu hai bản, chốt vào `exports/after`, ghi bất đồng vào `review_log.csv`.

Prelabel cố ý có lỗi. Sửa theo ảnh và guideline, không nộp lại nguyên file đó. Không suy ghế từ vị trí x nếu seat map không cho.

Ảnh demo `d22_d01`–`d22_d06` dùng trên lớp, không nằm trong bài nộp.

## Gợi ý chia việc (nhóm 5)

- Người A: ảnh trống `w01`–`w05`, pose trên `w01`, `w03`, `w04`, `w05`.
- Người B: ảnh trống `w06`–`w10`, pose trên `w08`, `w09`.
- Người C: sửa `w11`–`w20`, pose trên `w13`, `w17`, `w20`.
- Người D: gán lần 2 trên `w08`, `w11`, `w13`, `w15`, `w17`, kể cả pose của `w08`, `w13`, `w17`. Không xem bản của A, B, C.
- Người E: reviewer. Seat map, phiếu QC 4, chạy script, quyết định bàn giao.

## Lệnh

```bash
conda activate ai-lab
python -m pip install -r requirements.txt
python -m oms_lab preflight --config config/lab.yaml
python -m oms_lab schema validate --config config/lab.yaml
python -m oms_lab normalize --input data/prelabels/work_noisy.xml \
  --manifest data/manifests/images.jsonl --out work/noisy
python -m oms_lab check --input work/noisy --out reports/noisy \
  --config config/lab.yaml
```

Sau khi có export của nhóm:

```bash
python -m oms_lab normalize --input exports/before --manifest data/manifests/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
python -m oms_lab normalize --input exports/after --manifest data/manifests/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare
```

`check` trả exit 5 nếu còn ERROR và có cờ `--fail-on-confirmed-errors`. REVIEW không tự là lỗi. Hai người lớn cùng ghế là REVIEW; người lớn bế trẻ cũng là REVIEW và có thể bỏ qua nếu ảnh đúng như vậy.

Hai script ngắn trên slide (COCO) nằm ở `scripts/kiem_oms.py`. Export chuẩn của lab là XML. Nếu COCO làm rơi thuộc tính, bỏ file đó và dùng XML.

## Calibration (không nộp)

Mở 4 ảnh `d22_c0*`. Với mỗi ảnh, ghi nháp: có những lớp nào, seat nào hợp lệ, belt để gì, có phải ghế trống hay không. Đối chiếu guideline. Lời giải không có trong repo này.

## Pose

Pose chỉ trên 8 ảnh `w01`, `w03`, `w04`, `w05`, `w08`, `w09`, `w13`, `w20`. Mỗi person đủ điều kiện scope trong guideline một skeleton 17 điểm, thuộc tính `seat` trùng box của người đó. Trẻ trên các ảnh này vẫn gán pose nếu đủ điều kiện, không bỏ skeleton vì người nhỏ.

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
