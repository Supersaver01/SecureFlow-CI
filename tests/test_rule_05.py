import unittest
from secureflow_ci.models.asset import Asset
from secureflow_ci.rules.rule_05 import Rule05
class TestRule05(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'secrets_in_logs': True}); self.assertIsNotNone(Rule05().evaluate(asset))
