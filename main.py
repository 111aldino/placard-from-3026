"""Museum wall card, c. 3026 — writes one sentence to /output/entry.txt.

Choice of object: the plastic-bag-of-plastic-bags, a universal 2026
household artifact. Deadpan angle: treat the hoarding habit as a formal
archival system and report its stated justification ("might prove useful")
in flat curatorial language, letting the final clause ("a contingency
that occurred approximately never") carry the absurdity without winking.
"""

import os

ENTRY = (
    "Plastic Bag Containing Smaller Plastic Bags, c. 2026: a household "
    "archive system in which every grocery bag was retained inside one "
    "larger bag beneath the kitchen sink, on the stated grounds that it "
    "might prove useful, a contingency that occurred approximately never."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
