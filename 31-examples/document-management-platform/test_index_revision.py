import unittest

from index_revision import IndexEntry, apply_revision


class IndexRevisionTest(unittest.TestCase):
    def test_first_revision_and_update(self):
        first = IndexEntry(1, "Initial title")
        updated = IndexEntry(2, "Updated title")
        self.assertEqual(apply_revision(None, first), first)
        self.assertEqual(apply_revision(first, updated), updated)

    def test_deleted_document_is_not_restored_by_stale_delivery(self):
        deletion = IndexEntry(3, None)
        self.assertEqual(apply_revision(deletion, IndexEntry(2, "Old title")), deletion)

    def test_duplicate_delivery_is_idempotent(self):
        entry = IndexEntry(1, "Title")
        self.assertEqual(apply_revision(entry, entry), entry)

    def test_conflicting_duplicate_requires_investigation(self):
        with self.assertRaises(ValueError):
            apply_revision(IndexEntry(1, "Title"), IndexEntry(1, "Different title"))


if __name__ == "__main__":
    unittest.main()
