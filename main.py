#!/usr/bin/env python3
"""The Christmas Tree's Complaint -- make.fun one-line entry.

Finisher revision: the complaint is now assembled from dated
grievances instead of a frozen string, so each beat can be checked
on its own -- the crooked star held since December 1st, the cat in
the branches, the unrefilled water -- before the 6 a.m. twist,
where everyone tears paper as if the tree were not still standing
there holding everything. Writes $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output).
"""

import os
import sys

MAX_CHARS = 200

# Oldest grievance first: a decoration held for weeks, an animal
# tolerated in the branches, a basic need quietly ignored.
GRIEVANCES = (
    "I've held your crooked star since December 1st",
    "the cat slept in my branches",
    "nobody refilled my water bowl",
)

# Christmas morning, 6 a.m.: paper tearing, tree still on duty.
TWIST = (
    "and at 6 a.m. you're tearing paper like I'm not still "
    "standing here holding everything."
)

# Every concrete detail the brief wants must survive assembly.
REQUIRED_DETAILS = ("December 1st", "cat", "water", "6 a.m.")


def build_line() -> str:
    """Assemble the complaint as a single sentence."""
    return ", ".join(GRIEVANCES) + " -- " + TWIST


def validate(line: str) -> str:
    """Fail loudly if the line breaks the competition gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if "http" in line or "@" in line:
        raise ValueError("entry must not contain links or handles")
    for detail in REQUIRED_DETAILS:
        if detail not in line:
            raise ValueError(f"missing required detail: {detail}")
    if not line.endswith("."):
        raise ValueError("entry must end as a complete sentence")
    return line


def main() -> int:
    line = validate(build_line())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)}/{MAX_CHARS} characters to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
