import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from plot import read_table


class PlotTests(unittest.TestCase):
    def test_table(self):
        names, cols = read_table(ROOT / "example.csv")
        self.assertEqual(names, ["x_mm", "0.5Q", "1.0Q", "1.5Q"])
        self.assertEqual(len(cols[0]), 101)
        self.assertEqual([c[50] for c in cols], [0, 25, 30, 35])

    def test_bad_input(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "bad.csv"
            for data in ["x,x\n1,2\n2,3", "x,y\n1,0\n1,2", "x,y\n1,2\n2,nan",
                         "x,y\n1,2\n2,", "x,y\n1,2", "x,y\n1,2,3\n2,3,4"]:
                with self.subTest(data=data):
                    path.write_text(data, encoding="utf-8")
                    with self.assertRaises(ValueError):
                        read_table(path)

    def test_export(self):
        with TemporaryDirectory() as folder:
            subprocess.run([sys.executable, str(ROOT / "plot.py"), str(ROOT / "example.csv"),
                            "--out", folder, "--palette", "ink"], check=True, capture_output=True)
            for extension, signature in [("svg", b"<svg"), ("pdf", b"%PDF"), ("png", b"PNG")]:
                result = Path(folder, "example." + extension).read_bytes()
                self.assertIn(signature, result[:1000])
                self.assertGreater(len(result), 1000)


if __name__ == "__main__":
    unittest.main()
