#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices — make.fun entry.

Writes the cat's one-line review to /output/entry.txt.
"""

import os

LINE = "Ticket closed: I sat on your keyboard and rebooted your life twice — still buffering. Verdict: working as intended, unfortunately."

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 199


def self_check(line):
    """Gate self-check: the line must be a single non-empty line within the gate."""
    assert line, "entry line is empty"
    assert line.strip(), "entry line is only whitespace"
    assert "\n" not in line and "\r" not in line, "entry line must be a single line"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, "entry line must be 1-199 chars"


def main():
    self_check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
