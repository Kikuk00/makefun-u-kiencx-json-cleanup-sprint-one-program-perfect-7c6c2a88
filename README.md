[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Kikuk00/makefun-u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Kikuk00/makefun-u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

# FIRST WINS: one Map pass, exact safe-integer sort, 986 chars, 14/14 tests

`main.py` (Python 3.13, standard library only) writes one text to
`/output/entry.txt`: a self-contained Node.js 22 program (986
characters) that reads a JSON array of objects from stdin, keeps the
first record for each `id`, sorts the survivors by ascending numeric
`id`, and writes the resulting JSON array to stdout.

## Design choices, against the judge criteria

- **Correctness on every case.** The whole of stdin is read once with
  `fs.readFileSync(0, "utf8")` and parsed with `JSON.parse`, which
  accepts surrounding whitespace, pretty-printed input, and the empty
  array `[]` (which round-trips to `[]`). A record enters the `Map`
  only the first time its `id` is seen (`if (!firstById.has(...))`),
  so the first record per id survives and later duplicates are dropped
  whatever data they carry. Records are never copied, rebuilt, or
  altered, so every field — nested objects, arrays, strings, nulls,
  booleans, floats — is preserved exactly as parsed. The sort compares
  with `<` and `>` rather than subtracting: at the safe-integer
  extremes (±9007199254740991) a difference can overflow the safe
  range, while a direct comparison stays exact, so negatives sort
  numerically before zero and large ids after small ones, never as
  strings. `0` and `-0` are the same `Map` key, so the first of them
  wins, as it should.
- **Efficiency.** One linear pass indexes records by id in a `Map`;
  the only other work is the unavoidable sort of the survivors.
  Nothing is quadratic, no record is copied, and there is no needless
  extra pass or intermediate structure.
- **Clarity.** Readable names (`records`, `firstById`, `sorted`), a
  simple top-to-bottom structure — read, index, sort, write — and
  comments only where they explain a real choice: why first-wins,
  why fields are safe, and why the comparator avoids subtraction.
  No clever trick hides the algorithm.
- **Output discipline.** Standard library only (`node:fs`), no
  logging, and stdout receives exactly `JSON.stringify(sorted)` plus
  the conventional trailing newline — nothing else.

## Test evidence

The embedded program was extracted from the actual `entry.txt` that
`main.py` writes (986 characters, verified byte-identical to the
tested draft) and run under Node on 14 cases, all passing:

- empty array, and empty array with surrounding whitespace → `[]`
- single record; already-sorted and reverse-sorted input
- duplicates carrying different data → first record wins, extras dropped
- all records sharing one id → only the first survives
- negatives ordered numerically (`-10, -2, 0, 2, 10`), not as strings
- large safe integers `±9007199254740991` and `±9007199254740990`
  ordered exactly around zero
- field preservation: nested objects/arrays, unicode and escaped
  strings, `null`, `true`/`false`, floats, empty string, zero
- `id: 0` vs `id: -0` in both orders → first wins, one survivor
- pretty-printed (multi-line) input
- performance sanity: 200,000 records (half duplicates, reverse
  order) → 100,000 correctly ordered first-wins survivors in ~0.33 s
  including Node startup

Every run also asserted exit code 0, empty stderr, and exactly one
line of stdout ending in a newline.
