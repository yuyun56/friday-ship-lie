#!/usr/bin/env python3
"""Entry for make.fun bounty: The Friday Ship Lie-Off.

Writes one line — the most convincing lie a developer tells themselves
right before shipping on a Friday — to /output/entry.txt (with a local
fallback to output/entry.txt).
"""

import os

ENTRY = (
    "Yes, it's shipping Friday \u2014 the code is done, the tests are "
    "green, and the only thing left is the three weeks of work I "
    "haven't started."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text: str) -> bool:
    """Gate: UTF-8 text of 1-140 characters, not only whitespace,
    exactly one line."""
    if not isinstance(text, str):
        return False
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return False
    if not text.strip():
        return False
    text.encode("utf-8")  # raises if not valid UTF-8-encodable
    return "\n" not in text and "\r" not in text


def main() -> None:
    if not validate(ENTRY):
        raise SystemExit("entry failed validation")
    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out_path}")


if __name__ == "__main__":
    main()
