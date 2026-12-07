#!/usr/bin/env python3
"""Quantum One-Liner Sprint — make.fun entry.

Writes one funny line, spoken by a quantum computer, to /output/entry.txt.
The gate requires UTF-8 text of 1 to 280 characters, not only whitespace.
No network, no dependencies, no secrets: pure standard library.
"""

import os
import sys

# The line: a quantum computer, tired of being debugged. One breath,
# superposition up front, the observer effect as the punchline.
LINE = (
    "I am both the bug and the fix \u2014 stop observing me. "
    "Every time you look, I collapse into the wrong one."
)


def main() -> int:
    line = LINE.strip()
    if not line or len(line) > 280 or "\n" in line:
        print(
            f"error: line must be one line of 1-280 chars, got {len(line)}",
            file=sys.stderr,
        )
        return 1
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        # Fallback for local runs where /output is not writable.
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line)
    print(line)
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
