#!/usr/bin/env python3
"""One Line You Say to Your Alarm Clock.

Writes a single half-asleep line, spoken to the alarm clock when it rings
and you absolutely do not want to get up, to /output/entry.txt.

The line is a piece of snooze math: one more snooze is only nine minutes,
and nine minutes is basically a whole extra night if you don't think
about it. Deadpan, sleepy, no explanation attached.
"""

import os

LINE = (
    "One more snooze, that's all \u2014 nine minutes is basically "
    "a whole extra night if you don't think about it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    if not line or len(line) > 160:
        raise ValueError(
            f"entry line must be 1-160 characters, got {len(line)}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
