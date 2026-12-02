from urllib.parse import urlsplit, urlunsplit

ALLOWED_SCHEMES = {"http", "https"}
DEFAULT_PORTS = {"http": 80, "https": 443}


def is_valid_url(raw: str) -> bool:
    try:
        parts = urlsplit(raw)
        parts.port  # raises on a bad port
    except ValueError:
        return False
    return parts.scheme in ALLOWED_SCHEMES and bool(parts.hostname)


# Two URLs that point to the same page should normalize to the same string,
# so the same link isn't stored twice.
def normalize_url(raw: str) -> str:
    if not is_valid_url(raw):
        raise ValueError(f"invalid url: {raw}")
    parts = urlsplit(raw)
    netloc = parts.hostname
    if parts.port is not None and parts.port != DEFAULT_PORTS[parts.scheme]:
        netloc += f":{parts.port}"
    path = parts.path or "/"
    out = urlunsplit((parts.scheme, netloc, path, parts.query, ""))  # "" drops the #fragment
    if path == "/" and parts.query == "":
        out = out[:-1]
    return out
