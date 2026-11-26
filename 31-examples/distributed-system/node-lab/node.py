"""Private synthetic HTTP nodes for exercising delivery and saga boundaries."""

from contextlib import closing
from http.server import BaseHTTPRequestHandler, HTTPServer
import hmac
import json
import os
import ssl
from pathlib import Path
import sys

sys.path.insert(0, "/examples/distributed-system")
from order_saga import Phase, advance
import sqlite3


ROLE = sys.argv[1]
DB = Path("/state") / "node.db"
STOCK_TOKEN = os.environ["SAGA_LAB_STOCK_TOKEN"] if ROLE == "stock" else None
if ROLE == "stock" and not STOCK_TOKEN:
    raise RuntimeError("Missing synthetic Stock credential")


def handle(db, path, data, authorization):
    if path == "/state":
        if ROLE == "order":
            return 200, {
                "phase": db.execute("SELECT phase FROM state").fetchone()[0],
                "pending": [row[0] for row in db.execute("SELECT command FROM outbox")],
            }
        return 200, {"effects": [row[0] for row in db.execute("SELECT id FROM effects ORDER BY id")]}
    if ROLE == "order" and path == "/event":
        current = Phase[db.execute("SELECT phase FROM state").fetchone()[0]]
        event = data["event"]
        if event == "stock_released" and data.get("ack") != "release_stock":
            return 409, {}
        phase, command = advance(current, event)
        db.execute("UPDATE state SET phase=?", (phase.name,))
        if command:
            db.execute("INSERT INTO outbox VALUES (?)", (command,))
        if phase != current and data.get("ack"):
            db.execute("DELETE FROM outbox WHERE command=?", (data["ack"],))
        return 200, {"phase": phase.name}
    if ROLE == "stock" and path == "/release":
        if not hmac.compare_digest(authorization.encode(), f"Bearer {STOCK_TOKEN}".encode()):
            return 401, {}
        order_id = data.get("id")
        if not isinstance(order_id, str) or not order_id:
            return 400, {}
        try:
            grant = db.execute(
                "SELECT 1 FROM release_grants WHERE controller=? AND order_id=?",
                ("order-controller", order_id),
            ).fetchone()
        except sqlite3.Error:
            return 503, {}
        if grant is None:
            return 403, {}
        if data.get("step_id") != f"{order_id}:release-stock":
            return 400, {}
        db.execute("DELETE FROM effects WHERE id=?", (order_id,))
        return 200, {}
    if ROLE == "provider" and path == "/notify":
        inserted = db.execute("INSERT OR IGNORE INTO effects VALUES (?)", (data["id"],)).rowcount
        return (503 if inserted else 200), {}
    return 404, {}


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 4096:
                raise ValueError("Invalid body length")
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict):
                raise ValueError("Expected an object")
        except ValueError:
            status, result = 400, {}
        else:
            with closing(sqlite3.connect(DB)) as db, db:
                db.execute("BEGIN IMMEDIATE")
                status, result = handle(db, self.path, data, self.headers.get("Authorization", ""))
        payload = json.dumps(result).encode()
        self.send_response(status)
        if status == 401:
            self.send_header("WWW-Authenticate", "Bearer")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


with closing(sqlite3.connect(DB)) as db, db:
    if ROLE == "order":
        db.execute("CREATE TABLE IF NOT EXISTS state (phase TEXT NOT NULL)")
        db.execute("CREATE TABLE IF NOT EXISTS outbox (command TEXT PRIMARY KEY)")
        if db.execute("SELECT count(*) FROM state").fetchone()[0] == 0:
            db.execute("INSERT INTO state VALUES ('WAITING_FOR_STOCK')")
    elif not db.execute("SELECT name FROM sqlite_master WHERE name='effects'").fetchone():
        db.execute("CREATE TABLE effects (id TEXT PRIMARY KEY)")
        if ROLE == "stock":
            db.executemany("INSERT INTO effects VALUES (?)", [("order-1",), ("order-2",)])
            db.execute("CREATE TABLE release_grants (controller TEXT, order_id TEXT, PRIMARY KEY(controller, order_id))")
            db.execute("INSERT INTO release_grants VALUES ('order-controller', 'order-1')")
with HTTPServer(("0.0.0.0", 8080), Handler) as server:
    if ROLE == "stock":
        tls = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        tls.minimum_version = ssl.TLSVersion.TLSv1_2
        tls.load_cert_chain("/stock.pem", "/stock.key")
        server.socket = tls.wrap_socket(server.socket, server_side=True)
    server.serve_forever()
