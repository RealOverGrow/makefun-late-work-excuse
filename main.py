#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes the chosen excuse to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, else /output) and asserts the house gate:
UTF-8 text of 1 to 120 characters, a single line, not only whitespace.
Python 3 standard library only; no network, no secrets.
"""

import os
import sys

LINE = (
    "Sorry I'm late \u2014 the lift stopped between floors with a "
    "magician inside, and he made my 9 a.m. disappear."
)

MAX_CHARS = 120

def main() -> int:
    text = LINE.strip()
    # Gate: one line, 1-120 characters, not only whitespace.
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, gate is 1-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} characters")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
