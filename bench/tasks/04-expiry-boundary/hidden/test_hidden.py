from shrinkly.store import LinkStore

def test_a_link_stops_working_exactly_when_its_ttl_ends():
    store = LinkStore()
    link = store.create("https://example.com/promo", ttl_seconds=60, now=0)
    assert store.resolve(link.code, now=59.9) == "https://example.com/promo"
    assert store.resolve(link.code, now=60) is None
