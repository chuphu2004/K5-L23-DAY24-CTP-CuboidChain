# Báo cáo đối chiếu Gold · Nhóm NXX

Chỉ ghi lại số Coach công bố tại T8. Không chép hoặc commit dữ liệu Gold gốc.

## Phiên bản được đối chiếu

- Commit khóa snapshot v1:
- Snapshot: `r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv`
- Guideline: `guideline_v1.md`
- Thời điểm Coach công bố:

## F1 theo lớp

| Lớp | Số hộp Gold | Precision (TP / dự đoán) | Recall (TP / Gold) | F1 |
| --- | ---: | ---: | ---: | ---: |
| Car | | | | |
| Pedestrian | | | | |
| Cyclist | | | | |
| Truck | | | | |
| Bus | | | | |

- F1 có trọng số theo số hộp Gold:
- Tử số và mẫu số phép tính:

## Hình học và hướng

| Chỉ số | Tử số / mẫu số hoặc số ca | Kết quả Coach công bố |
| --- | --- | ---: |
| Ca ngược đầu, lệch góc > 90° | | |
| Sai số đáy trung bình | <số cặp ghép đúng lớp> | |
| Sai số kích thước trung bình | <số cặp ghép đúng lớp> | |
| Cặp BEV-IoU từ 0,50 đến dưới 0,70 | | |

## Chuyển tiếp theo Gold

| Chuyển tiếp | T → K1 | K1 → K2 | Tổng |
| --- | ---: | ---: | ---: |
| Sai → đúng (bắt thật) | | | |
| Đúng → sai (gây thêm) | | | |
| Sai → sai (bỏ lọt) | | | |

Ca các lượt giữ nguyên nhưng Gold vẫn cho thấy sai:

- Phần việc / frame / box ID:
- Trạng thái ở T, K1, K2:
- Kết quả Gold và mã lỗi:
- Bằng chứng định lượng:

## Ba nhận xét có số

1. <Lớp> có F1 <số>, dựa trên <TP>/<số dự đoán> và <TP>/<số Gold>; đây là <cao/thấp> nhất trong các lớp có mẫu.
2. Nhóm có <số ca> ngược đầu trên <số cặp ghép được>; sai số đáy trung bình <m> và sai số kích thước trung bình <%>.
3. Qua hai lượt kiểm có <số>/<tổng> ca bắt thật, <số>/<tổng> ca gây thêm và <số>/<tổng> ca bỏ lọt; ca giữ nguyên nhưng sai là <frame/box ID>.

## Bài học dùng cho slide 5

<Một câu có số, nêu điều nhóm sẽ giữ hoặc thay đổi ở lần gán nhãn tiếp theo.>
