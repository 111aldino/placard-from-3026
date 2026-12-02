"""A tiny museum label from the far future.

I picked the bag-of-bags because it is the most honest archive
most homes ever kept: nothing filed, nothing labelled, just quiet hope
stuffed under the sink. The joke lands better if the voice stays
flat and curatorial, so the entry is written deadpan, as if a
curator in 3026 were describing a serious storage technology.
"""

import os

ENTRY_TEXT = (
    "Plastic Bag Containing Smaller Plastic Bags, c. 2026: "
    "a household archive system in which every grocery bag was "
    "retained inside one larger bag beneath the kitchen sink, "
    "on the stated grounds that it might prove useful, "
    "a contingency that occurred approximately never."
)


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
