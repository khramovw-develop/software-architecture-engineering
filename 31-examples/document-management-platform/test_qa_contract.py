import tempfile
import unittest
from contextlib import ExitStack
from pathlib import Path

from qa_stand import initialize
from run_qa import counts, request, start


class QaHttpContractTest(unittest.TestCase):
    def test_version_submission_preserves_effect_across_retry(self):
        with tempfile.TemporaryDirectory() as directory, ExitStack() as stack:
            root = Path(directory)
            initialize(root)
            api = start(stack, "api", root)
            url = f"http://127.0.0.1:{int(api.stdout.readline())}"
            revision = {"id": 1, "title": "Initial"}
            self.assertEqual(request(url, "/versions", data=revision)[0], 201)
            self.assertEqual(request(url, "/versions", data=revision)[0], 200)
            self.assertEqual(request(url, "/versions", data={"id": 1, "title": "Conflict"})[0], 409)
            self.assertEqual(counts(root), (1, 1, 0))
