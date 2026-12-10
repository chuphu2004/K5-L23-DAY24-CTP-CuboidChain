# Phiếu QC 5 · Quyết định · Nhóm CTP

**Quyết định: Rework**

Căn cứ: mẫu có **1 lỗi nặng đã xác minh**: L2 s03f10 #1074, E1 ngược đầu. Theo mục 8.5, lỗi nặng trong mẫu → Rework. Lỗi chính: 3/60 = 5,0%, vừa chạm ngưỡng; riêng con số này thì chưa đủ để Rework. Các ca chờ phân xử đã được TA xử lý hết, không còn `ambiguous_pending=yes`.

## Lô được kiểm

- `r2_L1_K2.csv`: 64 hộp, 40 hộp trong phạm vi 30 m.
- `r2_L2_K2.csv`: 46 hộp, đều trong phạm vi 30 m.
- `r2_L3_K2.csv`: 110 hộp, 58 hộp trong phạm vi 30 m.
- Guideline: `guideline_v1.md`, đơn A, phạm vi 30 m; dung sai 5% cho xe và 10% cho người/xe đạp.
- Lịch: `schedule_r2.csv`; đủ T → K1 → K2 cho cả L1–L3.
- Người kiểm hồ sơ: TA/TB; ngày 2026-12-10.

## Mẫu cuboid

- 60 hộp duy nhất, seed 24 (`scripts/qc5_mau.py --vong 2`, chạy lại ra đúng mẫu), 20 hộp mỗi phần việc; mỗi phần có ít nhất một Truck/Bus và năm hộp ở dải 20–30 m.
- Lỗi nặng (1): **L2 s03f10 #1074 Car, E1**: yaw 93° nằm đúng làn ego (x = −0,2 m), ngay sau #1072 (x = −0,2 m, yaw 270°); các xe cùng chiều #1069, #1067, #1068 đều ~271°. Cam09 bị xe đỏ gần che, không có lý do giữ hướng theo ĐX-02. Hướng này có từ pre-label (`r0_L2` #780) và giữ nguyên qua cả 6 snapshot của hai vòng. Vòng 2 có cờ R_HUONG_TRUC, TB giữ lại "cho K1 (TA) đối chiếu", nhưng lượt K1 đó chạy bằng script nên không ai xem camera.
- Lỗi chính (3, E2): L2 s05f07 #1099 (đáy lệch 0,42 m), L2 s03f10 #1077 (0,52 m), L3 s03f20 #1159 (0,65 m).
- Đã phân xử 4 cờ hướng: #1074 là lỗi nặng (ở trên); #1104 (cam09 thấy cabin) và #1205 (cam01 thấy mũi xe) đúng hướng; #1159 cắt ngang giao lộ, nhìn ngang nên chưa phân biệt được đầu/đuôi, và hộp đã tính lỗi chính E2 nên mức không đổi.
- Không có E3 trong mẫu theo dải kích thước v1; không thấy hộp ma rõ ràng trên camera.

## Quét frame E5

- Quét lại trên lô v1: L1 s01f43 có 19 cụm, L2 s05f07 có 16 cụm, L3 s03f20 có 7 cụm. Không cụm nào được xác minh là vật thiếu hộp (E5 0/3 frame).
- L2 `c19` (28,4 m): 79 điểm, 90% nằm cao 1,5–2,6 m trên nền nên không giống thân xe; cam09 bị xe van gần che. Không đủ bằng chứng để tính E5, ghi `khong_xac_minh_duoc`.
- Coach không cung cấp danh sách frame khó chính thức. Nhóm dùng các frame có cờ hoặc che khuất làm mẫu thay thế.

## Việc phải làm khi Rework

1. L2 s03f10 #1074: quay 180° rồi rà lại hướng mọi xe trong 30 m bằng camera. Ưu tiên các hộp có cờ R_HUONG_TRUC/R_NGUOC_DAU đã giữ ở cổng QC mà lượt sau chạy bằng script.
2. Sửa đáy (ĐX-03) cho #1099, #1077, #1159; xác định đầu xe #1159 bằng camera trước.
3. Lượt K1 L2, K2 L2 và K2 L3 chạy bằng `auto_pass.py`: người trong lịch cần kiểm lại bằng camera các cờ E1/E6 mà script để lại.
4. Xuất lại `r2_*_K2` và rút lại mẫu QC 5.
