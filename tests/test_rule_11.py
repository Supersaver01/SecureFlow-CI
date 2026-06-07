import unittest
from secureflow_ci.models.asset import Asset
from secureflow_ci.rules.rule_11 import Rule11
class TestRule11(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'provenance_required': False}); self.assertIsNotNone(Rule11().evaluate(asset))
