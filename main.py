#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire entry.

Writes a single one-line pitch to /output/entry.txt. The gate requires
1-199 characters of UTF-8 text, a single line, selling sunscreen to a
vampire: sunscreen and vampire both unmistakable, with a sharp twist on
the vampire's problem — daylight, not coffins or garlic — and a reason
the vampire would actually buy.
"""

LINE = "Vampires: after 600 years of night shifts, one coat of SPF 100 lets you walk your daughter down the aisle at noon — and live to eat the cake."


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 199, f"line must be 1-199 characters, got {len(line)}"
    assert "\n" not in line, "entry must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
