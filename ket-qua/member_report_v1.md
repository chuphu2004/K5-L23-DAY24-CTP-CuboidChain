# Báo cáo điểm yếu v1 · Nhóm NXX

Nguồn vòng 1: `audit_log_r1.csv` (<số dòng>, <số lỗi do K2 tìm thấy sau K1>).  
Nguồn vòng 2: `audit_log_r2.csv` (<số dòng>, <số lỗi do K2 tìm thấy sau K1>).

Chỉ điền kết quả sau khi chạy `audit_guard.py` và `audit_report.py` cho cả hai vòng.

## Kết quả theo thành viên

Giữ nguyên định nghĩa, đơn vị và cơ sở so sánh đã chốt trước vòng 2. Tỷ lệ đạt mục tiêu được giới hạn trong khoảng 0–100%.

| Thành viên | Điểm yếu đã chốt | Hành động vòng 2 | Chỉ số và đơn vị | Vòng 1 | Mục tiêu vòng 2 | Kết quả vòng 2 | Mức đạt mục tiêu |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| TA | | | | | | | |
| TB | | | | | | | |
| TC | | | | | | | |

Công thức: `(kết quả vòng 2 − vòng 1) / (mục tiêu − vòng 1)`. Nếu kết quả giữ nguyên, xấu đi hoặc không so sánh được thì mức đạt bằng 0%.

## Mã lỗi theo tác giả

| Vòng | Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | TA | | | | | | | | | |
| 1 | TB | | | | | | | | | |
| 1 | TC | | | | | | | | | |
| 2 | TA | | | | | | | | | |
| 2 | TB | | | | | | | | | |
| 2 | TC | | | | | | | | | |

## Lỗi bị bỏ lọt sau K1

| Vòng | Người kiểm K1 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | TA | | | | | | | | | | |
| 1 | TB | | | | | | | | | | |
| 1 | TC | | | | | | | | | | |
| 2 | TA | | | | | | | | | | |
| 2 | TB | | | | | | | | | | |
| 2 | TC | | | | | | | | | | |

## Ba kết luận có số

1. <Thành viên/chỉ số> thay đổi từ <tử số/mẫu số vòng 1> thành <tử số/mẫu số vòng 2>, đạt <phần trăm> mục tiêu.
2. Lỗi <mã lỗi> thay đổi từ <số lần vòng 1> thành <số lần vòng 2> trên cùng <cơ sở so sánh>; thay đổi <số tuyệt đối hoặc phần trăm>.
3. Sau K1, nhóm còn <số lỗi>/<cơ sở> ở vòng 1 và <số lỗi>/<cơ sở> ở vòng 2; chênh lệch <số>.

## Khác biệt cần nêu khi so sánh

- Vai đã đổi ở vòng 2:
- Khác biệt về số hộp hoặc phần việc:
- Quy tắc v1 ảnh hưởng phép đo:
- Trường hợp không so sánh được và lý do:

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng thành viên.
