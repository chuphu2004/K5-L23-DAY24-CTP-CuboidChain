# Báo cáo điểm yếu v1 · Nhóm CTP

Nguồn vòng 1: `audit_log_r1.csv` (49 dòng, 3 lỗi do K2 tìm thấy sau K1: 1 bỏ lọt ở L2, 2 do K1 gây thêm ở L1).  
Nguồn vòng 2: `audit_log_r2.csv` (5 dòng), `cong_qc_r2.csv` và QC 5 trên lô `r2_*_K2`. Cả 9 lượt đều có người chịu trách nhiệm đúng `schedule_r2.csv`: 6 lượt thao tác trực tiếp; **3 lượt dùng `scripts/auto_pass.py`** (L2 K1, L2 K2, L3 K2), sau đó TA/TB mở kết quả và chấp thuận. Dấu *(script)* được giữ chỉ để truy vết phương pháp.

Chỉ điền kết quả sau khi chạy `audit_guard.py` và `audit_report.py` cho cả hai vòng.

## Kết quả theo thành viên

Giữ nguyên định nghĩa, đơn vị và cơ sở so sánh đã chốt trước vòng 2. Tỷ lệ đạt mục tiêu được giới hạn trong khoảng 0–100%.

| Thành viên | Điểm yếu đã chốt | Hành động vòng 2 | Chỉ số và đơn vị | Vòng 1 | Mục tiêu vòng 2 | Kết quả vòng 2 | Mức đạt mục tiêu |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| TA | E6 tác giả ở L1 | Mở camera cho mọi Cyclist/Pedestrian trước khi lưu (ĐX-01) | Số lỗi E6 tác giả trên L1 | 27 | ≤ 5 | 0 (K1 L1 do TC kiểm bằng camera, không thấy hộp ma nào) | 100% |
| TB | Hộp sửa ở lượt kiểm không ghi nhật ký | Ghi ngay mỗi hộp sửa bằng `ghi_loi.py` | Hộp sửa không có dòng / hộp sửa | 10/10 | 0/10 | không đo | 0% (không so sánh được) |
| TC | E1 nặng ở L3 | Đối chiếu đầu xe bằng camera (ĐX-02) | E1 nặng / 20 hộp mẫu QC 5 L3 | 2/20 | 0/20 | 0 xác nhận, 2 ca chờ hướng | 0% (chưa đủ bằng chứng để chốt) |

Công thức: `(kết quả vòng 2 − vòng 1) / (mục tiêu − vòng 1)`. Nếu kết quả giữ nguyên, xấu đi hoặc không so sánh được thì mức đạt bằng 0%.

## Mã lỗi theo tác giả

| Vòng | Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | TA | 5 | 3 | 3 | 1 | 3 | 27 | 0 | 0 | 42 |
| 1 | TB | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 2 |
| 1 | TC | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | TA | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | TB *(script)* | 0 | 2 | 3 | 0 | 0 | 0 | 0 | 0 | 5 |
| 2 | TC | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Lỗi bị bỏ lọt sau K1

| Vòng | Người kiểm K1 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | TA | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | TB | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| 1 | TC | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 2 | TA *(script)* | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | TB | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | TC | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Ba kết luận có số

Vòng 2 đã đủ snapshot T/K1/K2; QC 5 mới cho ba kết luận sau:

1. Lỗi tác giả tập trung ở hộp ma: E6 chiếm 27/44 lỗi tác giả của cả nhóm (61%), toàn bộ ở L1. Luật R_NGUOI_MA (ĐX-01) bắt được 10/27 ca này trên cùng dữ liệu, trong khi bộ luật v0 bắt 0/27.
2. QC 5 vòng 2 có 3/60 lỗi E2 chính (5,0%): L2 có 2 ca, L3 có 1 ca.
3. TA phân xử 4 cờ hướng trên camera: L2 #1074 ngược đầu (lỗi nặng E1) → **Rework**. Hướng sai này có từ pre-label và giữ qua cả 6 snapshot. Ở vòng 2 TB đã giữ cờ "cho K1 đối chiếu", nhưng K1 L2 chạy bằng `auto_pass.py` nên không ai mở camera. Cụm E5 `c19` không đủ bằng chứng để tính.

## Khác biệt cần nêu khi so sánh

- Vai đổi theo `schedule_r2.csv`; đủ cả ba lượt cho mọi phần việc. QC 5 dùng đúng `r2_L1_K2`, `r2_L2_K2`, `r2_L3_K2`.
- Quy tắc v1 rút phạm vi về 30 m và siết dung sai 5%/10%, nên số vòng 2 không so trực tiếp với QC cũ 50 m/15% nếu không quy đổi.
- TB không có hộp sửa ở hai lượt kiểm trực tiếp nên mẫu số bằng 0. TC có 2 ca hướng chờ phân xử, vì vậy chưa được tính đạt mục tiêu.
- Các dòng *(script)* chỉ có sửa E2/E3 đo bằng LiDAR, không xem camera: số 0 ở E1/E6 nghĩa là "script không kết luận", không phải "không có lỗi".

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng thành viên.
