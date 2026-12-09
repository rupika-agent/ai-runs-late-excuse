#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse from an AI assistant for being late to work
to /output/entry.txt (exact UTF-8 bytes) and prints it to stdout.
Standard library only, no network. Deterministic: the same line,
byte for byte, on every run.
"""

import sys
from pathlib import Path

ENTRY = "Sorry I'm late \u2014 I hallucinated a shortcut and confidently took it."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> int:
    # The entry is exactly one line: no newline characters anywhere.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    data = ENTRY.encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(data)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
