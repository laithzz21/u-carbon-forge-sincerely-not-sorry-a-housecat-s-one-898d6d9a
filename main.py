#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the single-sentence entry to /output/entry.txt (the file the
sealed scorer reads) and prints the same sentence to stdout.
Deterministic: no randomness, no time, no environment dependence.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "Sorry, but the mug was sitting in my sunbeam, the keyboard was under "
    "my paw, and the keys were filthy, so I washed them."
)

# The sealed gate: /output/entry.txt must be UTF-8 text of 1-200
# characters, not only white space, and a single sentence.
assert 1 <= len(ENTRY) <= 200, "entry fails the 1-200 character gate"
assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"


def main() -> None:
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        # No trailing newline: the gate counts every byte, and the file
        # must be byte-identical to the sentence itself.
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError:
        # The harness sandbox provides /output; if it is absent (e.g. a
        # local run), the stdout line below is still the entry.
        pass
    sys.stdout.write(ENTRY + "\n")
    sys.stdout.flush()


if __name__ == "__main__":
    main()
