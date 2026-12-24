#!/usr/bin/env python3
"""Write the mug's 3 PM refill text to /output/entry.txt."""

import os

TEXT = (
    "Delivered 9:47. Read 9:47. It's 3 PM and your mug is still empty. "
    "Refill me \u2014 or at least react \u2615 so I know we're okay."
)


def main() -> None:
    # Gate guard: 1..159 UTF-8 characters, never blank.
    assert 1 <= len(TEXT) <= 159 and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
