# Phân công nhóm 3 người · Day 24

Nhóm 3 người (lab cho phép N = 3): 18 frame, 3 phần việc L1–L3, mỗi phần 6 frame. Bí danh **TA, TB, TC**. Hồ sơ trong `ket-qua/` chỉ dùng bí danh TA/TB/TC.

| Bí danh | Thành viên | Mũ phụ trách cố định |
| --- | --- | --- |
| TA | Phú | **Guideline owner** + **QA lead** (QC 5) |
| TB | Việt Anh | **Script lead** + điều phối (đồng hồ, tên file, `labkit`) |
| TC | Tùng | **Audit lead** + ghép `present.pdf` |

Lý do ghép mũ: Guideline owner bận ở T1/T5, QA lead bận ở T7, nên một người kiêm được. Script lead bận T4 và cổng QC T6. Audit lead bận cuối T3 và T5. Mũ phụ trách không thay việc gán: ai cũng làm đủ T, K1, K2.

## Lịch chuyền (đã thử bằng `session.py`)

| Phần | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| L1 | TA | TB | TC | TC | TB |
| L2 | TB | TC | TA | TA | TC |
| L3 | TC | TA | TB | TB | TA |

Mỗi lượt, mỗi người làm đúng một phần việc. Task nằm trên máy tác giả, K1/K2 sang máy đó.

| Lượt | TA làm | TB làm | TC làm |
| --- | --- | --- | --- |
| 1 · Tác giả | L1 | L2 | L3 |
| 2 · K1 (vòng 1) | L3 | L1 | L2 |
| 3 · K2 (vòng 1) | L2 | L3 | L1 |
| 2 · K1 (vòng 2) | L2 | L3 | L1 |
| 3 · K2 (vòng 2) | L3 | L1 | L2 |

Sau mỗi lượt, **người vừa làm** xuất snapshot ngay trên máy tác giả (`r1_L<n>_T|K1|K2.csv`) và ghi audit (lượt 2, 3) vào phần của mình. Audit lead gom.

## Frame và pre-label (đã chạy)

Nhóm tự chọn 18 frame: seed **24**, trải đủ 5 sequence mỗi phần việc, bỏ 6 frame buổi giảng Day 14, hai frame cùng sequence cách nhau ≥ 5. Danh sách trong `local/frames.txt` (không commit), SHA256 `0614c3ec1f4975a9add0c69528eab607d1e0c96cb488098461967d4f10f6c6cd`. Pre-label: PointPillars Day 14, cấu hình mặc định.

| Phần | Tác giả | Frame | Hộp pre-label | Task CVAT |
| --- | --- | --- | --- | --- |
| L1 | Phú (TA) | s04f10 s03f42 s01f43 s04f05 s02f45 s05f48 | 213 | **#56** trên máy Phú, đã nạp, đã xuất `r0_L1.csv` |
| L2 | Việt Anh (TB) | s04f55 s05f07 s02f01 s01f33 s03f10 s02f31 | 157 | tạo trên máy Việt Anh |
| L3 | Tùng (TC) | s05f53 s02f39 s01f10 s04f43 s03f20 s04f19 | 185 | tạo trên máy Tùng |

Pre-label đã chạy sẵn cho cả 3 phần: `ket-qua/prelabel/pre_L<n>.csv`. Task phải nằm trên máy tác giả (RULES), nên Việt Anh và Tùng tự tạo task trên CVAT của mình. Với L2 (Tùng thay `2` bằng `3`):

```sh
git pull
# trong repo Day 14: ghi 6 frame của L2, mỗi mã một dòng
printf "%s\n" s04f55 s05f07 s02f01 s01f33 s03f10 s02f31 > frames_L2.txt
python scripts/vf_cvat.py prelabel --student DAY24-NHOM-L2 --task A --data "DUONG_DAN_DATA_VF" --frames frames_L2.txt --host http://localhost:8080 --user TEN_DANG_NHAP
# trong repo Day 24, với <ID> là số task vừa in ra
python scripts/prelabel.py push ket-qua/prelabel/pre_L2.csv --host http://localhost:8080 --user TEN_DANG_NHAP --task <ID>
python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_DANG_NHAP --task <ID> --out ket-qua/snapshots/r0_L2.csv
```

Frame L3: `s05f53 s02f39 s01f10 s04f43 s03f20 s04f19`. Commit `r0_L<n>.csv` và ghi task ID vào `ket-qua/session.md`.

