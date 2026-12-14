import os
import unittest
from main import get_health_status


class TestMain(unittest.TestCase):
    def test_health_with_env_token(self):
        os.environ["API_TOKEN"] = "test-token"
        code, _ = get_health_status()
        self.assertEqual(code, 200)


if __name__ == "__main__":
    unittest.main()
