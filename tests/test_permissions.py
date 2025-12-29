import unittest
from app.permissions import has_permission


class TestPermissions(unittest.TestCase):

    def test_admin_all_permissions(self):
        """Test that admin users have all permissions."""
        self.assertTrue(has_permission("admin", "read"))
        self.assertTrue(has_permission("admin", "write"))
        self.assertTrue(has_permission("admin", "delete"))
        self.assertTrue(has_permission("admin", "any_action"))

    def test_user_read_permission(self):
        """Test that regular users can only read."""
        self.assertTrue(has_permission("user", "read"))

    def test_user_no_write_permission(self):
        """Test that regular users cannot write."""
        self.assertFalse(has_permission("user", "write"))

    def test_user_no_delete_permission(self):
        """Test that regular users cannot delete."""
        self.assertFalse(has_permission("user", "delete"))

    def test_user_no_other_permissions(self):
        """Test that regular users have no other permissions."""
        self.assertFalse(has_permission("user", "any_action"))

    def test_guest_no_permissions(self):
        """Test that guests have no permissions."""
        self.assertFalse(has_permission("guest", "read"))
        self.assertFalse(has_permission("guest", "write"))
        self.assertFalse(has_permission("guest", "delete"))

    def test_unknown_role(self):
        """Test unknown role has no permissions."""
        self.assertFalse(has_permission("unknown", "read"))

    def test_empty_role(self):
        """Test empty role has no permissions."""
        self.assertFalse(has_permission("", "read"))

    def test_empty_action(self):
        """Test with empty action."""
        self.assertFalse(has_permission("user", ""))


if __name__ == "__main__":
    unittest.main()
