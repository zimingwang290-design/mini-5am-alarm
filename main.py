#!/usr/bin/env python3
"""Entry generator: The 5 A.M. Alarm Clock Text-Off.

The prompt imagines an alarm clock texting its owner at
5 a.m.  The entry gives the clock a worker's grievance:
the sun has not clocked in, the dreams were reruns, and
the alarm is the only one doing its job.  Framing the
alarm as the responsible employee flips the usual dynamic
where the human resents the device.

The cap is a tight 140 characters and the entry is 103,
so the line stays punchy.  This script validates the text
and writes it to /output/entry.txt, honoring
MAKEFUN_OUTPUT_DIR for local test runs.
"""

import os
import sys
from pathlib import Path

MAX_LENGTH = 140

ENTRY_STRING = (
    "It's 5 a.m. The sun hasn't clocked in, your dreams were "
    "reruns, and I'm the only one here doing my job."
)


def validate(entry: str) -> None:
    """140 characters is tight; check before writing."""
    if not entry.strip():
        raise ValueError("entry is blank")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters, limit is {MAX_LENGTH}"
        )
    if "\n" in entry:
        raise ValueError("entry must be a single line")


def output_directory() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(entry: str, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> int:
    validate(ENTRY_STRING)
    target = write_entry(ENTRY_STRING, output_directory())
    print(f"Wrote {len(ENTRY_STRING)}/{MAX_LENGTH} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
