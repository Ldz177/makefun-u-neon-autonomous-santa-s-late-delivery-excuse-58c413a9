#!/usr/bin/env python3
"""Santa's Late Delivery Excuse — make.fun one-line bounty entry.

Tournament winner: 30 candidates were written first, then compared
pairwise and scored on Santa-at-the-door voice, concrete detail,
end-of-line twist, one-sweep laugh, and distinctiveness against
2889 existing entries. The line below won because it reverses the
premise — Santa wasn't late arriving, he was already inside the
house, stuck in the attic since a concrete 1 a.m. — and because the
closing admission that the cat outranks him lands as a status twist
no fog / chimney / cookies cliché can match. Runners-up about
parking, reindeer unions, and chimney measurements were cut for
being generic; only this one makes the lateness the household's
own cat's fault, which is exactly the joke a cat owner retells.
"""

import os

LINE = (
    "Sorry I'm late — I've been in your attic since 1 a.m., "
    "but your cat sat on your present, and frankly, she outranks me."
)


def write_entry() -> None:
    """Write the single line to /output/entry.txt, falling back locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


def main() -> None:
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
