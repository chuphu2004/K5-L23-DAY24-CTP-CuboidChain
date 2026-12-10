# Guideline v0 · Nhóm NXX

Phạm vi: 5 lớp Car, Truck, Bus, Cyclist, Pedestrian; chỉ gán hộp có tâm trong 50 m. Mỗi cuboid là Shape của một frame. Kiểm mỗi hộp ở Top, Side, Front và ảnh camera trước khi lưu.

| Rule ID | Chủ đề | Quy tắc đo được | Mã lỗi khi vi phạm |
| --- | --- | --- | --- |
| R-NXX-01 | Che khuất | `occluded = 1` khi ≥ 20% thân vật bị che trên camera hoặc thiếu điểm LiDAR. Hộp vẫn ôm toàn thân vật ước lượng, không cắt theo phần thấy được. | E8 (nhẹ) |
| R-NXX-02 | Thưa điểm | Gán hộp khi vật có ≥ 5 điểm LiDAR trong hộp **hoặc** thấy rõ trên camera. Dưới 5 điểm và camera không rõ: không gán, ghi `ghi_chu`. Khi điểm không đủ để đo, lấy kích thước giữa khoảng Bảng 4.3. | E5 / E6 |
| R-NXX-03 | Hướng đầu xe | Yaw chỉ về đầu xe (đèn pha, kính chắn gió, gương trên camera). Xe đứng yên vẫn theo đầu xe. Trục dài hộp lệch ≤ 30° so với trục cụm điểm. Cyclist theo đầu xe đạp, Pedestrian theo hướng mặt. | E1 (> 90° nặng, 30°–90° chính) |
| R-NXX-04 | Đáy chạm đường | \|đáy hộp − mặt đường\| ≤ 0,3 m, đo ở view Side tại hàng điểm nền quanh hộp. Sửa bằng cách hạ/nâng cả hộp, không kéo riêng cạnh đáy. | E2 |
| R-NXX-05 | Ranh giới Car/Truck | Car: dài ≤ 5,3 m và cao ≤ 2,1 m, gồm sedan, SUV, bán tải, van chở người. Truck: có thùng hàng tách cabin, hoặc dài > 5,3 m, hoặc cao > 2,1 m. Bus: xe chở khách dài ≥ 10 m. | E4 |
| R-NXX-06 | Kích thước và tâm | Hộp ôm sát cụm điểm: mỗi chiều lệch ≤ 15% so với vật và trong khoảng Bảng 4.3 ± 15%; tâm lệch ≤ 0,3 m so với cụm điểm ở Top. | E3 / E7 |
| R-NXX-07 | Hộp ma, hộp trùng | Xóa hộp không có vật thật (chỉ chứa mặt đường, tường, cây) và hộp chồng hộp khác BEV-IoU > 0,3 (giữ hộp khớp điểm hơn). | E6 |

## Mã lỗi

Dùng E1–E8 theo mục 8.1 của hướng dẫn lab, không thêm mã riêng. Mức: `nang` / `chinh` / `nhe`. E5 ≤ 30 m là nặng, 30–50 m là chính. Pedestrian ↔ Cyclist sai lớp là nặng.

## Nhật ký

Mỗi lỗi một dòng, `ghi_chu` ghi Rule ID + số đo, ví dụ `R-NXX-04: đáy cao hơn nền 0,45 m ở Side`. Ca mơ hồ: ghi bằng chứng và chuyển phân xử, không tự đổi quy tắc.
