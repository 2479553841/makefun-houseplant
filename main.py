#!/usr/bin/env python3
"""The Houseplant's Long Memory -- make.fun program/v1 entry.

Writes one line -- the note a neglected houseplant leaves for the
person who forgot to water it -- to /output/entry.txt.

The program is fully deterministic: the same line on every run, no
network, no clock, no randomness. It writes only inside /output,
leaving the file readable by every user (mode 0644).
"""

import os

LINE = (
    "Please don't rush on my account \u2014 my leaves have learned "
    "to droop politely while they wait for you to remember I exist."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
