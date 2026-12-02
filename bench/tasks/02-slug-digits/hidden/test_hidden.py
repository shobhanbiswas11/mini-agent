from shrinkly.slug import validate_slug

def test_digits_are_allowed_after_a_dash():
    assert validate_slug("summer-sale-2026") is None
    assert validate_slug("v2-launch-3") is None
    assert validate_slug("double--dash") is not None
    assert validate_slug("-leading") is not None
