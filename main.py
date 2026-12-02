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

# The answer, in one line: no — rain is free, gallon water costs
# Rp20 thousand, and the punchline is that the bottle, not the water,
# is what we pay for. 135 characters, one line, no trailing newline,
# well inside the 140-character gate.
ANSWER = (
    "Tidak: H\u2082O-nya sama, tapi air hujan jatuh gratis dan air galon "
    "dijual Rp20 ribu \u2014 ternyata yang mahal bukan airnya, melainkan "
    "botolnya."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the answer to /output/entry.txt, exactly as it stands."""
    if not 1 <= len(ANSWER) <= 140:
        raise ValueError(
            "answer must be 1-140 characters, got %d" % len(ANSWER)
        )
    if ANSWER != ANSWER.strip():
        raise ValueError("answer must not start or end with whitespace")
    if "\n" in ANSWER or "\r" in ANSWER:
        raise ValueError("answer must be a single line")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ANSWER)


if __name__ == "__main__":
    main()
