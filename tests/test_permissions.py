import unittest
from app.permissions import has_permission

class TestPermissions(unittest.TestCase):

    def test_admin_permission(self):
        self.assertTrue(has_permission("admin", "any"))

    def test_user_read_permission(self):
        self.assertTrue(has_permission("user", "read"))

    def test_user_write_permission(self):
        self.assertFalse(has_permission("user", "write"))

    def test_other_role_no_permission(self):
        self.assertFalse(has_permission("guest", "read"))