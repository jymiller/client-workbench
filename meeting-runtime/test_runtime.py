# SPDX-License-Identifier: Apache-2.0
"""Run against a disposable copy so verification never writes to a client database."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from urllib.request import urlopen

root = Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as temp:
    kit = Path(temp)
    shutil.copytree(root / "web", kit / "web")
    shutil.copy(root / "workbench.py", kit)
    cmd = [sys.executable, str(kit / "workbench.py")]
    server = subprocess.Popen(cmd + ["serve", "--port", "0"], stdout=subprocess.PIPE, text=True)
    try:
        url = server.stdout.readline().strip().split()[-1]
        def read(path):
            with urlopen(url + path, timeout=5) as response:
                return response.read()
        def send(item, expected=0):
            result = subprocess.run(cmd + ["ingest", "-"], input=json.dumps(item), text=True, capture_output=True)
            assert result.returncode == expected, result.stderr
        assert json.loads(read("/api/meetings")) == []
        for path in ["/", "/review.html", "/workbench.html", "/live.js", "/assets/paper-harbor-storefront-team-v2.png"]:
            assert read(path)
        end, summary = [json.loads((root / "examples" / f).read_text()) for f in ("ended.json","summary.json")]
        send(end)
        assert "pending" in json.loads(read("/api/meetings"))[0]["decision"]
        send(summary)
        send(end)
        send(summary)
        send(dict(summary, title="Conflicting edit"), 1)
        send(dict(summary, priorities=[None], revision=3), 1)
        events = json.loads(read("/api/meetings"))
        assert len(events) == 1 and events[0]["nextTopic"] == summary["topic"]
        assert summary["priorities"][0]["task"].encode() in read("/client-data.js")
        assert json.loads(read("/api/version")) == [[end["id"], 2]]
        print("Passed: screens, assets, ingestion, enrichment, retry, ordering, conflict and validation.")
    finally:
        server.terminate()
        server.wait()
