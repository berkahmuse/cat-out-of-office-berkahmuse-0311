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


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(LINE)}")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
