"""Run the fare unit suite and count test cases reaching changed lines in fare.py."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
fare_file = str(root / "fare.py")
head = git("rev-parse", "HEAD")
base = git("merge-base", "origin/main", head)
receipt = Path(git("rev-parse", "--git-path", "fare-session-impact.json"))
receipt.unlink(missing_ok=True)
clean = not git("status", "--porcelain", "--untracked-files=all")
patch = git("diff", "--no-ext-diff", "--unified=0", base, head, "--", "fare.py")
edited = set()
for start, count in re.findall(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@", patch, re.MULTILINE):
    edited.update(range(int(start), int(start) + int(count or 1)))


class ReachResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.affected = set()

    def startTest(self, test):
        super().startTest(test)
        self.previous_trace = sys.gettrace()

        def trace(frame, event, arg):
            if frame.f_code.co_filename != fare_file:
                return None
            if event == "line" and frame.f_lineno in edited:
                self.affected.add(test.id())
            return trace

        sys.settrace(trace)

    def stopTest(self, test):
        sys.settrace(self.previous_trace)
        super().stopTest(test)


suite = unittest.defaultTestLoader.loadTestsFromName("test_fare")
result = unittest.TextTestRunner(resultclass=ReachResult, verbosity=2).run(suite)
if not result.wasSuccessful():
    sys.exit(1)
if clean and git("rev-parse", "HEAD") == head and not git("status", "--porcelain", "--untracked-files=all"):
    data = dict(head=head, base=base, observed=result.testsRun, count=len(result.affected))
    with tempfile.NamedTemporaryFile(mode="w", dir=receipt.parent, delete=False) as f:
        json.dump(data, f)
    os.replace(f.name, receipt)
    print(f"Session impact: {data['count']} of {data['observed']} unit cases reached edited fare.py lines.")
