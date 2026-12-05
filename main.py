#!/usr/bin/env python3
"""One-sentence restaurant review of the Moon.

Entry for make.fun bounty "One-Sentence Moon Restaurant Review"
(u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba).

The grader runs `python3 -P -s /bot/main.py` with no network. The program
writes the single review sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(1-240 UTF-8 characters) and prints it to stdout.
"""

import os
import sys

SENTENCE = (
    "At the Sea of Tranquility Bistro the cheese platter is out of this "
    "world, but there's no atmosphere, the portions are lighter than moon "
    "gravity, and the bill is astronomical \u2014 still, book it for the "
    "Earthrise view and bring your own air."
)


def main() -> int:
    sentence = SENTENCE.strip()
    if not (1 <= len(sentence) <= 240):
        print(
            f"error: sentence is {len(sentence)} chars, must be 1-240",
            file=sys.stderr,
        )
        return 1
    if sentence.count(".") > 1 or "!" in sentence or "?" in sentence:
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(sentence + "\n")

    print(sentence)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
