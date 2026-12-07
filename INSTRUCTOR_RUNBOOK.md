# Demo 60 phút

Làm offline trên ảnh `d22_d01`–`d22_d06`. Không cần tải dataset trong giờ. CVAT thật chưa được provision trong gói này; nếu lớp có CVAT, import `demo/checkpoints/D0_blank.xml` cùng ảnh demo và làm đúng các bước dưới. Checkpoint XML là bản offline, chưa phải export từ server.

| Phút | Việc | File |
|---|---|---|
| 0–10 | Mở seat map. S1 và S2 không có vì camera nhìn hàng sau. S4 là chỗ giữa, trống trong các ảnh này. Ảnh là render SVIRO, không phải cabin thật, không có trẻ thật. | `config/seat_maps/zoe_rear.json`, `d22_d06` |
| 10–25 | `d22_d01`: hai người lớn, hai ghế. `d22_d03`: child_seat trống, không thêm person. `d22_d02`: trẻ tổng hợp trên ghế sơ sinh + người lớn ghế kia, `can_review` cho trẻ. | `demo/checkpoints/D1_annotated.xml` |
| 25–40 | Pose trên `d22_d02` hoặc `d22_d05`. ID chẵn là bên phải ảnh. Outside khi chân ra khỏi khung. | guideline mục Pose |
| 40–50 | Chạy checker trên D2. Kỳ vọng ERROR vì một người bị gán S1. Người bị xóa khỏi `d22_d01` và `d22_d05` thì script không tự biết — phải nhìn ảnh. | lệnh bên dưới |
| 50–60 | So D2 với D3. QC 4. Giao `STUDENT_LAB.md` và đúng một zip lớp. Nhắc: 20 ảnh `w01`–`w20`, pose trên 8 ảnh, prelabel không phải đáp án, calibration không có lời giải trong repo này. | `send/class-a-student.zip` hoặc `send/class-b-student.zip` |

```bash
conda activate ai-lab
python -m oms_lab normalize --input demo/checkpoints/D2_with_errors.xml \
  --manifest data/manifests/images.jsonl --out work/demo-before
python -m oms_lab check --input work/demo-before --out reports/demo-before --config config/lab.yaml
python -m oms_lab normalize --input demo/checkpoints/D3_corrected.xml \
  --manifest data/manifests/images.jsonl --out work/demo-after
python -m oms_lab check --input work/demo-after --out reports/demo-after --config config/lab.yaml
python -m oms_lab compare --before reports/demo-before --after reports/demo-after --out reports/demo-compare
```

`demo reset` từ chối mọi task không nằm trong `demo_allowlist` của `config/lab.yaml`.

Đáp án calibration: `day22-oms-lab-coach/private/calibration.md`. Gold bài làm, đúng lớp: `private/class-a/gold` hoặc `private/class-b/gold`. `private/gold` chỉ còn demo và calibration.
