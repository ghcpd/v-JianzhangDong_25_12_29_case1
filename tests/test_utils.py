from datetime import datetime, timedelta
from app.utils import normalize_email, utc_now_iso


def test_normalize_email_strips_and_lowercases():
    assert normalize_email('  Foo@Example.COM  ') == 'foo@example.com'


def test_utc_now_iso_is_recent_and_isoformat():
    s = utc_now_iso()
    # should be ISO format and parseable
    dt = datetime.fromisoformat(s)
    assert isinstance(dt, datetime)
    # should be within a small delta of now (allow 5 seconds)
    assert datetime.utcnow() - dt < timedelta(seconds=5)
