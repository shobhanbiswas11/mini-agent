import pytest

from shrinkly.store import LinkStore


def test_creates_and_resolves_a_link():
    store = LinkStore()
    link = store.create("https://example.com/docs", now=0)
    assert store.resolve(link.code, now=1) == "https://example.com/docs"


def test_same_url_gives_the_same_link():
    store = LinkStore()
    a = store.create("https://example.com/", now=0)
    b = store.create("https://example.com", now=0)
    assert a.code == b.code


def test_custom_slugs():
    store = LinkStore()
    store.create("https://example.com/sale", slug="black-friday", now=0)
    assert store.resolve("black-friday", now=1) == "https://example.com/sale"
    with pytest.raises(ValueError, match="already taken"):
        store.create("https://other.example", slug="black-friday")


def test_unknown_codes_resolve_to_none():
    assert LinkStore().resolve("zzz", now=0) is None
