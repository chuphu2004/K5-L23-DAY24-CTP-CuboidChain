# Phiếu QC 5 · Quyết định · Nhóm CTP

**Quyết định: Release**

Căn cứ: QC 5 sau rework được rút trên đúng lô v1 sau K2 vòng 2. Mẫu có **0/60 lỗi nặng, 0/60 lỗi chính và không còn ca chờ phân xử**. Ba frame quét E5 không phát hiện vật bị bỏ sót đã xác minh.

## Lô được kiểm

- `r2_L1_K2.csv`: 64 hộp, 40 hộp trong phạm vi 30 m.
- `r2_L2_K2.csv`: 46 hộp; QC rework sửa đáy #1099 và #1077.
- `r2_L3_K2.csv`: 110 hộp; QC rework sửa đáy #1159.
- Guideline: `guideline_v1.md`, đơn A, phạm vi 30 m; dung sai 5% cho xe và 10% cho người/xe đạp.
- Lịch: `schedule_r2.csv`; đủ T → K1 → K2 cho L1–L3.
- Người kiểm hồ sơ: TA/TB; ngày 2026-12-10.

## Mẫu cuboid

- 60 hộp duy nhất, seed 24, 20 hộp mỗi phần việc; mỗi phần có ít nhất một Truck/Bus và năm hộp ở dải 20–30 m.
- Tất cả 15 frame trong mẫu đã được dựng overlay camera và đối chiếu LiDAR.
- Một lỗi nặng E1 đã sửa: L2 #1074 ngược đầu (yaw 93° → 273°), xem dưới.
- Ba E2 ban đầu đã sửa bằng cách đưa đáy về nền đo ngay dưới hộp. Chạy lại cho gap lần lượt -0,03 m, -0,01 m và -0,01 m; đều đạt ngưỡng ±0,30 m.
- Bốn cờ hướng đã phân xử:
  - L2 #1074: **lỗi thật, E1 nặng, đã quay 180°**. Hộp ở x = −0,24 m, cùng làn ego ngay sau #1072 (x = −0,19 m, yaw 270°); các xe cùng chiều bên cạnh đều ~271°. Mặt gần của cụm điểm đi 19,6 → 18,7 → 17,1 → 15,7 → 15,8 m qua s03f08–f12, cùng nhịp với #1072, nên xe chạy cùng chiều ego. Cam09 bị xe gần che. Hướng sai có từ pre-label `r0_L2` #780 và giữ qua 6 snapshot; vòng 2 TB đã giữ cờ cho K1, nhưng K1 L2 chạy bằng script.
  - L2 #1104: đầu xe tải khớp hướng làn, cờ trục là cờ nhầm.
  - L3 #1205: xe ở làn đối diện, `R_NGUOC_DAU` so nhầm xe khác làn.
  - L3 #1159: camera giao lộ xác nhận hướng đúng.
- Sau rework: 60/60 hộp đạt; `ambiguous_pending=no` cho toàn bộ mẫu.

## Quét frame E5

- Quét lại trên lô v1: L1 s01f43 có 19 cụm, L2 s05f07 có 16 cụm, L3 s03f20 có 7 cụm.
- L1 và L3 là cây, bụi, hàng rào, cột, bồn hoa, biển và xe đạp dựng.
- Ứng viên L2 `c19` đã chiếu lên camera: cột/biển hạ tầng, không phải vật thuộc năm lớp cần gán.
- Kết quả: 3/3 frame quét không phát hiện E5.

## Kết luận

Không có lỗi nặng, tỷ lệ lỗi chính 0% ≤ 5%, không còn bằng chứng chờ và quét E5 không phát hiện vật thiếu. Lô đủ điều kiện **Release** theo QC 5 nội bộ. Coach chưa cung cấp Gold nên kết luận này không thay cho điểm Gold.
