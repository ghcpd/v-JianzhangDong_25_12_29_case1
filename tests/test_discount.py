import pytest
from app.discount import apply_discount


def test_apply_discount_vip():
    assert apply_discount(100.0, "vip") == 80.0


def test_apply_discount_staff():
    assert apply_discount(200.0, "staff") == 100.0


def test_apply_discount_unknown_level_returns_same():
    assert apply_discount(50.0, "guest") == 50.0
