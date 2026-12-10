# Guideline v1 · Nhóm NXX

> Bản nháp: các thay đổi gắn ĐX-01…03 chỉ có hiệu lực khi đề xuất ở `cr_form.csv` được duyệt (`da_duyet`). Đề xuất còn `cho_duyet` thì vòng 2 dùng câu chữ v0 tương ứng (xem Changelog).

Phạm vi: 5 lớp Car, Truck, Bus, Cyclist, Pedestrian; chỉ gán hộp có tâm trong 50 m. Mỗi cuboid là Shape của một frame. Kiểm mỗi hộp ở Top, Side, Front và ảnh camera trước khi lưu.

| Rule ID | Chủ đề | Quy tắc đo được | Mã lỗi khi vi phạm |
| --- | --- | --- | --- |
| R-NXX-01 | Che khuất | `occluded = 1` khi vật khác che ≥ 15% thân vật (trên camera hoặc vùng mất điểm LiDAR do vật đứng trước). Hộp vẫn ôm toàn thân vật suy luận được, không cắt theo phần thấy được. | E8 (nhẹ) |
| R-NXX-02 | Thưa điểm | Gán hộp khi điểm LiDAR phủ ≥ 15% thể tích hộp và có ≥ 5 điểm. Ít hơn: chỉ gán khi camera thấy rõ và nhận ra hình dạng; không thì bỏ qua, ghi `ghi_chu` loại `LOW_VISIBILITY`. Khi điểm không đủ để đo, lấy kích thước giữa khoảng Bảng 4.3 của loại xe nhận ra trên camera. Xe hai bánh dựng không người: không gán. | E5 / E6 |
| R-NXX-03 | Hướng đầu xe | Yaw chỉ về đầu xe (đèn pha, kính chắn gió, gương trên camera). Xe đứng yên vẫn theo đầu xe. Trục dài hộp lệch ≤ 30° so với trục cụm điểm. Cyclist theo đầu xe đạp, Pedestrian theo hướng mặt. **(ĐX-02)** Hộp có camera trước/sau thấy đầu hoặc đuôi: mũi tên đỏ +X chỉ về phía camera thấy đầu xe (Cyclist: bánh trước, tay lái), đối chiếu ≥ 1 camera trước khi lưu. Hộp lệch > 150° so với ≥ 2 xe cùng làn phải ghi lý do. | E1 (> 90° nặng, 30°–90° chính) |
| R-NXX-04 | Đáy chạm đường | \|đáy hộp − mặt đường\| ≤ 0,3 m, đo ở view Side với **điểm nền ngay dưới mặt đáy hộp** (ĐX-03; không lấy vòng quanh hộp vì vỉa hè, dải phân cách cao hơn lòng đường). Sửa bằng cách hạ/nâng cả hộp, không kéo riêng cạnh đáy. | E2 |
| R-NXX-05 | Ranh giới Car/Truck | Car: xe chủ yếu chở người (sedan, SUV, minivan, van chở người), dài ≤ 5,3 m, cao ≤ 2,1 m. Truck: **bán tải**, van chở hàng, xe tải, xe công trình, hoặc mọi xe dài > 5,3 m hay cao > 2,1 m không chở khách; rơ-moóc vẽ hộp riêng. Bus: xe chở khách dài ≥ 10 m, gồm minibus chở khách. Người dắt xe là Pedestrian, người đang lái là Cyclist (hộp gồm cả xe và người). Không chắc: ghi `UNCERTAIN_CLASS` và chuyển phân xử. | E4 |
| R-NXX-06 | Kích thước và tâm | Hộp ôm sát cụm điểm, gồm gương và thùng: mỗi chiều lệch ≤ 15% so với vật (Day 13 siết ±5% xe, ±10% người; áp dụng nếu coach ra đơn A) và trong khoảng Bảng 4.3 ± 15%; tâm lệch ≤ 0,3 m so với cụm điểm ở Top. | E3 / E7 |
| R-NXX-07 | Hộp ma, hộp trùng | Xóa hộp không có vật thật (chỉ chứa mặt đường, tường, cây) và hộp chồng hộp khác BEV-IoU > 0,3 (giữ hộp khớp điểm hơn). **(ĐX-01)** Hộp Cyclist/Pedestrian trên cây, bụi, hàng rào hoặc dính sát thân xe khác: xóa, trừ khi camera thấy người trong hộp; hộp giữ lại cần ≥ 5 điểm cao hơn mặt đường ≥ 0,3 m. | E6 |

## Mã lỗi

Dùng E1–E8 theo mục 8.1 của hướng dẫn lab, không thêm mã riêng. Mức: `nang` / `chinh` / `nhe`. E5 ≤ 30 m là nặng, 30–50 m là chính. Pedestrian ↔ Cyclist sai lớp là nặng.

## Nhật ký

Mỗi lỗi một dòng, `ghi_chu` ghi Rule ID + số đo, ví dụ `R-NXX-04: đáy cao hơn nền 0,45 m ở Side`. Ca mơ hồ: ghi bằng chứng và chuyển phân xử, không tự đổi quy tắc.

## Changelog v0 → v1

| Đề xuất | Rule ID | Thay đổi | Lý do (nhật ký vòng 1) | Trạng thái |
| --- | --- | --- | --- | --- |
| ĐX-01 | R-NXX-07 | Thêm tiêu chí xóa hộp Cyclist/Pedestrian không thấy người trên camera | E6 27/42 dòng lượt 2 của L1 | cho_duyet |
| ĐX-02 | R-NXX-03 | Bắt buộc đối chiếu camera để xác định đầu xe; lệch > 150° so với xe cùng làn phải ghi lý do | E1 6 lần, cả 6 nặng | cho_duyet |
| ĐX-03 | R-NXX-04 | Mặt đường đo bằng điểm nền ngay dưới hộp | E2 4 lần; R_DAY 76 cờ, khớp 2 | cho_duyet |
