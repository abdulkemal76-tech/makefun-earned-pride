"""One Line of Earned Pride — make.fun entry.

Writes a single line of text (1 to 240 characters) to /output/entry.txt:
a quiet, earned moment of pride for someone in a scene.

The line: after 41 tries, Mara's vase finally holds water, and she sets
it on the windowsill beside the forty that leaked. The number is the
effort; the pride is inside the scene, never named; the last word is
the image.
"""

import os

MAX_CHARS = 240  # the bounty's gate: /output/entry.txt must be 1-240 chars

LINE = (
    "After 41 tries, Mara's vase held water, and she set it on the "
    "windowsill beside the forty that leaked."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, must be 1-{MAX_CHARS}")
    if text.count("\n") != 0:
        raise ValueError("line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    # Round-trip check: what the grader reads must be exactly the line.
    with open("/output/entry.txt", "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != text:
        raise ValueError("entry.txt does not match the line")
    print(f"wrote {len(written)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
