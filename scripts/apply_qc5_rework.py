"""Áp dụng ba sửa đáy đã xác minh ở QC5 lên snapshot K2 vòng 2."""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ket-qua"))
import checks  # noqa: E402

DATA = ROOT / "Data-VF"
CASES = {
    "L2": {("s05f07", "1099"), ("s03f10", "1077")},
    "L3": {("s03f20", "1159")},
}

for part, targets in CASES.items():
    path = ROOT / f"ket-qua/snapshots/r2_{part}_K2.csv"
    rows = list(csv.DictReader(path.open(encoding="utf-8")))
    fields = list(rows[0])
    by_frame = checks.load_snapshot(path)
    changed = set()
    for row in rows:
        key = (row["frame"], row["id"])
        if key not in targets:
            continue
        box = next(b for b in by_frame[row["frame"]] if b["id"] == row["id"])
        points = checks.load_points(DATA, row["frame"])
        ground = checks.Context(points, by_frame[row["frame"]]).ground_z(box)
        if ground is None:
            raise SystemExit(f"Không đo được nền cho {part} {key}")
        old_z = float(row["z"])
        row["z"] = f"{ground + float(row['h']) / 2:.8f}"
        changed.add(key)
        print(part, key[0], key[1], f"z {old_z:.4f} -> {float(row['z']):.4f}", f"ground={ground:.4f}")
    if changed != targets:
        raise SystemExit(f"Thiếu hộp {part}: {sorted(targets - changed)}")
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fields, lineterminator="\n")
        w.writeheader(); w.writerows(rows)
