#!/usr/bin/env python3
"""Apakah semua air sama?

The entry program for make.fun's "Apakah semua air sama?" bounty.
It writes exactly one line to /output/entry.txt: the answer to whether
all water is the same, and why.

The line is fixed, deterministic and written with no trailing newline,
so the file holds exactly the answer and nothing else. It is 1-140
characters, plain UTF-8 text, as the bounty gate requires.

The joke is a price twist: rain falls free and tap water costs almost
nothing, yet the same H2O in a gallon jug sells for Rp20 thousand — so
what is expensive was never the water, it is the bottle. The setup is
an everyday Indonesian fact (air galon vs air hujan), the punchline
lands on the last word, and the answer is direct: no, not all water
is the same, because someone put a price tag on it.

Run:  python3 main.py
"""

import os

# The answer is built from three beats so the joke's shape is visible
# in the code: the fact (same H2O), the contrast (free rain vs Rp20
# thousand gallon water), and the punchline (the bottle is the price).
# Joined with single spaces, the line is 135 characters, one line, no
# trailing newline, well inside the 140-character gate.
SETUP = "Tidak: H\u2082O-nya sama, tapi air hujan jatuh gratis"
CONTRAST = "dan air galon dijual Rp20 ribu"
PUNCHLINE = "\u2014 ternyata yang mahal bukan airnya, melainkan botolnya."

ANSWER = " ".join((SETUP, CONTRAST, PUNCHLINE))

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 140


def build_answer() -> str:
    """Compose the one-line answer from its three beats."""
    line = " ".join((SETUP, CONTRAST, PUNCHLINE))
    if line != ANSWER:
        raise ValueError("assembled answer drifted from the locked text")
    return line


def validate(line: str) -> None:
    """Enforce the bounty's one-line gate before anything is written."""
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "answer must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(line))
        )
    if line != line.strip():
        raise ValueError("answer must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("answer must be a single line")


def write_entry(line: str) -> None:
    """Write the answer, then read it back and prove it round-tripped."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("entry.txt did not round-trip byte-for-byte")
    if len(written.encode("utf-8")) != 139:
        raise ValueError("entry.txt must be 139 UTF-8 bytes, got %d"
                         % len(written.encode("utf-8")))


def main() -> None:
    """Write the answer to /output/entry.txt, exactly as it stands."""
    line = build_answer()
    validate(line)
    write_entry(line)


if __name__ == "__main__":
    main()
