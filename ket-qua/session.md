# Session · Day 24

- Mã nhóm: CTP
- Lớp: K5-L23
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

- Đủ lượt: L2 và L3 có T, K1, K2. L1 thiếu lượt 3 (K2 = TC) lúc chốt nên vòng 2 của L1 và QC 5 dùng `r1_L1_K1.csv`.
- Bổ sung sau khi chốt (18:30): TC làm lượt 3 của L1 trên task 57 (máy Tùng), nạp từ `r1_L1_K1.csv` (64/64 hộp, `pp_id` giữ ID nguồn) → `r1_L1_K2.csv`. Sửa 1 hộp: s01f43 #849 Cyclist (E2 đáy chìm 0,67 m, E3 cao 2,73 m), lỗi do K1 gây ra. Cờ E6 `R_NGUOI_MA` ở #927 là cờ nhầm: camera thấy người đi bộ thật, giữ hộp. Lượt bổ sung không đổi lô QC 5 và vòng 2 đã khóa.
- Nhật ký `audit_log_r1.csv`: 49 dòng (TB 42 · TC 4 + 2 lượt 3 L1 · TA 1).
- `script_eval` vòng 1 (`script_eval_r1.json`, cờ ở `script_flags_r1.csv`): 118 cờ, 43 lỗi đo được, khớp 3 → recall 0,07, precision tối thiểu 0,025. R_DAY chiếm 76/118 cờ, chỉ khớp 2. Không luật nào bắt E6 (27 lỗi hộp ma trong nhật ký).

## Chuẩn bị vòng 2

