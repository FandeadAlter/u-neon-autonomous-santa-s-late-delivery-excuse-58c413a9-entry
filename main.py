#!/usr/bin/env python3
"""Build Santa's one-line late-delivery excuse from named story beats.

The submission gate reads /output/entry.txt and accepts a single line of
1 to 140 characters. This module keeps each beat separate so the joke's
escalation stays readable, then validates the assembled line before
writing it. Set ENTRY_OUTPUT to override the destination for local runs.
"""

import os
from pathlib import Path

CHARACTER_LIMIT = 140
DEFAULT_OUTPUT = "/output/entry.txt"

# Beat 1: the apology opens in medias res, already mid-excuse.
BEAT_APOLOGY = "Sorry I'm late;"
# Beat 2: the traditional entrance has been sealed for months.
BEAT_BLOCKED_CHIMNEY = "your chimney's capped since October,"
# Beat 3: the modern entrance misidentifies him on camera.
BEAT_DOORBELL_CAMERA = "your Ring tagged me 'unknown male,'"
# Beat 4: even waiting outside has become a neighbourhood incident.
BEAT_REINDEER_COMPLAINT = "and the reindeer are a Nextdoor parking complaint."

BEATS = (
    BEAT_APOLOGY,
    BEAT_BLOCKED_CHIMNEY,
    BEAT_DOORBELL_CAMERA,
    BEAT_REINDEER_COMPLAINT,
)


def assemble_entry(beats: tuple[str, ...] = BEATS) -> str:
    """Join the named beats with single spaces into the entry line.

    Empty or whitespace-padded beats are rejected here, rather than
    silently producing double spaces that would waste the tight
    character budget and could push a future revision over the limit.
    """
    for beat in beats:
        if not beat or beat != beat.strip():
            raise ValueError(f"beat must be non-empty and unpadded: {beat!r}")
    return " ".join(beats)


def validate_entry(line: str) -> str:
    """Return ``line`` if it satisfies the single-line length gate.

    The gate counts characters, so leading/trailing whitespace is
    treated as an error instead of being stripped: what is validated
    here must be byte-for-byte what lands in the output file.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(line) > CHARACTER_LIMIT:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {CHARACTER_LIMIT}"
        )
    return line


def resolve_output_path() -> Path:
    """Return the ENTRY_OUTPUT override, or the gate's default path."""
    return Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))


def main() -> None:
    line = validate_entry(assemble_entry())
    destination = resolve_output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
