#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun entry.

Writes one line (<= 280 characters) to /output/entry.txt.
Standard library only.
"""

import os


ENTRY = (
    "I'd spend my last $100 on a tank of gas, a week's groceries, "
    "and one overpriced ice cream for my kid \u2014 because the last "
    "hundred shouldn't feel like a funeral; it should feel like a "
    "normal Tuesday that still had room for joy."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
