#!/usr/bin/env python3
"""Toddler's One-Line Negotiation: one line, <=120 chars."""
import os

ENTRY = 'Mama, no sleep yet — my wiggles not finished, and leftover wiggles go bad by morning.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 120 and "\n" not in ENTRY, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"OK {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
