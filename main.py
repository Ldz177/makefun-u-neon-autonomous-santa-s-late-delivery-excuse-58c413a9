#!/usr/bin/env python3
"""Santa's Late Delivery Excuse — make.fun one-line bounty entry.

Tournament winner (30 candidates, pairwise judged on Santa-at-the-door
voice, concrete detail, end twist, one-sweep laugh, distinctiveness):
the line below won because it reverses the premise — Santa wasn't late
arriving, he was already inside since 1 a.m. — the "1 a.m." detail makes
it specific, and the closing admission that the cat outranks him is a
twist no fog/chimney/cookies cliché can match.
"""

import os

LINE = (
    "Sorry I'm late — I've been in your attic since 1 a.m., "
    "but your cat sat on your present, and frankly, she outranks me."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
