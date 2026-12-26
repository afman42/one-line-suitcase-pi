#!/usr/bin/env python3
"""make.fun program/v1 entry: one line from the suitcase after the trip."""
import os

LINE = (
    "You sat on me to zip me shut, fed me souvenirs I never asked to carry, "
    "then left me unopened by the door for a week \u2014 apparently I live here now."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
