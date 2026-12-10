# Vòng 2 · Chia việc và hướng dẫn làm ngay

Hạn: **23:59 hôm nay**. Không cần coach phát thêm gì. Dùng `schedule_r2.csv`, `guideline_v1.md` và `Data-VF` đang có.

Mỗi phần việc chạy nối tiếp T → K1 → K2. Người sau chỉ bắt đầu khi người trước đã **push** snapshot. Xong lượt nào thì push và báo người kế tiếp ngay.

| Phần việc | T | K1 | K2 |
| --- | --- | --- | --- |
| L1 | TA ✅ `r2_L1_T` | TC | TB |
| L2 | TB | TA | TC |
| L3 | TC | TB | TA |

## Việc của từng người

### Việt Anh (TB): bắt đầu ngay

| # | Lượt | Nạp từ | Xuất | Bắt đầu khi |
| --- | --- | --- | --- | --- |
| 1 | **Tác giả L2** | `r1_L2_K2.csv` | `r2_L2_T.csv` | **ngay bây giờ** (Phú đang chờ file này) |
| 2 | K1 L3 | `r2_L3_T.csv` | `r2_L3_K1.csv` | Tùng push `r2_L3_T` |
| 3 | K2 L1 | `r2_L1_K1.csv` | `r2_L1_K2.csv` | Tùng push `r2_L1_K1` |

### Phú (TA)

| # | Lượt | Nạp từ | Xuất | Bắt đầu khi |
| --- | --- | --- | --- | --- |
| 1 | K1 L2 | `r2_L2_T.csv` | `r2_L2_K1.csv` | Việt Anh push `r2_L2_T` |
| 2 | K2 L3 | `r2_L3_K1.csv` | `r2_L3_K2.csv` | Việt Anh push `r2_L3_K1` |
| 3 | QC 5 vòng 2 | `r2_L1_K2`, `r2_L2_K2`, `r2_L3_K2` | `qc5.csv`, `qc5-frames.csv`, `decision.md` | đủ 3 file K2 |
| 4 | Đổi tên repo | | `K5-<Level>-DAY24-TenNhom-CuboidChain` (SUBMISSION.md) | trước khi nộp LMS |

Trong lúc chờ: chuẩn bị `scripts/qc5_mau.py` để rút mẫu trên bộ `r2_L*_K2`.

### Tùng (TC)

| # | Lượt | Nạp từ | Xuất | Bắt đầu khi |
| --- | --- | --- | --- | --- |
| 1 | K1 L1 | `r2_L1_T.csv` | `r2_L1_K1.csv` | ngay |
| 2 | Tác giả L3 | `r1_L3_K2.csv` | `r2_L3_T.csv` | ngay. Sửa 3 lỗi QC 5: s03f20 #981, #982 (E1), s01f10 #941 (E2) |
| 3 | K2 L2 | `r2_L2_K1.csv` | `r2_L2_K2.csv` | Phú push `r2_L2_K1` |
| 4 | Gom audit vòng 2, cập nhật `member_report_v1`, `present.pdf` | | | cuối cùng |

## Các bước cho mỗi lượt

Đặt biến cho máy mình một lần (sửa đường dẫn và tên CVAT):

```sh
cd <thư mục repo Day 24>
git pull
D14=../K5-L23-Day14-PointPillars-Prelabel   # repo Day 14 có scripts/vf_cvat.py
DATA=Data-VF                                 # thư mục Data-VF của coach
U=<tên đăng nhập CVAT>
```

**1. Tạo file nạp từ snapshot nguồn.** Ví dụ Việt Anh, lượt tác giả L2:

```sh
.venv/bin/python scripts/nap_snapshot.py ket-qua/snapshots/r1_L2_K2.csv L2 --out-dir $D14
```

Lệnh này tạo `$D14/local_r1_L2_K2.json` và `$D14/frames_L2.txt`. Thuộc tính `pp_id` của mỗi hộp giữ ID ở snapshot nguồn.

**2. Tạo task CVAT trên máy mình** (tự gõ mật khẩu):

