# SPDX-License-Identifier: MIT
"""Write the refill text for an empty mug at 3 PM."""

from pathlib import Path

TEXT = "Delivered 9:47. Read 9:47. It's 3 PM and your mug is still empty. Refill me — or at least react ☕ so I know we're okay."


def main() -> None:
    if not TEXT.strip() or not 1 <= len(TEXT) <= 159:
        raise ValueError("entry must be 1-159 non-blank characters")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
