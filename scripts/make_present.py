"""Dựng ket-qua/present.pdf (5 slide 16:9) từ số liệu đã chốt. Không dùng ảnh camera, CVAT, BEV hay Gold.
usage: .venv/bin/python scripts/make_present.py"""
import csv
import json
from collections import Counter
from pathlib import Path
import subprocess
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

ROOT = Path(__file__).resolve().parents[1]
K = ROOT / "ket-qua"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 17})
INK, MUTED, ACCENT, BAD, GOOD = "#1f2937", "#6b7280", "#2563eb", "#dc2626", "#16a34a"
LOT = {"L1": "r2_L1_K2", "L2": "r2_L2_K2", "L3": "r2_L3_K2"}


def cost(part):
    out = subprocess.run([sys.executable, str(ROOT / "scripts/prelabel.py"), "cost",
                          str(K / f"snapshots/r0_{part}.csv"), str(K / f"snapshots/{LOT[part]}.csv")],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out[out.index("{"):])


def slide(pdf, n, title, conclusion, draw):
    fig = plt.figure(figsize=(13.33, 7.5))
    fig.text(0.04, 0.90, title, fontsize=32, weight="bold", color=INK)
    fig.text(0.96, 0.93, f"{n}/5", fontsize=17, color=MUTED, ha="right")
    draw(fig)
    fig.patches.append(plt.Rectangle((0.04, 0.04), 0.92, 0.10, transform=fig.transFigure, color="#eff6ff", zorder=0))
    fig.text(0.06, 0.09, conclusion, fontsize=19, weight="bold", color=ACCENT, va="center")
    pdf.savefig(fig)
    plt.close(fig)


def vn(x, d=2):
    return f"{x:.{d}f}".replace(".", ",")


def table(fig, rect, header, rows, widths=None, size=18, height=2.6):
    ax = fig.add_axes(rect); ax.axis("off")
    t = ax.table(cellText=rows, colLabels=header, loc="upper left", cellLoc="center", colWidths=widths)
    t.auto_set_font_size(False); t.set_fontsize(size); t.scale(1, height)
    for (r, _), cell in t.get_celld().items():
        cell.set_edgecolor("#d1d5db")
        if r == 0:
            cell.set_facecolor("#f3f4f6"); cell.set_text_props(weight="bold")
    return t


