#!/usr/bin/env python3
"""Write fino's one-line cat review to /output/entry.txt.

Stdlib only. The entry is a single fixed line: the cat files (and closes)
a support ticket on its human's life choices.
"""

import os

LINE = (
    "Ticket closed: I sat on your keyboard and rebooted your life twice "
    "\u2014 still buffering. Verdict: working as intended, unfortunately."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
