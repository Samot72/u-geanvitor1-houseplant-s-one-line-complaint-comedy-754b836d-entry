"""Houseplant's One-Line Complaint: Comedy Sprint entry.

Writes exactly one short line to /output/entry.txt and prints it.
"""

import os

ENTRY = (
    "Day 7 without water: I've made a will—the cactus gets my "
    "windowsill, you get the empty pot and the guilt."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must fit the 160-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
