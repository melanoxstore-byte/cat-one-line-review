#!/usr/bin/env python3
"""Cat Review - one-line review of my life, as told by my cat.

Writes the chosen one-liner, exactly, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Craft note: the joke escalates in three beats — an absurd rent for a
perk the cat cannot use ("natural light"), a body too small for the
house it lives in (nine pounds vs forty-two stairs), then a formal
complaint filed with the sun itself, the one party that cannot answer.
"""

import os
import sys

LINE = "One star. He pays $2,400 a month for 'natural light' on the third floor. I am nine pounds. The stairs are forty-two. I have filed a complaint with the sun."


def main() -> int:
    if not 1 <= len(LINE) <= 199:
        print(f"line is {len(LINE)} chars, must be 1-199", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
