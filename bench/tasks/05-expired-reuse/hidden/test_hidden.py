from shrinkly.store import LinkStore

def test_shortening_an_expired_url_again_gives_a_working_link():
    store = LinkStore()
    first = store.create("https://example.com/a", ttl_seconds=10, now=0)
    second = store.create("https://example.com/a", ttl_seconds=10, now=20)
    assert second.code != first.code
    assert store.resolve(second.code, now=21) == "https://example.com/a"
    again = store.create("https://example.com/a", now=22)
    assert again.code == second.code
