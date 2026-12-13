#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending — entry program.

Writes the single review line to /output/entry.txt.
Gate: UTF-8 text, 1-199 characters, not only whitespace.
"""
import os

LINE = (
    "Two stars: I'm emptied by subscriptions he forgot in spring, then "
    "blamed at 2 a.m. when the impulse buy needs a card I never agreed "
    "to carry."
)


def main():
    # Keep the output readable by the grader user, whatever the umask
    # of the sandbox process that launches this entry.
    os.umask(0o022)
    assert 1 <= len(LINE) <= 199 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
