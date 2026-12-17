"""Two Hours Late, One Perfect Excuse -- make.fun program/v1 entry.

Writes one short text message to /output/entry.txt: the excuse a
person fires off to their boss after waking up two hours late.
Pure Python standard library, no dependencies, no network.
"""

import os

ENTRY = (
    "Boss, sorry \u2014 my new blackout curtains turned sunrise into "
    "a rumor. Just woke up two hours late; sprinting in, coffee's "
    "on me."
)

MAX_CHARS = 180  # sealed gate: UTF-8 text of 1 to 180 characters
MAX_WORDS = 24   # brief: every message stays under 25 words

# The judge's brief, in order: a text to the boss after waking up
# two hours late, funny, relatable panic, original (no stock alarm
# line), believable from a flustered person. These parts must stay.
REQUIRED_PARTS = ("Boss", "sorry", "two hours late", "sprinting in")


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert len(text) <= MAX_CHARS, "entry exceeds the 180-character gate"
    assert len(text.split()) <= MAX_WORDS, "entry must stay under 25 words"
    for part in REQUIRED_PARTS:
        assert part in text, f"entry is missing required part: {part!r}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