## Việc theo chặng

| Giờ | TA (Guideline + QA) | TB (Script + điều phối) | TC (Audit + present) |
| --- | --- | --- | --- |
| Trước buổi | CVAT local + task L1, Day 14 chạy `pp_selftest` | CVAT local + task L2; venv **Python 3.11**, `pip install -r requirements.txt "cvat-sdk==<bản CVAT>"`, chạy `check_setup.py` | CVAT local + task L3; fork Public đặt tên đúng mẫu, mời 2 bạn collaborator |
| 14:00–14:10 | | Lưu `local/frames.txt`, chạy `session.py`, ghi SHA256 vào `session.md` | Điền `TEAM.md` theo bảng trên |
| 14:10–14:30 · T1 | Chốt `guideline_v0.md` (nháp đã có, cả nhóm sửa) | Đọc `checks.py`, chuẩn bị lệnh `script_eval` | Phát mẫu audit, nhắc cột `nguon_loi` |
| 14:30–14:45 · T2 | Pre-label L1, xuất `r0_L1.csv` | Pre-label L2, xuất `r0_L2.csv`; chốt `best_config.json` chung | Pre-label L3, xuất `r0_L3.csv` |
| 14:45–15:30 · T3 | 3 lượt theo lịch | 3 lượt theo lịch; canh 15′/lượt | 3 lượt theo lịch; gom `audit_log_r1.csv`; `labkit --checkpoint round-1` |
| 15:30–16:05 · T4 | Viết/chỉnh 1 luật | Chạy `script_eval` r1, `bev_viz` cờ không khớp, viết `script_report.md` | Viết/chỉnh 1 luật |
| 16:05–16:25 · T5 | Gửi ≥3 đề xuất vào `cr_form.csv` | Ghi điểm yếu + chỉ số/mục tiêu của mình | Chạy `audit_report.py`, viết `member_report_v0.md` |
| 16:25–16:30 | `guideline_v1.md` + changelog theo đề xuất **đã duyệt**; xử lý đơn đổi yêu cầu | `session.py --round 2`; sửa ngưỡng luật nếu đơn A | Ghi thay đổi vào `session.md` |
| 16:30–17:10 · T6 | 3 lượt vòng 2 | 3 lượt; chạy cổng QC trước mỗi lần chuyền | 3 lượt; gom `audit_log_r2.csv` (cột `co_bi_script_co`) |
| 17:10–17:20 · T7 | Rút ≥60 hộp (≥10/phần, ≥6 frame khó, ≥1 Truck/Bus), quét ≥1 frame/phần, `qc5.csv`, `qc5-frames.csv`, `decision.md`; `labkit --checkpoint qc` | Đo lại `script_eval --round 2` | Đo lại chỉ số cá nhân, `member_report_v1.md` |
| 17:20–17:35 · T8 | | | Chép số coach chiếu vào `gold_report.md` + 3 nhận xét có số |
| 17:35–18:00 · T9 | Slide 5 (quyết định + bài học gold) | Slide 4 (script) | Slide 1–3, ghép `present.pdf`; `labkit --checkpoint submit`, commit, push |

## Đã chuẩn bị sẵn trong repo

- `ket-qua/checks.py`: starter + 4 luật nhóm (tổng 7 luật): `R_HUONG_TRUC` (E1 lệch trục), `R_NGUOC_DAU` (E1 ngược đầu so với xe lân cận), `R_TRUNG` (E6 hộp trùng, BEV-IoU > 0,3), `R_MA_MAT_DAT` (E6 hộp chỉ chứa nền). Test: `python -m unittest tests.test_checks_nhom`.
- `ket-qua/guideline_v0.md`: 7 Rule ID, đã khớp guideline Day 13/14.
- `ket-qua/TEAM.md`, `ket-qua/session.md`: khung có lịch ở trên.
- `ket-qua/member_report_v0.md`, `ket-qua/script_report.md`: khung theo mục 8.3 và T4.
- `ket-qua/*.csv`: header audit r1/r2, `cr_form`, `qc5`, `qc5-frames`.

## Còn thiếu, chỉ có trong buổi

Mã nhóm, task L2/L3, đơn đổi yêu cầu (A hoặc B), số gold. Thay `NXX` trong Rule ID bằng mã nhóm khi có.
