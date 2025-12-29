from datetime import datetime
from app.utils import utc_now_iso, normalize_email


def test_utc_now_iso_format():
    iso = utc_now_iso()
    # basic sanity check: parseable as ISO datetime
    parsed = datetime.fromisoformat(iso)
    assert isinstance(parsed, datetime)


def test_normalize_email():
    assert normalize_email("  ExAmPlE@Email.Com  ") == "example@email.com"
    assert normalize_email("USER@X.COM") == "user@x.com"
