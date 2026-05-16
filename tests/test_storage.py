import unittest
from secureflow_ci.storage.sqlite_store import SQLiteFindingStore
class TestStorage(unittest.TestCase):
    def test_empty_store(self):
        store=SQLiteFindingStore(); self.assertEqual(store.count(),0); store.close()
