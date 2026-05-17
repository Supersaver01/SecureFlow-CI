import unittest
from secureflow_ci.models.asset import Asset
from secureflow_ci.rules.rule_04 import Rule04
class TestRule04(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'third_party_actions_unpinned': True}); self.assertIsNotNone(Rule04().evaluate(asset))
