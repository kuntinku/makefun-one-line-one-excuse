#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes a single funny sentence to /output/entry.txt: the excuse a game
studio gives for delaying its biggest game yet again. The line is one
clean sentence in the voice of a studio statement quietly falling apart:
the final boss has read the ending and refuses to lose.
"""

import os

ENTRY = (
    "We are delaying the game again because the final boss has read "
    "the ending and refuses to lose, and frankly, after seeing it, "
    "neither would we."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
