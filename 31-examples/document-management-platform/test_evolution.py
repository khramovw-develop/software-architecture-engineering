"""Exercise durability boundaries of the document-indexing example."""

import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from index_revision import IndexEntry, apply_revision


class IndexEvolutionTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.documents_path = Path(directory.name) / "documents.db"
        self.index_path = Path(directory.name) / "index.db"
        with closing(sqlite3.connect(self.documents_path)) as documents:
            documents.executescript("""
                CREATE TABLE document (id TEXT PRIMARY KEY, revision INTEGER NOT NULL);
                CREATE TABLE outbox (
                    document_id TEXT NOT NULL, revision INTEGER NOT NULL, title TEXT,
                    PRIMARY KEY (document_id, revision)
                );
                INSERT INTO document VALUES ('doc', 0);
            """)
        with closing(sqlite3.connect(self.index_path)) as index:
            index.execute("""
                CREATE TABLE projection (
                    document_id TEXT PRIMARY KEY, revision INTEGER NOT NULL, title TEXT
                )
            """)

    def save_revision(self, expected_revision, title, *, fail_before_outbox=False):
        with closing(sqlite3.connect(self.documents_path)) as documents, documents:
            changed = documents.execute(
                "UPDATE document SET revision = revision + 1 WHERE id = ? AND revision = ?",
                ("doc", expected_revision),
            ).rowcount
            if changed != 1:
                raise ValueError("Stale revision")
            if fail_before_outbox:
                raise RuntimeError("Interrupted before outbox write")
            documents.execute(
                "INSERT INTO outbox VALUES (?, ?, ?)", ("doc", expected_revision + 1, title)
            )

    def pending(self):
        with closing(sqlite3.connect(self.documents_path)) as documents:
            return documents.execute(
                "SELECT document_id, revision, title FROM outbox ORDER BY revision"
            ).fetchall()

    def deliver(self, message, *, acknowledge=True):
        document_id, revision, title = message
        with closing(sqlite3.connect(self.index_path)) as index, index:
            index.execute("BEGIN IMMEDIATE")
            row = index.execute(
                "SELECT revision, title FROM projection WHERE document_id = ?", (document_id,)
            ).fetchone()
            current = IndexEntry(*row) if row is not None else None
            next_entry = apply_revision(current, IndexEntry(revision, title))
            index.execute(
                """INSERT INTO projection VALUES (?, ?, ?)
                   ON CONFLICT(document_id) DO UPDATE
                   SET revision = excluded.revision, title = excluded.title""",
                (document_id, next_entry.revision, next_entry.title),
            )
        if acknowledge:
            with closing(sqlite3.connect(self.documents_path)) as documents, documents:
                documents.execute(
                    "DELETE FROM outbox WHERE document_id = ? AND revision = ?",
                    (document_id, revision),
                )

    def projection(self):
        with closing(sqlite3.connect(self.index_path)) as index:
            return index.execute(
                "SELECT revision, title FROM projection WHERE document_id = ?", ("doc",)
            ).fetchone()

    def test_failure_between_local_writes_rolls_back_revision_and_outbox(self):
        with self.assertRaisesRegex(RuntimeError, "Interrupted"):
            self.save_revision(0, "First", fail_before_outbox=True)
        self.assertEqual(self.pending(), [])
        self.save_revision(0, "First")
        self.assertEqual(self.pending(), [("doc", 1, "First")])

    def test_second_writer_with_same_expected_revision_cannot_overwrite(self):
        self.save_revision(0, "First")
        with self.assertRaisesRegex(ValueError, "Stale"):
            self.save_revision(0, "Second")
        self.assertEqual(self.pending(), [("doc", 1, "First")])

    def test_redelivery_after_projection_commit_before_acknowledgement(self):
        self.save_revision(0, "First")
        message, = self.pending()
        self.deliver(message, acknowledge=False)
        self.assertEqual(self.projection(), (1, "First"))
        self.assertEqual(self.pending(), [message])
        self.deliver(self.pending()[0])
        self.assertEqual(self.pending(), [])
        self.assertEqual(self.projection(), (1, "First"))

    def test_reordered_delivery_does_not_restore_removed_document(self):
        self.save_revision(0, "First")
        self.save_revision(1, None)
        first, deletion = self.pending()
        self.deliver(deletion)
        self.deliver(first)
        self.assertEqual(self.pending(), [])
        self.assertEqual(self.projection(), (2, None))
