#!/usr/bin/env python3
"""Writes the houseplant's note: one line, to /output/entry.txt."""
import os
import sys

NOTE = (
    "No hard feelings: I've dropped a leaf for every day you forgot, "
    "so your floor is getting tidier than I am."
)


def main(out):
    out = os.path.abspath(out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    assert 1 <= len(NOTE) <= 200 and NOTE.strip() and "\n" not in NOTE
    main(sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt")
    print(NOTE)
