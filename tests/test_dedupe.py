import unittest
from secureflow_ci.engine.dedupe import deduplicate
from secureflow_ci.models.finding import Finding
class TestDedupe(unittest.TestCase):
    def test_duplicate_rule_asset(self):
        f=Finding("R","low","t","d","a","a","e","r"); self.assertEqual(len(deduplicate([f,f])),1)
