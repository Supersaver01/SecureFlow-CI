import unittest
from secureflow_ci.config import load_config
class TestConfig(unittest.TestCase):
    def test_defaults(self): self.assertEqual(load_config().log_level, "INFO")
