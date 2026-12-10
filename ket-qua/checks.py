"""Flag cuboids for review using a local VF point cloud and a snapshot CSV."""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
RANGE_M = 30  # Đơn A (vòng 2): phạm vi 30 m; vòng 1 dùng 50 m
TOL = {"Car": 0.05, "Truck": 0.05, "Bus": 0.05, "Cyclist": 0.10, "Pedestrian": 0.10}  # Đơn A
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """Mặt đường ngay dưới hộp (ĐX-03); thiếu điểm dưới hộp thì lấy vòng 4 m quanh hộp."""
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        bottom, z = box["z"] - box["h"] / 2, self.points[:, 2]
        under = z[(u <= l) & (v <= w) & (z < bottom + 1.0) & (z > bottom - 1.2)]
        if len(under) >= 8:
            return float(np.percentile(under, 3))
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        tol = TOL[cls]
        return tuple((low * (1 - tol), high * (1 + tol)) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# ---- Luật của nhóm (≥3). Ngưỡng là bản nháp: chỉnh theo script_eval vòng 1 và ghi vào script_report.md.
VEHICLES = {"Car", "Truck", "Bus"}


def angle_diff(a, b, period=2 * math.pi):
    """Góc lệch nhỏ nhất giữa a và b theo chu kỳ (π cho trục, 2π cho hướng đầu)."""
    d = (a - b) % period
    return min(d, period - d)


def rule_huong_truc(box, ctx):
    """E1 lệch hướng: trục dài hộp lệch > 30° so với trục chính của cụm điểm (PCA trên BEV).
    Không bắt được ngược đầu 180° vì trục không có chiều."""
    if box["cls"] not in VEHICLES:
        return []
    ground = ctx.ground_z(box)
    p = ctx.points
    # lấy điểm trong bán kính l/2 quanh tâm (không theo yaw hộp, để hộp xoay sai không cắt mất cụm điểm)
    near = (np.hypot(p[:, 0] - box["x"], p[:, 1] - box["y"]) <= box["l"] / 2) \
        & (abs(p[:, 2] - box["z"]) <= box["h"] / 2)
    pts = p[near]
    if ground is not None:
        pts = pts[pts[:, 2] > ground + 0.2]  # bỏ điểm mặt đường để PCA theo thân xe
    if len(pts) < 30:
        return []
    xy = pts[:, :2] - pts[:, :2].mean(axis=0)
    vals, vecs = np.linalg.eigh(np.cov(xy.T))
    if vals[1] < 2 * vals[0]:  # cụm gần tròn (chỉ thấy một mặt xe): trục không tin được
        return []
    axis = math.atan2(vecs[1, 1], vecs[0, 1])
    return ["E1"] if angle_diff(box["yaw"], axis, math.pi) > math.radians(30) else []


def rule_nguoc_dau(box, ctx):
    """E1 ngược đầu: cụm đồng thuận ≥2 xe trong 10 m có hướng lệch nhau ≤30°,
    còn hộp này cùng trục nhưng ngược đầu (>150°). Bỏ qua khi hai cụm lớn nhất hòa nhau.
    Làn ngược chiều vẫn có thể tạo cờ: đây là cờ để mở camera, không phải kết luận."""
    if box["cls"] not in VEHICLES:
        return []
    others = [o for o in ctx.neighbors(box, 10.0) if o["cls"] in VEHICLES]
    if len(others) < 2:
        return []
    tolerance = math.radians(30)
    clusters = []
    for candidate in others:
        cluster = [o for o in others if angle_diff(o["yaw"], candidate["yaw"]) <= tolerance]
        signature = frozenset(o["id"] for o in cluster)
        if signature and all(signature != seen[0] for seen in clusters):
            clusters.append((signature, cluster))
    clusters.sort(key=lambda item: len(item[1]), reverse=True)
    if len(clusters[0][1]) < 2:
        return []
    if len(clusters) > 1 and len(clusters[0][1]) == len(clusters[1][1]):
        return []
    consensus = clusters[0][1]
    ref = math.atan2(sum(math.sin(o["yaw"]) for o in consensus),
                     sum(math.cos(o["yaw"]) for o in consensus))
    return ["E1"] if angle_diff(box["yaw"], ref) > math.radians(150) else []


def bev_iou(a, b, n=24):
    # shortcut: IoU BEV ước lượng bằng lưới n×n điểm trong hộp a (sai số ~1/n), đổi sang cắt đa giác nếu cần chính xác.
    s = (np.arange(n) + 0.5) / n - 0.5
    u, v = [g.ravel() for g in np.meshgrid(s * a["l"], s * a["w"])]
    ca, sa = math.cos(a["yaw"]), math.sin(a["yaw"])
    x, y = a["x"] + ca * u - sa * v, a["y"] + sa * u + ca * v
    cb, sb = math.cos(b["yaw"]), math.sin(b["yaw"])
    dx, dy = x - b["x"], y - b["y"]
    inside = (abs(cb * dx + sb * dy) <= b["l"] / 2) & (abs(-sb * dx + cb * dy) <= b["w"] / 2)
    area_a, area_b = a["l"] * a["w"], b["l"] * b["w"]
    inter = inside.mean() * area_a
    return inter / (area_a + area_b - inter)


def rule_trung(box, ctx):
    """E6 hộp trùng: chồng hộp khác với BEV-IoU > 0,3."""
    radius = math.hypot(box["l"], box["w"])
    return ["E6"] if any(bev_iou(box, o) > 0.3 for o in ctx.neighbors(box, radius + 10)) else []


def rule_ma_mat_dat(box, ctx):
    """E6 hộp ma: có điểm trong hộp nhưng tất cả nằm sát mặt đường (≤0,3 m), tức hộp chỉ chứa nền."""
    ground = ctx.ground_z(box)
    pts = ctx.points_in_box(box)
    if ground is None or len(pts) < 5:  # <5 điểm đã do R_PTS cờ
        return []
    return ["E6"] if pts[:, 2].max() - ground <= 0.3 else []


def rule_nguoi_ma(box, ctx):
    """E6 (ĐX-01): Cyclist/Pedestrian dính vào thân xe khác, hoặc nằm trong một khối dài (bụi, hàng rào):
    vòng 0,3–1,0 m quanh hộp ở cùng độ cao có nhiều điểm hơn trong hộp."""
    if box["cls"] not in ("Cyclist", "Pedestrian"):
        return []
    if any(o["cls"] in VEHICLES and bev_iou(box, o) > 0 for o in ctx.neighbors(box, 6)):
        return ["E6"]
    ground = ctx.ground_z(box)
    if ground is None:
        return []
    u, v = ctx.footprint(box)
    l, w, z = box["l"] / 2, box["w"] / 2, ctx.points[:, 2]
    band = (z > ground + 0.3) & (z < ground + 2.0)
    inside = np.count_nonzero(band & (u <= l) & (v <= w))
    ring = np.count_nonzero(band & (u <= l + 1.0) & (v <= w + 1.0) & ((u > l + 0.3) | (v > w + 0.3)))
    return ["E6"] if inside >= 5 and ring > inside else []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= RANGE_M:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
