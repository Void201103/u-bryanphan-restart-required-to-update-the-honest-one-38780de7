#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest 'Restart Required to Install Updates' popup line
to /output/entry.txt. The line is a fixed string: deterministic by design,
so repeated runs produce byte-identical output.
"""

from pathlib import Path

ENTRY = (
    "Restart required to install updates. Your 40 unsaved tabs close in "
    "60 seconds \u2014 but don't worry, we'll reopen them as 40 blank files "
    "all named 'Recovered document (1)'."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 199 characters; fail loudly
    # here rather than shipping an invalid artifact.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the artifact is exactly the popup line.
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
