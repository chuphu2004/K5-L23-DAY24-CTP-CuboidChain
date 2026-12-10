# Báo cáo điểm yếu v0 · Nhóm NXX

Nguồn: audit_log_r1.csv (47 dòng; 1 lỗi tìm thấy ở lượt 3). L1 thiếu lượt 3 (xem `session.md`), nên Bảng 2 chỉ có L2 và L3. Bảng sinh từ `scripts/audit_report.py`.

## Bảng 1 · Mã lỗi × tác giả

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TA | 5 | 3 | 3 | 1 | 3 | 27 | 0 | 0 | 42 |
| TB | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 2 |
| TC | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (K1 bỏ, K2 mới bắt)

| Người kiểm | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TA | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TB | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TC | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |

## Mỗi người một điểm yếu, một hành động

Chỉ số đo trên cùng định nghĩa ở hai vòng, ví dụ "số lỗi E2 trên 10 hộp tác giả". Mục tiêu phải khác số vòng 1.

| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số | Vòng 1 | Mục tiêu vòng 2 |
| --- | --- | --- | --- | --- | --- |
| TA | E6 chiếm 27/42 lỗi tác giả ở L1 (hộp Cyclist/Pedestrian pre-label trên cây, hàng rào, thân xe) | Trước khi lưu, mở camera cho mọi hộp Cyclist/Pedestrian; không thấy người thì xóa (R-NXX-07, ĐX-01) | Số lỗi E6 tác giả trên L1 | 27 | ≤ 5 |
| TB | | | | | |
| TC | | | | | |

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi

| Mã lỗi | Số lần | Quy tắc gây ra | Mã đề xuất |
| --- | --- | --- | --- |
| E6 | 27 | R-NXX-07 | ĐX-01 |
| E1 | 6 | R-NXX-03 | ĐX-02 |
| E2 | 4 | R-NXX-04 | ĐX-03 |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng.
