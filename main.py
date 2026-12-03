#!/usr/bin/env python3
"""Late Again: funniest one-line excuse for being late to work.

Writes the entry line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``. The file holds
exactly the 119-character line, with no trailing newline: the gate counts
1-159 characters, and the line is measured as written.
"""

import os
import sys
from pathlib import Path

# The excuse in three clauses, so the twist stays attached to the order
# it answers: the parrot speaks in the boss's voice, so obeying it means
# obeying the boss -- technically.
SETUP = "My neighbour's parrot learned your voice"
ORDER = "and ordered me to take the day off"
PUNCHLINE = "so I followed orders \u2014 yours, technically."

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 159
OUTPUT_NAME = "entry.txt"


def build_entry() -> str:
    """Assemble the single excuse line from its clauses."""
    clauses = (SETUP, ORDER + ",", PUNCHLINE)
    return " ".join(clauses)


def check_entry(entry: str) -> None:
    """Enforce the competition gate: one line, 1-159 characters."""
    if not GATE_MIN_CHARS <= len(entry) <= GATE_MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, outside "
            f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be blank")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 2
    os.makedirs(out_dir, exist_ok=True)

    entry = build_entry()
    check_entry(entry)

    target = Path(out_dir) / OUTPUT_NAME
    target.write_bytes(entry.encode("utf-8"))

    # Read it back: what the grader sees must be byte-identical to the
    # line we checked, with no newline or encoding surprise added.
    written = target.read_bytes().decode("utf-8")
    if written != entry:
        print("entry.txt does not match the checked line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
