import re
import sys

# Fast run-length decoder: one regex pass splits letter/count pairs in C,
# a small cache reuses repeated runs (common in timed inputs), and a single
# bytes join builds the output without per-character Python work.
_pairs = re.compile(rb"([a-z])(\d+)").findall
_cache = {}


def decode(data: bytes) -> bytes:
    parts = []
    append = parts.append
    cache_get = _cache.get
    for letter, count in _pairs(data):
        key = letter + count
        run = cache_get(key)
        if run is None:
            run = letter * int(count)
            _cache[key] = run
        append(run)
    return b"".join(parts)


if __name__ == "__main__":
    sys.stdout.buffer.write(decode(sys.stdin.buffer.read()) + b"\n")