import unittest
from secureflow_ci.engine.orchestrator import Scanner
class TestEngine(unittest.TestCase):
    def test_empty_scan(self): self.assertEqual(Scanner().scan([]).scanned_assets, 0)
