"""Tiny holiday one-liner for make.fun.

Writes the single judged line to /output/entry.txt.
Revision pass vs judge order (charm, originality, memorable
name, doable today, no filler): the compliment now mirrors
the socks -- someone whose morning looks equally unmatched --
so the celebration lands as one warm, specific gesture.
"""

import os

LINE = (
    "Left-Sock Day: wear the mismatched pair proudly, then "
    "compliment someone whose morning looks equally unmatched."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
