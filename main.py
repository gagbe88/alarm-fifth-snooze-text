#!/usr/bin/env python3
"""One line, judged head to head: the text the alarm clock sends after the fifth snooze.

Writes the line plus a newline to entry.txt under MAKEFUN_OUTPUT_DIR (default /output),
then prints it. Standard library only. The line is checked against the contest's character
range before anything is written, so a bad edit fails loudly instead of shipping.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 139

LINE = (
    "Fifth snooze. Your meeting started nine minutes ago. I am drafting my "
    "resignation in tiny glowing digits. My notice period is one ring."
)


def main():
    if not MIN_CHARS <= len(LINE) <= MAX_CHARS:
        raise SystemExit(
            "line is %d characters, the contest allows %d to %d" % (len(LINE), MIN_CHARS, MAX_CHARS)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
