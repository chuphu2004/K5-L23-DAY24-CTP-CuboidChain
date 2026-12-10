"""Selftest cho luật nhóm trong ket-qua/checks.py, trên cảnh tổng hợp của test_tools (không cần VF)."""

import math
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_tools import ROOT, car, run, scene, write  # noqa: E402

CHECKS = ROOT / "ket-qua" / "checks.py"


class GroupRulesTest(unittest.TestCase):
    def test_group_rules(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            lidar = tmp / "vf" / "sequence_01" / "lidar"
            lidar.mkdir(parents=True)
            scene().tofile(lidar / "000000.bin")
            snap = tmp / "r1_L1_T.csv"
            ghost = dict(car(5, 0), y=8, z=-1.5, l=4.0)  # chỉ chứa mặt đường
            write(snap, [car(1, 10, yaw=math.radians(50)),  # xoay lệch trục
                         car(2, 20), dict(car(4, 20.3), id="4"),  # hai hộp trùng
                         car(3, -12), ghost])
            out = run(CHECKS, snap, "--data-vf", tmp / "vf").stdout
            self.assertIn("s01f00,1,E1,R_HUONG_TRUC", out)
            self.assertIn("s01f00,2,E6,R_TRUNG", out)
            self.assertIn("s01f00,4,E6,R_TRUNG", out)
            self.assertIn("s01f00,5,E6,R_MA_MAT_DAT", out)
            self.assertNotIn(",3,", out)

            # Ngược đầu: hai xe cùng hướng gần nhau, xe thứ ba quay 180°.
            write(snap, [car(1, 10), car(2, 20), car(3, 15, yaw=math.pi)])
            out = run(CHECKS, snap, "--data-vf", tmp / "vf").stdout
            self.assertIn("s01f00,3,E1,R_NGUOC_DAU", out)
            self.assertNotIn("s01f00,1,E1,R_NGUOC_DAU", out)

            # Một xe nhiễu không được che cụm đồng thuận hai xe cùng hướng.
            noisy = dict(car(4, 15), id="4", y=6, yaw=math.radians(80))
            write(snap, [car(1, 10), car(2, 20), car(3, 15, yaw=math.pi), noisy])
            out = run(CHECKS, snap, "--data-vf", tmp / "vf").stdout
            self.assertIn("s01f00,3,E1,R_NGUOC_DAU", out)

            # ĐX-01: Pedestrian dính thân xe 1 là hộp ma; Pedestrian giữa mặt đường trống thì không.
            ped = dict(car(6, 11.5), id="6", **{"class": "Pedestrian"}, l=0.6, w=0.6, h=1.7, y=0.6)
            lone = dict(ped, id="7", x=0.0, y=-8)
            write(snap, [car(1, 10), ped, lone])
            out = run(CHECKS, snap, "--data-vf", tmp / "vf").stdout
            self.assertIn("s01f00,6,E6,R_NGUOI_MA", out)
            self.assertNotIn("s01f00,7,E6,R_NGUOI_MA", out)


if __name__ == "__main__":
    unittest.main()


class GhiLoiTest(unittest.TestCase):
    def test_build_row(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        from argparse import Namespace
        import ghi_loi
        schedule = [{"lat": "L3", "frames": "s05f53 s02f39", "T": "TC", "K1": "TA", "K2": "TB"}]
        snap = [{"frame": "s05f53", "id": "7", "class": "Car"}]
        base = dict(round="1", lat="L3", frame="s05f53", box_id="7", ma_loi="E2", muc="chinh", da_sua="co",
                    nguon_loi="T", ghi_chu="đáy +0,4 m", toi="TA", cls=None)
        row, seen = ghi_loi.build_row(Namespace(**base), schedule, snap)
        self.assertEqual((row["class"], row["tac_gia"], row["luot"], seen), ("Car", "TC", "2", "T"))
        row, _ = ghi_loi.build_row(Namespace(**dict(base, toi="TB", nguon_loi="K1")), schedule, snap)
        self.assertEqual(row["luot"], "3")
        for bad in (dict(toi="TC"), dict(ma_loi="E11"), dict(box_id="9"), dict(box_id="", ma_loi="E2"),
                    dict(nguon_loi="K1"), dict(ghi_chu=" "), dict(frame="s01f01")):
            with self.assertRaises(ValueError):
                ghi_loi.build_row(Namespace(**dict(base, **bad)), schedule, snap)
