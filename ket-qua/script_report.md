# Báo cáo script · Nhóm CTP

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
| R_NGUOI_MA (ĐX-01) | E6 | Cyclist/Pedestrian chồng hộp xe, hoặc vòng 0,3–1,0 m quanh hộp nhiều điểm hơn trong hộp (khối bụi, hàng rào) | ≥ 5 điểm trong hộp |

Đổi sau vòng 1: R_DAY đo nền bằng điểm ngay dưới hộp, thiếu thì lấy vòng 4 m (ĐX-03); đơn A: phạm vi 30 m, R_SIZE dung sai 5% xe / 10% người (`RANGE_M`, `TOL` trong `checks.py`).

## Vòng 1 · Tổng và theo mã lỗi

Cùng cơ sở: 6 snapshot `r1_L*_T`, `r1_L*_K1`, phạm vi 50 m, dung sai 15%, 43 dòng audit đối chiếu được (4 dòng E5 nằm ngoài phép đo vì không có hộp). Cột "v0" là bộ luật lúc chạy vòng 1 (`script_eval_r1.json`); cột "v1" là bộ luật sau ĐX-01/ĐX-03 trên đúng dữ liệu đó (`script_eval_r1_luat_v1.json`).

| Mã | Audit | Khớp v0 | Recall v0 | Cờ v0 | Precision v0 | Khớp v1 | Recall v1 | Cờ v1 | Precision v1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| E1 | 6 | 1 | 1/6 = 0,167 | 23 | 1/23 = 0,043 | 1 | 1/6 = 0,167 | 25 | 1/25 = 0,040 |
| E2 | 4 | 2 | 2/4 = 0,50 | 76 | 2/76 = 0,026 | 1 | 1/4 = 0,25 | 51 | 1/51 = 0,020 |
| E3 | 4 | 0 | 0/4 = 0 | 17 | 0/17 = 0 | 0 | 0/4 = 0 | 17 | 0/17 = 0 |
| E4 | 2 | 0 | 0/2 = 0 | 0 | null (không luật nào cờ E4) | 0 | 0/2 = 0 | 0 | null |
| E6 | 27 | 0 | 0/27 = 0 | 2 | 0/2 = 0 | 10 | 10/27 = 0,37 | 23 | 10/23 = 0,435 |
| **Tổng** | **43** | **3** | **3/43 = 0,07** | **118** | **3/118 = 0,025** | **12** | **12/43 = 0,28** | **116** | **12/116 = 0,103** |

Precision là cận dưới. E5 không đo được bằng luật trên hộp có sẵn (cần quét cụm điểm, xem `qc5-frames.csv`).

Ghi `null` khi mẫu số bằng 0 và nêu lý do.

## Theo luật

| Luật | Số cờ v0 | Khớp v0 | Precision v0 | Số cờ v1 | Khớp v1 | Precision v1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| R_DAY | 76 | 2 | 0,026 | 51 | 1 | 0,020 |
| R_SIZE | 17 | 0 | 0 | 17 | 0 | 0 |
| R_PTS | 0 | 0 | null (không cờ) | 0 | 0 | null |
| R_HUONG_TRUC | 14 | 1 | 0,071 | 16 | 1 | 0,062 |
| R_NGUOC_DAU | 11 | 1 | 0,091 | 11 | 1 | 0,091 |
| R_TRUNG | 0 | 0 | null (không cờ) | 0 | 0 | null |
| R_MA_MAT_DAT | 2 | 0 | 0 | 0 | 0 | null |
| R_NGUOI_MA | — | — | — | 23 | 10 | 0,435 |

Với ngưỡng đơn A (30 m không áp khi đo vòng 1; chỉ đổi dung sai 5%/10%): R_SIZE tăng lên 48 cờ, khớp 1 E3; tổng 147 cờ, khớp 13, recall 13/43 = 0,30, precision 13/147 = 0,088.

### Nhận xét

