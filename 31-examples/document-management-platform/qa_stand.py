"""Loopback-only document API and restartable SQLite indexer for QA exercises."""

import argparse
import json
import math
import signal
import sqlite3
import time
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit


def connect(root, name):
    return sqlite3.connect(root / (name + ".db"), timeout=3)


def initialize(root):
    schemas = {
        "documents": """
            CREATE TABLE versions (id INTEGER PRIMARY KEY, title TEXT NOT NULL);
            CREATE TABLE outbox (id INTEGER PRIMARY KEY, title TEXT NOT NULL);
        """,
        "index": "CREATE TABLE hits (id INTEGER PRIMARY KEY, title TEXT NOT NULL);",
        "policy": """
            CREATE TABLE grants (principal TEXT NOT NULL, id INTEGER NOT NULL,
                                 PRIMARY KEY (principal, id));
            INSERT INTO grants VALUES ('alice', 0);
        """,
    }
    for name, schema in schemas.items():
        with closing(connect(root, name)) as db:
            db.execute("PRAGMA journal_mode=WAL")
            db.executescript(schema)


def index_forever(root, interrupt_after_commit=False, poll_seconds=0.02, measure=False):
    stopping = False
    idle_queries = batches = revisions = 0
    if measure:
        import resource

        def request_stop(*_):
            nonlocal stopping
            stopping = True

        signal.signal(signal.SIGTERM, request_stop)
        usage_start = resource.getrusage(resource.RUSAGE_SELF)
        cpu_start = time.process_time()
        wall_start = time.monotonic()
        print("metrics ready", flush=True)

    with closing(connect(root, "documents")) as documents, closing(connect(root, "index")) as index:
        while not stopping:
            batch = documents.execute("SELECT id,title FROM outbox ORDER BY id LIMIT 128").fetchall()
            if not batch:
                idle_queries += 1
                time.sleep(poll_seconds)
                continue
            with index:
                index.executemany("INSERT OR IGNORE INTO hits VALUES (?,?)", batch)
            if interrupt_after_commit:
                print("projection committed before acknowledgement", flush=True)
                time.sleep(3600)
            with documents:
                documents.executemany("DELETE FROM outbox WHERE id=?", ((row[0],) for row in batch))

            batches += 1
            revisions += len(batch)
    if measure:
        usage = resource.getrusage(resource.RUSAGE_SELF)
        print(json.dumps({"cpu_seconds": round(time.process_time() - cpu_start, 6),
                          "wall_seconds": round(time.monotonic() - wall_start, 6),
                          "empty_queries": idle_queries, "batches": batches,
                          "revisions": revisions, "peak_rss_native": usage.ru_maxrss,
                          "input_blocks": usage.ru_inblock - usage_start.ru_inblock,
                          "output_blocks": usage.ru_oublock - usage_start.ru_oublock}), flush=True)


class LocalServer(ThreadingHTTPServer):
    request_queue_size = 128


def serve(root):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def send_json(self, status, body):
            encoded = json.dumps(body).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(encoded)

        def do_POST(self):
            if self.path != "/versions":
                self.send_json(404, {})
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if not 0 < length <= 4096:
                    raise ValueError("Invalid length")
                data = json.loads(self.rfile.read(length))
                id_, title = data["id"], data["title"]
                if type(id_) is not int or not 0 <= id_ < 2**63 or not isinstance(title, str):
                    raise ValueError("Invalid document")
            except (TypeError, KeyError, ValueError):
                self.send_json(400, {})
                return
            try:
                with closing(connect(root, "documents")) as db, db:
                    inserted = db.execute(
                        "INSERT OR IGNORE INTO versions VALUES (?,?)", (id_, title)
                    ).rowcount
                    if inserted:
                        db.execute("INSERT INTO outbox VALUES (?,?)", (id_, title))
                    else:
                        existing = db.execute("SELECT title FROM versions WHERE id=?", (id_,)).fetchone()
                        if existing != (title,):
                            raise sqlite3.IntegrityError("Conflicting content for ID")
                self.send_json(201 if inserted else 200, {"committed_at": time.monotonic()})
            except sqlite3.IntegrityError:
                self.send_json(409, {})
            except sqlite3.Error:
                self.send_json(503, {})

        def do_GET(self):
            target = urlsplit(self.path)
            if target.path != "/search":
                self.send_json(404, {})
                return
            principal = self.headers.get("X-QA-Principal")
            if principal not in {"load", "alice", "bob"}:
                self.send_json(403, {})
                return
            try:
                id_ = int(parse_qs(target.query)["id"][0])
                if not 0 <= id_ < 2**63:
                    raise ValueError("Invalid ID")
            except (KeyError, ValueError):
                self.send_json(400, {})
                return
            try:
                with closing(connect(root, "index")) as index:
                    hit = index.execute("SELECT title FROM hits WHERE id=?", (id_,)).fetchone()
                with closing(connect(root, "policy")) as policy:
                    grant = policy.execute(
                        "SELECT 1 FROM grants WHERE principal=? AND id IN (?,-1)", (principal, id_)
                    ).fetchone()
            except sqlite3.Error:
                self.send_json(503, {})
                return
            results = [{"id": id_, "title": hit[0], "snippet": hit[0][:40]}] if hit and grant else []
            self.send_json(200, {"results": results, "count": len(results)})

    with LocalServer(("127.0.0.1", 0), Handler) as server:
        print(server.server_port, flush=True)
        server.serve_forever()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["init", "api", "indexer", "pause-after-commit"])
    parser.add_argument("root", type=Path)
    parser.add_argument("--poll-seconds", type=float, default=0.02)
    parser.add_argument("--measure", action="store_true")
    args = parser.parse_args()
    if args.measure and args.mode != "indexer":
        parser.error("metrics are available only in indexer mode")
    if not math.isfinite(args.poll_seconds) or args.poll_seconds <= 0:
        parser.error("poll interval must be finite and positive")
    if args.mode == "init":
        initialize(args.root)
    elif args.mode == "api":
        serve(args.root)
    else:
        index_forever(args.root, args.mode == "pause-after-commit", args.poll_seconds, args.measure)
