#!/usr/bin/env python3
"""Weekend With the Users: one funny line about deploying on a Friday."""

import os
import sys

LINE = "I deployed on Friday so the bug could have the whole weekend to settle in and meet the users."


def output_path():
    """Return where the grader expects the entry, honoring MAKEFUN_OUTPUT_DIR."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(output_dir, "entry.txt")


def validate(line):
    """Guard the one-line contract: 1-140 characters, never only whitespace."""
    if not line.strip():
        raise ValueError("entry line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry line must be between 1 and 140 characters")


def main():
    validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
