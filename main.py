#!/usr/bin/env python3
"""One line roasting an alarm clock that rings at 6 AM on a Saturday,
written to /output/entry.txt.

Three-part structure (setup -> twist -> punchline):
  1. Setup: the alarm rings at 6 AM on a Saturday, when nobody should
     be woken up.
  2. Twist: nine minutes of snooze, framed as a severance package --
     a tiny payoff for being woken up.
  3. Punchline: the alarm promotes itself to the sleeper's manager and
     puts their sleep on a performance plan, flipping who is in charge.

The entry is exactly one roast, nothing else: no title, no explanation,
no trailing newline. It must stay within the sealed gate: 1 to 200
characters, a single line of UTF-8 text. The entry text itself is
frozen at 174 characters; only this documentation and the code around
it may change.
"""

import os
import sys

ENTRY = (
    "My alarm clock rang at 6 AM on a Saturday, gave me nine minutes of "
    "snooze like a severance package, then promoted itself to my manager "
    "and put my sleep on a performance plan."
)

MAX_CHARS = 200


def validate_entry(entry: str) -> None:
    """Enforce the sealed gate: one line, 1-200 characters."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}"
        )


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
