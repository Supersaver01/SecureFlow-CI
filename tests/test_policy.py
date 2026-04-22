import unittest
from secureflow_ci.models.policy import Policy
class TestPolicy(unittest.TestCase):
    def test_default_policy(self): self.assertEqual(Policy().name,"baseline")
