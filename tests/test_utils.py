import unittest
from datetime import datetime
from app.utils import utc_now_iso, normalize_email


class TestUtils(unittest.TestCase):

    def test_utc_now_iso_format(self):
        s = utc_now_iso()
        # should be parseable by fromisoformat
        parsed = datetime.fromisoformat(s)
        self.assertIsInstance(parsed, datetime)

    def test_normalize_email(self):
        self.assertEqual(normalize_email("  Foo@Bar.COM \n"), "foo@bar.com")
