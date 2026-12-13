#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint.

Writes exactly one funny line about working with an AI coworker to
/output/entry.txt. The competition gate accepts UTF-8 text of 1 to 120
characters that is not only white space.
"""

import os
import sys

# The joke is the contrast: superhuman reading speed, then the most
# human office question there is -- which file was actually final.
LINE = (
    "My AI coworker read 10,000 company docs before standup, "
    "then asked me which one was final_final_REAL_v2."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def check(line):
    """Return a problem description, or None when the line passes the gate.

    The gate wants 1 to 120 UTF-8 characters, not only white space;
    a one-liner also has to sit on a single line to land at a glance.
    """
    if not line.strip():
        return "line is blank"
    if "\n" in line or "\r" in line:
        return "line must fit on one line"
    if not 1 <= len(line) <= MAX_CHARS:
        return "line is %d characters, outside 1-%d" % (len(line), MAX_CHARS)
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return "line is not encodable as UTF-8"
    return None


def main():
    problem = check(LINE)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
