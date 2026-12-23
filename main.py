#!/usr/bin/env python3
"""Write the one-line entry for Santa's backup reindeer naming contest."""

import os
import sys
from pathlib import Path

# The whole entry: a single line that introduces the second-string reindeer.
ENTRY_LINE = (
    "Meet Plan Bambi, Santa's backup reindeer, "
    "stepping in only after Christmas has already gone sideways."
)

MAX_LENGTH = 160


def check_line(line):
    """Raise ValueError unless the line fits every contest constraint."""
    if line != line.strip():
        raise ValueError("entry line must not have leading or trailing spaces")
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} characters; limit is {MAX_LENGTH}"
        )
    try:
        line.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry line must be plain ASCII") from exc


def output_directory():
    """Return where entry.txt belongs, creating the folder if needed."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    folder = Path(configured) if configured else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def main():
    check_line(ENTRY_LINE)
    destination = output_directory() / "entry.txt"
    destination.write_text(ENTRY_LINE + "\n", encoding="ascii")
    print(ENTRY_LINE)
    print(f"({len(ENTRY_LINE)} characters, written to {destination})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
