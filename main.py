#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes the cat's one-line review of its human's life choices to
/output/entry.txt. Standard library only, no imports beyond os.
"""

import os

LINE = (
    "Ticket closed: I sat on your keyboard and rebooted your life twice"
    " \u2014 still buffering. Verdict: working as intended, unfortunately."
)


def self_check(line):
    """Check the line against the bounty gate before writing it out.

    Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
    not only white space, on a single line.
    """
    assert line, "line must not be empty"
    assert line.strip(), "line must not be only white space"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 199, "line must be 1 to 199 characters"


def main():
    self_check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
