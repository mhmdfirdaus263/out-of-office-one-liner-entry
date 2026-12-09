#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes a single short out-of-office auto-reply line to /output/entry.txt.
The line is warm, a little self-deprecating, and reads like something a real
person would actually set before switching off for a break.
"""

import os

ONE_LINER = (
    "I'm away, recharging my batteries and pretending my inbox doesn't "
    "exist. Back soon, slightly more human than I left."
)


def main() -> None:
    line = ONE_LINER.strip()
    # One line only: no embedded newlines, so it reads at a glance on a phone.
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line.encode("utf-8")) <= 120, "line must be 1-120 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
