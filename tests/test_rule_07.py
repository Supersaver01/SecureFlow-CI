import unittest
from secureflow_ci.models.asset import Asset
from secureflow_ci.rules.rule_07 import Rule07
class TestRule07(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'artifact_retention_days': 366}); self.assertIsNotNone(Rule07().evaluate(asset))
