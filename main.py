#!/usr/bin/env python3
"""The Honest Excuse: writes one line to /output/entry.txt.

The line is the excuse given to a boss for missing a deadline: a flat,
specific confession (a week of opening the file, feeling the dread,
closing it, and answering 214 emails instead) that closes on the
inversion a boss can actually accept -- the inbox is at zero and the
report is still just its title.
"""
import os
import sys

LINE = (
    "I opened the file every morning this week, felt the dread, closed it, "
    "and answered 214 emails instead \u2014 my inbox is at zero and the "
    "report is still just its title."
)


def validate(text):
    """Enforce the sealed gate before writing: 1-280 characters, exactly one line,
    not only whitespace, and no trailing newline."""
    if not isinstance(text, str) or not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1 to 280 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no newline")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def main():
    text = validate(LINE)
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)  # exactly the line, no trailing newline


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        print(f"entry refused: {exc}", file=sys.stderr)
        sys.exit(1)
