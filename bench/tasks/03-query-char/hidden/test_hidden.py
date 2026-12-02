from shrinkly.url import normalize_url

def test_query_strings_on_the_root_path_are_kept():
    assert normalize_url("https://example.com/?ref=newsletter") == "https://example.com/?ref=newsletter"
    assert normalize_url("https://example.com/") == "https://example.com"
    assert normalize_url("https://example.com/docs?a=1") == "https://example.com/docs?a=1"
