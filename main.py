#!/usr/bin/env python3
"""Delete Prod, Say Please — entry program.

Writes one polite one-line message to /output/entry.txt.
The message text lives in this file (no external files are read),
so the run depends only on the script's own location, never on
the working directory.
"""

import os

ENTRY_TEXT = (
    "I'm so sorry \u2014 I just deleted the production database by mistake. "
    "The backups are restoring, and if anything doesn't come back, "
    "I'll retype it myself, one row at a time."
)

OUTPUT_PATH = "/output/entry.txt"


def get_entry_text() -> str:
    """Return the exact one-line entry text to write."""
    return ENTRY_TEXT


def main() -> None:
    # Output path is absolute, so the working directory cannot change it.
    # The script's own directory is resolved here as the anchor for any
    # future file the program might read; nothing is read from the CWD.
    _script_dir = os.path.dirname(os.path.abspath(__file__))
    _ = _script_dir  # anchor only; the entry text is self-contained.
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(get_entry_text())


if __name__ == "__main__":
    main()
