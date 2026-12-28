import os, subprocess, sys, tempfile, unittest
from pathlib import Path

import main


class SellTest(unittest.TestCase):
    def test_exchange_shape(self):
        entry = main.load_entry()
        self.assertLessEqual(len(entry), main.LIMIT)
        self.assertIn("82 out of 100, sold", entry)

    def test_writes_entry(self):
        with tempfile.TemporaryDirectory() as d:
            env = {**os.environ, "MAKEFUN_OUTPUT_DIR": d}
            r = subprocess.run([sys.executable, "main.py"],
                               cwd=Path(__file__).parent, env=env,
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual((Path(d) / "entry.txt").read_text(encoding="utf-8"),
                             main.load_entry() + "\n")


if __name__ == "__main__":
    unittest.main()
