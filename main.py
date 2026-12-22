#!/usr/bin/env python3
"""The Christmas Tree's Complaint -- make.fun one-line entry.

Writes one original line (at most 200 characters), spoken by the
Christmas tree itself on Christmas morning, to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output).

The line is built from the tree's grievances, in the order it would
list them if it finally got one sentence: the crooked star it has
held since December 1st, the cat that slept in its branches, the
water bowl nobody refilled -- and then the twist, that at 6 a.m.
everyone tears paper as if it were not still standing there holding
everything up.
"""

import os
import sys

MAX_CHARS = 200

# The grievances, oldest first. Each one is a concrete detail the tree
# has actually endured: a decoration held for weeks, an animal in the
# branches, a basic need ignored.
GRIEVANCES = [
    "I've held your crooked star since December 1st",
    "the cat slept in my branches",
    "nobody refilled my water",
]

# The twist lands last: Christmas morning, 6 a.m., paper tearing --
# and the tree is still on duty.
TWIST = (
    "and at 6 a.m. you're tearing paper like I'm not still "
    "standing here holding everything."
)


def build_line() -> str:
    """Assemble the complaint as a single sentence."""
    return ", ".join(GRIEVANCES) + " -- " + TWIST


def validate(line: str) -> None:
    """Fail loudly if the line breaks the competition gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    line = build_line()
    validate(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)}/{MAX_CHARS} characters to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
