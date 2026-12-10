"""Rút mẫu QC 5 (seed 24) trên lô chốt vòng 1 và đo từng hộp; guideline v0 nên phạm vi 50 m, dung sai 15%."""
import csv, math, random, sys
from pathlib import Path
sys.path.insert(0, "ket-qua"); import checks
checks.RANGE_M = 50
checks.TOL = dict.fromkeys(checks.TOL, 0.15)
LOT = {"L1": "r1_L1_K1", "L2": "r1_L2_K2", "L3": "r1_L3_K2"}
rng = random.Random(24); D = Path("/home/phu/Documents/AI20K/data/Data-VF"); out = []
for lat, s in LOT.items():
    rows = [r for r in csv.DictReader(open(f"ket-qua/snapshots/{s}.csv")) if math.hypot(float(r["x"]), float(r["y"])) <= 50]
    big = [r for r in rows if r["class"] in ("Truck", "Bus")]; far = [r for r in rows if math.hypot(float(r["x"]), float(r["y"])) > 30]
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
w = csv.DictWriter(open("local/qc5_mau.csv", "w", newline=""), list(res[0])); w.writeheader(); w.writerows(res)
open(sys.argv[1], "w").write("".join(f"{r['frame']} {r['id']}\n" for r in res))
for i, r in enumerate(res, 1): print(i, r["lat"], r["frame"], r["id"], r["class"], r["dist"], r["pts"], r["gap"], r["face"], r["size"], r["flags"])
