import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class MenuTests(unittest.TestCase):
    def setUp(self):
        # Work on a fresh copy so a test never reads or replaces local records.
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.script = shutil.copy(Path(__file__).with_name("student_oop_system.py"), self.root)

    def run_menu(self, *answers):
        result = subprocess.run(
            [sys.executable, self.script],
            cwd=self.root,
            input="\n".join(answers) + "\n",
            text=True,
            capture_output=True,
            timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_csv_round_trip(self):
        self.run_menu("1", "101", "Demo", "CSE", "5", "101", "CS101", "Python",
                      "85", "90", "6", "101", "9")
        report = (self.root / "report_101.txt").read_text(encoding="utf-8")
        self.assertIn("Grade: A | Average Attendance: 90.0%", report)
        for filename in ("students.csv", "marks.csv", "attendance.csv"):
            self.assertTrue((self.root / filename).is_file())
        output = self.run_menu("2", "101", "9")
        self.assertIn("Name: Demo", output)
        self.assertIn("CS101 - Python", output)
        self.assertIn("Average Marks: 85.0", output)


if __name__ == "__main__":
    unittest.main()
