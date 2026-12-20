"""Fridge grumbles entry.

Writes exactly one line (the fridge's 2 AM complaint, at most 139
characters) to /output/entry.txt, as the bounty gate requires.
"""

import os

TEXT = (
    'You told the kids "we have food at home," then ate their last '
    "six nuggets at 2 AM. I am the food at home. I counted."
)


def main() -> None:
    # Gate: UTF-8, 1-139 characters, one line, not only whitespace.
    assert 1 <= len(TEXT) <= 139, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip() == TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
