from pathlib import Path
import subprocess
import sys
import unittest

SCRIPT = Path(__file__).with_name("duration-check.py")


class DurationCheck(unittest.TestCase):
    def run_case(self, start, end, minutes, status, output):
        r = subprocess.run([sys.executable, str(SCRIPT), "--start", start, "--end",
                            end, "--minutes", str(minutes)], capture_output=True, text=True)
        self.assertEqual(r.returncode, status, r.stdout + r.stderr)
        self.assertIn(output, r.stdout + r.stderr)

    def test_spring_bad(self):
        self.run_case("2027-03-14T06:30Z", "2027-03-14T07:30Z", 120, 1, "Observed: 60 min")

    def test_spring_correct(self):
        self.run_case("2027-03-14T01:30-05:00", "2027-03-14T04:30-04:00", 120, 0, "2027-03-14T08:30:00+00:00")

    def test_fall_bad(self):
        self.run_case("2027-11-07T05:30Z", "2027-11-07T07:30Z", 60, 1, "Observed: 120 min")

    def test_fall_distinguishes_two_occurrences_of_0130(self):
        self.run_case("2027-11-07T01:30-04:00", "2027-11-07T01:30-05:00", 60, 0, "2027-11-07T06:30:00+00:00")

    def test_ordinary(self):
        self.run_case("2027-03-13T06:30Z", "2027-03-13T08:30Z", 120, 0, "Observed: 120 min")

    def test_naive_fall_start(self):
        self.run_case("2027-11-07T01:30", "2027-11-07T06:30Z", 60, 2, "explicit known UTC offset")

    def test_end_before_start(self):
        self.run_case("2027-11-07T01:30-05:00", "2027-11-07T01:45-04:00", 60, 2, "end must be after start")

    def test_fraction_not_rounded_into_pass(self):
        self.run_case("2027-11-07T05:30Z", "2027-11-07T06:30:00.1Z", 60, 1, "Observed: 60.0016667 min")

    def test_invalid_offset(self):
        self.run_case("2027-11-07T01:30-04:60", "2027-11-07T06:30Z", 60, 2, "explicit known UTC offset")


if __name__ == "__main__":
    unittest.main()
