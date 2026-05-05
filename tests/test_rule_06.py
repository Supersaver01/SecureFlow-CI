import unittest
from secureflow_ci.models.asset import Asset
from secureflow_ci.rules.rule_06 import Rule06
class TestRule06(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'deployment_approval': False}); self.assertIsNotNone(Rule06().evaluate(asset))
