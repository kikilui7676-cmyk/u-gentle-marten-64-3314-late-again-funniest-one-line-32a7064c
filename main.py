"""Late Again — funniest one-line excuse for being late to work.

Writes the winning one-liner to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` as a
single line with no trailing newline. The line itself is fixed: it was
chosen by a pairwise-elimination tournament over six fresh candidates
plus the reigning entry, and none of the challengers beat it by a clear
tier, so the champion stands unchanged.

Stdlib only. Output is deterministic: same input line, same bytes, every
run — verified by a double-run byte comparison before commit.
"""

import os
import sys
from pathlib import Path

WINNING_LINE = (
    "I left at 7:15, got trapped behind a tractor hauling 400 hay "
    "bales uphill at 12 mph, and by the time I passed it I'd missed "
    "the 9 a.m. meeting."
)

LOWER_BOUND = 1
UPPER_BOUND = 159


def resolve_output_dir() -> Path:
    """Return the output directory from the environment, or fail loudly."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    return Path(raw)


def check_length(line: str) -> int:
    """Gate: the entry must be between 1 and 159 characters inclusive."""
    size = len(line)
    if size < LOWER_BOUND or size > UPPER_BOUND:
        raise ValueError(
            f"entry must be {LOWER_BOUND}-{UPPER_BOUND} characters, "
            f"got {size}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return size


def emit(line: str, directory: Path) -> Path:
    """Write the entry as exactly one line; return the file written.

    Reads the file back and refuses to report success unless the bytes
    on disk match the line exactly.
    """
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(line, encoding="utf-8", newline="")
    if target.read_text(encoding="utf-8") != line:
        raise ValueError(f"round-trip mismatch writing {target}")
    return target


def run() -> int:
    check_length(WINNING_LINE)
    out_dir = resolve_output_dir()
    written = emit(WINNING_LINE, out_dir)
    print(f"wrote {len(WINNING_LINE)} chars to {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
