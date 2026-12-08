# Báo cáo nhóm Day 22 OMS

Nhóm LabelKing · L2 · ca sáng `class-a` · thành viên và phân công ở [TEAM.md](../../TEAM.md).

## Seat map và bộ dữ liệu

- **Gói:** `class-a-student`, 20 ảnh `d22_wa01.jpg`–`d22_wa20.jpg`. Cài bằng `install-pack`, checksum SHA-256 khớp. Manifest gói giữ nguyên tại [`qc/pack_manifest.jsonl`](../../qc/pack_manifest.jsonl). 8 ảnh `pose_required=true`: `w01`, `w03`, `w04`, `w05`, `w08`, `w09`, `w13`, `w20`. 10 ảnh `prelabel=noisy`: `w11`–`w20`.
- **Seat map:** `config/seat_maps/zoe_rear.json` (`zoe_rear_v1`), camera hàng sau Renault Zoe. S1, S2 là `not_present`. S3 trái ảnh, S4 giữa, S5 phải ảnh. Ghế gán theo chỗ hông, không theo đầu hay tay. Không dùng tâm box để suy ghế.
- **Thực tế trên 20 ảnh:** không ai ngồi S4. Mọi person, child_seat và item ở S3 hoặc S5.
- **Giấy phép:** SVIRO (DFKI), CC BY-NC-SA 4.0, ảnh render tổng hợp, không phải người thật. Ảnh lớp, ZIP và prelabel chỉ giữ trên máy, không đưa lên fork.
- **Calibration (không nộp):** `c01` sơ sinh trong ghế sơ sinh S3; `c02` người lớn S3, dây treo ở cột, không cài; `c03` ghế sơ sinh trống S3; `c04` trẻ trong ghế trẻ S5. Nhóm thống nhất bốn quy ước trước khi gán:
  - Ghế trẻ trống vẫn gán.
  - Trẻ chỉ gán `child` khi ngồi trong ghế trẻ hoặc ghế sơ sinh, và bật `can_review`.
  - Chỉ gán `fastened` khi thấy dây chéo vai–hông.
  - Người bị khung ảnh cắt thì box kéo tới mép ảnh.

**Bản cuối:** 39 box trên 20 ảnh, gồm 20 person (12 adult, 8 child), 14 child_seat và 5 item. Pose có 8 skeleton trên 6/8 ảnh.

## Before/after và ca khó

### Quy trình

1. Thành tạo trên CVAT task `class-a-LabelKing-OMS`: 20 ảnh, segment 5, 4 job. Task `class-a-LabelKing-Pose` có 8 ảnh, segment 4, 2 job. Hai task riêng `…-OMS-R2` (5 ảnh) và `…-Pose-R2` (3 ảnh) dành cho lượt gán độc lập.
2. Upload `work_noisy.xml` vào task OMS và mở `w11` để xác nhận prelabel hiện đúng.
3. A, B, C gán lần đầu.
   - Ảnh tối (`w05`, `w09`, `w12`, `w16`) được xem bản tăng sáng có lưới tọa độ 50 px.
   - Detector YOLO11 (Ultralytics, model seg/pose COCO) chỉ dùng để gợi ý box và keypoint ban đầu. Mỗi box và điểm đều được người phụ trách đối chiếu trên ảnh rồi sửa.
   - Detector sai nhiều trên bộ này: gọi ghế trẻ là "teddy bear" hoặc "chair", thùng carton là "scissors", và bỏ sót người trong ảnh tối. Vì vậy mọi lớp, ghế và thuộc tính đều do người gán quyết.
4. Export `exports/before/`.
5. Khải gán độc lập OMS `w08`, `w11`, `w13`, `w15`, `w17` và pose `w08`, `w13`, `w20` trong task R2. Khải không mở XML lượt 1 cho tới khi cả hai lượt đã export.
6. Nam chạy checker và [`src/double_pass.py`](../../src/double_pass.py) để so hai lượt. Nam xem lại ảnh, sửa trong task chính, rồi export `exports/after/`.

### Checker trước/sau

Chi tiết ở `reports/*/issues.csv`. Lệnh ở mục cuối.

| Bản | ảnh | box | skeleton | ERROR | REVIEW |
|---|---:|---:|---:|---:|---:|
| prelabel `work_noisy.xml` | 10 | 19 | 0 | 3 (`E_SEAT_LAYOUT` w11, thiếu belt w12, w19) | 1 (`R_DUP_SEAT` w14) |
| before | 20 | 37 | 8 | 0 | 7 (5 `R_PENDING`, 1 `R_CHILD_REVIEW_FLAG` w13, 1 `R_SCOPE` w03) |
| after | 20 | 39 | 8 | 0 | 9 (8 `R_PENDING` cố ý, 1 `R_SCOPE` w03) |

Checker không phát hiện thiếu người, thiếu ghế trẻ hay đặt nhầm lớp. Các lỗi đó chỉ tìm được bằng mắt, được liệt kê dưới đây.

### Lỗi prelabel C đã sửa trong lượt 1

