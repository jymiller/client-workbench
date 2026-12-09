# SPDX-License-Identifier: Apache-2.0
"""One local workbench per checkout. Python 3.10+, standard library only."""
import argparse
from datetime import datetime, timezone
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import secrets
from pathlib import Path
import sqlite3
import sys
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parent
WEB = ROOT / "web"
DATABASE = "meetings.sqlite3"


def connect():
    folder = ROOT / ".local"
    folder.mkdir(mode=0o700, exist_ok=True)
    db = sqlite3.connect(folder / DATABASE)
    db.execute("CREATE TABLE IF NOT EXISTS meetings (id TEXT PRIMARY KEY, revision INTEGER, payload TEXT)")
    return db


def string(item, key):
    value = item.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{key} must be a nonempty string")
    return value.strip()


def normalize(item):
    if not isinstance(item, dict):
        raise ValueError("Expected a meeting object")
    meeting_id = string(item, "id")
    revision = item.get("revision")
    if type(revision) is not int or not 1 <= revision < 2**63:
        raise ValueError("Expected positive integer revision")
    ended = datetime.fromisoformat(string(item, "endedAt").replace("Z", "+00:00"))
    if ended.utcoffset() is None:
        raise ValueError("endedAt requires a timezone")
    stamp = ended.astimezone(timezone.utc)
    label = stamp.strftime("%d %b")
    evidence = item.get("sources", [])
    if not isinstance(evidence, list) or any(not isinstance(s, str) or not s.strip() for s in evidence):
        raise ValueError("sources must be a list of displayable evidence references")
    def optional(key, fallback):
        return string(item, key) if key in item else fallback
    topic = optional("topic", "Review the meeting record")
    rows = item.get("priorities", [])
    if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
        raise ValueError("priorities must be a list of objects")
    priorities = [dict(title=string(row,"task"), detail=string(row,"owner"),
                       due=string(row,"due"), state=string(row,"state"),
                       target="#relationship", link="View conversation context") for row in rows]
    return revision, dict(id=meeting_id, occurredAt=stamp.isoformat(timespec="microseconds"),
        dateLabel=label + " · digital meeting", shortDate=label, title=string(item,"title"),
        decision=optional("decision","Meeting ended. Decision summary pending."),
        evidence=" · ".join(evidence) or "Meeting-end notification only.",
        nextTopic=topic, topicShort=topic, priorities=priorities,
        nextReview=dict(title=optional("nextReview","Next review to confirm"), detail=topic))


def ingest(item):
    revision, event = normalize(item)
    payload = json.dumps(event, sort_keys=True)
    with connect() as db:
        db.execute("BEGIN IMMEDIATE")
        old = db.execute("SELECT revision,payload FROM meetings WHERE id=?", (event["id"],)).fetchone()
        if old and old[0] >= revision:
            if old[0] == revision and old[1] != payload:
                raise ValueError("Changed content needs a higher revision")
            return "Already processed" if old[0] == revision else "Ignored older revision"
        db.execute("INSERT OR REPLACE INTO meetings VALUES (?,?,?)", (event["id"], revision, payload))
    return "Saved " + event["id"]


class Handler(SimpleHTTPRequestHandler):
    def do_POST(self):
        if not self.server.demo_mode or self.path not in (
            "/demo/ended", "/demo/summary", "/demo/reset"
        ):
            self.send_error(404)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 1024:
                self.send_error(400, "Invalid demo form")
                return
            form = parse_qs(self.rfile.read(length).decode())
            if not secrets.compare_digest(form.get("token", [""])[0], self.server.demo_token):
                self.send_error(403, "Open the demo page before using its controls")
                return
            if self.path == "/demo/reset":
                with connect() as db:
                    db.execute("DELETE FROM meetings")
            else:
                name = "ended.json" if self.path == "/demo/ended" else "summary.json"
                ingest(json.loads((ROOT / "examples" / name).read_text()))
        except (ValueError, OSError, sqlite3.Error) as exc:
            self.send_error(400, str(exc))
            return
        self.send_response(303)
        self.send_header("Location", "/demo")
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/demo":
            if not self.server.demo_mode:
                self.send_error(404, "Start with serve --demo to try the fictional flow")
                return
            body = (WEB / "demo.html").read_text().replace("{{token}}", self.server.demo_token)
            data = body.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        if path not in ("/api/meetings", "/api/version", "/client-data.js"):
            return super().do_GET()
        with connect() as db:
            rows = db.execute("SELECT id,revision,payload FROM meetings ORDER BY id").fetchall()
        kind = "application/json"
        if path == "/api/version":
            body = json.dumps([[r[0],r[1]] for r in rows])
        else:
            events = json.dumps([json.loads(r[2]) for r in rows])
            body = events
            if path == "/client-data.js":
                kind = "text/javascript"
                body = (WEB / "client-data.js").read_text()
                # Bind the revision to the exact data rendered by this page.
                if rows:
                    body += "\nwindow.WORKBENCH.conversationEvents=" + events + ";"
                body += "\nwindow.meetingVersion=" + json.dumps([[r[0],r[1]] for r in rows]) + ";"
        data = body.encode()
        self.send_response(200)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    serve = commands.add_parser("serve")
    serve.add_argument("--port", type=int, default=8765)
    serve.add_argument("--demo", action="store_true", help="Enable fictional browser controls in an isolated demo database")
    commands.add_parser("ingest").add_argument("file", help="JSON file or - for stdin")
    args = parser.parse_args()
    if args.action == "serve":
        if args.demo:
            DATABASE = "demo.sqlite3"
        with ThreadingHTTPServer(("127.0.0.1", args.port), partial(Handler, directory=str(WEB))) as server:
            server.demo_mode = args.demo
            server.demo_token = secrets.token_urlsafe(32)
            route = "/demo" if args.demo else ""
            print(f"Open http://127.0.0.1:{server.server_port}{route}", flush=True)
            server.serve_forever()
    else:
        try:
            raw = sys.stdin.read() if args.file == "-" else Path(args.file).read_text()
            print(ingest(json.loads(raw)))
        except (ValueError, OSError, sqlite3.Error) as exc:
            parser.exit(1, f"{exc}\n")
