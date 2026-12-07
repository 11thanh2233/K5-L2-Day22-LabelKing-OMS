# Day 22 — OMS annotation lab

Repo học viên. Đáp án bài làm, calibration và chấm điểm nằm ở repo riêng `day22-oms-lab-coach`.

| Tài liệu | Việc |
|---|---|
| [STUDENT_LAB.md](STUDENT_LAB.md) | đề bài 3–4 giờ, nhóm 4–5 người |
| [docs/GUIDELINE.md](docs/GUIDELINE.md) | lớp nhãn, seat map, pose, QC 4 |
| [docs/DECISIONS.md](docs/DECISIONS.md) | chỗ thu nhỏ so với plan 60 ảnh, và chỗ gold không chấm |
| [docs/DATA_USAGE.md](docs/DATA_USAGE.md) | SVIRO, CC BY-NC-SA 4.0 |
| [INSTRUCTOR_RUNBOOK.md](INSTRUCTOR_RUNBOOK.md) | demo 60 phút trên 6 ảnh |

## Cài và kiểm tra

Đã chạy trên conda env `ai-lab` (Python 3.12).

```bash
conda activate ai-lab
python -m pip install -r requirements.txt
python -m pytest -q
python -m oms_lab preflight --config config/lab.yaml
```

CVAT không bắt buộc để chạy checker. Khi có server, điền `CVAT_URL` và token trong `.env` (không commit). Lab này chưa gọi API CVAT: trạng thái `OFFLINE_READY`.

## Ảnh

Repo này có 6 ảnh demo và 4 ảnh calibration. 20 ảnh bài làm nằm trong zip giảng viên gửi cho từng lớp. Làm theo mục «Lấy ảnh của lớp» trong `STUDENT_LAB.md`. Không đè cả thư mục `data/`. Hai lớp không dùng chung zip.
