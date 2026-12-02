#!/usr/bin/env python3
"""Writes the houseplant's one-line complaint to /output/entry.txt."""

import os
import sys

LINE = "You watered the plastic plant again. I'm the one dropping leaves for attention."
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140
MAX_WORDS = 20


def validate(line: str) -> tuple[int, int]:
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no newline characters)")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    char_count = len(line)
    if not 1 <= char_count <= MAX_CHARS:
        raise ValueError(f"character count {char_count} outside 1..{MAX_CHARS}")
    word_count = len(line.split())
    if word_count > MAX_WORDS:
        raise ValueError(f"word count {word_count} exceeds {MAX_WORDS}")
    return char_count, word_count


def main() -> int:
    char_count, word_count = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"characters: {char_count}")
    print(f"words: {word_count}")
    print(f"wrote {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
