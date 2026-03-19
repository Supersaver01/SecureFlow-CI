import unittest
from secureflow_ci.api.routes import health
class TestAPI(unittest.TestCase):
    def test_health(self): self.assertEqual(health()["status"], "ok")
