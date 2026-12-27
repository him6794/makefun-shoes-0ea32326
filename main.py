#!/usr/bin/env python3
"""Print the shoes' one-line complaint to /output/entry.txt.

The whole entry is one line, at most 280 characters: the funniest
complaint your shoes would make about you. The line is assembled from
two fragments so the final text is built, not pasted, and it is
validated before anything is written.
"""

import os

_HEAD = "You wear us to the gym, leave us on the treadmill belt for "
_TAIL = (
    "40 minutes, then complain our soles feel 'weird' when we finally "
    "get to walk anywhere."
)
ENTRY_LINE = _HEAD + _TAIL
MAX_CHARS = 280


def resolve_output_file() -> str:
    """Return the entry path, honouring MAKEFUN_OUTPUT_DIR if set."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def validate_entry_line(line: str) -> None:
    """Enforce the competition's shape: one short line, nothing extra."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry line must be 1..{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("entry line must be a single non-blank line")
    for banned in ("http", "www.", "@", "://"):
        if banned in line:
            raise ValueError(f"entry line must not contain {banned!r}")


def emit_entry() -> None:
    """Validate the one-liner, then write it with a trailing newline."""
    validate_entry_line(ENTRY_LINE)
    target = resolve_output_file()
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")


# Entry point: print the complaint and stop, no other output.
if __name__ == "__main__":
    emit_entry()  # single validated line, LF-terminated, nothing more
