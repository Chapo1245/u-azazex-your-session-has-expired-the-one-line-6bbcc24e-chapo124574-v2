#!/usr/bin/env python3
"""make.fun entry: Your Session Has Expired — the one-line version that hurts.

Writes exactly one line (99 characters) to /output/entry.txt.
Standard library only; reads no other files.
"""

import os

LINE = "Your session has expired. Please log in again. That 40-minute form you just finished never existed."


def main():
    # Deterministic: same single line on every run, no input, no randomness.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
