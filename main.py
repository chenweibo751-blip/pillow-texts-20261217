#!/usr/bin/env python3
"""Write the pillow's midnight text to /output/entry.txt.
Revision: the full stop at the end is the coldest part.

One line, at most 140 characters, ending with a period. The pillow
keeps receipts: flipped to the cool side at 12:04 a.m., drooled on,
then hugged like an ex the sleeper swore was blocked -- a complaint
only the thing under your head could send.
"""

import os
from pathlib import Path

ENTRY = (
    "12:04 a.m. \u2014 you flipped me to the cool side, drooled on it, "
    "then hugged me like an ex you swore you'd blocked."
)
MAX_CHARS = 140


def validate(entry: str) -> str:
    """Return the entry stripped, or raise if it breaks the rules.

    The gate wants UTF-8 text of 1 to 140 characters; the brief wants
    one short funny line from the pillow, ending with a period.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    text = entry.strip()
    if not text:
        raise ValueError("entry is empty")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must be a single line of printable text")
    if "  " in text:
        raise ValueError("entry must not contain repeated spaces")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, limit is {MAX_CHARS}"
        )
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    return text


def output_dir() -> Path:
    """Resolve where entry.txt should be written.

    An explicit MAKEFUN_OUTPUT_DIR wins, then the harness /output
    directory when it exists and is writable, and finally an output
    folder beside this file for local runs.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    """Validate the text, write it out, and print it."""
    line = validate(ENTRY)
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    # Re-validate right before writing so nothing unchecked reaches disk,
    # and pin the file mode so the grader can always read it back.
    line = validate(line)
    target.write_text(line + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except OSError:
        pass  # Some mounted filesystems refuse chmod; do not fail the entry.
    print(line)


if __name__ == "__main__":
    main()
