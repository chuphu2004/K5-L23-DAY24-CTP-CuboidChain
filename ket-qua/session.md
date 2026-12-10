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
- Lượt 3 của L2 (TA, K2): task 58 nạp từ `r1_L2_K1.csv` (65/65 hộp), sửa 1 hộp → `r1_L2_K2.csv`.

## Chốt vòng 1

- Đủ lượt: L2 và L3 có T, K1, K2. **L1 thiếu lượt 3 (K2 = TC)**: chưa có `r1_L1_K2.csv` lúc chốt, nhóm bỏ qua lượt này. Vòng 2 của L1 bắt đầu từ `r1_L1_K1.csv`.
- Nhật ký `audit_log_r1.csv`: 47 dòng (TB 42 · TC 4 · TA 1).
- `script_eval` vòng 1 (`script_eval_r1.json`, cờ ở `script_flags_r1.csv`): 118 cờ, 43 lỗi đo được, khớp 3 → recall 0,07, precision tối thiểu 0,025. R_DAY chiếm 76/118 cờ, chỉ khớp 2. Không luật nào bắt E6 (27 lỗi hộp ma trong nhật ký).

## Chuẩn bị vòng 2

- Đề xuất đổi quy tắc: ĐX-01 (R-NXX-07, hộp ma), ĐX-02 (R-NXX-03, hướng đầu xe), ĐX-03 (R-NXX-04, đo đáy) trong `cr_form.csv`, đang `cho_duyet` chờ Coach.
- `guideline_v1.md`: bản nháp, chỉ áp dụng các đề xuất đã duyệt; chưa có đơn đổi yêu cầu của khách (mục 9.2).
- `schedule_r2.csv` sinh bằng `session.py --round 2` (cùng SHA256 frame): giữ tác giả, đổi chỗ K1/K2. L1: TA/TC/TB · L2: TB/TA/TC · L3: TC/TB/TA.