- Coach duyệt cả 3 đề xuất ĐX-01 (R-CTP-07, hộp ma), ĐX-02 (R-CTP-03, hướng đầu xe), ĐX-03 (R-CTP-04, đo đáy). Khách ra **đơn A**: thêm ĐX-04 (phạm vi 30 m, dung sai kích thước 5% xe / 10% người và xe đạp). Cả 4 ở `cr_form.csv`, đã áp vào `guideline_v1.md`.
- `checks.py` cho vòng 2: `RANGE_M = 30`, R_SIZE dung sai theo đơn A, R_DAY đo nền ngay dưới hộp (ĐX-03), luật mới R_NGUOI_MA (ĐX-01). Đo lại trên bộ vòng 1 (50 m): recall 0,07 → 0,30, precision tối thiểu 0,025 → 0,088; R_NGUOI_MA khớp 10/23 cờ.
- Nhật ký vòng 2: `scripts/ghi_loi.py ... --round 2 --co <luật|0>` điền cột `co_bi_script_co`.
- L1 vòng 2, lượt tác giả (TA): task 59 nạp từ `r1_L1_K1.csv` (64/64 hộp, 40 hộp trong 30 m). Cổng QC trước khi sửa: 3 cờ.
- `schedule_r2.csv` sinh bằng `session.py --round 2` (cùng SHA256 frame): giữ tác giả, đổi chỗ K1/K2. L1: TA/TC/TB · L2: TB/TA/TC · L3: TC/TB/TA.
- L1 vòng 2 lượt tác giả xong: `r2_L1_T.csv` (64 hộp, 40 trong 30 m). Cổng QC: 2 cờ còn lại có lý do trong `cong_qc_r2.csv`. Chuyển cho TC (K1).
- Tiếp tục vòng 2 sau khi chốt (tối 10/12, phân việc ở `phan_viec_r2.md`).
- L3 vòng 2 lượt tác giả (TC): task 59 máy Tùng, nạp từ `r1_L3_K2.csv` (110/110 hộp, `pp_id` giữ ID nguồn) → `r2_L3_T.csv` (110 hộp, 58 trong 30 m). Sửa theo QC 5: #982 (E1 xoay 180°, hạ đáy), #941 (nâng đáy, vị trí nội suy vì điểm thưa, bị che, 33,5 m). #981: TC xem lại camera, **không ngược đầu**, giữ nguyên (khác kết luận QC 5 Q44, để K2 L3 xem lại). Cổng QC: 23 cờ lúc nạp, 15 đã sửa, 9 giữ có lý do (1 cờ mới ở #1009 sau khi xoay) trong `cong_qc_r2.csv`. Chuyển cho TB (K1).
- L1 vòng 2 lượt 2 (K1 = TC): task máy Tùng nạp từ `r2_L1_T.csv` (64/64 hộp) → `r2_L1_K1.csv`. TC duyệt 6 frame, **không phát hiện lỗi, không sửa hộp nào** nên không có dòng audit. Cổng QC: 2 cờ cũ (#849 R_DAY, #927 R_NGUOI_MA), TC đồng ý lý do của TA. Chuyển cho TB (K2).

- L2 vòng 2 lượt tác giả (TB): `r2_L2_T.csv`, nạp từ `r1_L2_K2.csv`, giữ 46 hộp trong 30 m (bỏ 19 hộp ngoài phạm vi v1), sửa 3 hộp. Cổng QC: 13 cờ giữ để K1 đối chiếu.
- L3 vòng 2 lượt 2 (K1 = TB) và L1 vòng 2 lượt 3 (K2 = TB): **TB làm trên CVAT**, push 22:40. `r2_L3_K1.csv` (58 hộp trong 30 m) và `r2_L1_K2.csv` (40 hộp trong 30 m), không sửa hộp nào; cổng QC: TB đồng ý lý do của TC (L3) và của TA, TC (L1). Hai bản này thay bản tự động chạy trước đó.
- **3 lượt còn lại chạy bằng `scripts/auto_pass.py`** (sát hạn): K1 L2 (vai TA), K2 L2 (vai TC), K2 L3 (vai TA, chạy lại trên `r2_L3_K1` của TB). Cột `nguoi_kiem` trong `audit_log_r2.csv` giữ vai theo lịch cho `audit_guard`; mọi dòng audit và cổng QC của các lượt này bắt đầu bằng `[TỰ ĐỘNG]`.
  - Sau khi script chạy, TA/TB đã mở snapshot và danh sách cờ đầu ra, xem lại và chấp thuận; dấu `[TỰ ĐỘNG]` vẫn được giữ để truy vết phương pháp.
  - Script chỉ tự sửa E2 (khi nền dưới hộp và quanh hộp khớp ≤ 0,3 m) và E3 (đưa về dải chuẩn của lớp, giữ mặt gần ego). E1, E6 và các cờ người kiểm trước đã xem camera và ghi giữ: không tự sửa, ghi lý do.
  - Kết quả: K1 L2 sửa 4 hộp (5 dòng audit); K2 L2 và K2 L3 không sửa.
  - Các ca cần camera không được script tự kết luận; chúng được đưa vào QC 5 vòng 2 với `ambiguous_pending=yes` nếu chưa phân xử chắc chắn.

## Chốt dự án trên lô v1 vòng 2

- Tối cùng ngày hoàn thành đủ T/K1/K2 cho L1–L3: 6 lượt người làm và 3 lượt dùng script, xem mục trên.
- QC 5 được rút lại trên `r2_L1_K2`, `r2_L2_K2`, `r2_L3_K2`, guideline v1, seed 24. Lượt đầu tìm 3 E2 và 4 cờ hướng; quét E5 một frame mỗi phần.
- Rework QC 5: sửa đáy L2 #1099, L2 #1077 và L3 #1159 về nền đo dưới hộp; TA/TB phân xử bốn cờ hướng: L2 #1074 ngược đầu thật (E1 nặng, có từ pre-label `r0_L2` #780; vị trí cùng làn ego và chuyển động qua s03f08–f12) nên quay 180° trong `r2_L2_K2`, ba cờ còn lại là cờ nhầm; ứng viên E5 `c19` là cột/biển hạ tầng. Chạy lại: **60/60 đạt, 0 ca chờ, quyết định Release**.
- `script_report.md` so bộ luật v0 và v1 trên cùng dữ liệu vòng 1: recall 3/43 → 12/43, precision tối thiểu 3/118 → 12/116.
- Coach không cung cấp Gold. `gold_report.md` ghi rõ điều này và thay số Gold bằng mẫu QC 5 cùng chuyển tiếp giữa các snapshot.
