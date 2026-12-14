#!/usr/bin/env python3
"""The Honest Excuse — one line, honest enough it might work.

The joke is built like a real status update that goes wrong at the end:
a named deck, a missed hour, and a whole Tuesday spent fixing slide 14
all sound diligent — until the last clause admits the brief was never
opened. That final confession is the part you probably should not send.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, the Q4 churn deck missed 4pm — I rebuilt slide 14's broken "
    "chart all Tuesday, then realised I'd never opened the brief you "
    "sent Monday at 9:04."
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
    if not line.endswith("9:04."):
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
