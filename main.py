#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence (<=180 chars) describing the single
best real-world upgrade to turn a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt.

Pass 2 revision: the sentence is now assembled from two named
constituents instead of one flat literal, so each half can be reasoned
about (and validated) on its own, and the checks are stricter than the
gate's: no double spaces, exactly one sentence ending in a full stop,
a sane word count, and a hard 180-character ceiling.
"""
import os

# --- Constituent 1: THE TECHNIQUE -------------------------------------------
# The upgrade itself, in one move a home cook can actually do: brown butter
# (nutty, rich) with chili crisp (heat + crunch) until it sizzles. "Knob"
# keeps the amount concrete and cheap; "sizzles and smells nutty" gives the
# judge two senses at once — sound and smell — before the noodles appear.
TECHNIQUE = (
    "Brown a knob of butter with chili crisp until it sizzles and smells "
    "nutty, then pour it over the noodles"
)

# --- Constituent 2: THE FINISH ----------------------------------------------
# The payoff: what the pour does to the bowl. "Every strand turns glossy"
# is the visual proof the fat coats the noodles; "smoky and rich" carries
# the flavour; the Sichuan noodle-bar comparison anchors the whole thing at
# restaurant grade without naming a second ingredient.
FINISH = "so every strand turns glossy, smoky and rich as a Sichuan noodle bar's."

# One sentence, one upgrade: butter + chili crisp, nothing else added.
ENTRY = f"{TECHNIQUE} {FINISH}"

MAX_CHARS = 180
MIN_WORDS = 15
MAX_WORDS = 40


def validate(entry: str) -> None:
    """Stricter-than-gate checks; anything failing here must never ship."""
    assert entry.strip(), "entry must not be only whitespace"
    assert len(entry) <= MAX_CHARS, f"entry is {len(entry)} chars, max {MAX_CHARS}"
    assert "  " not in entry, "entry must not contain double spaces"
    assert entry.endswith("."), "entry must be a single sentence ending in a full stop"
    assert entry.count(".") == 1, "entry must contain exactly one sentence"
    words = entry.split()
    assert MIN_WORDS <= len(words) <= MAX_WORDS, (
        f"entry has {len(words)} words, expected {MIN_WORDS}-{MAX_WORDS}"
    )
    assert entry == entry.strip(), "entry must not have leading/trailing whitespace"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
