import unittest
from app.discount import apply_discount


class TestDiscount(unittest.TestCase):

    def test_vip_discount(self):
        """Test that VIP users receive 20% discount."""
        result = apply_discount(100.0, "vip")
        self.assertEqual(result, 80.0)

    def test_staff_discount(self):
        """Test that staff users receive 50% discount."""
        result = apply_discount(100.0, "staff")
        self.assertEqual(result, 50.0)

    def test_no_discount(self):
        """Test that regular users receive no discount."""
        result = apply_discount(100.0, "regular")
        self.assertEqual(result, 100.0)

    def test_zero_price(self):
        """Test apply_discount with zero price."""
        result = apply_discount(0.0, "vip")
        self.assertEqual(result, 0.0)

    def test_large_price(self):
        """Test apply_discount with large price."""
        result = apply_discount(1000.0, "vip")
        self.assertEqual(result, 800.0)

    def test_empty_user_level(self):
        """Test apply_discount with empty user level."""
        result = apply_discount(100.0, "")
        self.assertEqual(result, 100.0)


if __name__ == "__main__":
    unittest.main()