def main():
    c = {p: cost(p) for p in LOT}
    audit = list(csv.DictReader((K / "audit_log_r1.csv").open(encoding="utf-8")))
    ev0 = json.loads((K / "script_eval_r1.json").read_text(encoding="utf-8"))
    ev1 = json.loads((K / "script_eval_r1_luat_v1.json").read_text(encoding="utf-8"))
    qc = list(csv.DictReader((K / "qc5.csv").open(encoding="utf-8")))
    n_pl = {p: c[p]["kept"] + c[p]["edited"] + c[p]["deleted"] for p in c}
    deleted, total_pl = sum(c[p]["deleted"] for p in c), sum(n_pl.values())
    nang = [q for q in qc if q["muc"] == "nang"]; chinh = [q for q in qc if q["muc"] == "chinh"]
    pending = [q for q in qc if q["ambiguous_pending"] == "yes"]
    assert len(qc) == 60

    with PdfPages(K / "present.pdf") as pdf:
        def s1(fig):
            fig.text(0.04, 0.80, "18 frame VF, chia 3 phần × 6 frame · pre-label PointPillars (Day 14) · so r0 với bản chốt",
                     fontsize=17, color=MUTED)
            rows = [[p, n_pl[p], c[p]["kept"], c[p]["edited"], c[p]["deleted"], c[p]["added"],
                     f"{vn(c[p]['chi_phi_sua'], 1)} / {c[p]['chi_phi_ve_tu_dau']}", f"{c[p]['tiet_kiem']:.0%}"] for p in c]
            rows.append(["Tổng", total_pl, *(sum(c[p][k] for p in c) for k in ("kept", "edited", "deleted", "added")),
                         f"{vn(sum(c[p]['chi_phi_sua'] for p in c), 1)} / {sum(c[p]['chi_phi_ve_tu_dau'] for p in c)}", ""])
            table(fig, [0.04, 0.20, 0.92, 0.55], ["Phần", "Hộp PL", "Giữ", "Sửa", "Xóa", "Thêm", "Chi phí sửa / vẽ mới", "Tiết kiệm"],
                  rows, [0.08, 0.11, 0.08, 0.08, 0.08, 0.08, 0.30, 0.13], size=20, height=3.0)
        slide(pdf, 1, "Gói frame và chi phí sửa pre-label",
              f"Bản v1 còn {sum(c[p]['chi_phi_ve_tu_dau'] for p in c)} hộp; chi phí có cả xóa ngoài 30 m nên không dùng xếp hạng.", s1)

        def s2(fig):
            ax = fig.add_axes([0.03, 0.30, 0.58, 0.48]); ax.axis("off"); ax.set_xlim(0, 4); ax.set_ylim(0, 3.4)
            sched = list(csv.DictReader((K / "schedule.csv").open(encoding="utf-8")))
            for i, r in enumerate(sched):
                y = 2.8 - i * 1.1
                ax.text(0.05, y, r["lat"], fontsize=20, weight="bold", va="center")
                for j, role in enumerate(("T", "K1", "K2")):
                    done = True
                    ax.add_patch(plt.Rectangle((0.5 + j * 1.15, y - 0.32), 0.9, 0.64, fc="#dbeafe" if done else "#fee2e2",
                                               ec=ACCENT if done else BAD, lw=1.5))
                    ax.text(0.95 + j * 1.15, y, f"{role}: {r[role]}" + ("" if done else " ✗"), ha="center", va="center", fontsize=17)
                    if j < 2:
                        ax.annotate("", (0.5 + (j + 1) * 1.15, y), (1.4 + j * 1.15, y), arrowprops=dict(arrowstyle="->", lw=1.5))
            fig.text(0.63, 0.74, "Vai phụ trách", fontsize=20, weight="bold")
            for k, line in enumerate(["TA · Guideline, QA lead (QC 5)", "TB · Script lead, điều phối",
                                      "TC · Audit lead, ghép bài present", "", "Vòng 2: giữ tác giả, đổi chỗ K1/K2",
                                      "(schedule_r2.csv); đủ 9/9 lượt", "6 lượt người làm, 3 lượt script hỗ trợ"]):
                fig.text(0.63, 0.67 - k * 0.055, line, fontsize=17, color=INK if k < 3 else MUTED)
            fig.text(0.04, 0.22, "Kiểm chéo: nạp snapshot lượt trước vào CVAT máy người kiểm; mỗi lượt xuất một snapshot.",
                     fontsize=17, color=MUTED)
        slide(pdf, 2, "Dây chuyền và phân vai hai vòng",
              "Hai vòng đủ T/K1/K2 cho cả L1–L3; mọi lượt script vẫn giữ dấu vết trong audit.", s2)

        def s3(fig):
            rows = [["TA", "Hộp ma E6 (tác giả, L1)", "27/42 lỗi", "≤ 5", "0/20 mẫu"],
                    ["TB", "Sửa mà không ghi nhật ký", "10/10 hộp", "0/10", "không đo"],
                    ["TC", "E1 nặng, mẫu QC 5 L3", "2/20 hộp", "0/20", "0 + 2 chờ"]]
            table(fig, [0.04, 0.47, 0.60, 0.30], ["Ai", "Điểm yếu", "Vòng 1", "Mục tiêu", "Vòng 2"], rows,
                  [0.08, 0.44, 0.17, 0.14, 0.15], size=17, height=2.8)
            for k, line in enumerate(["Hành động: TA mở camera cho mọi", "Cyclist/Pedestrian (ĐX-01); TB ghi ngay",
                                      "mỗi hộp sửa; TC đối chiếu đầu xe (ĐX-02)."]):
                fig.text(0.04, 0.37 - k * 0.055, line, fontsize=17)
            fig.text(0.04, 0.19, "QC 5 v1: 3 E2 chính; 4 cờ hướng và 1 cụm E5 còn chờ.", fontsize=17, color=MUTED)
            ax = fig.add_axes([0.71, 0.20, 0.25, 0.54])
            cnt = Counter(r["ma_loi"] for r in audit); codes = [f"E{i}" for i in range(1, 7)]
            vals = [cnt.get(e, 0) for e in codes]
            ax.barh(codes[::-1], vals[::-1], color=[BAD if v == max(vals) else "#93c5fd" for v in vals[::-1]])
            for y, v in enumerate(vals[::-1]):
                ax.text(v + 0.5, y, str(v), va="center", fontsize=17)
            ax.set_title(f"Mã lỗi, nhật ký vòng 1\n({len(audit)} dòng; E7, E8: 0)", fontsize=17)
            ax.set_xlim(0, max(vals) * 1.25)
            ax.spines[["top", "right"]].set_visible(False); ax.tick_params(labelsize=17); ax.set_xticks([])
        slide(pdf, 3, "Điểm yếu, hành động và kết quả vòng 2",
              "TA đạt trên mẫu; TB không có mẫu số; TC còn 2 ca hướng chờ.", s3)

        def s4(fig):
            ax = fig.add_axes([0.06, 0.24, 0.40, 0.52])
            m = [("Recall", ev0["khop"], ev0["audit_so_duoc"], ev1["khop"], ev1["audit_so_duoc"]),
                 ("Precision", ev0["khop"], ev0["co"], ev1["khop"], ev1["co"])]
            for i, (name, a, b, c2, d) in enumerate(m):
                for j, (num, den, col, lab) in enumerate(((a, b, "#93c5fd", "luật v0"), (c2, d, ACCENT, "luật v1"))):
                    x = i * 1.0 + j * 0.38
                    ax.bar(x, num / den, 0.34, color=col, label=lab if i == 0 else None)
                    ax.text(x, num / den + 0.01, f"{num}/{den}\n= {vn(num / den)}", ha="center", fontsize=17)
            ax.set_xticks([0.19, 1.19], [m[0][0], m[1][0]]); ax.set_ylim(0, 0.42); ax.set_yticks([])
            ax.spines[["top", "right", "left"]].set_visible(False); ax.legend(frameon=False, fontsize=17, loc="upper right")
            rows = [[r, v["co"], v["khop"], f"{v['khop']}/{v['co']}" if v["co"] else "null"]
                    for r, v in sorted(ev1["theo_luat"].items(), key=lambda kv: -kv[1]["khop"])]
            table(fig, [0.52, 0.30, 0.44, 0.46], ["Luật (v1)", "Cờ", "Khớp", "Precision"], rows, [0.42, 0.16, 0.16, 0.26], size=18, height=2.4)
            fig.text(0.52, 0.20, "Cùng dữ liệu: snapshot T và K1 vòng 1, 43 lỗi audit.", fontsize=17, color=MUTED)
        slide(pdf, 4, "Hiệu quả của script",
              f"Luật mới R_NGUOI_MA (ĐX-01) khớp 10/23 cờ; recall {ev0['khop']}/43 → {ev1['khop']}/43.", s4)

        def s5(fig):
            rows = [["Mẫu cuboid", "60 hộp (20 / phần, seed 24), lô r2_*_K2, phạm vi 30 m"],
                    ["Lỗi nặng", f"{len(nang)}/60: L2 #1074 ngược đầu, giữ từ pre-label qua 6 snapshot"],
                    ["Lỗi chính", f"{len(chinh)}/60 = {len(chinh) / 60:.0%}: 3 ca E2 (đáy lệch 0,42–0,65 m)"],
                    ["Ca chờ", f"{len(pending)}: 4 cờ hướng đã phân xử (1 sai, 2 đúng, 1 đã là E2)"],
                    ["Quét E5", "3/3 frame, E5 xác minh 0/3 (1 cụm không đủ bằng chứng)"]]
            table(fig, [0.04, 0.36, 0.92, 0.42], ["Hạng mục", "Số liệu (decision.md, qc5.csv)"], rows, [0.18, 0.74], size=19, height=2.8)
            fig.text(0.04, 0.25, "Bài học: hộp có cờ hướng được giữ \"cho K1 đối chiếu\" nhưng K1 chạy bằng script, không ai mở camera.",
                     fontsize=17)
            fig.text(0.04, 0.19, "Coach không cung cấp Gold: không có F1; dùng mẫu QC 5 làm bằng chứng.", fontsize=17, color=MUTED)
        slide(pdf, 5, "Quyết định QC 5: Rework",
              f"Rework: {len(nang)} lỗi nặng đã xác minh (E1); lỗi chính {len(chinh)}/60 = {len(chinh) / 60:.0%}.", s5)
    print(K / "present.pdf")


if __name__ == "__main__":
    main()
