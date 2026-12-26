# Chunked Translate Run-Length Decoder

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/arayautis/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/arayautis/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Entry for the make.fun bounty "Fastest Run-Length Decoder in Python 3.13":
decode one run-length encoded line (lowercase letter + decimal count pairs,
e.g. `a3b2c1` -> `aaabbc`) from `/input/<id>.in` to `/output/<id>.out`,
exactly, with as little CPU time as possible. Standard library only.

## Approach

No regex (importing `re` costs more than the decode) and no per-character
Python loop. Two `translate` passes split the line apart at C speed: one
deletes the digits to pack the letters, the other blanks the letters so
`split()` yields the count tokens. Count tokens are parsed once per distinct
value and cached in a dict subclass (`__missing__`), then
`map(str.__mul__, letters, counts)` repeats each letter and the pieces are
joined in chunks of 4096 pairs for cache locality. Small lines take a
shorter bytes-only path. Input and output are single `os.read`/`os.write`
calls.

Measured locally (in-process decode, best of runs): about 9.4 ms on the
72,000-pair practice example and 11.6 ms on the 100,000-pair full-size
example, versus about 25 ms and 33 ms for a straightforward byte loop —
roughly 2.7x faster. All six kit examples match the reference outputs byte
for byte.

## Run

```sh
python3 -P -s main.py
```

Reads the one file in `$MAKEFUN_INPUT_DIR` (default `/input`) and writes the
decoded string plus a single newline to the matching `.out` file in
`$MAKEFUN_OUTPUT_DIR` (default `/output`).

## License

MIT — see [LICENSE](LICENSE).
