#!/usr/bin/env python3
"""Late Again v2: funniest one-line excuse for being late to work.

The entry is a single deadpan line, written straight to
$MAKEFUN_OUTPUT_DIR/entry.txt with no trailing newline, so the file
bytes are exactly the entry (119 characters / 121 bytes, inside the
1-159 gate).

Why this line: the judge rewards an excuse that reads like something
said to a boss, lands its laugh in its own words, and uses a premise
the field will not touch. A neighbour's parrot that learned the boss's
voice and issued the day off is fresh (no alarm, no traffic, no dog),
the absurd image arrives in the first clause, and the kicker turns the
blame back on the boss's own orders.
"""

import os
import sys

ENTRY = (
    "My neighbour's parrot learned your voice and ordered me to take "
    "the day off, so I followed orders \u2014 yours, technically."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
