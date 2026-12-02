from shrinkly.stats import top_links
from shrinkly.store import LinkStore


def test_counts_one_click_per_resolve():
    store = LinkStore()
    a = store.create("https://a.example", now=0)
    store.resolve(a.code, now=1)
    store.resolve(a.code, now=2)
    store.resolve(a.code, now=3)
    assert top_links(store.clicks, 1) == [(a.code, 3)]


def test_top_links_are_most_clicked_first():
    store = LinkStore()
    a = store.create("https://a.example", now=0)
    b = store.create("https://b.example", now=0)
    store.resolve(a.code, now=1)
    store.resolve(b.code, now=1)
    store.resolve(b.code, now=2)
    assert [code for code, _ in top_links(store.clicks, 2)] == [b.code, a.code]
