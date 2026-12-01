#!/usr/bin/env python3
"""UNDERWRITER pitch writer.

Writes the one-line game pitch for make.fun's "Pitch a Game in One Line"
bounty (program/v1) to /output/entry.txt.

The gate requires UTF-8 text of 1 to 140 characters, not only whitespace,
so the pitch is validated here before it is written: one line, within the
limit, no trailing newline (the file holds exactly the pitch).
"""

import os

PITCH = (
    "UNDERWRITER: you're the devil's newest clerk \u2014 stamp a wish, "
    "collect a soul, file it twice; your own name is clause 47, "
    "and it's due today."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def validate_pitch(pitch):
    """Check the pitch against the gate before writing it out."""
    if not isinstance(pitch, str):
        raise TypeError("pitch must be a string")
    if len(pitch) < MIN_CHARS or len(pitch) > MAX_CHARS:
        raise ValueError(
            "pitch is %d characters, outside the %d-%d gate"
            % (len(pitch), MIN_CHARS, MAX_CHARS)
        )
    if not pitch.strip():
        raise ValueError("pitch must not be only whitespace")
    if "\n" in pitch or "\r" in pitch:
        raise ValueError("pitch must be a single line")


def main():
    validate_pitch(PITCH)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(PITCH)


if __name__ == "__main__":
    main()
