#!/usr/bin/env python3
"""Write one standup excuse, one sentence, to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The line is 158 characters, inside the
contest's 1-180 gate. It is a first-person excuse for missing the
morning standup, it names concrete times and a concrete object, and
the last clause quietly turns a missed meeting into one that was
attended, and rated.
"""

import os

# One morning standup, missed because the phone rescheduled it to a
# call with the pillow.
ENTRY = (
    "My alarm went off at 7:00, I snoozed it once, and my phone "
    "rescheduled standup to a call with my pillow, which I attended "
    "for nine hours and rated five stars."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 180


def main() -> None:
    size = len(ENTRY)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-180")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
