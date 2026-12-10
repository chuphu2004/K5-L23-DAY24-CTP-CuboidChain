# Checklist Audit lead · TC (Tùng)

Tài liệu này là checklist vận hành. Không điền số liệu giả khi chưa có snapshot hoặc kết quả Coach công bố.

## 1. Trước vòng 1

- Xác nhận `session.md` có mã nhóm, SEED, SHA256 của `local/frames.txt` và Task ID cho L1–L3.
- Xác nhận `schedule.csv` có đúng 3 phần việc, 6 frame/phần và lịch T/K1/K2 khớp `TEAM.md`.
- Phát đúng header `audit_log_r1.csv` cho cả nhóm; không tự ý đổi tên cột.
- Nhắc người kiểm ghi một dòng cho mỗi lỗi xác nhận được, kể cả khi đã sửa ngay.

## 2. Quy ước một dòng audit

| Cột | Cách ghi |
| --- | --- |
| `round` | `1` hoặc `2`, khớp tệp audit. |
| `lat` | `L1`, `L2` hoặc `L3`, khớp lịch. |
| `frame` | Mã frame đúng như snapshot. |
| `box_id` | ID cuboid trong snapshot; để trống chỉ khi lỗi là hộp bị thiếu. |
| `class` | `Car`, `Pedestrian`, `Cyclist`, `Truck` hoặc `Bus`; lỗi thiếu hộp ghi lớp dự kiến nếu xác định được. |
| `tac_gia` | Bí danh tác giả của phần việc trong lịch. |
| `nguoi_kiem` | Người thực hiện lượt kiểm đang ghi. |
| `luot` | `2` cho K1, `3` cho K2. |
| `ma_loi` | Mã lỗi trong guideline đang áp dụng, ví dụ `E1`. |
| `muc` | Mức theo guideline; không để trống. |
| `da_sua` | Ghi nhất quán `1`/`0`. |
| `nguon_loi` | `PL`, `T` hoặc `K1`; không suy diễn từ người đang kiểm. |
| `ghi_chu` | Bằng chứng đo được: giá trị thực tế, ngưỡng Rule ID và snapshot nguồn. |
| `co_bi_script_co` | Chỉ vòng 2: luật/cờ đã phát hiện hoặc `0`; giải thích cờ giữ lại trong `ghi_chu`. |

`nguon_loi` chỉ ra bước tạo lỗi: `PL` từ pre-label, `T` do tác giả tạo hoặc bỏ sót, `K1` do K1 tạo. K2 bắt lại lỗi đã tồn tại từ `T`/`PL` thì vẫn giữ nguồn ban đầu, không ghi `K1`.

## 3. Sau mỗi lượt

- Người vừa làm lưu CVAT rồi xuất snapshot ngay trên máy tác giả.
- Kiểm tên tệp theo mẫu `r<round>_L<n>_T|K1|K2.csv` trước khi nhận audit.
- Đối chiếu `lat`, `frame`, `box_id`, `tac_gia`, `nguoi_kiem`, `luot` với schedule và snapshot.
- Gộp bằng công cụ CSV, không dán cả header lần thứ hai vào giữa tệp.
- Khử dòng trùng theo bộ khóa `round + lat + frame + box_id + ma_loi + nguon_loi`; lỗi thiếu hộp phải kiểm thủ công vì không có `box_id`.
- Giữ UTF-8 và xuống dòng chuẩn CSV; nội dung có dấu phẩy phải nằm trong dấu nháy kép.

## 4. Chốt vòng 1

```sh
python scripts/audit_guard.py ket-qua/audit_log_r1.csv \
  --schedule ket-qua/schedule.csv --round 1 \
  --out ket-qua/audit_guard_r1.json
python scripts/audit_report.py ket-qua/audit_log_r1.csv \
  --schedule ket-qua/schedule.csv \
  --out ket-qua/audit_report_r1.json
python -m labkit --checkpoint round-1
```

- Đọc `audit_report_r1.json`, chuyển số liệu sang `member_report_v0.md` nhưng không xếp hạng thành viên.
- Mỗi kết luận phải có tử số, mẫu số hoặc số đếm cụ thể.
- Chốt cho TC một điểm yếu, một hành động đo được, một chỉ số và mục tiêu vòng 2 trước khi bắt đầu vòng 2.

## 5. Chốt vòng 2

```sh
python scripts/audit_guard.py ket-qua/audit_log_r2.csv \
  --schedule ket-qua/schedule_r2.csv --round 2 \
  --out ket-qua/audit_guard_r2.json
python scripts/audit_report.py ket-qua/audit_log_r2.csv \
  --schedule ket-qua/schedule_r2.csv \
  --out ket-qua/audit_report_r2.json
python -m labkit --checkpoint qc
```

- Với mỗi lượt, ghi cờ script đã phát hiện, cờ đã xử lý và lý do giữ lại.
- Đo lại đúng chỉ số, đơn vị và cơ sở so sánh đã chốt ở vòng 1.
- Ghi số vòng 2 và mức đạt mục tiêu vào `member_report_v1.md`.

## 6. Gold và bàn giao

- Chỉ chép số Coach chiếu vào `gold_report.md`; không đưa Gold gốc vào repo.
- Mỗi nhận xét Gold phải kèm số và nối được tới bảng Coach công bố.
- Slide 1–3 dùng bảng, biểu đồ hoặc sơ đồ; không chèn ảnh camera, CVAT hay BEV.
- Nhận slide 4 từ TB và slide 5 từ TA, ghép đủ 5 slide thành `present.pdf`.
- Chạy `python -m labkit --checkpoint submit`, kiểm đúng năm trang/slide và mở PDF xem lại trước khi push.
