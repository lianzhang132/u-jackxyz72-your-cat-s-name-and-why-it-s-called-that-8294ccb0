#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text — the cat's name and why it is called that —
to /output/entry.txt (at most 280 characters).
"""
import os

ENTRY = (
    "Mochi, named the day he flopped onto the warm laptop like a dropped rice cake "
    "and refused to be moved — he has governed the keyboard ever since."
)


def main():
    assert 1 <= len(ENTRY) <= 280, f"entry must be 1-280 chars, got {len(ENTRY)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
