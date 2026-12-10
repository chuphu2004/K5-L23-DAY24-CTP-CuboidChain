# Chia việc vòng 2

Lịch theo `schedule_r2.csv` (giữ T và frame, đổi chỗ K1/K2). Guideline áp dụng: `guideline_v1.md` (phạm vi 30 m, dung sai 5% xe / 10% người và xe đạp, ĐX-01..04). Hạn 23:59.

| Phần việc | T | K1 | K2 |
| --- | --- | --- | --- |
| L1 | TA ✅ `r2_L1_T` | TC | TB |
| L2 | TB (nạp `r1_L2_K2`) | TA | TC |
| L3 | TC (nạp `r1_L3_K2`) | TB | TA |

## Việc từng người, theo thứ tự

| Người | Lượt | Nạp từ | Xuất | Chờ |
| --- | --- | --- | --- | --- |
| TB | T L2 | `r1_L2_K2.csv` | `r2_L2_T.csv` | làm ngay |
| TB | K1 L3 | `r2_L3_T.csv` | `r2_L3_K1.csv` | TC xong T L3 |
| TB | K2 L1 | `r2_L1_K1.csv` | `r2_L1_K2.csv` | TC xong K1 L1 |
| TA | K1 L2 | `r2_L2_T.csv` | `r2_L2_K1.csv` | TB xong T L2 |
| TA | K2 L3 | `r2_L3_K1.csv` | `r2_L3_K2.csv` | TB xong K1 L3 |
| TA | QC 5 vòng 2 | bộ `r2_L*_K2` | `qc5.csv`, `qc5-frames.csv`, `decision.md` | đủ 3 file K2 |
| TC | K1 L1 | `r2_L1_T.csv` | `r2_L1_K1.csv` | làm ngay |
| TC | T L3 | `r1_L3_K2.csv` | `r2_L3_T.csv` | làm ngay |
| TC | K2 L2 | `r2_L2_K1.csv` | `r2_L2_K2.csv` | TA xong K1 L2 |

Lượt T L3 phải sửa 3 lỗi QC 5 đã chỉ: s03f20 #981 và #982 (E1 ngược đầu), s01f10 #941 (E2 đáy chìm).

## Các bước cho mỗi lượt

```sh
git pull
# 1. Tạo file nạp từ snapshot nguồn (thay <nguồn> và <Ln>)
.venv/bin/python scripts/nap_snapshot.py ket-qua/snapshots/<nguồn>.csv <Ln> --out-dir ../K5-L23-Day14-PointPillars-Prelabel
# 2. Tạo task CVAT trên máy mình (tự gõ mật khẩu)
cd ../K5-L23-Day14-PointPillars-Prelabel
python scripts/vf_cvat.py prelabel --student DAY24-R2-<Ln>-<luot>-<vai> --task A --data <Data-VF> --frames frames_<Ln>.txt --boxes local_<nguồn>.json --host http://localhost:8080 --user <tên>
cd -
# 3. Sửa trên CVAT. Lượt K1/K2: mỗi hộp sửa ghi ngay một dòng (box_id = pp_id)
.venv/bin/python scripts/ghi_loi.py <Ln> <frame> <pp_id> <Ex> <muc> co <T|K1|PL> "R-NXX-..: số đo" --toi <vai> --round 2 --co <luật|0>
# 4. Xuất snapshot (cuboid phải thẳng đứng)
.venv/bin/python scripts/export_snapshot.py --host http://localhost:8080 --user <tên> --task <id> --out ket-qua/snapshots/r2_<Ln>_<T|K1|K2>.csv
# 5. Cổng QC trước khi chuyền: sửa cờ hoặc ghi lý do giữ vào ket-qua/cong_qc_r2.csv
.venv/bin/python ket-qua/checks.py ket-qua/snapshots/r2_<Ln>_<...>.csv --data-vf <Data-VF> --out local/flags.csv
# 6. Chép dòng audit từ local/ vào ket-qua/audit_log_r2.csv, commit, push, báo người kế tiếp
```

Không commit dữ liệu Data-VF, ảnh camera hay ảnh BEV.
