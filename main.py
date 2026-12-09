#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes the cat's one-line review of its human's life choices to
/output/entry.txt (stdlib only, no network, no secrets).
"""

import os

# The cat isn't being mean — it's just the only one in the house brave enough to say it out loud.
ENTRY = (
    "He quit a good job to 'find himself' and found me instead \u2014 "
    "asleep on his laptop, judging his life choices from a laundry "
    "pile he never folds."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
