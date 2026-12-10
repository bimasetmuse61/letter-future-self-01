#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter to /output/entry.txt (489 characters, UTF-8):
a letter from the writer to their future self about the night a free
mint cost half a BNB in gas, and the lesson it taught — hurry is the
most expensive fee in crypto. Standard library only, deterministic.
"""

import os

# The gate allows 1 to 500 characters of UTF-8 text, not only whitespace.
MAX_CHARS = 500

LETTER = (
    "Dear future me,\n"
    "\n"
    "Do you remember the free mint that cost you half a BNB? You pushed "
    "gas to max at 1 a.m. because the timer was screaming and the chat "
    "was already in. The NFT was free. Getting it cost more than it "
    "was worth.\n"
    "\n"
    "That night you learned hurry is the most expensive fee in crypto. "
    "Nobody was chasing you but you.\n"
    "\n"
    "So slow down. Read the button twice. If the timer scares you, let "
    "it expire \u2014 the next chance is cheaper than the rushed one.\n"
    "\n"
    "Still here, still learning. Love, you."
)


def main() -> None:
    assert 1 <= len(LETTER) <= MAX_CHARS and LETTER.strip(), (
        "letter must be 1-500 non-blank characters"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
