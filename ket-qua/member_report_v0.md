# Báo cáo điểm yếu v0 · Nhóm NXX

Nguồn: audit_log_r1.csv (49 dòng; 3 lỗi tìm thấy ở lượt 3: 1 ở L2, 2 ở L1 trên cùng hộp #849 do K1 gây thêm). Lượt 3 của L1 nộp bổ sung sau khi chốt (xem `session.md`). Bảng sinh từ `scripts/audit_report.py`.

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
| TB | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 (1 hộp: L1 #849, E2 + E3) |
| TC | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |

## Mỗi người một điểm yếu, một hành động

Chỉ số đo trên cùng định nghĩa ở hai vòng, ví dụ "số lỗi E2 trên 10 hộp tác giả". Mục tiêu phải khác số vòng 1.

| Thành viên | Điểm yếu (có số) | Hành động đo được ở vòng 2 | Chỉ số | Vòng 1 | Mục tiêu vòng 2 |
| --- | --- | --- | --- | --- | --- |
| TA | E6 chiếm 27/42 lỗi tác giả ở L1 (hộp Cyclist/Pedestrian pre-label trên cây, hàng rào, thân xe) | Trước khi lưu, mở camera cho mọi hộp Cyclist/Pedestrian; không thấy người thì xóa (R-NXX-07, ĐX-01) | Số lỗi E6 tác giả trên L1 | 27 | ≤ 5 |
| TB | Lượt K2 của L3: đổi occluded ở 10 hộp nhưng nhật ký lượt 3 có 0 dòng; QC 5 còn thấy 2 E1 nặng ở L3 (s03f20) sau lượt K2 | Mỗi hộp sửa ở lượt kiểm ghi ngay 1 dòng bằng `ghi_loi.py`; với mọi xe ở frame giao lộ, đối chiếu đầu xe trên camera trước khi chuyền (ĐX-02) | Số hộp đã sửa không có dòng nhật ký, trên số hộp đã sửa | 10/10 | 0/10 |
| TC | Phần L3 (tác giả TC) có 2/20 hộp mẫu QC 5 ngược đầu (E1 nặng, s03f20 #981, #982) và 1/20 đáy chìm 0,67 m (#941) | Mở camera xác định đầu xe cho mọi xe ở giao lộ và mọi xe hướng khác dòng chính (R-NXX-03, ĐX-02); đo đáy ở Side với điểm nền dưới hộp (ĐX-03) | Số hộp E1 nặng trong 20 hộp mẫu QC 5 của L3 | 2/20 | 0/20 |

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi

| Mã lỗi | Số lần | Quy tắc gây ra | Mã đề xuất |
| --- | --- | --- | --- |
| E6 | 27 | R-NXX-07 | ĐX-01 |
| E1 | 6 | R-NXX-03 | ĐX-02 |
| E2 | 4 | R-NXX-04 | ĐX-03 |

Dòng TB và TC do QA lead soạn từ số liệu, chờ TB/TC xác nhận hoặc tự đổi điểm yếu của mình. Chỉ số TA đo trên lỗi tác giả do K1 ghi; TB/TC đo trên mẫu QC 5 vì nhật ký lượt 2/3 của hai phần này quá ít dòng.

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng.
