import unittest
from secureflow_ci.models.asset import Asset
from secureflow_ci.rules.rule_10 import Rule10
class TestRule10(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'runner_persistent': True}); self.assertIsNotNone(Rule10().evaluate(asset))
