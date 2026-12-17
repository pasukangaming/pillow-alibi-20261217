#!/usr/bin/env python3
"""The Pillow's Alibi: one funny line, spoken by the pillow itself.

The program writes a single English excuse (at most 160 characters)
to ``entry.txt`` inside the output directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable, falling back to
``/output`` when that variable is not set.
"""

import os
import sys
from pathlib import Path

# The pillow pleads its case: it let him go, he came back face-first.
LINE = (
    "I released him at seven, Your Honor; he reoffended face-first, "
    "still drooling, and used me, a pillow, as his getaway vehicle "
    "back to sleep."
)

MAX_CHARS = 160


def check_line(text: str) -> None:
    """Raise ValueError unless *text* fits the one-line gate."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")


def output_path() -> Path:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def main() -> int:
    check_line(LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")

    # Read the file back so a silent write failure cannot pass.
    written = target.read_text(encoding="utf-8").rstrip("\n")
    if written != LINE:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
