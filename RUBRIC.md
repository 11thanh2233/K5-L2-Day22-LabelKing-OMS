# Rubric Day 22 OMS

| Tiêu chí | Điểm | Bằng chứng |
|---|---:|---|
| C1 — Seat map, manifest và quyền dữ liệu | 10 | Xác định đúng ghế quan sát được, phạm vi ảnh và giấy phép SVIRO |
| C2 — Box và thuộc tính OMS | 30 | Bản OMS cuối qua schema và được đối chiếu với gold của ca |
| C3 — Pose 17 trên 8 ảnh | 25 | Người đủ scope có skeleton, pose đúng phía ảnh, ghi rõ điểm ngoài khung và ca chưa đủ căn cứ |
| C4 — QC 4 và review | 25 | Tám mục QC có bằng chứng, review log, bản trước/sau và quyết định có lý do |
| C5 — Báo cáo và lệnh chạy lại | 10 | `TEAM.md`, báo cáo nhóm, báo cáo thành viên và các lệnh có thể chạy lại |
| **Tổng điểm chính** | **100** | |

## Tính điểm OMS

Grader tính C2 bằng `30 × (n − n_bad) / n`, làm tròn đến hai chữ số. `n` là tổng số cặp box đã ghép, box thiếu và box thừa. `n_bad` là số đơn vị có ít nhất một lỗi. Box thiếu, box thừa và cặp sai lớp, sai thuộc tính được chấm hoặc sai ngưỡng IoU đều tính lỗi. Một cặp có nhiều lỗi vẫn tính một đơn vị.

Ngưỡng IoU để ghép cặp là 0,50. Với cặp đã ghép, box gold có cạnh ngắn từ 20 đến dưới 50 pixel cần IoU ≥ 0,70. Từ 50 pixel trở lên cần IoU ≥ 0,85. Dưới 20 pixel áp dụng kiểm tra lớp và thuộc tính. `belt` và `can_review` phải đúng schema. Coach duyệt bằng chứng dây an toàn trong phiếu QC vì gold chưa có nhãn belt đã xác nhận.

Hồ sơ có kích thước ảnh trong XML lệch manifest cần xuất lại trước khi tính C2. Checker báo `R_CHILD_REVIEW_FLAG` nếu box trẻ chưa bật `can_review`. Coach duyệt cờ này và bằng chứng xác định tuổi trong C4.

## Release, Hold và Rework

Trong báo cáo, nhóm đề xuất quyết định dựa trên ảnh, hai bản gán độc lập, phiếu QC và review log. Dùng số `ERROR` của checker để tìm lỗi định dạng và schema cần sửa.

Coach tính `n_bad/n` bằng cách đối chiếu bản OMS cuối với gold riêng của từng ca. Quyết định tự động cho box áp dụng các ngưỡng sau. Coach xem thêm bằng chứng QC và pose để hoàn tất đánh giá bàn giao.

- **Release** khi tỷ lệ lỗi box ≤ 5%, các thuộc tính được chấm đạt ≥ 98% và đủ các điều kiện review.
- **Hold** khi tỷ lệ lỗi trên 5% đến 10%, một thuộc tính được chấm dưới 98% hoặc thiếu bằng chứng.
- **Rework** khi tỷ lệ lỗi trên 10%, có từ 3 đơn vị cùng kiểu lỗi hoặc trẻ trong gold bị bỏ sót hay gán sai thành người lớn hoặc lớp khác.

Kết quả tự động áp dụng cho box. Coach chấm C1, C3, C4 và C5 dựa trên hồ sơ của nhóm. Nếu một người trong ảnh pose chưa đủ scope, ghi nguyên nhân và bằng chứng để Coach đối chiếu.

## Bonus

Ghi điểm bonus riêng, tối đa **10 điểm**. Nhóm có thể nộp công cụ hỗ trợ kiểm hoặc một thí nghiệm trên chính bộ ảnh của ca trong `src/`. Công cụ cần lệnh chạy lại và test cho tình huống liên quan. Thí nghiệm cần mô tả cách làm, cách người review đối chiếu kết quả với ảnh và giới hạn quan sát được.
