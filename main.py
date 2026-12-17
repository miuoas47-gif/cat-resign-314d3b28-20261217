#!/usr/bin/env python3
"""Write a house cat's one-line formal resignation letter."""

import os


LINE = (
    "Please accept my resignation, citing late feedings, unclean litter, "
    "and unacknowledged 6 a.m. yowling; management may retain the sofa "
    "I have already shredded."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as output:
        output.write(LINE + "\n")


if __name__ == "__main__":
    main()
