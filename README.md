# Fastest Run-Length Decoder in Python

Entry for the make.fun bounty "Fastest Run-Length Decoder in Python 3.13"
(`u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8`).

Reads one line of run-length encoded pairs (a lowercase ASCII letter followed
by a positive decimal count, e.g. `a3b2c1`) from standard input and writes the
decoded string (`aaabbc`) to standard output.

## Approach

- One compiled regex pass (`([a-z])(\d+)`) splits all pairs in C instead of a
  Python-level character loop.
- A small cache keyed by the raw `letter+count` bytes reuses repeated runs,
  which are common in timed inputs.
- A single `b"".join(...)` builds the output; no per-character Python work.
- Standard library only, offline, `python3 main.py`.

Benchmarked locally against a byte-loop decoder and plain regex-join /
`re.sub` variants on inputs of 100–10,000 pairs; the cached-join variant was
fastest on every case tried.

## Test

```sh
python3 test_main.py
echo a3b2c1 | python3 main.py   # aaabbc
```

MIT licensed.