- **`w11`:** seat S1 đổi thành S3. Thêm person S5 bị thiếu.
- **`w12`:** box "person" S5 thực ra là thùng carton, đổi thành item. Thêm belt cho S3.
- **`w13`, `w18`, `w20`:** thêm trẻ hoặc sơ sinh ngồi trong ghế trẻ.
- **`w14`:** xóa box person trùng.
- **`w16`:** xóa box person S3 vì ghế trống (prelabel còn gán `belt=fastened`).
- **`w19`:** box "person" S3 thực ra là balo, đổi thành item. Thêm belt cho S5.

### Hai lượt gán độc lập (5 ảnh OMS)

IoU các cặp ghép được giữa lượt 1 và lượt 2:

| Ảnh | IoU |
|---|---|
| `w08` | 0.97–0.99 |
| `w11` | 0.97–0.98 |
| `w13` | 0.93–0.98 |
| `w15` | 0.94–0.98 |
| `w17` | 0.96 |

Mọi cặp đều trên ngưỡng 0.85. Bất đồng nằm ở lớp, thuộc tính và box thiếu:

- **`w15` S5:** lượt 1 giữ nhãn adult của prelabel. Lượt 2 gán child kèm child_seat. Xem ảnh thấy một người nhỏ ngồi trong ghế trẻ có tựa đầu. Bản cuối dùng `74ee075b719f8332-b3` (child, `can_review`) và `-b2` (child_seat).
- **`w17` S3:** lượt 1 chỉ sửa hai child_seat của prelabel và bỏ sót trẻ trong ghế trái. Bản cuối thêm `1de5b86e08166adf-b2`.
- **`w13`:** lượt 1 chưa bật `can_review` cho trẻ, nên checker báo `R_CHILD_REVIEW_FLAG`. Bản cuối đã bật.
- **`w15` S3 belt:** lượt 1 gán `not_fastened`, lượt 2 gán `unknown`. Giữ `not_fastened` vì dây treo dọc cột C, không vắt qua người. Mục này ghi `ignored` trong review log.

Nếu chỉ tính 39 đơn vị box của bản cuối, lượt 1 có 6 đơn vị sai:

- thiếu trẻ `w17`;
- thiếu child_seat `w15`;
- `w15` sai age adult;
- `w13` chưa bật `can_review`;
- `w09` box không ôm hết phần nhìn thấy;
- `w12` box rộng hơn phần nhìn thấy.

Tỷ lệ khoảng 15%, nên lượt 1 đứng riêng sẽ là Rework. Ba trong sáu lỗi chỉ lộ ra nhờ lượt gán độc lập. Đây là ước lượng nội bộ, không phải điểm so với gold.

### Pose

- **Ảnh có skeleton:**
  - `w01`: S3 (12 visible).
  - `w03`: S3 và S5.
  - `w04`: trẻ S3.
  - `w08`: trẻ S3 và người lớn S5.
  - `w13`: trẻ S3.
  - `w20`: trẻ S5.
- **Đánh ID theo phía ảnh:** ID chẵn ở bên phải ảnh. Điểm ra ngoài khung, ví dụ gối và cổ chân ở `w01`, đặt `outside=1` và không dùng tọa độ.
- **`w08` trẻ S3:** lượt 1 (B) đánh ID theo trái/phải giải phẫu. Công cụ so hai lượt báo "nghi đảo ID": 14 điểm lệch, sau khi lật còn 6. Bản cuối đổi lại theo phía ảnh. Vai 6 ở x=334 (phải ảnh), vai 7 ở x=250.
- **`w08` người lớn S5:** hai gối bị quần tối che và lệch hơn 20 px giữa hai lượt. Chọn vị trí theo đường đùi và giữ `occluded`.
- **`w03` S3, `UNCERTAIN_SCOPE` (`R_SCOPE`):** người cúi gập sang trái, chỉ thấy gáy và tóc. Tai ước lượng `occluded`; vai, khuỷu và gối bị tóc hoặc lưng che. Skeleton có 4 visible và 7 occluded. Nhóm giữ skeleton và box OMS để Coach đối chiếu.
- **`w05` sơ sinh S3, không vẽ skeleton:** ghế sơ sinh quay ngược và ảnh rất tối. Tăng sáng chỉ thấy chân và tất, không có mốc đầu nên ngoài scope. Box OMS vẫn giữ.
- **`w09` người S5, không vẽ skeleton:** người cúi hẳn sang cửa phải. Chỉ thấy lưng áo tím, một cẳng tay và chân jeans, mặt và đầu ra sát mép hoặc khuất. Dưới 6 điểm visible và không có mốc đầu nên ngoài scope.
- **Lượt pose độc lập** (`w08`, `w13`, `w20`): `w13` và `w20` không có điểm nào khác trạng thái hay lệch quá dung sai. `w08` như mô tả ở trên.

## QC và quyết định bàn giao

