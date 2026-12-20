#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review entry.

Writes the one-line review to /output/entry.txt (1-140 characters).
The harness may set MAKEFUN_OUTPUT_DIR; fall back to /output.
"""

import os

LINE = '★☆☆☆☆ Snooze and off sit 2cm apart; at 6:30 my thumb picked "unemployed" over "later."'


def main() -> None:
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("review line must be 1-140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
