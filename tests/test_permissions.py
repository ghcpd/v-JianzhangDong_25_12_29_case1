from app.permissions import has_permission


def test_admin_has_all_permissions():
    assert has_permission("admin", "read")
    assert has_permission("admin", "write")


def test_user_read_only():
    assert has_permission("user", "read")
    assert not has_permission("user", "write")


def test_unknown_role_denied():
    assert not has_permission("guest", "read")
    assert not has_permission("", "read")
