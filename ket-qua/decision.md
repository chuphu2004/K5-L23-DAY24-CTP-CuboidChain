# Phiếu QC 5 · Quyết định · Nhóm NXX

**Quyết định: Rework**

Căn cứ: mẫu cuboid có **2 lỗi nặng đã xác minh** (E1 ngược đầu, phần việc L3). Theo mục 8.5, lỗi nặng trong mẫu → Rework. Tỷ lệ lỗi chính cũng vượt ngưỡng: **6/60 = 10% > 5%** (Wilson 95% ≈ 4,7–20,1%).

## Lô được kiểm

- Nhóm chốt từ kết quả **vòng 1** và không chạy vòng 2 (L1 chỉ xong lượt tác giả vòng 2). Lô gồm bản cuối vòng 1 của từng phần việc:
  - L1: `r1_L1_K1.csv`: lô khóa trước khi có `r1_L1_K2.csv`. Lượt K2 nộp bổ sung chỉ sửa #849, một lỗi chính trong mẫu; nếu tính lại, lỗi chính còn 5/60 = 8,3% > 5%, nên quyết định không đổi.
  - L2: `r1_L2_K2.csv`
  - L3: `r1_L3_K2.csv`
- Guideline áp dụng: `guideline_v0.md` (phạm vi 50 m, dung sai 15%), vì lô được gán theo v0.
- Danh sách frame: 18 frame, SHA256 `0614c3ec1f4975a9add0c69528eab607d1e0c96cb488098461967d4f10f6c6cd`.
- Mốc commit khóa lô: `a28ea27` (nhánh `phu/l1-vong1`).
- Người kiểm và ký: TA (QA lead), 2026-12-10.

## Mẫu cuboid (`qc5.csv`)

- 60 hộp duy nhất trong 50 m, 20 mỗi phần việc; rút ngẫu nhiên bằng `random.Random(24)` (`scripts/qc5_mau.py`): mỗi phần việc 1 Truck/Bus, 5 hộp ở dải 30–50 m, 14 hộp từ phần còn lại.
- Có 28 hộp ở dải 30–50 m, 5 Truck/Bus (4 Truck, 1 Bus).
- Mỗi hộp kiểm bằng ảnh camera (hướng đầu xe, lớp, hộp ma) và điểm LiDAR (đáy so với nền, kích thước, số điểm).
- **Frame khó do coach chỉ định: không có danh sách**, nên chưa đạt hạn ngạch ≥ 6 hộp ở frame khó. Riêng điều này đã đủ để giữ Hold; vì có lỗi nặng nên quyết định vẫn là Rework.

| Mức | Số hộp | Chi tiết |
| --- | ---: | --- |
| Nặng | 2 | L3 s03f20 #981 E1, L3 s03f20 #982 E1 |
| Chính | 6 | L1 s02f45 #870 E6, L1 s01f43 #847 E3, L1 s01f43 #849 E3, L2 s01f33 #39213 E6, L2 s05f07 #39270 E2, L3 s01f10 #941 E2 |
| Đạt | 52 | 3 hộp ghi chú để phân xử nhưng không tính lỗi: L1 #925 (van: Truck hay Car), L2 #39212 (Pedestrian hay chậu cây), L2 #39269 (bị che, chưa thấy đầu xe) |

Theo phần việc: L1 3 lỗi chính; L2 2 lỗi chính; L3 2 nặng và 1 chính.

## Quét frame E5 (`qc5-frames.csv`)

- Chốt trước 3 frame, mỗi phần việc 1 frame: L1 s01f43, L2 s05f07, L3 s03f20.
- Cách quét: tìm mọi cụm điểm trong 30 m, cao hơn nền 0,3–2,5 m, nằm ngoài mọi hộp (`scripts/quet_e5.py`), rồi đối chiếu từng cụm với camera. Có 41 cụm: cây, bụi, hàng rào, cột, biển báo, bãi xe đạp dựng, và phần thân của xe đã có hộp.
- **E5 xác minh: 0/3 frame.** Giới hạn: cách quét chỉ thấy cụm ≥ 25 điểm, nên vật rất thưa có thể lọt.

## Việc phải làm khi Rework

1. L3: quay 180° #981 và #982, và hạ #982 về mặt đường. Rà lại hướng mọi xe ở s03f20 bằng camera (ĐX-02).
2. Sửa đáy (ĐX-03) cho L2 #39270 và L3 #941. Sửa kích thước cho L1 #849 (đã sửa trong `r2_L1_T.csv`) và #847.
3. Xóa hộp ma L1 #870 và L2 #39213. Thêm hộp cho người đi bộ đứng cạnh cột ở s02f45 (~32 m).
4. Sau khi sửa, chạy `checks.py` làm cổng (`R_NGUOI_MA`, `R_NGUOC_DAU`, `R_DAY`) rồi rút mẫu QC 5 mới. Mẫu mới cần đủ hạn ngạch frame khó.
