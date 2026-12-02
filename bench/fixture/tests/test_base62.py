import pytest

from shrinkly.base62 import decode, encode


def test_encodes_small_numbers():
    assert encode(1) == "1"
    assert encode(61) == "Z"
    assert encode(62) == "10"


def test_decode_reverses_encode():
    for n in [1, 7, 61, 62, 3843, 3844, 1_000_000]:
        assert decode(encode(n)) == n


def test_rejects_bad_input():
    with pytest.raises(ValueError):
        encode(-1)
    with pytest.raises(ValueError):
        decode("ab_c")
