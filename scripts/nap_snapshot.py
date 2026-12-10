"""Tạo file nạp CVAT (Day 14 vf_cvat.py prelabel --boxes) từ một snapshot của lượt trước.

    python scripts/nap_snapshot.py ket-qua/snapshots/r2_L1_T.csv L1 --schedule ket-qua/schedule_r2.csv --out-dir ../K5-L23-Day14-PointPillars-Prelabel

Ghi <out-dir>/local_<snapshot>.json và <out-dir>/frames_<lat>.txt. Cột id của snapshot
được giữ trong thuộc tính pp_id, để box_id trong audit khớp với snapshot nguồn.
"""
import argparse
import csv
import json
from pathlib import Path


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("snapshot", type=Path)
    ap.add_argument("lat")
    ap.add_argument("--schedule", type=Path, default=Path("ket-qua/schedule_r2.csv"))
    ap.add_argument("--out-dir", type=Path, default=Path("."))
    a = ap.parse_args()

    sched = {r["lat"]: r["frames"].split() for r in csv.DictReader(a.schedule.open(encoding="utf-8"))}
    if a.lat not in sched:
        raise SystemExit(f"Không có {a.lat} trong {a.schedule}")
    frames = {f: [] for f in sched[a.lat]}
    with a.snapshot.open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["frame"] not in frames:
                raise SystemExit(f"Frame {r['frame']} không thuộc {a.lat}")
            frames[r["frame"]].append(dict(
                label=r["class"], x=float(r["x"]), y=float(r["y"]), z=float(r["z"]),
                length=float(r["l"]), width=float(r["w"]), height=float(r["h"]),
                yaw=float(r["yaw"]), pp_id=r["id"], score=1.0))

    a.out_dir.mkdir(parents=True, exist_ok=True)
    boxes = a.out_dir / f"local_{a.snapshot.stem}.json"
    flist = a.out_dir / f"frames_{a.lat}.txt"
    boxes.write_text(json.dumps({"source": a.snapshot.name, "frames": frames}, indent=1), encoding="utf-8")
    flist.write_text("\n".join(sched[a.lat]) + "\n", encoding="utf-8")
    print(f"{sum(map(len, frames.values()))} hộp, {len(frames)} frame -> {boxes}, {flist}")


if __name__ == "__main__":
    main()
