import unittest
from secureflow_ci.models.asset import Asset
from secureflow_ci.rules.rule_03 import Rule03
class TestRule03(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'workflow_permissions': 'write-all'}); self.assertIsNotNone(Rule03().evaluate(asset))
