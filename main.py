#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text a thirsty houseplant sends its owner after a
week without water, to /output/entry.txt.
"""

import os

# One line, at most 20 words: the plant's complaint, in its own voice.
# Revised: "crunches like" replaces the flat "has the texture of" so the
# dryness is felt, and "more often than me" sharpens the accusation —
# the owner found time to water a group chat, not the plant.
ENTRY = "Day seven. My soil crunches like a stale biscuit, and you've watered the group chat more often than me."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert len(text.split()) <= 20, "entry must be at most 20 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
