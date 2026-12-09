#!/usr/bin/env python3
"""Verify entry.txt matches the chosen one-liner byte-for-byte."""

import os
import sys

LINE = "One star. He pays $2,400 a month for 'natural light' on the third floor. I am nine pounds. The stairs are forty-two. I have filed a complaint with the sun."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    try:
        raw = open(path, "rb").read()
    except OSError as e:
        print(f"entry.txt not found: {e}", file=sys.stderr)
        return 1
    if raw != LINE.encode("utf-8"):
        print("entry.txt does not match the chosen line byte-for-byte", file=sys.stderr)
        return 1
    print(f"OK: entry.txt matches ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
