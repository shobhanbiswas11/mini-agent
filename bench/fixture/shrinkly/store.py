import time
from dataclasses import dataclass

from shrinkly.base62 import decode, encode
from shrinkly.slug import validate_slug
from shrinkly.stats import record_click
from shrinkly.url import normalize_url


@dataclass
class Link:
    id: int
    code: str
    url: str
    created_at: float  # seconds since epoch
    ttl_seconds: int | None  # None = never expires


class LinkStore:
    def __init__(self):
        self.by_id: dict[int, Link] = {}
        self.by_slug: dict[str, Link] = {}
        self.by_url: dict[str, Link] = {}
        self.next_id = 1
        self.clicks: dict[str, int] = {}

    def create(self, raw_url: str, slug: str | None = None, ttl_seconds: int | None = None, now: float | None = None) -> Link:
        url = normalize_url(raw_url)
        now = time.time() if now is None else now
        if slug is not None:
            problem = validate_slug(slug)
            if problem:
                raise ValueError(problem)
            if slug in self.by_slug:
                raise ValueError(f'slug "{slug}" is already taken')
        else:
            existing = self.by_url.get(url)
            if existing and not is_expired(existing, now):
                return existing
        link_id = self.next_id
        self.next_id += 1
        link = Link(link_id, slug or encode(link_id), url, now, ttl_seconds)
        self.by_id[link_id] = link
        if slug is not None:
            self.by_slug[slug] = link
        else:
            self.by_url[url] = link
        return link

    def resolve(self, code: str, now: float | None = None) -> str | None:
        """Returns the target URL and counts a click, or None if the code is unknown or expired."""
        now = time.time() if now is None else now
        link = self._find(code)
        if link is None or is_expired(link, now):
            return None
        record_click(self.clicks, link.code)
        return link.url

    def _find(self, code: str) -> Link | None:
        if code in self.by_slug:
            return self.by_slug[code]
        try:
            return self.by_id.get(decode(code))
        except ValueError:
            return None


# A link with a ttl stops working once ttl_seconds have passed since it was created.
def is_expired(link: Link, now: float) -> bool:
    if link.ttl_seconds is None:
        return False
    return now >= link.created_at + link.ttl_seconds
