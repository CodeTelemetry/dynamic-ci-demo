import subprocess
import sys
import unittest


class TicketMachineTests(unittest.TestCase):
    def test_printed_fare(self):
        result = subprocess.run([sys.executable, "fare.py", "2"], check=True,
                                capture_output=True, text=True)
        self.assertEqual(result.stdout, "250\n")

    def test_invalid_trip(self):
        result = subprocess.run([sys.executable, "fare.py", "-1"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn("zones must be positive", result.stderr)
