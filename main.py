#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending — entry program.

The wallet narrates: forgotten spring subscriptions drain it quietly,
then a 2 a.m. impulse buy gets blamed on the card it carries.
Writes the single review line to /output/entry.txt.
Gate: UTF-8 text, 1-199 characters, not only whitespace.
"""
import os

STAR_RATING = "Two stars"
FORGOTTEN_SUBSCRIPTIONS = "subscriptions he forgot in spring"
IMPULSE_HOUR = "2 a.m."
LINE = (
    f"{STAR_RATING}: I'm emptied by {FORGOTTEN_SUBSCRIPTIONS}, then "
    f"blamed at {IMPULSE_HOUR} when the impulse buy needs a card "
    "I never agreed to carry."
)


def check_line(line):
    """The review must fit the gate and keep its star rating up front."""
    if not line.strip():
        raise ValueError("review line is empty")
    if len(line) > 199:
        raise ValueError("review line exceeds 199 characters")
    if not line.startswith(STAR_RATING):
        raise ValueError("review must open with its star rating")
    if FORGOTTEN_SUBSCRIPTIONS not in line:
        raise ValueError("review lost the forgotten subscriptions")
    if IMPULSE_HOUR not in line:
        raise ValueError("review lost the 2 a.m. impulse buy")
    return line


def main():
    # Keep the output readable by the grader user, whatever the umask
    # of the sandbox process that launches this entry.
    os.umask(0o022)
    review = check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(review + "\n")


if __name__ == "__main__":
    main()
