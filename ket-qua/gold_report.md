# Báo cáo đối chiếu Gold · Nhóm CTP

**Coach không cung cấp Gold cho buổi này.** Nhóm không bịa F1, sai số hình học hay số chuyển tiếp do Coach công bố. Phần dưới chỉ là bằng chứng nội bộ và được ghi rõ không thay cho Gold.

## Phiên bản chờ Coach đối chiếu

- Lô v1: `r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv`.
- Guideline: v1, đơn A, phạm vi 30 m, dung sai 5% xe và 10% người/xe đạp.
- QC 5: 60 hộp, seed 24, 20 hộp mỗi phần việc.

## Kết quả nội bộ, không phải Gold

| Chỉ số QC 5 vòng 2 | Tử số / mẫu số |
| --- | ---: |
| E2 xác minh bằng LiDAR | 3 / 60 |
| E3 theo dải v1 | 0 / 60 |
| E1 nặng đã xác minh | 0 / 60 |
| Cờ hướng chờ phân xử | 4 / 60 |
| Cụm E5 mới chờ phân xử | 1 cụm / 3 frame quét |

## Ba nhận xét có số

1. Từ vòng 1 sang lô vòng 2, ba lỗi nặng E1/E2 đã biết ở L3 được sửa trong lượt tác giả; mẫu mới không xác minh lỗi nặng nào nhưng còn hai cờ hướng ở L3.
2. QC 5 vẫn tìm 3/60 lỗi đáy E2 dù cổng script đã chạy. Vì vậy cổng tự động chỉ hỗ trợ sàng lọc, không đủ để ký Release.
3. L1 đạt 0 E6 xác minh trong 20 hộp mẫu mới, so với 27 lỗi E6 tác giả trong nhật ký vòng 1; kết quả này chỉ áp dụng cho mẫu, không phải recall toàn lô.

## Kết luận

Không có Gold nên không tính được 23 điểm đối chiếu Gold. Quyết định nội bộ là **Rework**: TA phân xử 4 cờ hướng trên camera, L2 #1074 ngược đầu (lỗi nặng E1); khi Coach công bố Gold, phải đối chiếu đúng ba snapshot K2 vòng 2 nói trên.
