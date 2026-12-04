import unittest
from core import scan_diff

class TestSecretPrecommit(unittest.TestCase):
    def test_catches_db_password(self):
        r = scan_diff("+ url = 'postgres://user:hunter2@10.0.0.1/db'")
        self.assertFalse(r["clean"])
        self.assertEqual(r["findings"][0]["rule"], "Database URL Password")

if __name__ == "__main__":
    unittest.main()
