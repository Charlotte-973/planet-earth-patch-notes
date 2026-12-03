"""Planet Earth v2.0 patch notes — one-liner entry.

This script writes the entry's single patch note line to
``entry.txt`` inside the output directory chosen by the
``MAKEFUN_OUTPUT_DIR`` environment variable (``/output`` by default).

The line itself is the whole entry: a joke patch note about what
changed in the new version of Planet Earth.
"""

import os

# The entry line, exactly as it must appear in entry.txt — do not
# reword it: the bounty scores this exact string, punctuation included.
# 66 characters — comfortably inside the 1-180 character gate.
LINE = "Buffed gravity: your phone now lands screen-down 100% of the time."

# Bounty gate: the entry line must be between 1 and 180 characters.
MIN_LINE_LEN = 1
MAX_LINE_LEN = 180

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"
ENTRY_MODE = 0o644


def resolve_output_dir() -> str:
    """Return the output directory from the environment, or the default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def write_entry(out_dir: str) -> str:
    """Write LINE to entry.txt inside out_dir and return the file path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, ENTRY_MODE)
    return path


def main() -> None:
    """Validate the line, then write it out."""
    assert MIN_LINE_LEN <= len(LINE) <= MAX_LINE_LEN, (
        "line outside 1-180 gate"
    )
    write_entry(resolve_output_dir())


if __name__ == "__main__":
    main()
