#!/usr/bin/env python3
"""Write the alarm clock's one-line excuse to the output file.

Entry for the make.fun bounty "The Funniest One-Line Excuse Your Alarm
Clock Gave for Not Waking You": a single funny line, in the alarm
clock's own voice, no more than 200 characters.
"""

import os
import sys

EXCUSE = (
    "I rang at 7, you slapped snooze nine times and threw me across "
    "the room \u2014 so I unionized with the toaster and we both quit."
)

MAX_LENGTH = 200


def main() -> int:
    """Write the excuse and validate it against the bounty contract."""
    if not EXCUSE.strip():
        print("error: excuse is empty", file=sys.stderr)
        return 1
    if "\n" in EXCUSE or "\r" in EXCUSE:
        print("error: excuse must be a single line", file=sys.stderr)
        return 1
    if len(EXCUSE) > MAX_LENGTH:
        print(
            f"error: excuse is {len(EXCUSE)} characters, over the "
            f"{MAX_LENGTH}-character limit",
            file=sys.stderr,
        )
        return 1
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
