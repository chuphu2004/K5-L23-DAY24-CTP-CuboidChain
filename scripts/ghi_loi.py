"""Append one audit row, filling round/class/author/reviewer/pass from the schedule and snapshot.

    python scripts/ghi_loi.py L3 s05f53 39120 E2 chinh co T "R-NXX-04: đáy cao hơn nền 0,45 m ở Side" --toi TA
    python scripts/ghi_loi.py L3 s05f53 "" E5 nang co T "người đi bộ 12 m bên phải" --toi TA --class Pedestrian

The snapshot is the one the reviewer opened (pass 2 → r<round>_<lat>_T.csv, pass 3 → _K1.csv).
"""

import argparse
import csv
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
HEADER = "round,lat,frame,box_id,class,tac_gia,nguoi_kiem,luot,ma_loi,muc,da_sua,nguon_loi,ghi_chu".split(",")
CLASSES = {"Car", "Truck", "Bus", "Cyclist", "Pedestrian"}


def build_row(args, schedule, snapshot_rows):
    row = next((r for r in schedule if r["lat"] == args.lat), None)
    if row is None:
        raise ValueError(f"{args.lat} không có trong lịch")
    if args.frame not in row["frames"].split():
        raise ValueError(f"{args.frame} không thuộc {args.lat}")
    roles = {row["K1"]: ("2", "T"), row["K2"]: ("3", "K1")}
    if args.toi not in roles:
        raise ValueError(f"{args.toi} không phải K1/K2 của {args.lat} ở vòng {args.round}")
    luot, seen = roles[args.toi]
    if not re.fullmatch(r"E([1-9]|10)", args.ma_loi):
        raise ValueError("ma_loi phải là E1…E10")
    if args.muc not in {"nang", "chinh", "nhe"} or args.da_sua not in {"co", "khong"}:
        raise ValueError("muc: nang/chinh/nhe; da_sua: co/khong")
    if args.nguon_loi not in {"T", "K1", "PL"} or (luot == "2" and args.nguon_loi == "K1"):
        raise ValueError("nguon_loi: T/K1/PL (lượt 2 không có K1)")
    if not args.ghi_chu.strip():
        raise ValueError("ghi_chu cần bằng chứng ngắn")
    cls = args.cls
    if args.box_id:
        match = [r for r in snapshot_rows if r["frame"] == args.frame and r["id"] == args.box_id]
        if not match:
            raise ValueError(f"không có hộp {args.frame} #{args.box_id} trong snapshot {seen}")
        cls = cls or match[0]["class"]
    elif args.ma_loi != "E5":
        raise ValueError("chỉ E5 được để trống box_id")
    if cls not in CLASSES:
        raise ValueError("cần --class hợp lệ khi không có box_id")
    return dict(zip(HEADER, (args.round, args.lat, args.frame, args.box_id, cls, row["T"], args.toi, luot,
                             args.ma_loi, args.muc, args.da_sua, args.nguon_loi, args.ghi_chu.strip()))), seen


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for name in ("lat", "frame", "box_id", "ma_loi", "muc", "da_sua", "nguon_loi", "ghi_chu"):
        p.add_argument(name)
    p.add_argument("--toi", required=True, help="bí danh người kiểm, ví dụ TA")
    p.add_argument("--class", dest="cls", help="bắt buộc với E5 không có box_id")
    p.add_argument("--round", choices=("1", "2"), default="1")
    p.add_argument("--out", type=Path, help="mặc định local/audit_r<round>_<toi>.csv")
    p.add_argument("--co", help="vòng 2, cột co_bi_script_co: tên luật đã cờ hộp này (vd R_DAY) hoặc 0")
    args = p.parse_args()
    if (args.round == "2") != (args.co is not None):
        p.exit(2, "✗ --co bắt buộc ở vòng 2 và chỉ dùng ở vòng 2\n")
    out_dir = ROOT / "ket-qua"
    schedule_file = out_dir / ("schedule.csv" if args.round == "1" else "schedule_r2.csv")
    try:
        schedule = list(csv.DictReader(schedule_file.open(encoding="utf-8-sig")))
        row = next((r for r in schedule if r["lat"] == args.lat), {})
        seen = "T" if row.get("K1") == args.toi else "K1"
        snap = out_dir / "snapshots" / f"r{args.round}_{args.lat}_{seen}.csv"
        snap_rows = list(csv.DictReader(snap.open(encoding="utf-8-sig"))) if snap.exists() else []
        if args.box_id and not snap_rows:
            raise ValueError(f"chưa có {snap.relative_to(ROOT)}: xuất snapshot trước khi ghi")
        record, _ = build_row(args, schedule, snap_rows)
        if args.co is not None:
            record["co_bi_script_co"] = args.co.strip()
    except (OSError, ValueError) as exc:
        p.exit(2, f"✗ {exc}\n")
    out = args.out or ROOT / "local" / f"audit_r{args.round}_{args.toi}.csv"
    out.parent.mkdir(exist_ok=True)
    new = not out.exists()
    with out.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, list(record))
        if new:
            writer.writeheader()
        writer.writerow(record)
    print(f"✓ {out}: " + ",".join(record.values()))


if __name__ == "__main__":
    main()
