"""Lượt kiểm TỰ ĐỘNG cho vòng 2 (không có người kiểm): chạy checks.py trên snapshot nguồn, tự sửa
những cờ đo được bằng LiDAR, giữ các cờ cần camera kèm lý do.

    python scripts/auto_pass.py L2 K1 --data-vf Data-VF

Nạp r2_<lat>_T.csv (K1) hoặc r2_<lat>_K1.csv (K2), ghi r2_<lat>_<luot>.csv, thêm dòng vào
audit_log_r2.csv và cong_qc_r2.csv. Mọi dòng ghi chú bắt đầu bằng [TỰ ĐỘNG]: người trong lịch
(schedule_r2.csv) KHÔNG thực hiện lượt này; cột nguoi_kiem chỉ giữ vai theo lịch cho audit_guard.

Tự sửa:
- R_DAY (E2): chỉ khi nền ngay dưới hộp và nền vòng 0,5–3 m quanh hộp khớp nhau (≤ 0,3 m); đặt đáy về nền, giữ chiều cao.
- R_SIZE (E3): đưa từng chiều về dải chuẩn của lớp; chiều dài/rộng giữ mặt gần ego, chiều cao giữ đáy.
  Xe quá lớn so với Car (có thể là Truck) thì không tự đổi: cần camera.
Không tự sửa: cờ mà người kiểm trước đã xem camera và ghi giữ ở cổng QC; E1 (hướng đầu), E6 (hộp ma/người ma) vì cần camera.
"""
import argparse
import csv
import importlib.util
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("checks", ROOT / "ket-qua" / "checks.py")
ck = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ck)
RULES = [(f"R_{n[5:].upper()}", f) for n, f in vars(ck).items() if n.startswith("rule_") and callable(f)]
TAG = "[TỰ ĐỘNG] lượt chạy bằng scripts/auto_pass.py, {vai} không thực hiện; "
KEEP = {
    "R_HUONG_TRUC": "trục hộp lệch trục cụm điểm > 30°; xác định đầu xe cần camera, script không tự xoay",
    "R_NGUOC_DAU": "ngược hướng cụm xe gần; có thể là làn ngược chiều, cần camera, script không tự xoay",
    "R_NGUOI_MA": "người/xe đạp sát vật khác; xác nhận người thật cần camera, script không tự xóa",
    "R_MA_MAT_DAT": "hộp chỉ chứa điểm sát nền; cần camera để xác nhận hộp ma, script không tự xóa",
    "R_TRUNG": "chồng hộp khác BEV-IoU > 0,3; chọn hộp giữ cần camera, script không tự xóa",
    "R_PTS": "ít điểm trong hộp, có thể do che khuất; cần camera, script không tự xóa",
}


def flags_of(box, ctx):
    return [(code, name) for name, rule in RULES for code in rule(box, ctx)]


def ring_ground(ctx, box):
    u, v = ctx.footprint(box)
    l, w = box["l"] / 2, box["w"] / 2
    z = ctx.points[(u <= l + 3) & (v <= w + 3) & ((u > l + 0.5) | (v > w + 0.5)), 2]
    return float(np.percentile(z, 10)) if len(z) >= 30 else None


def grow(box, axis_angle, key, new):
    """Đổi cạnh `key` sang `new`, giữ mặt gần ego."""
    ux, uy = math.cos(axis_angle), math.sin(axis_angle)
    sign = 1.0 if ux * box["x"] + uy * box["y"] >= 0 else -1.0
    d = sign * (new - box[key]) / 2
    box["x"] += d * ux
    box["y"] += d * uy
    box[key] = new


def fix_day(box, ctx):
    g, r = ctx.ground_z(box), ring_ground(ctx, box)
    bottom = box["z"] - box["h"] / 2
    if g is None or r is None or abs(g - r) > 0.3:
        return None, f"nền dưới hộp {g if g is None else round(g, 2)} m và quanh hộp {r if r is None else round(r, 2)} m không khớp; không đủ căn cứ dời đáy"
    box["z"] = g + box["h"] / 2
    return f"đáy {bottom:.2f}→{g:.2f} m (nền dưới hộp {g:.2f}, quanh hộp {r:.2f})", None


