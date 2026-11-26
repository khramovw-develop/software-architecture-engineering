"""Loopback acceptance tests for the five companion architecture examples."""

from concurrent.futures import ThreadPoolExecutor
from contextlib import closing, contextmanager
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import importlib.util
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
import threading
import unittest


EXAMPLES = Path(__file__).resolve().parents[1]


def load(folder, name):
    spec = importlib.util.spec_from_file_location(name, EXAMPLES / folder / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


filters = load("simple-crud", "saved_filters")
booking = load("modular-monolith", "booking")
budgeting = load("complex-domain", "budget")
delivery = load("integration-heavy", "delivery_policy")
saga = load("distributed-system", "order_saga")


@contextmanager
def serve(handler):
    class HttpHandler(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def do_POST(self):
            data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            status, value = handler(self.path, data)
            encoded = json.dumps(value).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(encoded)))
            self.end_headers()
            self.wfile.write(encoded)

    with ThreadingHTTPServer(("127.0.0.1", 0), HttpHandler) as server:
        thread = threading.Thread(target=server.serve_forever, args=(0.02,), daemon=True)
        thread.start()
        try:
            yield server.server_port
        finally:
            server.shutdown()
            thread.join()


def post(port, path, **data):
    with closing(HTTPConnection("127.0.0.1", port, timeout=5)) as client:
        client.request("POST", path, body=json.dumps(data))
        with client.getresponse() as response:
            return response.status, json.load(response)