- **R_NGUOI_MA bắt tốt nhất**: 10/23 cờ là hộp ma Cyclist/Pedestrian mà nhật ký xác nhận (cây, bụi, hàng rào, thân ô tô). Lỗi hay gặp nhất vòng 1 (E6: 27/43) trước đó không luật nào bắt được.
- **R_DAY cờ nhầm nhiều nhất** (76 rồi 51 cờ, khớp 1–2). Đo nền bằng điểm dưới hộp giảm 25 cờ nhưng gặp ca mới: dưới hộp không có điểm nền thì luật lấy nhầm thân xe làm nền. Một phần cờ không khớp là lỗi thật người bỏ sót: QC 5 xác minh 3 ca đáy lệch > 0,3 m trong các hộp R_DAY từng cờ (s01f10 #941, s05f07 #39270, s03f20 #982).
- **R_SIZE** (dung sai 15%) không khớp ca E3 nào: 4 lỗi E3 trong nhật ký đều nằm trong khoảng Bảng 4.3 ± 15% (lệch so với vật, không lệch so với bảng).
- **Không có luật cho E4**: 2 ca sai lớp cần camera hoặc tỉ lệ kích thước giữa các lớp.

## Ví dụ

Cờ đúng (khớp nhật ký):
1. `r1_L1_T` s02f45 #38922 Cyclist, R_NGUOI_MA: hộp trong bụi hoa, vòng quanh hộp nhiều điểm hơn trong hộp; K1 xóa (E6).
2. `r1_L1_T` s01f43 #38888 Car, R_DAY: đáy lệch 0,83 m so với nền; K1 sửa (E2).
3. `r1_L2_K1` s05f07 #10812 Truck, R_NGUOC_DAU + R_HUONG_TRUC: yaw 91° ngược hai xe cùng làn (~270°); K2 quay 180° (E1 nặng).
4. *(Bổ sung từ K2 L1 `r1_L1_K1`)* s01f43 #849 Cyclist, R_DAY + R_SIZE: đáy chìm 0,67 m (E2) và cao 2,73 m (E3); K2 sửa (số liệu bảng trên giữ mốc 43 dòng lúc chốt vòng 1 trước khi bổ sung `r1_L1_K2`).

Cờ nhầm (đã mở camera và điểm):
1. `r2_L1_T` s01f43 #39282 Cyclist, R_DAY: 9 điểm dưới hộp là thân xe đạp (bánh bị bụi cây che), luật lấy làm nền; nền thật quanh hộp bằng đáy hộp.
2. `r2_L1_T` s01f43 #39289 Pedestrian, R_NGUOI_MA: người đứng sát bãi xe đạp và hộp Cyclist 860, nên vòng quanh nhiều điểm; Pedestrian đúng trên cam01.
3. *(Bổ sung từ K2 L1)* s01f43 #927 Pedestrian, R_NGUOI_MA: cờ báo hộp ma do vòng quanh nhiều điểm, nhưng camera xác nhận đúng là người đi bộ nên K2 giữ hộp.

Luật chưa có ca thật: R_TRUNG (0 cờ) và R_PTS (0 cờ); minh họa bằng cảnh tự tạo trong `tests/test_checks_nhom.py`.

## Vòng 2 · Cổng QC

Vòng 2 đủ T/K1/K2 cho cả ba phần việc. Cổng QC có 83 dòng quyết định; ba lượt cuối của L2 K1/K2 và L3 K2 dùng script, các lượt còn lại do người làm.

| Phần việc | Cờ trước chuyền | Đã sửa | Giữ lại + lý do |
| --- | --- | --- | --- |
| L1 | 7 lượt-cờ qua T/K1/K2 | 1 | 6 giữ có lý do |
| L2 | 34 lượt-cờ qua T/K1/K2 | 5 | 29 giữ có lý do |
| L3 | 42 lượt-cờ qua T/K1/K2 | 15 | 27 giữ có lý do |

QC 5 lượt đầu tìm 3 E2 trong mẫu 60 hộp và 4 cờ hướng. Sau rework, ba E2 hết cờ; bốn cờ hướng được camera xác nhận là cờ nhầm. Kết quả cuối 60/60 đạt, đồng thời cho thấy cổng script là bộ lọc hỗ trợ chứ không thay thế phân xử camera.
