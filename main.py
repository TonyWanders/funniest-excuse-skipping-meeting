#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes a single line, the funniest excuse for skipping a meeting,
to /output/entry.txt. Deterministic: the same line every run.
"""

import os

EXCUSE = (
    "I can't join the meeting, my washing machine is walking across "
    "the kitchen and I am the only one who can talk it down."
)


def write_entry(text: str, path: str) -> int:
    """Write the excuse line to path, returning its character count."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return len(text)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    write_entry(EXCUSE, "/output/entry.txt")


if __name__ == "__main__":
    main()
