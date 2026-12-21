#!/usr/bin/env python3
"""Santa's late-delivery excuse: one line, assembled from named beats.

The gate accepts 1 to 140 characters of UTF-8 text in /output/entry.txt,
so the line is validated for length and single-line shape before writing.
ENTRY_OUTPUT overrides the output path for local testing.
"""

import os
from pathlib import Path

MAX_CHARS = 140

# Each beat escalates the delay: a blocked chimney, a doorbell camera that
# does not recognise Santa, and neighbours complaining about the reindeer.
APOLOGY = "Sorry I'm late;"
CHIMNEY = "your chimney's capped since October,"
RING = "your Ring tagged me 'unknown male,'"
REINDEER = "and the reindeer are a Nextdoor parking complaint."


def build_line() -> str:
    return " ".join([APOLOGY, CHIMNEY, RING, REINDEER])


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters; cap is {MAX_CHARS}")


def main() -> None:
    line = build_line()
    validate(line)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
