from app.permissions import has_permission


def test_admin_has_all_permissions():
    assert has_permission("admin", "read") is True
    assert has_permission("admin", "write") is True


def test_user_can_read_but_not_write():
    assert has_permission("user", "read") is True
    assert has_permission("user", "write") is False


def test_unknown_role_denied():
    assert has_permission("guest", "read") is False
    assert has_permission("", "read") is False
