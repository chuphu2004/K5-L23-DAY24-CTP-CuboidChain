# Báo cáo điểm yếu v1 · Nhóm NXX

Nguồn vòng 1: `audit_log_r1.csv` (49 dòng, 3 lỗi do K2 tìm thấy sau K1: 1 bỏ lọt ở L2, 2 do K1 gây thêm ở L1).  
Nguồn vòng 2: `audit_log_r2.csv` (5 dòng) và `cong_qc_r2.csv`. 4 lượt chỉnh trực tiếp (L1 T = TA, L1 K1 = TC, L2 T = TB, L3 T = TC); **5 lượt kiểm còn lại dùng `scripts/auto_pass.py`, sau đó TA/TB mở kết quả và xác nhận chấp thuận** (xem `session.md`). Số vòng 2 từ các lượt này được đánh dấu *(script hỗ trợ, đã xác nhận)*.

Chỉ điền kết quả sau khi chạy `audit_guard.py` và `audit_report.py` cho cả hai vòng.

## Kết quả theo thành viên

Giữ nguyên định nghĩa, đơn vị và cơ sở so sánh đã chốt trước vòng 2. Tỷ lệ đạt mục tiêu được giới hạn trong khoảng 0–100%.

| Thành viên | Điểm yếu đã chốt | Hành động vòng 2 | Chỉ số và đơn vị | Vòng 1 | Mục tiêu vòng 2 | Kết quả vòng 2 | Mức đạt mục tiêu |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| TA | E6 tác giả ở L1 | Mở camera cho mọi Cyclist/Pedestrian trước khi lưu (ĐX-01) | Số lỗi E6 tác giả trên L1 | 27 | ≤ 5 | 0 (K1 L1 do TC kiểm bằng camera, không thấy hộp ma nào) | 100% |
| TB | Hộp sửa ở lượt kiểm không ghi nhật ký | Ghi ngay mỗi hộp sửa bằng `ghi_loi.py` | Hộp sửa không có dòng / hộp sửa | 10/10 | 0/10 | không đo | 0% (không so sánh được) |
| TC | E1 nặng ở L3 | Đối chiếu đầu xe bằng camera (ĐX-02) | E1 nặng / 20 hộp mẫu QC 5 L3 | 2/20 | 0/20 | không đo | 0% (không so sánh được) |

Công thức: `(kết quả vòng 2 − vòng 1) / (mục tiêu − vòng 1)`. Nếu kết quả giữ nguyên, xấu đi hoặc không so sánh được thì mức đạt bằng 0%.

## Mã lỗi theo tác giả

| Vòng | Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | TA | 5 | 3 | 3 | 1 | 3 | 27 | 0 | 0 | 42 |
| 1 | TB | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 2 |
| 1 | TC | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | TA | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | TB *(script hỗ trợ, đã xác nhận)* | 0 | 2 | 3 | 0 | 0 | 0 | 0 | 0 | 5 |
| 2 | TC *(script hỗ trợ, đã xác nhận)* | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Lỗi bị bỏ lọt sau K1

| Vòng | Người kiểm K1 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | TA | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | TB | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| 1 | TC | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 2 | TA *(script hỗ trợ, đã xác nhận)* | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | TB *(script hỗ trợ, đã xác nhận)* | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | TC | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Ba kết luận có số

Không có vòng 2 nên không có kết luận về thay đổi. Ba kết luận dưới đây dùng số vòng 1 và QC 5:

1. Lỗi tác giả tập trung ở hộp ma: E6 chiếm 27/44 lỗi tác giả của cả nhóm (61%), toàn bộ ở L1. Luật R_NGUOI_MA (ĐX-01) bắt được 10/27 ca này trên cùng dữ liệu, trong khi bộ luật v0 bắt 0/27.
2. Đồng thuận giữa các lượt không bảo đảm đúng: QC 5 tìm 2/60 hộp E1 nặng và 6/60 lỗi chính (10%) trong lô đã qua đủ 3 lượt (L2, L3) hoặc 2 lượt (L1). Cả 2 ca E1 nặng ở L3 đều đi qua T, K1 (TA) và K2 (TB) mà không ai ghi.
3. Lượt 3 ghi rất ít: 3/49 dòng nhật ký đến từ lượt 3 (1 ở L2, 2 ở L1), còn lượt 3 của L3 sửa 10 hộp nhưng có 0 dòng. Sau K1 chỉ ghi được 1 lỗi bỏ lọt và 1 hộp do K1 gây thêm (L1 #849), quá ít để đánh giá người kiểm K1.

## Khác biệt cần nêu khi so sánh

- Vai đã đổi ở vòng 2: theo `schedule_r2.csv` (đổi K1/K2), nhưng chỉ lượt tác giả L1 đã chạy.
- Khác biệt về số hộp hoặc phần việc: lượt K2 của L1 (`r1_L1_K2`) nộp sau khi khóa lô, nên QC 5 vẫn dùng `r1_L1_K1`. Số `script_eval` giữ mốc 43 dòng audit lúc chốt.
- Quy tắc v1 ảnh hưởng phép đo: đơn A rút phạm vi về 30 m và siết dung sai 5%/10%. Mọi số trên đây đo theo v0 (50 m, 15%).
- Trường hợp không so sánh được và lý do: TB (lượt có script hỗ trợ không đo được thói quen tự ghi nhật ký) và TC (QC 5 vòng 2 chưa chạy nên không có mẫu 20 hộp L3). Chỉ số của TA đo được nhờ lượt K1 L1 chỉnh trực tiếp.
- Lượt có script hỗ trợ chỉ tự sửa E2/E3 đo bằng LiDAR. TA/TB đã xem và chấp thuận đầu ra, nhưng số 0 ở E1/E6 vẫn nghĩa là "script không kết luận", không phải "không có lỗi" nếu không có bằng chứng camera riêng.

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng thành viên.
