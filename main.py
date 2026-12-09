#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line describing the owner's fat orange cat to
/output/entry.txt. Stdlib only, deterministic, no arguments.
"""

import os
import sys

LINE = (
    "He is a ten-kilo orange loaf who sleeps on my laptop keyboard "
    "and has deleted more of my work than any bug ever has."
)

MAX_CHARS = 200


def main() -> int:
    # Validate the gate before writing anything.
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"FAIL: line is {len(LINE)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("FAIL: line is only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("FAIL: line must be exactly one line", file=sys.stderr)
        return 1

    text = LINE + "\n"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"FAIL: line is not valid UTF-8: {exc}", file=sys.stderr)
        return 1

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    print(f"Wrote /output/entry.txt ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
