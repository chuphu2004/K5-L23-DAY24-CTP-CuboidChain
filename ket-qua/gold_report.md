# Báo cáo đối chiếu Gold · Nhóm NXX

**Coach không cung cấp Gold cho buổi này.** Vì vậy không có F1 theo lớp, sai số đáy/kích thước theo Gold, hay số chuyển tiếp đúng/sai do Coach công bố. Các mục dưới đây không bịa số Gold. Chúng trả lời ba câu hỏi của T8 bằng bằng chứng nội bộ: mẫu QC 5 đã xác minh bằng camera và điểm LiDAR (`qc5.csv`), các snapshot r0 → T → K1 → K2, và nhật ký `audit_log_r1.csv`.

## Phiên bản được đối chiếu

- Lô chốt từ vòng 1 (không có vòng 2): `r1_L1_K1.csv` (lô khóa trước khi có `r1_L1_K2`), `r1_L2_K2.csv`, `r1_L3_K2.csv`.
- Guideline: `guideline_v0.md` (50 m, dung sai 15%).
- Mốc commit khóa lô: `a28ea27`.

## F1 theo lớp, hình học và hướng

Không có số: cần Gold. Thay bằng kết quả mẫu QC 5 (60 hộp, xác minh thủ công):

| Chỉ số trong mẫu QC 5 | Tử số / mẫu số |
| --- | ---: |
| Ngược đầu (E1, lệch > 90°) | 2 / 60 |
| Đáy lệch > 0,3 m (E2) | 3 / 60 (gồm 1 hộp cũng ngược đầu) |
| Kích thước ngoài khoảng (E3) | 2 / 60 |
| Hộp ma (E6) | 2 / 60 |
| Hộp đạt | 52 / 60 |

## Chuyển tiếp giữa các lượt (đối chiếu snapshot, thay cho Gold)

Chỉ đếm các ca đã xác minh: dòng nhật ký và lỗi QC 5. Đây không phải toàn bộ lô.

| Chuyển tiếp | T → K1 | K1 → K2 | Ca tiêu biểu |
| --- | ---: | ---: | --- |
| Sai → đúng (bắt thật) | 46 | 2 | L1: K1 xóa 27 hộp ma; L2: K2 quay 180° xe tải #10812; L1: K2 sửa lại #849 |
| Đúng → sai (gây thêm) | 1 | 0 | L1 #38890 → #849: K1 đổi Pedestrian → Cyclist nhưng kéo cao 1,57 → 2,73 m |
| Sai → sai (bỏ lọt) | 3 | 3 | L3 #981, #982, #941: giữ nguyên từ pre-label qua cả T, K1, K2 |

Ca các lượt giữ nguyên nhưng vẫn sai:

- Phần việc / frame / box ID: L3 / s03f20 / #982 (`r0_L3` #10659).
- Trạng thái ở T, K1, K2: yaw 79°, giống hệt pre-label ở cả 3 snapshot (không lượt nào sửa).
- Mã lỗi: E1 nặng (thêm E2: đáy lơ lửng +0,56 m).
- Bằng chứng: hai xe cùng làn trong 10 m có yaw 266° và 262°; camera sau (cam09) thấy đầu các xe đi sau.

## Ba nhận xét có số

1. **Lỗi còn sót sau cả quy trình là lỗi pre-label không ai đụng tới:** 3/3 hộp lỗi của L3 trong mẫu QC 5 (#981, #982, #941) giữ nguyên yaw và z từ `r0_L3` qua T, K1 và K2. Không có Gold nên không ước được tổng số hộp như vậy trong lô.
2. **Một thao tác kiểm gây thêm lỗi:** đổi lớp nhưng không đo lại kích thước. K1 đổi Pedestrian → Cyclist ở L1 #849 và kéo cao lên 2,73 m (> 2,0 m của Bảng 4.3). Cách phòng: đổi lớp xong phải chạy `R_SIZE` và xem lại view Side trước khi lưu. Luật này đã cờ đúng hộp đó ở cổng QC.
3. **Pre-label sai nhiều nhất ở hộp ma Cyclist/Pedestrian:** 365/555 hộp pre-label bị xóa (66%), và 27/44 lỗi tác giả trong nhật ký là E6, chủ yếu là Cyclist trên cây, hàng rào hoặc thân ô tô.

## Bài học dùng cho slide 5

Đồng thuận không phải là đúng: 2/60 hộp mẫu ngược đầu đã đi qua T, K1 và K2 mà không ai sửa. Lần sau, mỗi lượt phải đối chiếu đầu xe bằng camera (ĐX-02) và chạy `R_NGUOC_DAU` trước khi chuyền.
