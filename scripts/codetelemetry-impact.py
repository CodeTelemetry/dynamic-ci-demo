"""Count changed fare test files with successful edits in the hosted session replay."""
import http.client
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from uuid import UUID

WORKSPACE = "tm_a1865a26b3660565ee000033c54ab9b3"
TEST_FILES = ("test_cli.py", "test_fare.py")
LIMIT = 2 * 1024 * 1024


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def read_session(session, token):
    conn = http.client.HTTPSConnection("codetelemetry.com", timeout=10)
    try:
        path = f"/api/open-workspaces/{WORKSPACE}/sessions/{session}/timeline?service=claude-code&turn=all"
        conn.request("GET", path, headers={"Authorization": f"Bearer {token}"})
        response = conn.getresponse()
        if response.status == 404:
            return None
        if response.status != 200:
            raise SystemExit(f"CodeTelemetry replay returned HTTP {response.status}")
        data = response.read(LIMIT + 1)
        if len(data) > LIMIT:
            raise SystemExit("Replay exceeds the demo size limit")
        return next((s for s in json.loads(data)["sessions"] if s["sessionId"] == session), None)
    finally:
        conn.close()


def observed_files(replay, head, paths):
    if replay is None:
        return None
    page = replay.get("page", {})
    if replay.get("truncated") or page.get("hasOlder") or page.get("hasNewer"):
        raise SystemExit("Incomplete replay; cannot measure distinct file edits")
    files = set()
    bound = False
    for event in sorted(replay["events"], key=lambda e: e["ts"]):
        if event.get("ok") is not True:
            continue
        blocks = {b["label"]: b["text"] for b in event.get("content", []) if not b.get("truncated")}
        if event["label"] in ("Edit", "Write"):
            if "Tool input" not in blocks:
                raise SystemExit("Incomplete edit evidence")
            name = json.loads(blocks["Tool input"]).get("file_path")
            if name in paths:
                files.add(paths[name])
            bound = False
        if event["detail"] == "$ git rev-parse HEAD":
            bound = blocks.get("Tool output", "").strip() == head
    return files if bound else None


session = str(UUID(os.environ["CODETELEMETRY_SESSION_ID"]))
token = Path(os.environ["CODETELEMETRY_TOKEN_FILE"]).read_text().strip()
head = sys.argv[1]
if git("rev-parse", "HEAD") != head:
    raise SystemExit("Push must name the checkout being measured")
base = git("merge-base", "origin/main", head)
root = Path(git("rev-parse", "--show-toplevel"))
changed = git("diff", "--name-only", base, head, "--", *TEST_FILES).splitlines()
paths = {str(root / name): name for name in changed}
for attempt in range(12):
    files = observed_files(read_session(session, token), head, paths)
    if files is not None:
        break
    if attempt < 11:
        time.sleep(5)
else:
    raise SystemExit("CodeTelemetry has not returned the recorded HEAD yet; retry the push")
print(json.dumps(dict(head=head, base=base, session=session, files=sorted(files), count=len(files)), separators=(",", ":")))
