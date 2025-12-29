from app.discount import apply_discount


def test_apply_discount_vip():
    assert apply_discount(100.0, "vip") == 80.0


def test_apply_discount_staff():
    assert apply_discount(200.0, "staff") == 100.0


def test_apply_discount_normal():
    assert apply_discount(50.0, "regular") == 50.0


def test_apply_discount_edge_cases():
    # zero and negative prices should be handled mathematically
    assert apply_discount(0.0, "vip") == 0.0
    assert apply_discount(-20.0, "staff") == -10.0
