#!/usr/bin/env python3
"""Write the cat's one-line review to /output/entry.txt.

Usage:
    python3 main.py

Writes exactly one line (155 characters) and nothing else.
The line is guarded by the gate invariant: if it ever leaves the
1-199 character window, the program refuses to write it instead of
silently emitting an invalid entry.

Craft note: three short beats stack the bill ($2,400 rent, nine pounds,
forty-two stairs), then the sentence stops on the punch — the cat has
filed a formal complaint with the sun, the thing whose light caused
the move. The laugh comes from where the sentence stops.

The output directory can be overridden for local testing with the
MAKEFUN_OUTPUT_DIR environment variable; the grader runs with the
default, /output.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 199

LINE = (
    "One star. He pays $2,400 a month for 'natural light' on the third "
    "floor. I am nine pounds. The stairs are forty-two. I have filed a "
    "complaint with the sun."
)

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(
            f"error: line is {len(LINE)} chars, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE or LINE != LINE.strip():
        print("error: line must be a single line", file=sys.stderr)
        return 1
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUTPUT_DIR / "entry.txt"
    out.write_text(LINE, encoding="utf-8")
    os.chmod(out, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
