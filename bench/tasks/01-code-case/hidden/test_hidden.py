from shrinkly.base62 import decode, encode

def test_capital_letters_decode_to_their_own_value():
    assert decode("Z") == 61
    assert decode("z") == 35
    assert decode("aB") != decode("ab")
    for n in [36, 61, 100, 12345, 999999]:
        assert decode(encode(n)) == n
