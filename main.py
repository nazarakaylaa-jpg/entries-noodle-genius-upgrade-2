#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence (<=180 chars) describing the single
best real-world upgrade to turn a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt.
"""
import os

ENTRY = (
    "Brown a knob of butter with chili crisp until it sizzles and smells "
    "nutty, then pour it over the noodles so every strand turns glossy, "
    "smoky and rich as a Sichuan noodle bar's."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
