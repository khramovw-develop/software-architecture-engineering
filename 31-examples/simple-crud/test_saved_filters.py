import sqlite3
import unittest

from saved_filters import create_filter, delete_filter, initialize, read_filter


class SavedFiltersTest(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        initialize(self.db)

    def test_users_can_reuse_names_without_sharing_filters(self):
        create_filter(self.db, "alice", "recent", {"days": 7})
        self.assertIsNone(read_filter(self.db, "bob", "recent"))
        delete_filter(self.db, "bob", "recent")
        create_filter(self.db, "bob", "recent", {"days": 3})
        self.assertEqual(read_filter(self.db, "alice", "recent"), {"days": 7})
        self.assertEqual(read_filter(self.db, "bob", "recent"), {"days": 3})

    def test_duplicate_create_preserves_first_value(self):
        create_filter(self.db, "alice", "recent", {"days": 7})
        with self.assertRaises(sqlite3.IntegrityError):
            create_filter(self.db, "alice", "recent", {"days": 1})
        self.assertEqual(read_filter(self.db, "alice", "recent"), {"days": 7})

    def test_delete_can_be_repeated(self):
        create_filter(self.db, "alice", "recent", {"days": 7})
        delete_filter(self.db, "alice", "recent")
        delete_filter(self.db, "alice", "recent")
        self.assertIsNone(read_filter(self.db, "alice", "recent"))
