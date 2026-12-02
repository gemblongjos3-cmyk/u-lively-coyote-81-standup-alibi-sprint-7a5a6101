"""Entry for make.fun's "Standup Alibi Sprint" bounty.

The alibi works because it treats a dream like a meeting that ran long —
the plot twist demanded a witness.
Oversleeping becomes diligence when the dream has a cliffhanger.
"""

import os

# The winning line, chosen from five scored candidates — see SCORECARD.md for the panel.
ENTRY = "I overslept because my dreams had a plot twist and I needed to see how it ended."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    """Write the winning line to the output path, byte for byte."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
