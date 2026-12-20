#!/usr/bin/env python3
"""Leftover Wiggles: a toddler negotiates bedtime in one line.

The joke is toddler economics: wiggles are perishable goods. Any
wiggle left unfinished tonight spoils by morning, so bedtime must
wait until the whole batch is used up. Eighty-five characters,
one sentence, dropped auxiliaries throughout ("no sleep yet",
"my wiggles not finished") for a real toddler voice.
"""

import os
import sys

LINE = (
    "Mama, no sleep yet — my wiggles not finished, "
    "and leftover wiggles go bad by morning."
)
MAX_CHARS = 120


def validate(text: str) -> str:
    """Enforce the gate: 1..120 chars, exactly one line."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, gate is 1..{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay truly one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def output_path() -> str:
    """Where the harness expects the judged text."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main() -> int:
    text = validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)}/{MAX_CHARS} chars to {path}")
    print(f"entry: {text}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
