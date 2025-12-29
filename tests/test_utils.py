import unittest
from datetime import datetime
from app.utils import utc_now_iso, normalize_email


class TestUtcNowIso(unittest.TestCase):

    def test_utc_now_iso_format(self):
        """Test that utc_now_iso returns ISO format string."""
        result = utc_now_iso()
        self.assertIsInstance(result, str)
        # Check that it follows ISO format (contains T and optional timezone info)
        self.assertIn("T", result)

    def test_utc_now_iso_is_valid_iso(self):
        """Test that the returned string is a valid ISO format."""
        result = utc_now_iso()
        # Should be parseable as ISO format
        try:
            datetime.fromisoformat(result)
            valid = True
        except ValueError:
            valid = False
        self.assertTrue(valid)

    def test_utc_now_iso_recent(self):
        """Test that utc_now_iso returns a recent timestamp."""
        result = utc_now_iso()
        # Parse and check it's recent (within last minute)
        parsed = datetime.fromisoformat(result)
        now = datetime.utcnow()
        delta = (now - parsed).total_seconds()
        self.assertLess(delta, 60)  # Should be recent


class TestNormalizeEmail(unittest.TestCase):

    def test_normalize_lowercase(self):
        """Test that email is converted to lowercase."""
        result = normalize_email("Test@Example.com")
        self.assertEqual(result, "test@example.com")

    def test_normalize_strip_whitespace(self):
        """Test that whitespace is stripped."""
        result = normalize_email("  test@example.com  ")
        self.assertEqual(result, "test@example.com")

    def test_normalize_both_operations(self):
        """Test lowercase and strip together."""
        result = normalize_email("  JOHN@EXAMPLE.COM  ")
        self.assertEqual(result, "john@example.com")

    def test_normalize_no_change(self):
        """Test email that's already normalized."""
        result = normalize_email("user@example.com")
        self.assertEqual(result, "user@example.com")

    def test_normalize_empty_string(self):
        """Test with empty string."""
        result = normalize_email("")
        self.assertEqual(result, "")

    def test_normalize_whitespace_only(self):
        """Test with whitespace only."""
        result = normalize_email("   ")
        self.assertEqual(result, "")

    def test_normalize_mixed_case_with_spaces(self):
        """Test mixed case with multiple spaces."""
        result = normalize_email("  JoHn.DoE@ExAmPlE.CoM  ")
        self.assertEqual(result, "john.doe@example.com")


if __name__ == "__main__":
    unittest.main()
