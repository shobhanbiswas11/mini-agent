# Short codes are numeric ids written in base62: 0-9, a-z, A-Z.
ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"


def encode(n: int) -> str:
    if not isinstance(n, int) or n < 0:
        raise ValueError(f"cannot encode {n}")
    if n == 0:
        return ALPHABET[0]
    out = ""
    while n > 0:
        out = ALPHABET[n % 62] + out
        n //= 62
    return out


def decode(code: str) -> int:
    if not code:
        raise ValueError("cannot decode an empty code")
    n = 0
    for ch in code:
        digit = ALPHABET.find(ch.lower())
        if digit == -1:
            raise ValueError(f"invalid character {ch!r} in code")
        n = n * 62 + digit
    return n
