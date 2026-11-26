import sqlite3
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
from threading import Barrier

from booking import initialize, reserve


class BookingTest(unittest.TestCase):
    def test_only_one_concurrent_booking_and_confirmation(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "booking.db"
            with closing(sqlite3.connect(path)) as db, db:
                initialize(db)
                db.execute("INSERT INTO capacity VALUES ('pottery', 1)")
            started = Barrier(2)

            def customer(customer_id):
                with closing(sqlite3.connect(path)) as db:
                    started.wait(timeout=3)
                    return reserve(db, "pottery", customer_id, customer_id)

            with ThreadPoolExecutor(2) as pool:
                results = list(pool.map(customer, ["alice", "bob"]))
            self.assertEqual(sorted(results), [False, True])
            winner = ["alice", "bob"][results.index(True)]
            with closing(sqlite3.connect(path)) as db:
                self.assertTrue(reserve(db, "pottery", winner, winner))
                self.assertEqual(db.execute("SELECT remaining FROM capacity").fetchone(), (0,))
                self.assertEqual(
                    db.execute("SELECT * FROM outbox").fetchall(),
                    [(winner, "ReservationConfirmed")],
                )