def fix_size(box):
    base = ck.SIZES[box["cls"]]
    lo_hi = ck.Context(None, []).size_range(box["cls"])
    if box["cls"] == "Car" and (box["l"] > lo_hi[0][1] or box["h"] > lo_hi[2][1]):
        return None, f"Car {box['l']:.2f}×{box['w']:.2f}×{box['h']:.2f} m vượt dải Car; có thể là Truck, cần camera để đổi lớp"
    notes = []
    for i, key in enumerate("lwh"):
        lo, hi = lo_hi[i]
        if lo <= box[key] <= hi:
            continue
        old = box[key]
        new = base[i][0] if old < lo else base[i][1]
        if key == "h":
            bottom = box["z"] - old / 2
            box["h"], box["z"] = new, bottom + new / 2
        else:
            grow(box, box["yaw"] + (0 if key == "l" else math.pi / 2), key, new)
        notes.append(f"{'dài rộng cao'.split()[i]} {old:.2f}→{new:.2f} m")
    return "; ".join(notes), None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lat")
    ap.add_argument("luot", choices=("K1", "K2"))
    ap.add_argument("--data-vf", type=Path, default=ROOT / "Data-VF")
    a = ap.parse_args()
    snaps = ROOT / "ket-qua" / "snapshots"
    src_name = f"r2_{a.lat}_{'T' if a.luot == 'K1' else 'K1'}"
    out_path = snaps / f"r2_{a.lat}_{a.luot}.csv"
    if out_path.exists():
        raise SystemExit(f"{out_path.name} đã có (người thật đã làm?): không ghi đè")
    plan = next(r for r in csv.DictReader(open(ROOT / "ket-qua/schedule_r2.csv", encoding="utf-8")) if r["lat"] == a.lat)
    vai, tac_gia, luot_no = plan[a.luot], plan["T"], "2" if a.luot == "K1" else "3"
    tag = TAG.format(vai=vai)
    rows = list(csv.DictReader(open(snaps / f"{src_name}.csv", encoding="utf-8")))
    t_rows = {r["id"]: r for r in csv.DictReader(open(snaps / f"r2_{a.lat}_T.csv", encoding="utf-8"))}
    by_id = {r["id"]: r for r in rows}
    in_range = ck.load_snapshot(snaps / f"{src_name}.csv")
    human_keep = {(r["box_id"], r["luat"]): r["ly_do"] for r in csv.DictReader(open(ROOT / "ket-qua/cong_qc_r2.csv", encoding="utf-8"))
                  if r["lat"] == a.lat and r["quyet_dinh"] == "giu_ly_do" and not r["ly_do"].startswith("[TỰ ĐỘNG]")
                  and not any(k in r["ly_do"] for k in ("cho K1", "cho K2"))}  # người trước ghi giữ để lượt sau đối chiếu thì vẫn kiểm
    audit, gate = [], []
    for frame, boxes in in_range.items():
        ctx = ck.Context(ck.load_points(a.data_vf, frame), boxes)
        for box in boxes:
            before = flags_of(box, ctx)
            if not before:
                continue
            row = by_id[box["id"]]
            changed = []
            for code, name in before:
                if (box["id"], name) in human_keep:
                    note, keep = None, "giữ theo quyết định người kiểm trước đó ở cổng QC (đã xem camera)"
                elif name == "R_DAY":
                    note, keep = fix_day(box, ctx)
                elif name == "R_SIZE":
                    note, keep = fix_size(box)
                else:
                    note, keep = None, KEEP.get(name, "cần camera, script không tự sửa")
                if note:
                    changed.append((code, name, note))
                elif keep:
                    gate.append([a.lat, luot_no, vai, frame, box["id"], name, "giu_ly_do", tag + keep])
            if not changed:
                continue
            after = {n for _, n in flags_of(box, ctx)}
            for code, name, note in changed:
                if name in after:
                    gate.append([a.lat, luot_no, vai, frame, box["id"], name, "giu_ly_do",
                                 tag + f"đã thử sửa ({note}) nhưng vẫn còn cờ; cần người xem"])
                else:
                    gate.append([a.lat, luot_no, vai, frame, box["id"], name, "da_sua", tag + note + "; hết cờ"])
                same_as_t = all(abs(float(t_rows.get(box["id"], row)[k]) - float(row[k])) < 1e-6 for k in "xyzlwh")
                audit.append(dict(round="2", lat=a.lat, frame=frame, box_id=box["id"], **{"class": box["cls"]},
                                  tac_gia=tac_gia, nguoi_kiem=vai, luot=luot_no, ma_loi=code, muc="chinh", da_sua="co",
                                  nguon_loi="T" if a.luot == "K1" or same_as_t else "K1",
                                  ghi_chu=tag + note, co_bi_script_co=name))
            for k in ("x", "y", "z", "l", "w", "h"):
                row[k] = f"{box[k]:.4f}"
    with out_path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=ck.FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows({k: r[k] for k in ck.FIELDS} for r in rows)
    alog = ROOT / "ket-qua/audit_log_r2.csv"
    fields = next(csv.reader(open(alog, encoding="utf-8")))
    with alog.open("a", newline="", encoding="utf-8") as fh:
        csv.DictWriter(fh, fieldnames=fields, lineterminator="\n").writerows(audit)
    with (ROOT / "ket-qua/cong_qc_r2.csv").open("a", newline="", encoding="utf-8") as fh:
        csv.writer(fh, lineterminator="\n").writerows(gate)
    print(f"{out_path.name} [TỰ ĐỘNG, thay {vai}]: nạp {src_name} ({len(rows)} hộp), sửa {len({r['box_id'] for r in audit})} hộp, "
          f"{len(audit)} dòng audit, cổng QC {sum(g[6] == 'da_sua' for g in gate)} đã sửa / {sum(g[6] == 'giu_ly_do' for g in gate)} giữ")


if __name__ == "__main__":
    main()
