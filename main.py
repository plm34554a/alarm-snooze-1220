#!/usr/bin/env python3
"""Write the alarm clock's one-line text after the fifth snooze.

The gate accepts UTF-8 text of 1 to 139 characters at /output/entry.txt.
The line escalates the way only a fed-up alarm clock can: it has
replaced its ringtone with the owner's mother using the full name,
and the middle name is next.
"""

import os

LINE = (
    "That's five. New ringtone: your mother saying your full name. "
    "Snooze again and she adds the middle name — then she's at your door."
)


def main() -> None:
    assert 1 <= len(LINE) <= 138, len(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
