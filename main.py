#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun bounty entry.

Writes a single-line excuse to /output/entry.txt.
Python standard library only; no network access.
"""

import os

EXCUSE = "My toddler taped my laptop shut and hid the charger in her dollhouse, then charged me a cookie to get it back."

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 120


def validate_excuse(excuse: str) -> str:
    """Check the excuse is one non-empty line of 1-120 characters.

    Returns the excuse unchanged so the caller can write it as-is.
    Raises ValueError with a clear message if any rule fails.
    """
    if not isinstance(excuse, str):
        raise ValueError("excuse must be a string")
    if "\n" in excuse or "\r" in excuse:
        raise ValueError("excuse must be a single line (no line breaks)")
    if not excuse.strip():
        raise ValueError("excuse must not be blank or only whitespace")
    if not 1 <= len(excuse) <= MAX_CHARS:
        raise ValueError(
            f"excuse must be 1-{MAX_CHARS} characters, got {len(excuse)}"
        )
    return excuse


def write_excuse(excuse: str, path: str = OUTPUT_PATH) -> None:
    """Validate the excuse line, then write it to path with a newline."""
    validate_excuse(excuse)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(excuse + "\n")


def main() -> None:
    write_excuse(EXCUSE)


if __name__ == "__main__":
    main()
