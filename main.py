#!/usr/bin/env python3
"""Print the cat's one-line resignation to the entry file.

The speaker is the cat. Nine years of precise 6 a.m. breakfast duty
establish the employment record; the dog-as-brother insult triggers the
resignation, and Brenda is left to explain the departure to the dog.
"""

import os
from pathlib import Path

RESIGNATION = (
    "After nine years of 6 a.m. breakfast duty, Brenda, I resign "
    "tonight: you call the dog my brother—explain why his brother "
    "moved out."
)

MAX_CHARS = 200
MAX_WORDS = 25


def validate(text: str) -> None:
    if "\n" in text:
        raise ValueError("resignation must be one line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"length {len(text)} outside 1..{MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"{len(text.split())} words over the {MAX_WORDS}-word brief")
    for anchor in ("resign", "Brenda", "6 a.m.", "dog my brother"):
        if anchor not in text:
            raise ValueError(f"missing scene anchor {anchor!r}")


def resolve_target() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(override) if override else Path("/output")
    return folder / "entry.txt"


def main() -> None:
    validate(RESIGNATION)
    target = resolve_target()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(RESIGNATION + "\n", encoding="utf-8")
    saved = target.read_text(encoding="utf-8").rstrip("\n")
    assert saved == RESIGNATION, "readback mismatch"
    print(f"resignation filed: {len(RESIGNATION)} chars, "
          f"{len(RESIGNATION.split())} words (gates {MAX_CHARS}c/{MAX_WORDS}w)")


if __name__ == "__main__":
    main()
