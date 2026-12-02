from shrinkly.slug import validate_slug


def test_accepts_good_slugs():
    assert validate_slug("black-friday") is None
    assert validate_slug("sale2026") is None


def test_rejects_bad_slugs():
    assert validate_slug("ab") is not None
    assert validate_slug("Has Space") is not None
    assert validate_slug("admin") is not None
