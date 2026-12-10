# Phiếu QC 5 · Quyết định · Nhóm CTP

**Quyết định: Hold**

Căn cứ: QC 5 được rút lại trên đúng lô v1 sau K2 của vòng 2. Mẫu có **3/60 lỗi chính E2 = 5,0%**, không có lỗi nặng đã xác minh, nhưng còn **4 hộp có cờ hướng chờ TA/TB phân xử** và một cụm ứng viên E5 mới ở L2. Theo quy tắc thiếu bằng chứng thì chưa Release.

## Lô được kiểm

- `r2_L1_K2.csv`: 64 hộp, 40 hộp trong phạm vi 30 m.
- `r2_L2_K2.csv`: 46 hộp, đều trong phạm vi 30 m.
- `r2_L3_K2.csv`: 110 hộp, 58 hộp trong phạm vi 30 m.
- Guideline: `guideline_v1.md`, đơn A, phạm vi 30 m; dung sai 5% cho xe và 10% cho người/xe đạp.
- Lịch: `schedule_r2.csv`; đủ T → K1 → K2 cho cả L1–L3.
- Người kiểm hồ sơ: TA/TB; ngày 2026-12-10.

## Mẫu cuboid

- 60 hộp duy nhất, seed 24, 20 hộp mỗi phần việc; mỗi phần có ít nhất một Truck/Bus và năm hộp ở dải 20–30 m.
- Tất cả 15 frame xuất hiện trong mẫu đã được dựng overlay lên bảy camera và đối chiếu với LiDAR.
- Ba lỗi chắc chắn: L2 s05f07 #1099, L2 s03f10 #1077, L3 s03f20 #1159; đáy lệch nền lần lượt 0,42 m, 0,52 m và 0,65 m.
- Bốn ca chờ xác nhận hướng: L2 #1074, L2 #1104, L3 #1205 và L3 #1159. Các ca này giữ `ambiguous_pending=yes`, không tự kết luận bằng script.
- Không có E3 trong mẫu theo dải kích thước v1; không phát hiện hộp ma rõ ràng trên overlay camera của mẫu.

## Quét frame E5

- Quét lại trên lô v1: L1 s01f43 có 19 cụm, L2 s05f07 có 16 cụm, L3 s03f20 có 7 cụm.
- L1 và L3 khớp các cụm nền đã được loại ở vòng 1: cây, bụi, hàng rào, cột, bồn hoa, biển và xe đạp dựng.
- L2 có một cụm mới `c19` ở 28,4 m cần xác nhận camera; vì vậy giữ Hold.
- Coach không cung cấp danh sách frame khó chính thức. Nhóm dùng các frame có cờ/che khuất làm mẫu thay thế và ghi rõ giới hạn này.

## Điều kiện để đổi Hold

1. TA/TB xác nhận bốn cờ hướng trên camera và ghi kết quả vào `qc5.csv`.
2. Xác nhận cụm `c19` của L2 là vật cần gán hay nền; nếu là vật, thêm hộp và chạy lại QC.
3. Sửa ba lỗi E2 trên task tác giả, xuất lại snapshot K2 liên quan rồi rút lại mẫu bị ảnh hưởng.
4. Chỉ đổi sang Release khi không còn `ambiguous_pending=yes`, không có lỗi nặng và tỷ lệ lỗi chính không vượt 5%.
