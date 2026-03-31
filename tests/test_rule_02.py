import unittest
from secureflow_ci.models.asset import Asset
from secureflow_ci.rules.rule_02 import Rule02
class TestRule02(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'required_reviews': 0}); self.assertIsNotNone(Rule02().evaluate(asset))
