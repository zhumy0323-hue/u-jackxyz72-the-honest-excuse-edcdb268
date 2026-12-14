#!/usr/bin/env python3
"""The Honest Excuse — one line, honest enough it might work.

The joke is built like a real status update that goes wrong at the end:
a named deck, a missed hour, and a whole Tuesday spent fixing slide 14
all sound diligent — until the brief finally gets opened and slide 14
turns out not to be in it. That last clause is the part you probably
should not send.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I missed 4pm on the Q4 churn deck — I spent all Tuesday "
    "rebuilding slide 14's broken chart, then opened your Monday 9:04 "
    "brief and saw slide 14 wasn't in it."
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it is not a tight one-liner."""
    if not line.strip():
        raise ValueError("excuse must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if not 130 <= len(line) <= 170:
        raise ValueError(f"excuse must be 130-170 characters, got {len(line)}")
    # The confession has to land last, so the line must end on it.
    if not line.endswith("wasn't in it."):
        raise ValueError("excuse must end on the confession twist")
    return line


def output_path() -> Path:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if directory:
        return Path(directory) / "entry.txt"
    return Path.cwd() / "entry.txt"


def main() -> None:
    line = validate(EXCUSE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} characters, written to {path})")


if __name__ == "__main__":
    main()
