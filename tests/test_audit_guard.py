import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "audit_guard.py"


class AuditGuardTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="audit-guard-")
        self.addCleanup(temp.cleanup)
        self.tmp = Path(temp.name)
        self.schedule = self.tmp / "schedule.csv"
        self.schedule.write_text(
            "lat,frames,T,K1,K2\nL1,s01f00 s01f01,TA,TB,TC\n",
            encoding="utf-8",
        )

    def write_audit(self, rows, round_number=1):
        template = ROOT / "templates" / f"audit_log_r{round_number}.csv"
        fields = template.read_text(encoding="utf-8").strip().split(",")
        path = self.tmp / f"audit-r{round_number}.csv"
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fields)
            writer.writeheader()
            writer.writerows(rows)
        return path

    def run_guard(self, audit, round_number):
        return subprocess.run(
            [sys.executable, SCRIPT, audit, "--schedule", self.schedule, "--round", str(round_number)],
            capture_output=True,
            text=True,
        )

    def base(self, **changes):
        row = {
            "round": "1", "lat": "L1", "frame": "s01f00", "box_id": "10", "class": "Car",
            "tac_gia": "TA", "nguoi_kiem": "TB", "luot": "2", "ma_loi": "E2", "muc": "nang",
            "da_sua": "1", "nguon_loi": "T", "ghi_chu": "day 0.31 m > nguong 0.20 m",
        }
        row.update(changes)
        return row

    def test_accepts_complete_round_one_log(self):
        result = self.run_guard(self.write_audit([self.base()]), 1)
        self.assertEqual(result.returncode, 0, result.stderr or result.stdout)
        report = json.loads(result.stdout)
        self.assertTrue(report["hop_le"])
        self.assertEqual(report["ty_le_du"], 1.0)

    def test_rejects_wrong_reviewer_frame_and_low_coverage(self):
        bad = self.base(frame="s99f99", nguoi_kiem="TC", muc="", ghi_chu="")
        result = self.run_guard(self.write_audit([bad]), 1)
        self.assertEqual(result.returncode, 1)
        errors = "\n".join(json.loads(result.stdout)["loi"])
        self.assertIn("không thuộc L1", errors)
        self.assertIn("phải là TB", errors)
        self.assertIn("dưới 90%", errors)

    def test_round_two_requires_script_flag(self):
        row = self.base(round="2", co_bi_script_co="")
        result = self.run_guard(self.write_audit([row], round_number=2), 2)
        self.assertEqual(result.returncode, 1)
        self.assertIn("thiếu co_bi_script_co", result.stdout)


if __name__ == "__main__":
    unittest.main()