- Phiếu QC 4: [`qc/qc_form.csv`](../../qc/qc_form.csv). 8/8 mục trả lời `yes`, có bằng chứng theo ảnh và mã annotation.
- Review log: [`qc/review_log.csv`](../../qc/review_log.csv), 29 dòng.
  - `fixed` 20: lỗi prelabel, bất đồng hai lượt, box lỏng hoặc rộng, ID pose.
  - `confirmed` 7: `R_PENDING` cố ý, `R_SCOPE` w03, hai ca pose ngoài scope.
  - `ignored` 2: belt `w15` S3 và vùng tối S3 `w09`.

**Đề xuất: Release cho bản `exports/after`.** Căn cứ:

1. Checker bản cuối có 0 ERROR. Mọi REVIEW còn lại đã giải thích: 8 `R_PENDING` là trẻ cố ý bật `can_review`, còn `R_SCOPE` w03 đã ghi lý do.
2. Mọi bất đồng giữa hai lượt độc lập đã xử lý theo ảnh. Sau review chỉ còn bất đồng belt `w15`, và belt không có gold.
3. Không còn trẻ bị gán adult. Mọi trẻ đều bật `can_review`.
4. Hồ sơ đủ bằng chứng: QC, log, before/after và lệnh chạy lại.

Giới hạn nhóm tự thấy, để Coach đối chiếu với gold:

- **Mép box chưa có thước đo khách quan:** nhóm không có gold, nên ngưỡng IoU 0.85 với cạnh ≥ 50 px chỉ ước lượng được qua hai lượt gán. Phần dễ lệch nhất là mép dưới của người bị khung cắt (nhóm để 639).
- **Ảnh rất tối:** `w05` (box sơ sinh và ghế sơ sinh) và vùng S3 của `w09` (không gán gì) độ tin cậy thấp.
- **Hai lỗi có thể đổi kết luận:** nếu gold có người ở S3 `w09`, hoặc box `w05` lệch ngưỡng, thì mỗi trường hợp là 1 đơn vị lỗi trong khoảng 40 đơn vị. Tỷ lệ lỗi sẽ vượt 5% nếu có thêm khoảng 2 lỗi nữa, khi đó quyết định là **Hold**.
- **Nhận diện trẻ:** gold lấy tuổi từ mã nguồn. Nhóm dựa vào việc người đó ngồi trong ghế trẻ hoặc ghế sơ sinh. Nếu nguồn có trẻ ngồi thẳng trên băng ghế thì quy tắc này sẽ sót.

## Phân công và lệnh chạy lại

Phân công chi tiết ở [TEAM.md](../../TEAM.md) và báo cáo cá nhân trong `report/team/`. Chạy từ gốc fork, trong terminal đã kích hoạt `.venv`:

```text
python -m pip install -r requirements.txt
python -m pytest -q
python -m oms_lab preflight --config config/lab.yaml
python -m oms_lab install-pack --pack "../class-a-student"

python -m oms_lab normalize --input data/prelabels/work_noisy.xml --manifest work/images.jsonl --out work/noisy
python -m oms_lab check --input work/noisy --out reports/noisy --config config/lab.yaml

python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml --fail-on-confirmed-errors
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare

python -m oms_lab strip-metadata
python -m oms_lab verify-submission
```

### Bonus: so hai lượt gán độc lập

Công cụ: [`src/double_pass.py`](../../src/double_pass.py). Test nằm ở `src/test_double_pass.py`.

Lượt gán độc lập lần hai được export từ task R2 vào `work/r2/`. Thư mục này chỉ để trên máy, không nộp.

```text
python -m pytest src -q
python src/double_pass.py --a exports/before/oms.xml  --b work/r2/oms.xml  --out reports/double/oms.csv
python src/double_pass.py --a exports/before/pose.xml --b work/r2/pose.xml --out reports/double/pose.csv
```

**Box.** Công cụ ghép box bằng IoU qua `oms_lab.match` rồi báo:

- lớp hoặc thuộc tính khác nhau (`seat`, `age`, `belt`, `can_review`);
- box chỉ có ở một lượt;
- IoU dưới ngưỡng rubric theo cạnh ngắn (0.70 hoặc 0.85).

**Pose.** Công cụ ghép skeleton theo `seat` rồi báo:

- điểm khác trạng thái;
- điểm lệch quá ±5 px (visible) hoặc ±20 px (occluded);
- nghi đảo ID trái/phải ảnh, khi bản lật khớp tốt hơn bản gốc.

**Đầu ra** là CSV cùng cột với review log, `status=open`, để reviewer xem ảnh rồi quyết định. Công cụ không tự sửa nhãn.

**Kết quả trên bộ ca sáng:**

- OMS: 6 khác biệt. Cả 6 đều là lỗi thật của lượt 1 và đã ghi trong review log.
- Pose: 2 khác biệt, gồm ca đảo ID `w08`.

**Giới hạn của công cụ:**

- Công cụ chỉ so hai lượt với nhau. Khi cả hai lượt cùng sót một người, công cụ không phát hiện được (ví dụ vùng tối `w09` nằm ngoài danh sách gán lần hai).
- Ghép pose theo `seat` sẽ nhầm nếu một ghế có hai người, ví dụ người lớn bế trẻ.
