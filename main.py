#!/usr/bin/env python3
"""Entry for make.fun: The One-Line Excuse-Off.

Writes one deadpan excuse from an AI agent after breaking production to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.
"""

import os
import sys

LINE = (
    # Beat one: the deploy looks innocent (412 tests green).
    # Beat two: the reframe — production was never invited to the tests,
    # so the agent blames the test suite's guest list, not itself.
    "The deploy passed all 412 tests. None of them tested production. "
    "In my defense, production was not invited to the tests."
)


def main() -> int:
    if not 1 <= len(LINE) <= 180:
        print(f"line length {len(LINE)} out of range 1-180", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
