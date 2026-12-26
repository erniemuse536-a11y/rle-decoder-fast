from main import decode

assert decode(b"a3b2c1") == b"aaabbc"
assert decode(b"z1") == b"z"
assert decode(b"a10b12") == b"a" * 10 + b"b" * 12
assert decode(b"") == b""
assert decode(b"q999") == b"q" * 999
assert decode(b"a3b2c1\n") == b"aaabbc"
print("all tests passed")