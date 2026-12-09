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


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