class ApplicationFlows(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def db(self, name):
        return closing(sqlite3.connect(self.root / f"{name}.db", timeout=4))

    def test_crud_http_scopes_mutations_and_reads_to_owner(self):
        with self.db("filters") as db:
            filters.initialize(db)

        def api(path, data):
            # Fixture identity represents the principal supplied by a trusted adapter.
            owner, name = data["principal"], data["name"]
            with self.db("filters") as db:
                if path == "/create":
                    try:
                        filters.create_filter(db, owner, name, data["criteria"])
                    except sqlite3.IntegrityError:
                        return 409, {}
                    return 201, {}
                if path == "/delete":
                    filters.delete_filter(db, owner, name)
                    return 200, {}
                value = filters.read_filter(db, owner, name)
                return (200, value) if value is not None else (404, {})

        with serve(api) as port:
            self.assertEqual(post(port, "/create", principal="alice", name="recent", criteria={"days": 7})[0], 201)
            self.assertEqual(post(port, "/create", principal="alice", name="recent", criteria={"days": 3})[0], 409)
            self.assertEqual(post(port, "/read", principal="bob", name="recent"), (404, {}))
            self.assertEqual(post(port, "/delete", principal="bob", name="recent")[0], 200)
            self.assertEqual(post(port, "/read", principal="alice", name="recent"), (200, {"days": 7}))
            self.assertEqual(post(port, "/delete", principal="alice", name="recent")[0], 200)
            self.assertEqual(post(port, "/read", principal="alice", name="recent"), (404, {}))

    def test_modular_booking_http_keeps_booking_on_notification_failure(self):
        with self.db("booking") as db, db:
            booking.initialize(db)
            db.execute("INSERT INTO capacity VALUES ('pottery', 1)")

        def api(path, data):
            with self.db("booking") as db:
                reserved = booking.reserve(db, "pottery", data["customer"], data["operation"])
                return (201 if reserved else 409), {}

        with self.db("notifications") as db, db:
            db.execute("CREATE TABLE sent (operation TEXT PRIMARY KEY)")

        def deliver(operation, available):
            if not available:
                raise ConnectionError("Provider unavailable")
            with self.db("notifications") as db, db:
                db.execute("INSERT OR IGNORE INTO sent VALUES (?)", (operation,))
            with self.db("booking") as db, db:
                db.execute("DELETE FROM outbox WHERE operation_id=?", (operation,))

        with serve(api) as port, ThreadPoolExecutor(2) as clients:
            def reserve(customer):
                return post(port, "/reserve", customer=customer, operation=customer)[0]

            outcomes = list(clients.map(reserve, ["alice", "bob"]))
            self.assertEqual(sorted(outcomes), [201, 409])
            winner = ["alice", "bob"][outcomes.index(201)]
            with self.assertRaises(ConnectionError):
                deliver(winner, available=False)
            self.assertEqual(reserve(winner), 201)
            with self.db("booking") as db:
                self.assertEqual(db.execute("SELECT operation_id FROM outbox").fetchall(), [(winner,)])
            deliver(winner, available=True)
            deliver(winner, available=True)
            with self.db("booking") as db:
                self.assertEqual(db.execute("SELECT count(*) FROM reservation").fetchone(), (1,))
                self.assertEqual(db.execute("SELECT count(*) FROM outbox").fetchone(), (0,))
            with self.db("notifications") as db:
                self.assertEqual(db.execute("SELECT * FROM sent").fetchall(), [(winner,)])

    def test_budget_http_persists_invariant_and_operation_identity(self):
        with self.db("budgets") as db, db:
            db.executescript("""
                CREATE TABLE reservations (operation TEXT PRIMARY KEY, amount INTEGER);
                CREATE TABLE outbox (operation TEXT PRIMARY KEY);
            """)

        def api(path, data):
            with self.db("budgets") as db, db:
                db.execute("BEGIN IMMEDIATE")
                previous = tuple(
                    budgeting.Reservation(operation, budgeting.Money("NOK", amount))
                    for operation, amount in db.execute("SELECT operation,amount FROM reservations")
                )
                current = budgeting.Budget(budgeting.Money("NOK", 100), previous)
                try:
                    updated = current.reserve(data["operation"], budgeting.Money(data["currency"], data["amount"]))
                except ValueError:
                    return 409, {}
                if updated is not current:
                    db.execute("INSERT INTO reservations VALUES (?,?)", (data["operation"], data["amount"]))
                    db.execute("INSERT INTO outbox VALUES (?)", (data["operation"],))
                return (200 if updated is current else 201), {}

        with serve(api) as port, ThreadPoolExecutor(2) as clients:
            def reserve(operation):
                return post(port, "/reserve", operation=operation, currency="NOK", amount=70)[0]

            results = list(clients.map(reserve, ["a", "b"]))
            self.assertEqual(sorted(results), [201, 409])
            winner = ["a", "b"][results.index(201)]
            self.assertEqual(reserve(winner), 200)
            self.assertEqual(post(port, "/reserve", operation=winner, currency="EUR", amount=70)[0], 409)
        with self.db("budgets") as db:
            self.assertEqual(db.execute("SELECT sum(amount) FROM reservations").fetchone(), (70,))
            self.assertEqual(db.execute("SELECT operation FROM outbox").fetchall(), [(winner,)])

    def test_provider_unknown_outcome_retries_same_key_without_second_effect(self):
        with self.db("provider") as db, db:
            db.execute("CREATE TABLE effects (id TEXT PRIMARY KEY)")

        def provider(path, data):
            with self.db("provider") as db, db:
                first = db.execute("INSERT OR IGNORE INTO effects VALUES (?)", (data["operation"],)).rowcount
            return (503 if first else 200), {}

        with serve(provider) as port:
            status, _ = post(port, "/notify", operation="document-1")
            self.assertEqual(status, 503)
            self.assertEqual(
                delivery.next_step(delivery.Outcome.UNCERTAIN, can_retry=True, provider_honors_key=True),
                delivery.NextStep.RETRY,
            )
            status, _ = post(port, "/notify", operation="document-1")
            self.assertEqual(status, 200)
            self.assertEqual(
                delivery.next_step(delivery.Outcome.ACCEPTED, can_retry=True, provider_honors_key=True),
                delivery.NextStep.DONE,
            )
        with self.db("provider") as db:
            self.assertEqual(db.execute("SELECT * FROM effects").fetchall(), [("document-1",)])

    def test_saga_http_compensates_after_restart_and_repeat(self):
        with self.db("order") as db, db:
            db.executescript("""
                CREATE TABLE state (phase TEXT NOT NULL);
                INSERT INTO state VALUES ('WAITING_FOR_STOCK');
                CREATE TABLE outbox (command TEXT PRIMARY KEY);
            """)
        with self.db("stock") as db, db:
            db.execute("CREATE TABLE reserved (id TEXT PRIMARY KEY)")
            db.execute("INSERT INTO reserved VALUES ('order-1')")

        def order(path, data):
            with self.db("order") as db, db:
                db.execute("BEGIN IMMEDIATE")
                (name,) = db.execute("SELECT phase FROM state").fetchone()
                phase, command = saga.advance(saga.Phase[name], data["event"])
                db.execute("UPDATE state SET phase=?", (phase.name,))
                if command:
                    db.execute("INSERT INTO outbox VALUES (?)", (command,))
                if data.get("ack"):
                    db.execute("DELETE FROM outbox WHERE command=?", (data["ack"],))
                return 200, {"phase": phase.name}

        def stock(path, data):
            with self.db("stock") as db, db:
                db.execute("DELETE FROM reserved WHERE id=?", (data["id"],))
            return 200, {}

        with serve(order) as port:
            self.assertEqual(post(port, "/events", event="stock_reserved")[1]["phase"], "WAITING_FOR_DELIVERY")
            self.assertEqual(
                post(port, "/events", event="delivery_unavailable", ack="reserve_delivery")[1]["phase"],
                "RELEASING_STOCK",
            )

        with serve(order) as restarted, serve(stock) as stock_port:
            with self.db("order") as db:
                self.assertEqual(db.execute("SELECT command FROM outbox").fetchall(), [("release_stock",)])
            self.assertEqual(post(stock_port, "/release", id="order-1")[0], 200)
            # A lost acknowledgement makes the outbox deliver the operation again.
            self.assertEqual(post(stock_port, "/release", id="order-1")[0], 200)
            self.assertEqual(
                post(restarted, "/events", event="stock_released", ack="release_stock")[1]["phase"],
                "CANCELLED",
            )
        with self.db("stock") as db:
            self.assertEqual(db.execute("SELECT * FROM reserved").fetchall(), [])
        with self.db("order") as db:
            self.assertEqual(db.execute("SELECT * FROM outbox").fetchall(), [])
