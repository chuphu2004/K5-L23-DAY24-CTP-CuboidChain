"""Validate an audit log against its handoff schedule and rubric coverage."""

import argparse
import csv
import json
from pathlib import Path


AUDIT_FIELDS = {
    "round", "lat", "frame", "box_id", "class", "tac_gia", "nguoi_kiem",
    "luot", "ma_loi", "muc", "da_sua", "nguon_loi", "ghi_chu",
}
SCHEDULE_FIELDS = {"lat", "frames", "T", "K1", "K2"}
VALID_SOURCES = {"PL", "T", "K1"}


def read_csv(path, required):
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle, strict=True)
        fields = reader.fieldnames or []
        if len(fields) != len(set(fields)) or not required <= set(fields):
            missing = ", ".join(sorted(required - set(fields)))
            raise ValueError(f"{path}: thiếu hoặc trùng cột" + (f" ({missing})" if missing else ""))
        rows = list(reader)
        for index, row in enumerate(rows, start=2):
            if None in row or None in row.values():
                raise ValueError(f"{path}: dòng {index} không khớp số cột")
        return fields, rows


def load_schedule(path):
    _, rows = read_csv(path, SCHEDULE_FIELDS)
    schedule = {}
    for index, row in enumerate(rows, start=2):
        part = row["lat"].strip()
        frames = row["frames"].split()
        if not part or part in schedule:
            raise ValueError(f"{path}: dòng {index} có phần việc trống hoặc trùng")
        if not frames or len(frames) != len(set(frames)):
            raise ValueError(f"{path}: {part} thiếu frame hoặc có frame trùng")
        if len({row["T"].strip(), row["K1"].strip(), row["K2"].strip()}) != 3:
            raise ValueError(f"{path}: {part} cần ba người T/K1/K2 khác nhau")
        schedule[part] = {**row, "frames": set(frames)}
    if not schedule:
        raise ValueError(f"{path}: lịch trống")
    return schedule


def validate(audit_path, schedule_path, expected_round):
    fields, rows = read_csv(audit_path, AUDIT_FIELDS)
    schedule = load_schedule(schedule_path)
    problems = []
    seen = set()
    complete = 0
    source_counts = {source: 0 for source in sorted(VALID_SOURCES)}

    if expected_round == 2 and "co_bi_script_co" not in fields:
        problems.append("audit vòng 2 thiếu cột co_bi_script_co")

    for line, row in enumerate(rows, start=2):
        clean = {key: value.strip() for key, value in row.items()}
        part = clean["lat"]
        plan = schedule.get(part)
        if clean["round"] != str(expected_round):
            problems.append(f"dòng {line}: round phải là {expected_round}")
        if plan is None:
            problems.append(f"dòng {line}: phần việc {part or '<trống>'} không có trong lịch")
            continue
        if clean["frame"] not in plan["frames"]:
            problems.append(f"dòng {line}: frame {clean['frame'] or '<trống>'} không thuộc {part}")
        if clean["tac_gia"] != plan["T"].strip():
            problems.append(f"dòng {line}: tác giả phải là {plan['T']} theo lịch")
        expected_reviewer = {"2": plan["K1"].strip(), "3": plan["K2"].strip()}.get(clean["luot"])
        if expected_reviewer is None:
            problems.append(f"dòng {line}: lượt phải là 2 hoặc 3")
        elif clean["nguoi_kiem"] != expected_reviewer:
            problems.append(f"dòng {line}: người kiểm lượt {clean['luot']} phải là {expected_reviewer}")
        if clean["nguon_loi"] not in VALID_SOURCES:
            problems.append(f"dòng {line}: nguồn lỗi phải là PL, T hoặc K1")
        else:
            source_counts[clean["nguon_loi"]] += 1
        if expected_round == 2 and not clean.get("co_bi_script_co", ""):
            problems.append(f"dòng {line}: thiếu co_bi_script_co")

        key = tuple(clean[name] for name in ("round", "lat", "frame", "box_id", "ma_loi", "nguon_loi"))
        if clean["box_id"] and key in seen:
            problems.append(f"dòng {line}: trùng lỗi theo round/lat/frame/box_id/ma_loi/nguon_loi")
        seen.add(key)
        if all(clean[name] for name in ("ma_loi", "muc", "ghi_chu")):
            complete += 1

    coverage = None if not rows else round(complete / len(rows), 3)
    if coverage is not None and coverage < 0.9:
        problems.append(
            f"tỷ lệ đủ mã lỗi, mức và bằng chứng là {complete}/{len(rows)} ({coverage:.1%}), dưới 90%"
        )
    return {
        "round": expected_round,
        "so_dong": len(rows),
        "du_ma_muc_bang_chung": complete,
        "ty_le_du": coverage,
        "theo_nguon_loi": source_counts,
        "hop_le": not problems,
        "loi": problems,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audit", type=Path)
    parser.add_argument("--schedule", type=Path, required=True)
    parser.add_argument("--round", type=int, choices=(1, 2), required=True)
    parser.add_argument("--out", type=Path, help="Ghi báo cáo JSON UTF-8")
    args = parser.parse_args()
    try:
        report = validate(args.audit, args.schedule, args.round)
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(2, f"{exc}\n")
    payload = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        args.out.write_text(payload, encoding="utf-8")
    else:
        print(payload, end="")
    return 0 if report["hop_le"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
