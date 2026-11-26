import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from quality_model import SearchHit, authorized_results, simulate_queue


class QueueScenarioTest(unittest.TestCase):
    def test_steady_arrivals_have_no_backlog(self):
        run = simulate_queue(20, 60, 0, 1800)
        self.assertEqual((run.completed, run.backlog), (36_000, 0))
        self.assertEqual(run.within_60_seconds, 36_000)

    def test_recovery_capacity_boundary(self):
        recovered = simulate_queue(20, 60, 600, 900)
        slower = simulate_queue(20, 59, 600, 900)
        self.assertEqual((recovered.cleared_after_seconds, recovered.backlog), (300, 0))
        self.assertEqual((slower.cleared_after_seconds, slower.backlog), (None, 300))

    def test_overload_keeps_unfinished_work_visible(self):
        run = simulate_queue(20, 19, 0, 900)
        self.assertEqual(run.completed + run.backlog, 18_000)
        self.assertEqual(run.backlog, 900)


class AuthorizationTest(unittest.TestCase):
    def test_current_policy_hides_stale_hit_after_revocation(self):
        hits = [SearchHit("doc", "Private title", "Private snippet")]
        access = {"doc"}
        self.assertEqual(authorized_results(hits, access.__contains__), hits)
        access.clear()
        self.assertEqual(authorized_results(hits, access.__contains__), [])

    def test_candidates_outside_scope_are_omitted(self):
        allowed = SearchHit("one", "Allowed", "Allowed excerpt")
        other = SearchHit("two", "Other tenant", "Other excerpt")
        self.assertEqual(authorized_results([allowed, other], {"one"}.__contains__), [allowed])

    def test_policy_failure_prevents_partial_response(self):
        def policy(document_id):
            if document_id == "two":
                raise ConnectionError("Policy unavailable")
            return True

        hits = [SearchHit("one", "Allowed", "Allowed excerpt"), SearchHit("two", "Unknown", "Unknown excerpt")]
        with self.assertRaises(ConnectionError):
            authorized_results(hits, policy)


class RestoreTest(unittest.TestCase):
    def test_file_snapshot_contains_consistent_revision_and_pending_record(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source_path = root / "source.db"
            snapshot_path = root / "snapshot.db"
            restore_path = root / "restored.db"
            with closing(sqlite3.connect(source_path)) as source:
                source.executescript("""
                    CREATE TABLE revision (id INTEGER PRIMARY KEY);
                    CREATE TABLE outbox (revision_id INTEGER PRIMARY KEY);
                    INSERT INTO revision VALUES (1);
                    INSERT INTO outbox VALUES (1);
                """)
                with closing(sqlite3.connect(snapshot_path)) as snapshot:
                    source.backup(snapshot)
                with source:
                    source.execute("INSERT INTO revision VALUES (2)")
                    source.execute("INSERT INTO outbox VALUES (2)")
            with closing(sqlite3.connect(snapshot_path)) as snapshot, closing(sqlite3.connect(restore_path)) as restored:
                snapshot.backup(restored)
                self.assertEqual(restored.execute("PRAGMA integrity_check").fetchall(), [("ok",)])
                self.assertEqual(restored.execute("SELECT id FROM revision").fetchall(), [(1,)])
                self.assertEqual(restored.execute("SELECT revision_id FROM outbox").fetchall(), [(1,)])