```sh
(cd $D14 && python scripts/vf_cvat.py prelabel --student DAY24-R2-L2-T-TB --task A \
  --data ../<repo Day 24>/$DATA --frames frames_L2.txt --boxes local_r1_L2_K2.json \
  --host http://localhost:8080 --user $U)
```

**3. Sửa trên CVAT theo `guideline_v1.md`:**
- Phạm vi 30 m. Dung sai 5% với Car, Truck, Bus; 10% với Pedestrian, Cyclist.
- Mở camera để xác định đầu xe (ĐX-02) và để xác nhận người hoặc xe đạp trước khi giữ hộp (ĐX-01).
- Đo đáy bằng điểm nền ngay dưới hộp (ĐX-03).
- Cuboid phải là **Shape**, không phải Track, và thẳng đứng (chỉ xoay quanh trục Z). Hộp nghiêng sẽ làm lệnh xuất báo lỗi.
- Nhớ bấm **Save**.

**4. Lượt K1 hoặc K2: ghi mỗi hộp đã sửa ngay khi sửa.** `box_id` là **`pp_id`** trong CVAT. Lượt tác giả không ghi.

```sh
.venv/bin/python scripts/ghi_loi.py L2 s05f07 830 E1 nang co T "R-CTP-03: cam05 thấy đầu xe, xoay 180°" --toi TA --round 2 --co 0
.venv/bin/python scripts/ghi_loi.py L2 s02f01 "" E5 nang co T "người đi bộ 12 m bên phải" --toi TA --class Pedestrian --round 2 --co 0
```

- `nguon_loi`: `T` nếu lỗi có từ bản tác giả, `K1` nếu lượt K1 gây ra, `PL` nếu lỗi có từ pre-label và chưa ai sửa.
- `--co`: tên luật `checks.py` đã gắn cờ hộp đó, hoặc `0` nếu không có cờ.
- Dòng được ghi vào `local/audit_r2_<vai>.csv`.

**5. Xuất snapshot:**

```sh
.venv/bin/python scripts/export_snapshot.py --host http://localhost:8080 --user $U --task <id task> --out ket-qua/snapshots/r2_L2_T.csv
```

**6. Cổng QC trước khi chuyền:**

```sh
.venv/bin/python ket-qua/checks.py ket-qua/snapshots/r2_L2_T.csv --data-vf $DATA --out local/flags_r2_L2_T.csv
```

Mỗi cờ còn lại thì sửa trên CVAT rồi xuất lại (xóa file cũ trước, vì lệnh xuất không ghi đè), hoặc thêm một dòng vào `ket-qua/cong_qc_r2.csv`:

```
lat,luot,nguoi,frame,box_id,luat,quyet_dinh,ly_do
L2,1,TB,s05f07,<id>,R_DAY,giu_ly_do,"lý do có số đo"
```

`luot` lấy giá trị 1 = T, 2 = K1, 3 = K2. `quyet_dinh` là `da_sua` hoặc `giu_ly_do`.

**7. Ghép audit, commit, push, báo người kế tiếp:**

```sh
tail -n +2 local/audit_r2_TB.csv >> ket-qua/audit_log_r2.csv   # chỉ lượt K1/K2; mỗi dòng chép một lần
.venv/bin/python scripts/audit_guard.py --schedule ket-qua/schedule_r2.csv --round 2 ket-qua/audit_log_r2.csv
git add ket-qua/snapshots/r2_L2_T.csv ket-qua/cong_qc_r2.csv ket-qua/audit_log_r2.csv
git commit -m "r2_L2_T: TB tác giả L2 vòng 2"
git pull --rebase && git push
```

Nếu `audit_guard` báo lỗi thì sửa dòng đó trước khi push. Sau khi chép, xóa `local/audit_r2_<vai>.csv` để lượt sau không chép trùng.

## Không commit

Data-VF, BIN/PCD, ảnh camera, ảnh chụp CVAT, ảnh BEV, Gold, mật khẩu.

## Khi đủ 8 file

Chạy `python -m labkit --checkpoint submit`. Lệnh phải qua. Sau đó cả ba người nộp link repo (Public, đã đổi tên) lên LMS trước 23:59.
