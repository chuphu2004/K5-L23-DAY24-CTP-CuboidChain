"""Rút mẫu QC 5 (seed 24) trên lô K2 rồi đo từng hộp.
usage: .venv/bin/python scripts/qc5_mau.py KEYS.txt [--vong 1|2] [--data-vf PATH]
  vòng 1: lô chốt r1 (L1 = r1_L1_K1, khóa trước khi có r1_L1_K2), guideline v0: 50 m, dung sai 15%, dải xa 30–50 m
  vòng 2: lô r2_L*_K2, guideline v1 (đơn A): 30 m, dung sai theo checks.TOL, dải xa 20–30 m
Ghi local/qc5_mau_r<vòng>.csv và KEYS.txt (frame id) để vẽ crop."""
import argparse, csv, math, random, sys
from pathlib import Path
sys.path.insert(0, "ket-qua"); import checks
ap = argparse.ArgumentParser(); ap.add_argument("keys"); ap.add_argument("--vong", choices=("1", "2"), default="2")
ap.add_argument("--data-vf", type=Path, default=Path("Data-VF"))
args = ap.parse_args()
if args.vong == "1":
    checks.RANGE_M = 50; checks.TOL = dict.fromkeys(checks.TOL, 0.15)
    LOT = {"L1": "r1_L1_K1", "L2": "r1_L2_K2", "L3": "r1_L3_K2"}
else:
    LOT = {p: f"r2_{p}_K2" for p in ("L1", "L2", "L3")}
SCOPE, FAR = checks.RANGE_M, (30 if args.vong == "1" else 20)
missing = [s for s in LOT.values() if not Path(f"ket-qua/snapshots/{s}.csv").exists()]
if missing:
    sys.exit(f"chưa có snapshot: {', '.join(missing)}")
rng = random.Random(24); D = args.data_vf; out = []
for lat, s in LOT.items():
    rows = [r for r in csv.DictReader(open(f"ket-qua/snapshots/{s}.csv")) if math.hypot(float(r["x"]), float(r["y"])) <= SCOPE]
    big = [r for r in rows if r["class"] in ("Truck", "Bus")]; far = [r for r in rows if math.hypot(float(r["x"]), float(r["y"])) > FAR]
    pick = [rng.choice(big)] if big else []
    pick += rng.sample([r for r in far if r not in pick], 5)
    pick += rng.sample([r for r in rows if r not in pick], 20 - len(pick))
    out += [dict(lat=lat, snap=s, **r) for r in pick]
res = []
for o in out:
    S = checks.load_snapshot(Path(f"ket-qua/snapshots/{o['snap']}.csv"))
    b = [b for b in S[o["frame"]] if b["id"] == o["id"]][0]; P = checks.load_points(D, o["frame"]); ctx = checks.Context(P, S[o["frame"]])
    g = ctx.ground_z(b); d = math.hypot(b["x"], b["y"]); toward = math.cos(b["yaw"]) * -b["x"] + math.sin(b["yaw"]) * -b["y"]
    res.append(dict(o, dist=round(d, 1), pts=len(ctx.points_in_box(b)), gap=None if g is None else round(b["z"] - b["h"] / 2 - g, 2),
                    face="F" if toward / d > 0.3 else "R" if toward / d < -0.3 else "S",
                    size=" ".join(f"{b[k]:.2f}" for k in "lwh"), flags=" ".join(n for n, r in (("SIZE", checks.rule_size), ("DAY", checks.rule_day), ("HUONG", checks.rule_huong_truc), ("NGUOC", checks.rule_nguoc_dau), ("NGUOIMA", checks.rule_nguoi_ma), ("PTS", checks.rule_pts)) if r(b, ctx))))
w = csv.DictWriter(open(f"local/qc5_mau_r{args.vong}.csv", "w", newline=""), list(res[0])); w.writeheader(); w.writerows(res)
open(args.keys, "w").write("".join(f"{r['frame']} {r['id']}\n" for r in res))
for i, r in enumerate(res, 1): print(i, r["lat"], r["frame"], r["id"], r["class"], r["dist"], r["pts"], r["gap"], r["face"], r["size"], r["flags"])
