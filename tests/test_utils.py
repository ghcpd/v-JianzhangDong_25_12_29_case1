import unittest
from app.utils import utc_now_iso, normalize_email

class TestUtils(unittest.TestCase):

    def test_utc_now_iso(self):
        result = utc_now_iso()
        self.assertIsInstance(result, str)
        self.assertIn('T', result)  # ISO format has T

    def test_normalize_email(self):
        self.assertEqual(normalize_email("  TEST@EXAMPLE.COM  "), "test@example.com")
        self.assertEqual(normalize_email("user@domain.org"), "user@domain.org")