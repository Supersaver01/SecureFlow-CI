import unittest
from secureflow_ci.models.asset import Asset
from secureflow_ci.rules.rule_08 import Rule08
class TestRule08(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'code_scanning': False}); self.assertIsNotNone(Rule08().evaluate(asset))
