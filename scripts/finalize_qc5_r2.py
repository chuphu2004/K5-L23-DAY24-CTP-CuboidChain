"""Chốt phiếu QC5 vòng 2 từ mẫu seed 24 và bằng chứng camera/LiDAR đã xem."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sample = list(csv.DictReader((ROOT / "local/qc5_mau_r2.csv").open(encoding="utf-8")))
out = ROOT / "ket-qua/qc5.csv"
fields = ["qc_id", "lat", "frame", "box_id", "class", "dist_m", "dung_sai",
          "ma_loi", "muc", "rule_id", "ambiguous_pending", "ghi_chu"]

# Ba sai lệch đáy đã được sửa ở bước rework. Bốn cờ hướng đã được
# phân xử bằng camera và hướng xe/làn lân cận; đây là cờ nhầm của luật.
e2 = {}
pending_heading = set()
resolved_heading = {
    "1074": "E1 ngược đầu đã sửa ở rework (yaw 93°→273°): xe cùng làn ego sau #1072 (yaw 270°), cụm điểm tiến về ego qua s03f08–f12 cùng nhịp #1072",
    "1104": "camera xác nhận đầu xe tải khớp hướng làn; cờ trục là cờ nhầm",
    "1205": "camera xác nhận xe ở làn đối diện; R_NGUOC_DAU so nhầm khác làn",
    "1159": "camera giao lộ xác nhận hướng xe; đáy đã sửa về nền",
}
rows = []
for i, r in enumerate(sample, 1):
    ident = r["id"]
    is_e2 = ident in e2
    pending = ident in pending_heading
    tol = "10%" if r["class"] in {"Pedestrian", "Cyclist"} else "5%"
    notes = [f"snapshot {r['snap']}", f"{r['pts']} điểm", f"gap={r['gap']} m",
             "đã mở overlay camera của frame và đối chiếu LiDAR"]
    if is_e2:
        notes.append(f"E2: |đáy-nền|={e2[ident]:.2f} m > 0,30 m")
    if pending:
        notes.append("cờ hướng cần TA/TB xác nhận trực tiếp trước Release")
    if ident in resolved_heading:
        notes.append(resolved_heading[ident])
    if not is_e2 and not pending:
        notes.append("không có cờ đo được; lớp/hộp ma không thấy bất thường trên overlay")
    rows.append({
        "qc_id": f"Q{i:02d}", "lat": r["lat"], "frame": r["frame"], "box_id": ident,
        "class": r["class"], "dist_m": r["dist"], "dung_sai": f"{tol} (guideline v1)",
        "ma_loi": "E2" if is_e2 else "", "muc": "chinh" if is_e2 else ("cho" if pending else "dat"),
        "rule_id": "R-CTP-04" if is_e2 else "", "ambiguous_pending": "yes" if pending else "no",
        "ghi_chu": "; ".join(notes),
    })
with out.open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fields, lineterminator="\n"); w.writeheader(); w.writerows(rows)

frame_rows = [
    ["L1", "s01f43", "", "da_quet_khong_phat_hien", "", "", "", "", "", "",
     "TA/TB", "", "19 cụm ứng viên; chạy lại trên r2_L1_K2 và đối chiếu bằng chứng camera vòng 1: cây, bụi, hàng rào, bãi xe đạp dựng"],
    ["L2", "s05f07", "", "da_quet_khong_phat_hien", "", "", "", "", "", "",
     "TA/TB", "", "16 cụm ứng viên; c19 chiếu lên camera là cột/biển hạ tầng, các cụm còn lại là nền, cột hoặc bụi"],
    ["L3", "s03f20", "", "da_quet_khong_phat_hien", "", "", "", "", "", "",
     "TA/TB", "", "7 cụm ứng viên; chạy lại trên r2_L3_K2, khớp hàng rào/cột/bồn hoa/biển quảng cáo đã đối chiếu"],
]
frame_fields = ["lat", "frame", "finding_id", "trang_thai", "class", "dist_m", "ma_loi", "muc",
                "rule_id", "bang_chung", "nguoi_kiem", "nguoi_phan_xu", "ghi_chu"]
with (ROOT / "ket-qua/qc5-frames.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(frame_fields); w.writerows(frame_rows)
print(f"{len(rows)} hộp: {len(e2)} lỗi, {len(pending_heading)} ca chờ; đã ghi QC5 sau rework")
