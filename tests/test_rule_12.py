import unittest
from secureflow_ci.models.asset import Asset
from secureflow_ci.rules.rule_12 import Rule12
class TestRule12(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'secret_scanning': False}); self.assertIsNotNone(Rule12().evaluate(asset))
