import unittest
from unittest.mock import Mock

from case01_triage import main


class BatchTest(unittest.TestCase):
    def test_requests(self):
        rows = list(main.build("test"))
        self.assertEqual(len({r["custom_id"] for r in rows}), 3)
        self.assertTrue(all(r["url"] == "/v1/responses" for r in rows))

    def test_retrieve_never_submits(self):
        client = Mock()
        client.batches.retrieve.return_value = Mock(output_file_id=None, error_file_id=None)
        main.run(client, "", "batch_123")
        client.batches.create.assert_not_called()
        client.files.create.assert_not_called()
