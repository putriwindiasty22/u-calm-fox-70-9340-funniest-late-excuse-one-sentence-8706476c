#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting
to /output/entry.txt.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my satnav sent me through a llama sanctuary, "
    "and the head llama held me hostage until I signed a formal apology."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
