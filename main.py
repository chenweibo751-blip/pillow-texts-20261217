#!/usr/bin/env python3
"""The pillow's midnight text; the full stop is the coldest part.

Compact rewrite so every line is authored in session.
"""

import os
from pathlib import Path

ENTRY = (
    "12:04 a.m. \u2014 you flipped me to the cool side, drooled on it, "
    "then hugged me like an ex you swore you'd blocked."
)


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line and "  " not in line
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        folder = Path(configured)
    elif Path("/output").is_dir() and os.access("/output", os.W_OK):
        folder = Path("/output")
    else:
        folder = Path(__file__).resolve().parent / "output"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
