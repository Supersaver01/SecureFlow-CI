import unittest
from secureflow_ci.models.asset import Asset
from secureflow_ci.rules.rule_01 import Rule01
class TestRule01(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'branch_protection': False}); self.assertIsNotNone(Rule01().evaluate(asset))
