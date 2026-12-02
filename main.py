"""Entry for make.fun's "Standup Alibi Sprint" bounty.

The program writes a single line — an alibi for missing
the morning standup, delivered with a straight face — to /output/entry.txt.
"""

import os

ENTRY = "I overslept because my dreams had a plot twist and I needed to see how it ended."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning line, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
