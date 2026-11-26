#!/usr/bin/env python3
"""One line roasting an alarm clock that rings at 6 AM on a Saturday,
written to /output/entry.txt.

The entry is exactly one roast, nothing else: no title, no explanation,
no trailing newline. It must stay within the sealed gate: 1 to 200
characters, a single line of UTF-8 text.
"""

import os
import sys

ENTRY = (
    "My alarm clock rang at 6 AM on a Saturday, gave me nine minutes of "
    "snooze like a severance package, then promoted itself to my manager "
    "and put my sleep on a performance plan."
)

MAX_CHARS = 200


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(ENTRY)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
