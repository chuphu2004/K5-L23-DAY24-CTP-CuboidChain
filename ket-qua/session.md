# Session · Day 24

- Mã nhóm:
- SEED: 24 (nhóm tự chọn frame, không có danh sách coach)
- SHA256 danh sách frame (`local/frames.txt`): 0614c3ec1f4975a9add0c69528eab607d1e0c96cb488098461967d4f10f6c6cd
- Lệnh chia lượt: `python scripts/session.py local/frames.txt TA TB TC --out ket-qua/schedule.csv`

## Thành viên và vai phụ trách

| Số | Bí danh | Vai phụ trách |
| --- | --- | --- |
| 1 | TA | Guideline owner, QA lead |
| 2 | TB | Script lead, điều phối |
| 3 | TC | Audit lead, ghép `present.pdf` |

## Phần việc vòng 1

| Phần việc | Frame | T | K1 | K2 | Task ID (máy tác giả) |
| --- | --- | --- | --- | --- | --- |
| L1 | s04f10 s03f42 s01f43 s04f05 s02f45 s05f48 | TA | TB | TC | 56 |
| L2 | s04f55 s05f07 s02f01 s01f33 s03f10 s02f31 | TB | TC | TA | 14 |
| L3 | s05f53 s02f39 s01f10 s04f43 s03f20 s04f19 | TC | TA | TB | 55 |

Pre-label: PointPillars Day 14, cấu hình mặc định (L1 213, L2 157, L3 185 hộp).

## Thay đổi trước vòng 2

- Đơn đổi yêu cầu coach công bố:
- Đề xuất đã duyệt áp dụng vào guideline v1:
- Lịch vòng 2: `schedule_r2.csv` (giữ T và frame, đổi chỗ K1/K2)

## Ghi chú quy trình vòng 1

- L1 lượt tác giả: sau khi TA lưu, nhóm dùng script đối chiếu camera để sửa thêm 19 hộp (5 ngược đầu, 9 đáy, 1 lớp, 1 kích thước, xóa 2, thêm 2) trước khi xuất `r1_L1_T.csv`. Vì vậy số lỗi K1 tìm được ở L1 có thể thấp hơn các phần khác.
- Kiểm chéo không sang máy tác giả: người kiểm nạp snapshot của lượt trước vào task CVAT trên máy mình. L3 lượt K1 (TA): task 57 nạp từ `r1_L3_T.csv`, khớp 110/110 hộp. Thuộc tính `pp_id` giữ ID hộp trong snapshot nguồn để ghi `box_id` của nhật ký.
