"""Ứng viên E5: cụm điểm trong 30 m, cao hơn nền 0,3–2,5 m, không nằm trong hộp nào. Ghi CSV dạng snapshot để vẽ crop."""
import argparse, csv, math, sys, numpy as np
from pathlib import Path
sys.path.insert(0, "ket-qua"); import checks
ap = argparse.ArgumentParser()
ap.add_argument("out", type=Path)
ap.add_argument("jobs", nargs="+", help="snapshot:frame")
ap.add_argument("--data-vf", type=Path, default=Path("Data-VF"))
args = ap.parse_args()
checks.RANGE_M = 50; D = args.data_vf
jobs = [a.split(":") for a in args.jobs]  # snap:frame
out = []
for snap, f in jobs:
    bs = checks.load_snapshot(Path(f"ket-qua/snapshots/{snap}.csv"))[f]; P = checks.load_points(D, f)
    P = P[(np.hypot(P[:, 0], P[:, 1]) < 30) & (np.hypot(P[:, 0], P[:, 1]) > 3)]
    gi = np.floor(P[:, :2] / 2).astype(int); key = gi[:, 0] * 1000 + gi[:, 1]
    ground = {k: np.percentile(P[key == k, 2], 5) for k in np.unique(key)}
    h = P[:, 2] - np.array([ground[k] for k in key]); Q = P[(h > 0.3) & (h < 2.5)]
    ctx = checks.Context(Q, bs); free = np.ones(len(Q), bool)
    for b in bs:
        u, v = ctx.footprint(b); free &= ~((u <= b["l"] / 2 + 0.5) & (v <= b["w"] / 2 + 0.5))
    Q = Q[free]; cell = np.floor(Q[:, :2] / 0.3).astype(int); off = cell.min(0); cell -= off
    cells = {}; [cells.setdefault(tuple(k), []).append(j) for j, k in enumerate(cell)]
    seen, groups = set(), []
    for start in cells:  # gom ô 8 láng giềng
        if start in seen: continue
        stack, g = [start], []; seen.add(start)
        while stack:
            a, b2 = stack.pop(); g += cells[(a, b2)]
            for da in (-1, 0, 1):
                for db in (-1, 0, 1):
                    nb = (a + da, b2 + db)
                    if nb in cells and nb not in seen: seen.add(nb); stack.append(nb)
        groups.append(g)
    for g in groups:
        c = Q[g]
        if len(c) < 25: continue
        ext = np.ptp(c[:, :2], 0); hgt = np.ptp(c[:, 2])
        if max(ext) > 6 or max(ext) < 0.3 or hgt < 0.8: continue
        x, y = c[:, :2].mean(0); l, w = max(ext.max(), 0.5), max(ext.min(), 0.5)
        out.append(dict(frame=f, id=f"c{len(out)}", **{"class": "Car"}, x=x, y=y, z=(c[:, 2].min() + c[:, 2].max()) / 2,
                        l=l, w=w, h=hgt, yaw=0.0 if ext[0] >= ext[1] else math.pi / 2, occluded=0))
        print(f, f"c{len(out)-1}", f"{math.hypot(x, y):.1f} m", f"pts {len(c)}", f"ext {ext.round(1)} h {hgt:.1f}")
w = csv.DictWriter(open(args.out, "w", newline=""), checks.FIELDS); w.writeheader(); w.writerows(out)
