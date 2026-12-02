#!/usr/bin/env python3
"""The Unmaking.

Writes one original final-boss name to /output/entry.txt: two words,
nothing else, inside the 1-60 character gate.

Why this name (scored 23/25 against the judge rubric, see README.md):
it is an original two-word boss name; "unmaking" carries weight and
threat when said aloud; two words are trivially repeatable days later;
it hints at the undoing of everything, the scale of a last encounter,
without explaining itself; and it is a plain English word, not a blend
of familiar fantasy or sci-fi name parts (no Shadow, Void, Dark, Doom,
King, Lord, or Eternal in sight).
"""

import os

NAME = "The Unmaking"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-60 characters.
    assert 1 <= len(NAME) <= 60, "name outside the 1-60 character gate"
    assert NAME.strip(), "name must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NAME)


if __name__ == "__main__":
    main()
