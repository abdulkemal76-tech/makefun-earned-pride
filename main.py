#!/usr/bin/env python3
"""One Line of Earned Pride — make.fun entry.

Writes a single quiet, earned moment of pride to /output/entry.txt.
The line is assembled from named parts so the scene stays concrete:
a person, a count of attempts, the object that finally held, and
where she puts it when it works.
"""

import sys
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# Scene parts — each one names something the reader can see.
PERSON = "Mara"
ATTEMPTS = 41
OBJECT = "vase"
SUCCESS = "held water"
SETTING = "on the windowsill beside the forty that leaked"


def build_line() -> str:
    """Compose the single line from its named parts."""
    opening = f"After {ATTEMPTS} tries, {PERSON}'s {OBJECT} {SUCCESS},"
    closing = f"and she set it {SETTING}."
    return f"{opening} {closing}"


def check_line(line: str) -> None:
    """Enforce the bounty gate: 1-240 chars, one line, no bare whitespace."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if not 1 <= len(line) <= 240:
        raise ValueError(f"entry line is {len(line)} chars, must be 1-240")
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    # Content guard: the effort (a number of tries) and the closing image
    # must both survive any later edit to the scene parts.
    if str(ATTEMPTS) not in line:
        raise ValueError("entry line lost its attempt count")
    if not line.endswith("leaked."):
        raise ValueError("entry line must end on the closing image")


def main() -> int:
    line = build_line()
    check_line(line)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    # Read-back: what the grader reads must be exactly the line.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != line:
        raise ValueError("entry.txt does not match the line")
    print(f"Wrote {len(written)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
