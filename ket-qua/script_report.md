# Báo cáo script · Nhóm NXX

Đo bằng `scripts/script_eval.py` trên snapshot `_T` và `_K1` của mọi phần việc (không đo trên `_K2`). Precision là cận dưới: cờ không khớp audit được mở bằng `bev_viz.py` trước khi gọi là cờ nhầm.

## Luật

| Luật | Mã | Ý tưởng | Ngưỡng |
| --- | --- | --- | --- |
| R_DAY | E2 | Đáy lệch mặt đường | > 0,3 m |
| R_SIZE | E3 | Ngoài khoảng Bảng 4.3 ± 15% | ±15% |
| R_PTS | E6 | Ít điểm trong hộp | < 5 điểm |
| R_HUONG_TRUC | E1 | Trục dài hộp lệch trục PCA cụm điểm | > 30° |
| R_NGUOC_DAU | E1 | Ngược đầu so với ≥ 2 xe cùng hướng trong 10 m | > 150° |
| R_TRUNG | E6 | Chồng hộp khác | BEV-IoU > 0,3 |
| R_MA_MAT_DAT | E6 | Mọi điểm trong hộp sát mặt đường | ≤ 0,3 m |

## Vòng 1 · Tổng và theo mã lỗi

| Mã | Khớp | Audit đối chiếu được | Recall | Cờ | Precision |
| --- | --- | --- | --- | --- | --- |
| Tổng | | | | | |

Ghi `null` khi mẫu số bằng 0 và nêu lý do.

## Theo luật

| Luật | Số cờ | Cờ khớp audit | Precision |
| --- | --- | --- | --- |

## Ví dụ

- Cờ đúng (≤ 3): frame, ID, luật, số đo.
- Cờ nhầm (≤ 2): frame, ID, luật, vì sao nhầm.
- Luật chưa có ca thật: ghi số ca có thật, minh họa bằng ca tự tạo (`tests/test_checks_nhom.py`), tách khỏi số đo.

## Vòng 2 · Cổng QC

| Phần việc | Cờ trước chuyền | Đã sửa | Giữ lại + lý do |
| --- | --- | --- | --- |
