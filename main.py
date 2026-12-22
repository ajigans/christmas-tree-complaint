"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Writes the entry line to /output/entry.txt.
"""

import os

LINE = (
    "Christmas morning, and I am still the only one here who got "
    "dressed up just to hold everyone else's presents."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, "entry must be at most 160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
