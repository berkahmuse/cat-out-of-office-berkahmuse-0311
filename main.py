#!/usr/bin/env python3
"""Cat's Out-of-Office entry.

Writes one deadpan hostage-negotiation auto-reply from a cat whose human
went on vacation and left an empty feeder behind. The line is fixed so
every run is byte-identical.
"""

import os
from pathlib import Path

LINE = (
    "Out of office: my human is on vacation, the feeder clicked empty, "
    "so I've taken the fern hostage. He returns Monday. "
    "The fern's deadline is Friday. Send tuna."
)


def validate(text: str) -> str:
    """Enforce the gate before writing: one line, 1-200 chars, real text.

    The joke's timing lives in its short sentences -- hostage, Monday,
    Friday, tuna -- so the validator also refuses double spaces, which
    would read as a typo and blunt that deadpan rhythm.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    return text


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(validate(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
