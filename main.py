#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one original line to /output/entry.txt: a prediction about what AI
does to customer-support work by 2027. Stdlib only, no network.
"""

import os

ENTRY = "By 2027, support agents only talk to customers angry enough to beat the chatbot."

MIN_CHARS = 1
MAX_CHARS = 140


def validate(line: str) -> None:
    """Gate: UTF-8 text, 1-140 characters, not only whitespace, one line."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "entry is %d characters, gate requires %d-%d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be exactly the entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("round-trip mismatch: file content differs from entry")
    print("wrote %d characters to /output/entry.txt" % len(ENTRY))


if __name__ == "__main__":
    main()
