import unittest
from app.permissions import has_permission


class TestPermissions(unittest.TestCase):

    def test_admin_all_actions(self):
        self.assertTrue(has_permission("admin", "read"))
        self.assertTrue(has_permission("admin", "write"))

    def test_user_read_allowed(self):
        self.assertTrue(has_permission("user", "read"))

    def test_user_write_denied(self):
        self.assertFalse(has_permission("user", "write"))

    def test_unknown_role_denied(self):
        self.assertFalse(has_permission("guest", "read"))
