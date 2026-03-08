import unittest
from secureflow_ci.models.asset import Asset
from secureflow_ci.rules.rule_09 import Rule09
class TestRule09(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'dependency_scanning': False}); self.assertIsNotNone(Rule09().evaluate(asset))
