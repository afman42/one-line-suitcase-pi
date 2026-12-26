#!/usr/bin/env python3
"""make.fun program/v1 entry: one line from the suitcase after the trip."""
import os

ENTRY_LINE = (
    "You sat on me to zip me shut, fed me souvenirs I never asked to carry, "
    "then left me unopened by the door for a week \u2014 apparently I live here now."
)


def write_entry(out_dir):
    """Write ENTRY_LINE to <out_dir>/entry.txt: UTF-8, one line, no trailing newline."""
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_LINE)


def main():
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


if __name__ == "__main__":
    main()
