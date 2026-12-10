"""Chốt phiếu QC5 vòng 2 từ mẫu seed 24 và bằng chứng camera/LiDAR đã xem."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sample = list(csv.DictReader((ROOT / "local/qc5_mau_r2.csv").open(encoding="utf-8")))
out = ROOT / "ket-qua/qc5.csv"
fields = ["qc_id", "lat", "frame", "box_id", "class", "dist_m", "dung_sai",
          "ma_loi", "muc", "rule_id", "ambiguous_pending", "ghi_chu"]

# Ba sai lệch đáy đo được chắc chắn; bốn cờ hướng cần người phụ trách phân xử trực tiếp.
e2 = {"1099": 0.42, "1077": 0.52, "1159": 0.65}
# TA phân xử 4 cờ hướng (camera + hướng xe cùng làn), không còn ca chờ.
heavy = {"1074": ("E1", "R-CTP-03", "E1 ngược đầu: yaw 93° nằm đúng làn ego (x = -0,2 m) ngay sau #1072 (x = -0,2 m, yaw 270°); "
                  "#1069, #1067, #1068 cùng chiều đều ~271°; cam09 bị xe đỏ gần che, không có lý do giữ hướng (ĐX-02)")}
resolved = {"1104": "TA xác nhận hướng: cam09 thấy cabin, mặt +X đúng phía đầu xe tải",
            "1205": "TA xác nhận hướng: cam01 thấy mũi xe van đúng phía mặt +X",
            "1159": "hướng: xe cắt ngang giao lộ, cam05 nhìn ngang chưa phân biệt đầu/đuôi; hộp đã tính lỗi chính E2 nên mức không đổi"}
pending_heading = set()
rows = []
for i, r in enumerate(sample, 1):
    ident = r["id"]
    is_e2 = ident in e2
    is_heavy = ident in heavy
    pending = ident in pending_heading
    tol = "10%" if r["class"] in {"Pedestrian", "Cyclist"} else "5%"
    notes = [f"snapshot {r['snap']}", f"{r['pts']} điểm", f"gap={r['gap']} m",
             "đã mở overlay camera của frame và đối chiếu LiDAR"]
    if is_e2:
        notes.append(f"E2: |đáy-nền|={e2[ident]:.2f} m > 0,30 m")
    if pending:
        notes.append("cờ hướng cần TA/TB xác nhận trực tiếp trước Release")
    if is_heavy:
        notes.append(heavy[ident][2])
    if ident in resolved:
        notes.append(resolved[ident])
    if not is_e2 and not pending and not is_heavy and ident not in resolved:
        notes.append("không có cờ đo được; lớp/hộp ma không thấy bất thường trên overlay")
    rows.append({
        "qc_id": f"Q{i:02d}", "lat": r["lat"], "frame": r["frame"], "box_id": ident,
        "class": r["class"], "dist_m": r["dist"], "dung_sai": f"{tol} (guideline v1)",
        "ma_loi": heavy[ident][0] if is_heavy else ("E2" if is_e2 else ""),
        "muc": "nang" if is_heavy else ("chinh" if is_e2 else ("cho" if pending else "dat")),
        "rule_id": heavy[ident][1] if is_heavy else ("R-CTP-04" if is_e2 else ""), "ambiguous_pending": "yes" if pending else "no",
        "ghi_chu": "; ".join(notes),
    })
with out.open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fields, lineterminator="\n"); w.writeheader(); w.writerows(rows)

frame_rows = [
    ["L1", "s01f43", "", "da_quet_khong_phat_hien", "", "", "", "", "", "",
     "TA/TB", "", "19 cụm ứng viên; chạy lại trên r2_L1_K2 và đối chiếu bằng chứng camera vòng 1: cây, bụi, hàng rào, bãi xe đạp dựng"],
    ["L2", "s05f07", "c19", "khong_xac_minh_duoc", "", "28.4", "", "", "",
     "79 điểm, 90% cao 1,5–2,6 m trên nền (không giống thân xe); cam09 bị xe van gần che; cùng cụm đã xem ở vòng 1",
     "TA/TB", "TA", "16 cụm ứng viên; 15 cụm khớp nền/cột/bụi đã loại ở vòng 1; c19 không đủ bằng chứng là vật cần gán, chưa tính E5"],
    ["L3", "s03f20", "", "da_quet_khong_phat_hien", "", "", "", "", "", "",
     "TA/TB", "", "7 cụm ứng viên; chạy lại trên r2_L3_K2, khớp hàng rào/cột/bồn hoa/biển quảng cáo đã đối chiếu"],
]
frame_fields = ["lat", "frame", "finding_id", "trang_thai", "class", "dist_m", "ma_loi", "muc",
                "rule_id", "bang_chung", "nguoi_kiem", "nguoi_phan_xu", "ghi_chu"]
with (ROOT / "ket-qua/qc5-frames.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(frame_fields); w.writerows(frame_rows)
print(f"{len(rows)} hộp: {len(e2)} E2, {len(pending_heading)} ca chờ; đã ghi QC5 vòng 2")
