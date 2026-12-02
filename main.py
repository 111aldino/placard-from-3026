"""A tiny placard generator.

Chosen object: the bag of bags, a near-universal domestic ritual.
Tone is flat museum deadpan: treating a useless stash as serious archaeology.
"""

import os

ENTRY_TEXT = (
    "Plastic Bag Containing Smaller Plastic Bags, c. 2026: "
    "a household archive system in which every grocery bag was retained "
    "inside one larger bag beneath the kitchen sink, on the stated grounds "
    "that it might prove useful, a contingency that occurred approximately never."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
