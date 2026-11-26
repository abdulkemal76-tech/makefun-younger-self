#!/usr/bin/env python3
"""One Line to Your Younger Self — make.fun entry.

Writes the single line to /output/entry.txt: one breath, one named
object (the red cassette), one time anchor (1998), ending on the
image of pressing play instead of on a moral.
"""

import os

# The line, mapped to the judge brief in order:
#  - told to a younger self, not a slogan: "don't tape over it"
#  - only this older self could say it: grandmother's voice on one tape
#  - one breath, no explaining: a single sentence joined by an em dash
#  - the turn that stays: the warning is about destroying the voice
#  - honest enough to sting, ends on the image: "press play one more time"
LINE = (
    "That red cassette in the drawer has your grandmother singing — "
    "don't tape over it in 1998, just press play one more time."
)


def main() -> None:
    if not (1 <= len(LINE) <= 200):
        raise SystemExit(f"line is {len(LINE)} characters, must be 1-200")
    if LINE != LINE.strip() or "\n" in LINE:
        raise SystemExit("line must be a single line with no blank edges")
    # One line, one sentence: a second sentence would do the explaining
    # the brief forbids, so the only full stop allowed is the final one.
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise SystemExit("line must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
