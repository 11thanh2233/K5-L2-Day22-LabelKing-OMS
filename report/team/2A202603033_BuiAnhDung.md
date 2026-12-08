# Báo cáo cá nhân Day 22 OMS — Bùi Anh Dũng (2A202603033)

## Phần việc phụ trách

- OMS ảnh trống `w06`–`w10` (job 2 của task OMS).
- Pose `w08`, `w09`, `w13`, `w20` (job 2 của task Pose).

## Đóng góp và kiểm chéo

- `w06`, `w07`: hai ghế trẻ trống ở S3. `w07` là ghế sơ sinh có tấm phủ hoa văn che hết thân ghế. Ban đầu mình tưởng là túi đồ, sau thấy tay cầm và vỏ ghế nên gán child_seat.
- `w10`: không có người, chỉ có thùng carton ở S3 và túi ở S5. Cạnh ngắn khoảng 184 px nên đủ cỡ item.
- `w08`: trẻ trong ghế trẻ S3 (child, `can_review`) và người lớn S5.
- `w09`: ảnh rất tối. Người S5 cúi hẳn sang cửa phải. Mình chỉ ôm phần lưng áo tím, Nam sửa lại để box gồm cả tay và chân. Pose `w09` không vẽ vì không thấy đầu và dưới 6 điểm.
- **Lỗi mình gây ra: `w08`.** Mình đánh ID trẻ theo tay trái/phải của chính đứa trẻ, trong khi guideline yêu cầu theo phía ảnh: ID chẵn là bên phải ảnh. Lượt của Khải làm đúng và công cụ so sánh báo "nghi đảo ID". Sau khi sửa, vai 6 ở x=334 (phải ảnh), vai 7 ở x=250. Từ đó mình soát lại `w13`, `w20`: hai ảnh này đúng và khớp lượt 2.
- Kiểm chéo cho Thành: soát pose `w01`. Gối và cổ chân ra ngoài khung dưới nên để `outside`, không gán tọa độ giả.

## Bằng chứng

- Annotation:
  - `27536920911a2cff-b1` (`w06`)
  - `22da5db6e05d25b9-b1` (`w07`)
  - `2e0451039b057f52-b1`..`b3` (`w08`)
  - `bfbfd55b1e3ce714-b1` (`w09`)
  - `97140d707cb88cbb-b1`, `-b2` (`w10`)
- Skeleton: `2e0451039b057f52-p1`, `-p2`, `a227a59d85cedf62-p1`, `693a2f20979fcd5f-p1`.
- Review log: dòng `d22_wa08.jpg` (đảo ID) và `d22_wa09.jpg` (box, scope pose).
