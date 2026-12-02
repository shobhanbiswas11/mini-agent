# Custom slugs chosen by users, e.g. sho.rt/black-friday
import re

MIN_SLUG = 3
MAX_SLUG = 32
RESERVED = {"api", "admin", "login", "stats"}


def validate_slug(slug: str) -> str | None:
    """Returns a problem description, or None if the slug is fine."""
    if len(slug) < MIN_SLUG:
        return f"slug must be at least {MIN_SLUG} characters"
    if len(slug) > MAX_SLUG:
        return f"slug must be at most {MAX_SLUG} characters"
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
        return "slug may only use a-z, 0-9 and single dashes between words"
    if slug in RESERVED:
        return f'"{slug}" is reserved'
    return None
