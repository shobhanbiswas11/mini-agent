from shrinkly.url import is_valid_url, normalize_url


def test_accepts_http_and_https():
    assert is_valid_url("https://example.com")
    assert is_valid_url("http://example.com/a?b=1")


def test_rejects_garbage_and_other_schemes():
    assert not is_valid_url("not a url")
    assert not is_valid_url("ftp://example.com")


def test_normalizes_default_ports_and_fragments():
    assert normalize_url("https://example.com:443/docs#intro") == "https://example.com/docs"
    assert normalize_url("https://example.com/") == "https://example.com"
