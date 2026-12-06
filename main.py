#!/usr/bin/env python3
"""Entry for make.fun — What You'd Do With Your Last $100.

Writes exactly one line of plain text to entry.txt, then exits 0.
Deterministic: no randomness, no clock, no network, no input.
"""

import os
import sys

# The entry: one line, 216 characters, plain English.
# A concrete split ($38 ticket + $62 groceries), a human reason
# (coming home), and an honest admission at the end.
ENTRY = (
    "My last $100 buys a $38 train ticket home and $62 of groceries "
    "for one last dinner in my mother's kitchen, because the last "
    "money I ever spend should taste like coming home \u2014 and "
    "honestly, I stayed away far too long."
)


def output_dir():
    """Where entry.txt goes: MAKEFUN_OUTPUT_DIR when set, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def entry_text():
    """Return the single entry line, with no trailing newline inside it."""
    return ENTRY.strip()


def write_entry():
    """Write the entry as exactly one line plus a trailing newline."""
    text = entry_text()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


def main():
    """Print the entry to stdout, write entry.txt, exit 0."""
    text = entry_text()
    print(text)
    write_entry()
    return 0


if __name__ == "__main__":
    sys.exit(main())
